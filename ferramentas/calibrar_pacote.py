#!/usr/bin/env python3
"""Roda a calibração em uma pasta nova, sem usar saídas anteriores. Exemplo no LEIA-ME.md."""
import argparse
import csv
import hashlib
from importlib import metadata
import json
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys
import tempfile

F = Path(__file__).resolve().parent
R = F.parent
REVISAO = "536b0662742c02347bc0e980a01041f333bce120"
MODELO = {
    "model.bin": "3e305921506d8872816023e4c273e75d2419fb89b24da97b4fe7bce14170d671",
    "tokenizer.json": "fb7b63191e9bb045082c79fd742a3106a12c99513ab30df4a0d47fa6cb6fd0ab",
    "config.json": "b55496ac7940a7ae47d2c01eab40edfd8701feec1229d9cce3b40014383fb828",
    "vocabulary.txt": "34ce3fe1c5041027b3f8d42912270993f986dbc4bb34cf27f951e34a1e453913",
}


def hash_arquivo(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def preparar(offline):
    for k in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
        os.environ[k] = "1"
    os.environ.update(PYTHONDONTWRITEBYTECODE="1", MPLBACKEND="Agg", PYTHONUTF8="1")
    versoes = {}
    ausentes = []
    for linha in (F / "requirements-calibracao.txt").read_text().splitlines():
        if '==' not in linha or linha.startswith('#'):
            continue
        nome, esperado = linha.split('==')
        try:
            versoes[nome] = metadata.version(nome)
        except metadata.PackageNotFoundError:
            ausentes.append(nome)
            continue
        if versoes[nome] != esperado:
            print(f"Aviso de versão em {nome}. Testado com {esperado}, local {versoes[nome]}")
    if ausentes:
        sys.exit("Instale ferramentas/requirements-calibracao.txt. Ausentes " + ", ".join(ausentes))
    nativos = {}
    for cmd in ("ffmpeg", "ffprobe", "tesseract", "espeak-ng"):
        if not shutil.which(cmd):
            sys.exit(f"Programa ausente. Instale {cmd}")
        op = "-version" if cmd in ("ffmpeg", "ffprobe") else "--version"
        linha = subprocess.check_output([cmd, op], text=True).splitlines()[0]
        nativos[cmd] = linha.split("  Data at")[0].split(" Copyright")[0]
    idiomas = subprocess.check_output(["tesseract", "--list-langs"], text=True).splitlines()
    if not {"por", "eng"}.issubset(idiomas):
        sys.exit("O OCR precisa dos idiomas por e eng")
    if not Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf").is_file():
        sys.exit("Fonte ausente. Instale fonts-dejavu-core")
    from testar_lote_imagem import referencias
    referencias()
    from faster_whisper.utils import download_model
    local = os.environ.get("WHISPER_MODEL")
    if local and local != "small":
        modelo = Path(local).expanduser().resolve()
    else:
        modelo = Path(download_model("small", revision=REVISAO, local_files_only=offline))
    for arquivo, esperado in MODELO.items():
        if not (modelo / arquivo).is_file() or hash_arquivo(modelo / arquivo) != esperado:
            sys.exit(f"Confira a revisão do modelo Whisper small. Arquivo ausente ou diferente em {arquivo}")
    os.environ.update(WHISPER_MODEL=str(modelo), HF_HUB_OFFLINE="1")
    return {"python": platform.python_version(), "sistema": platform.system(), "arquitetura": platform.machine(),
            "programas": nativos, "dependencias": versoes, "modelo": "Systran/faster-whisper-small",
            "revisao": REVISAO, "sha256_modelo": MODELO, "ocr": "por+eng"}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("saida", nargs="?", help="Pasta nova. Se omitida, cria uma pasta na pasta atual.")
    ap.add_argument("--offline", action="store_true", help="Só usa os pesos já disponíveis localmente")
    ap.add_argument("--lote", action="store_true", help="Inclui os 265 controles descritivos de imagem")
    a = ap.parse_args()
    if a.saida:
        base = Path(a.saida).expanduser().resolve()
        if base.exists():
            sys.exit("Use um destino novo. Nenhuma saída anterior foi modificada.")
        base.mkdir(parents=True)
    else:
        base = Path(tempfile.mkdtemp(prefix="rodada-", dir=Path.cwd())).resolve()
    print(f"Pasta de resultados — {base}", flush=True)
    ambiente = preparar(a.offline)
    (base / "ambiente.json").write_text(json.dumps(ambiente, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    falhas = []

    def executar(nome, script, args, conferir):
        print(f"Executando {nome}", flush=True)
        r = subprocess.run([sys.executable, str(F / script), *map(str, args)], cwd=R,
                           input="", capture_output=True, text=True, errors="replace")
        txt = r.stdout + ("\n" + r.stderr if r.stderr else "")
        for caminho, substituto in [(base, "[resultados]"), (R, "[estudo]")]:
            txt = txt.replace(str(caminho), substituto)
        (base / (nome + ".txt")).write_text(txt, encoding="utf-8")
        if r.returncode != 0 or not conferir(r.stdout):
            print(f"Falhou. Confira {nome}.txt\n{txt[-650:]}", flush=True)
            falhas.append(nome)
        else:
            print(r.stdout.strip().splitlines()[-1], flush=True)

    executar("revisao", "testar_revisao.py", [], lambda s: re.findall(r"^(0[1-7]) ", s, re.M) ==
             [f"{i:02}" for i in range(1, 8)])
    executar("tempos", "testar_tempo.py", [base / "tempo"], lambda s: "35/35 quadros, 18/18 amostras" in s)
    executar("audiovisual", "teste_calibracao.py", [base / "audiovisual"],
             lambda s: "Calibração: 39/39 checagens ok" in s and
             (base / "audiovisual/calibracao-resultado.md").read_text(encoding="utf-8").count("| ✅ |") == 39)
    for nome, args in [("imagem-v4", []), ("imagem-inicial", [R / "validacao/referencias/plano_31_inicial.jpg"])]:
        executar(nome, "teste_verificar_imagem.py", args,
                 lambda s: "5/5 ok" in s and len(re.findall(r"^✅", s, re.M)) == 5)
    if a.lote:
        arq = base / "lote.csv"

        def lote_completo(_):
            with arq.open(encoding="utf-8", newline="") as f:
                linhas = list(csv.DictReader(f))
            return len(linhas) == 265 and len({(l["quadro"], l["controle"]) for l in linhas}) == 265
        executar("lote", "testar_lote_imagem.py", [arq], lote_completo)
    if falhas:
        sys.exit("Falhas em " + ", ".join(falhas))
    print("Controles principais concluídos. Avalie as divergências do lote separadamente." if a.lote
          else "Controles principais concluídos.")


if __name__ == "__main__":
    main()

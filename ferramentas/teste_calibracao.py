#!/usr/bin/env python3
"""Teste de calibração: as ferramentas acham o que sabemos que está lá?

Gera um vídeo sintético com respostas conhecidas (cortes, batidas, silêncio,
texto na tela, fala, plano repetido, movimento, fade para preto), roda o
extrator e compara o resultado com o gabarito. Depois testa o verificador da
ficha com uma ficha incompleta, uma completa e outras com erros plantados.

Uso:  python3 ferramentas/teste_calibracao.py [PASTA_DE_TRABALHO]
Rode sempre que mudar o extrator ou o ambiente. Sai com código 0 se tudo passar.
"""
import copy
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

AQUI = Path(__file__).resolve().parent
FONTE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
W, H, FPS, DUR = 720, 1280, 30, 20.0

# gabarito
CORTES = [2.0, 3.5, 6.0, 9.0, 11.5, 15.0]
SILENCIO = (16.0, 17.5)
BPM = 120
FALA_EM = 9.2
FRASE = "Olá, este é um teste de transcrição automática."


def ff(*args):
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *args], capture_output=True, text=True)
    if r.returncode:
        sys.exit("ffmpeg falhou: " + r.stderr)


def texto(t):
    return f"drawtext=fontfile={FONTE}:text='{t}':fontsize=70:fontcolor=white:borderw=6:x=(w-tw)/2:y=h*0.4"


def gerar(pasta):
    segs = [  # (duração, fonte lavfi, filtro)
        (2.0, f"color=c=0xd02020:s={W}x{H}:r={FPS}", texto("TESTE GANCHO")),
        (1.5, f"testsrc2=s={W}x{H}:r={FPS}", None),
        (2.5, f"color=c=0x2040c0:s={W}x{H}:r={FPS}", None),
        (3.0, f"color=c=0x20a040:s={W}x{H}:r={FPS}", "MOVER"),  # quadrado branco atravessando
        (2.5, f"color=c=0xe0c020:s={W}x{H}:r={FPS}", texto("PALAVRA")),
        (3.5, f"color=c=0x2040c0:s={W}x{H}:r={FPS}", None),  # repete o plano 3
        (5.0, f"gradients=s={W}x{H}:r={FPS}:speed=0.02:seed=7:c0=0xff8000:c1=0x8000ff", "fade=t=out:st=4.0:d=1.0"),
    ]
    partes = []
    for i, (d, src, filt) in enumerate(segs):
        p = pasta / f"s{i}.mp4"
        if filt == "MOVER":
            ff("-f", "lavfi", "-i", f"{src}:d={d}", "-f", "lavfi", "-i", f"color=c=white:s=120x120:r={FPS}:d={d}",
               "-filter_complex", "[0][1]overlay=x='mod(t*400,600)':y=500",
               "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "veryfast", str(p))
        else:
            ff("-f", "lavfi", "-i", f"{src}:d={d}", *(["-vf", filt] if filt else []),
               "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "veryfast", str(p))
        partes.append(p)
    (pasta / "lista.txt").write_text("".join(f"file '{p}'\n" for p in partes))
    ff("-f", "concat", "-safe", "0", "-i", str(pasta / "lista.txt"), "-c", "copy", str(pasta / "video.mp4"))
    voz = pasta / "voz.wav"
    subprocess.run(["espeak-ng", "-v", "pt-br", "-s", "150", "-w", str(voz), FRASE], check=True)
    clique = f"0.35*sin(2*PI*880*t)*exp(-40*mod(t,{60 / BPM}))"
    ff("-f", "lavfi", "-i", f"aevalsrc='{clique}':s=44100:d={DUR}", "-i", str(voz),
       "-filter_complex",
       f"[1:a]aresample=44100,adelay={int(FALA_EM * 1000)}|{int(FALA_EM * 1000)},volume=2.5[v];"
       f"[0:a][v]amix=inputs=2:duration=first:normalize=0,"
       f"volume=enable='between(t,{SILENCIO[0]},{SILENCIO[1]})':volume=0,aformat=channel_layouts=stereo[a]",
       "-map", "[a]", str(pasta / "audio.wav"))
    ff("-i", str(pasta / "video.mp4"), "-i", str(pasta / "audio.wav"), "-c:v", "copy", "-c:a", "aac",
       "-shortest", str(pasta / "calibracao.mp4"))
    return pasta / "calibracao.mp4"


def main():
    base = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(tempfile.mkdtemp(prefix="calib-"))
    base.mkdir(parents=True, exist_ok=True)
    print(f"pasta de trabalho: {base}")
    video = gerar(base)
    saida = base / "extracao"
    shutil.rmtree(saida, ignore_errors=True)
    r = subprocess.run([sys.executable, str(AQUI / "extrair.py"), str(video), str(saida), "--idioma", "pt"], capture_output=True, text=True)
    print(r.stdout[-800:], r.stderr[-1500:])

    res = []

    def chk(nome, ok, det=""):
        res.append((nome, bool(ok), det)); print(("✅" if ok else "❌"), nome, det)

    chk("extrator terminou com todas as checagens internas ok", r.returncode == 0, f"código {r.returncode}")
    meta = json.loads((saida / "metadados.json").read_text())["resumo"]
    planos = list(__import__("csv").DictReader(open(saida / "planos.csv", encoding="utf-8")))
    audio = json.loads((saida / "audio.json").read_text())
    corr = json.loads((saida / "correlacoes.json").read_text())
    vis = json.loads((saida / "visual.json").read_text())
    transc = json.loads((saida / "transcricao.json").read_text())

    chk("duração", abs(meta["duracao"] - DUR) < 0.15, f"{meta['duracao']:.2f}s")
    chk("resolução e proporção", (meta["largura"], meta["altura"], meta["proporcao"]) == (W, H, "9:16"), meta["proporcao"])
    ach = [float(p["inicio"]) for p in planos[1:]]
    tol = 1.5 / FPS
    acertos = [c for c in CORTES if any(abs(c - a) <= tol for a in ach)]
    falsos = [a for a in ach if not any(abs(c - a) <= tol for c in CORTES)]
    chk("cortes: todos achados (recall)", len(acertos) == len(CORTES), f"{len(acertos)}/{len(CORTES)}")
    chk("cortes: nenhum falso (precisão)", not falsos, f"falsos: {falsos}")
    bpm = audio["bpm"]
    chk("BPM ~120 (±5%)", abs(bpm - BPM) <= BPM * 0.05, f"{bpm}")
    s = audio["silencios"]
    chk("silêncio 16,0–17,5 s achado (±0,15 s)", any(abs(x["inicio"] - SILENCIO[0]) <= .15 and abs(x["fim"] - SILENCIO[1]) <= .15 for x in s),
        str([(x["inicio"], x["fim"]) for x in s]))
    chk("fade para preto no fim", any(b["fim"] >= DUR - 0.2 for b in vis["pretos"]), str(vis["pretos"]))
    ocr = {int(p["plano"]): p["texto_ocr"].upper() for p in planos}
    chk("OCR leu 'TESTE' no plano 1", "TESTE" in ocr.get(1, ""), ocr.get(1, ""))
    chk("OCR leu 'PALAVRA' no plano 5", "PALAVRA" in ocr.get(5, ""), ocr.get(5, ""))
    falado = " ".join(x["texto"] for x in transc["segmentos"]).lower()
    chk("transcrição contém 'teste' e 'transcrição'", "teste" in falado and "transcri" in falado, falado[:80])
    ini = min((x["inicio"] for x in transc["segmentos"]), default=-1)
    chk("fala começa perto de 9,2 s (±0,6 s)", abs(ini - FALA_EM) <= 0.6, f"{ini}")
    fracos = [c["t"] for c in vis["cortes_fracos"]]
    chk("candidatos fracos são listados para conferência", isinstance(vis.get("cortes_fracos"), list), str(fracos))
    chk("plano 6 reconhecido como repetição do 3", [3, 6] in vis["repetidos"], str(vis["repetidos"]))
    mov = {int(p["plano"]): float(p["movimento"] or 0) for p in planos}
    chk("movimento: planos 2 e 4 mais agitados que 3 e 5", min(mov[2], mov[4]) > 5 * max(mov[3], mov[5], 1e-3),
        f"2={mov[2]:.2f} 4={mov[4]:.2f} 3={mov[3]:.3f} 5={mov[5]:.3f}")
    pal1 = planos[0]["paleta"].split()[0].split(":")[0]
    rgb = tuple(int(pal1[i:i + 2], 16) for i in (1, 3, 5))
    chk("cor dominante do plano 1 é vermelha", rgb[0] > 150 and rgb[1] < 80 and rgb[2] < 80, pal1)
    cb = corr.get("corte_x_batida", {})
    chk("correlação corte x batida = 100% (cortes foram postos na batida)", cb.get("cortes_na_batida_pct") == 100.0, str(cb))

    # ---------------- verificador da ficha
    ver = [sys.executable, str(AQUI / "verificar_ficha.py")]
    ficha_p = saida / "ficha.yaml"
    r0 = subprocess.run(ver + [str(ficha_p)], capture_output=True, text=True)
    chk("verificador reprova a ficha recém-gerada (há itens manuais pendentes)", r0.returncode == 1)

    original = yaml.safe_load(ficha_p.read_text(encoding="utf-8"))
    completa = copy.deepcopy(original)
    for it in completa["itens"]:
        if it["status"] == "pendente":
            it.update(status="feito", valor="(teste)", evidencia="0:02; folha-de-contato.jpg")
            if it["como"] == "semi":
                it["conferencia"] = "(teste) conferido"
    tmp = saida / "ficha_teste.yaml"

    def rodar_com(f):
        tmp.write_text(yaml.safe_dump(f, allow_unicode=True, sort_keys=False), encoding="utf-8")
        return subprocess.run(ver + [str(tmp)], capture_output=True, text=True)

    r1 = rodar_com(completa)
    chk("verificador aprova ficha completa e correta", r1.returncode == 0, r1.stdout.splitlines()[2] if r1.returncode else "")

    def plantar(desc, mexer, espera):
        f = copy.deepcopy(completa); mexer(f)
        r = rodar_com(f)
        chk(f"verificador pega erro plantado: {desc}", r.returncode == 1 and espera in r.stdout, espera)

    def item(f, i):
        return next(x for x in f["itens"] if x["id"] == i)
    plantar("tempo fora do vídeo", lambda f: item(f, "CON.04").update(evidencia="0:45"), "passa da duração")
    plantar("semi sem conferência", lambda f: item(f, "MON.01").update(conferencia=""), "sem 'conferencia'")
    plantar("feito sem evidência", lambda f: item(f, "VIS.01").update(evidencia=""), "sem 'evidencia'")
    plantar("arquivo de evidência inexistente", lambda f: item(f, "VIS.02").update(evidencia="quadros/plano_999.jpg"), "não existe")
    plantar("n/a sem justificativa", lambda f: item(f, "AUD.09").update(status="nao_se_aplica"), "sem 'justificativa'")
    plantar("correlação com dependência pendente", lambda f: item(f, "AUD.06").update(status="pendente"), "depende de AUD.06")
    plantar("item removido", lambda f: f["itens"].pop(0), "ausente na ficha")
    plantar("arquivo da extração adulterado",
            lambda f: f["arquivos_extracao"].update({"planos.csv": "0" * 64}), "foi alterado")
    tmp.unlink(missing_ok=True)

    ok = sum(1 for _, o, _ in res if o)
    print(f"\nCalibração: {ok}/{len(res)} checagens ok")
    (base / "calibracao-resultado.md").write_text(
        "# Resultado da calibração\n\n| checagem | ok | detalhe |\n|---|---|---|\n"
        + "".join(f"| {n} | {'✅' if o else '❌'} | {str(d)[:120].replace('|', '/')} |\n" for n, o, d in res), encoding="utf-8")
    sys.exit(0 if ok == len(res) else 1)


if __name__ == "__main__":
    main()

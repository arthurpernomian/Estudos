#!/usr/bin/env python3
"""Confronta o PTS da série visual com um gabarito e com os tempos independentes do FFprobe."""
import csv
import tempfile
import json
import subprocess
import sys
from pathlib import Path

from auditar_midia import analisar
from extrair import amostrar_visual

F = Path(__file__).resolve().parent


def exigir(condicao, texto):
    if not condicao:
        raise RuntimeError(texto)


def testar(base):
    base.mkdir(parents=True, exist_ok=False)
    video = base / "intervalos.mkv"
    # A fonte é de 10 quadros/s. Retirar os índices 5 a 9 sem retimar mantém o corte em 2 s.
    subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "lavfi", "-i",
                    "color=red:s=320x180:r=10:d=2", "-f", "lavfi", "-i", "color=blue:s=320x180:r=10:d=2",
                    "-filter_complex", r"[0:v][1:v]concat=n=2:v=1:a=0,select=not(between(n\,5\,9))",
                    "-fps_mode", "vfr", "-c:v", "ffv1", str(video)], check=True)
    pts = [float(f["pts_time"]) for f in analisar(video)["quadros_v0"]]
    gabarito = [n / 10 for n in range(40) if not 5 <= n <= 9]
    exigir(pts == gabarito, "O FFprobe não encontrou os tempos previstos no arquivo de teste")
    todos = amostrar_visual(video, fps_amostra=10)
    exigir([s["t"] for s in todos] == pts, "Os tempos dos 35 quadros não coincidem com o FFprobe")
    import cv2
    with tempfile.TemporaryDirectory() as pasta:
        chaves = []
        amostrar_visual(video, limites=[0.0, 1.9, 2.0, 4.0], pasta=pasta, chaves=chaves)
        exigir(chaves[1]["t"] == 1.9 and chaves[1]["quadro_base_zero"] == 14, "Plano de um quadro invadiu o seguinte")
        ultima = cv2.imread(str(Path(pasta) / "q2.png"))
        exigir(ultima[..., 2].mean() > 240 and ultima[..., 0].mean() < 10, "A imagem deveria ser vermelha")
        print("Confirmado o plano de um quadro de 1,9 s antes do corte para o azul")
    saida = base / "extracao"
    subprocess.run([sys.executable, str(F / "extrair.py"), str(video), str(saida)], check=True)
    vis = json.loads((saida / "visual.json").read_text(encoding="utf-8"))
    serie = vis["amostragem_visual"]["amostras"]
    esperados = [n / 10 for n in range(0, 40, 2) if not 5 <= n <= 9]
    exigir([s["t"] for s in serie] == esperados, "A amostragem criou um instante ausente ou deslocou uma amostra")
    exigir(all(pts[s["quadro_base_zero"]] == s["t"] for s in serie), "O índice não corresponde ao quadro exibido")
    exigir(vis["cortes_detectados"] == [2.0], "O corte foi deslocado ou o extrator encontrou cortes adicionais")
    exigir(next(s["t"] for s in serie if s["luma"] < 50) == 2.0, "O primeiro quadro azul mudou de posição")
    exigir(serie[3]["intervalo_s"] == 0.6, "O intervalo longo foi encurtado")
    with (base / "tempos.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["indice_base_zero", "previsto_s", "ffprobe_s", "serie_10hz_s", "serie_5hz_s"])
        subset = {s["quadro_base_zero"]: s["t"] for s in serie}
        for i, s in enumerate(todos):
            w.writerow([i, gabarito[i], pts[i], s["t"], subset.get(i, "")])
    print(f"PTS confirmados — {len(pts)}/35 quadros, {len(serie)}/18 amostras a 5 Hz, intervalo de 0,4 a 1,0 s e corte em 2,0 s")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Informe uma pasta nova para o ensaio")
    testar(Path(sys.argv[1]).resolve())

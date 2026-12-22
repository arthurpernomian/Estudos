"""Executa localmente o Whisper no filme inteiro para a conferência do Estudo D."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import tempfile
from extrair import transcrever


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("video", type=Path)
    ap.add_argument("arquivo", type=Path)
    a = ap.parse_args()
    if a.arquivo.exists():
        raise SystemExit("Use um nome de saída novo")
    with tempfile.TemporaryDirectory() as tmp:
        audio = Path(tmp) / "voz.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", str(a.video), "-map", "0:a:0",
                        "-vn", "-ac", "2", "-ar", "22050", str(audio)], check=True)
        print("Áudio preparado. Transcrevendo em inglês com o modelo small.", flush=True)
        tr, aviso = transcrever(audio, os.getenv("WHISPER_MODEL") or "small", "en")
        if not tr:
            raise SystemExit(aviso)
        with a.arquivo.open("x", encoding="utf-8") as f:
            json.dump(tr, f, ensure_ascii=False, indent=1)
        print(len(tr["segmentos"]), "segmentos detectados")


if __name__ == "__main__":
    main()

"""Extrai e testa os 48 quadros-chave pelo índice conferido de cada plano, no arquivo recebido."""
import argparse
import csv
from pathlib import Path
import subprocess
from conferir_planos import cortes, gravar
from extrair import sha256
from testar_lote_imagem import ensaiar


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("video", type=Path)
    ap.add_argument("indices", type=Path)
    ap.add_argument("saida", type=Path)
    a=ap.parse_args()
    with a.indices.open(encoding="utf-8",newline="") as f:
        chaves=list(csv.DictReader(f))
    _,limites=cortes()
    if len(chaves)!=len(limites)-1 or any(int(c["plano"])!=n or not limites[n-1]<=int(c["quadro_base_zero"])<limites[n]
                                        for n,c in enumerate(chaves,1)):
        raise ValueError("Os tempos das imagens não correspondem à lista conferida")
    a.saida.mkdir(parents=True,exist_ok=False)
    expr="+".join("eq(n\\," + str(int(c["quadro_base_zero"])) + ")" for c in chaves)
    subprocess.run(["ffmpeg","-nostdin","-v","error","-i",str(a.video),"-map","0:v:0","-an","-t","60",
                    "-vf", "select="+expr+",scale=1280:720", "-fps_mode","passthrough","-q:v","2",
                    "-frames:v",str(len(chaves)),str(a.saida/"plano_%02d.jpg")],check=True)
    refs = sorted(a.saida.glob("plano_*.jpg"))
    if len(refs)!=len(chaves):
        raise ValueError("Quantidade de quadros inconsistente")
    for c,p in zip(chaves,refs):
        c.update(arquivo=p.name,sha256=sha256(p))
    gravar(a.saida/"indice.csv",chaves)
    ensaiar(a.saida/"controle_48.csv",refs=refs)


if __name__=="__main__":
    main()

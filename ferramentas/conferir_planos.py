"""Conferência independente do primeiro minuto de What If. Exige o arquivo de origem, sem recodificação de entrada."""
import csv
import json
from pathlib import Path
import sys
import subprocess

import cv2
import numpy as np

from extrair import metadados, resumo_tecnico, sha256

R = Path(__file__).resolve().parents[1]
CASO = R / 'producao-visual/referencias/estudos/casos/what-if'
REF = R / 'producao-visual/recriacao/what-if-1000-pound-weights-min1/referencias-originais'


def gravar(destino, linhas):
    with destino.open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]))
        w.writeheader()
        w.writerows(linhas)


def cortes():
    with (CASO / 'cortes-conferidos.csv').open(encoding='utf-8', newline='') as f:
        itens = list(csv.DictReader(f))
    limites = [0] + [round(float(c['tempo'])*30) for c in itens if c['conferido'] == 'sim'] + [1800]
    if len(itens) != 53 or len(limites) != 49 or sorted(set(limites)) != limites:
        raise ValueError('Confira o arquivo com as marcações de origem')
    return itens, limites


def assinatura_video(video):
    # Compara apenas os dados de imagem descodificados, na mesma ordem de apresentação.
    s = subprocess.check_output(['ffmpeg', '-loglevel', 'error', '-threads', '2', '-i', str(video), '-t', '60',
                                 '-map', '0:v:0', '-an', '-pix_fmt', 'yuv420p', '-fps_mode', 'passthrough',
                                 '-f', 'hash', '-hash', 'sha256', '-'], text=True)
    return s.strip().split('=')[-1]


def conferir(video, recorte, out):
    out.mkdir(parents=True, exist_ok=False)
    cv2.setNumThreads(1)
    tec = resumo_tecnico(metadados(video))
    if (tec['largura'], tec['altura'], tec['fps']) != (1920, 1080, 30):
        raise ValueError('Os limites de quadro destas anotações exigem a edição 1080p30')
    itens, limites = cortes()
    cap = cv2.VideoCapture(str(video))
    marcas = np.zeros(1800, dtype=int)
    for plano, (a,b) in enumerate(zip(limites, limites[1:]),1):
        marcas[a:b] = plano
    amostras, pares, giz = [], [], []
    prev = None
    for i in range(1800):
        ok, frame = cap.read()
        if not ok:
            raise ValueError(f'Falha no quadro {i}')
        amostras.append(cv2.resize(frame, (64,36), interpolation=cv2.INTER_AREA))
        y = cv2.cvtColor(cv2.resize(frame, (960,540), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
        if prev is not None and marcas[i] == marcas[i-1]:
            delta = cv2.absdiff(y, prev)
            fracao = (delta>10).mean()
            pares.append(dict(plano=int(marcas[i]), de=i-1, para=i, fracao_acima_10=round(float(fracao),7),
                              quase_igual=int(fracao < 0.003)))
            if 420 < i <= 470:
                giz.append(dict(de=i-1, para=i, fase_inicial=(i-1)%2,
                                diferenca_media=round(float(delta[122:381,593:871].mean()),6)))
        prev = y
    cap.release()
    gravar(out/'pares.csv',pares)
    gravar(out/'giz.csv',giz)
    bank = np.array(amostras)
    planos = []
    for n, (a,b) in enumerate(zip(limites,limites[1:]),1):
        quadro = cv2.imread(str(REF / f'plano_{n:02}.jpg'))
        mini = cv2.resize(quadro,(64,36),interpolation=cv2.INTER_AREA)
        dif = np.abs(np.subtract(bank,mini,dtype=np.int16)).mean(axis=(1,2,3))
        k = int(dif.argmin())
        local = a + int(dif[a:b].argmin())
        ps = [p for p in pares if p['plano']==n]
        planos.append(dict(plano=n, inicio_quadro=a, fim_exclusivo=b, inicio_s=round(a/30,6),
                           duracao_quadros=b-a, pares=len(ps), quase_iguais=sum(p['quase_igual'] for p in ps),
                           maior_que_3=int(b-a>3), quadro_local=local, erro_local=round(float(dif[local]),4),
                           melhor_no_minuto=k, erro_minuto=round(float(dif[k]),4),
                           minimo_no_plano=int(abs(float(dif[local]-dif[k]))<1e-9)))
    gravar(out/'planos.csv',planos)
    resumo = dict(sha256_arquivo=sha256(video), bytes=video.stat().st_size, duracao_s=tec['duracao'],
                  fps=tec['fps'], total_primeiro_minuto=len(bank), n_planos=len(planos),
                  com_minimo_no_plano=sum(p['minimo_no_plano'] for p in planos),
                  erro_mediano=float(np.median([p['erro_local'] for p in planos])),
                  tres_ou_menos=[p['plano'] for p in planos if p['duracao_quadros']<=3],
                  planos_com_quase_iguais={p['plano']:p['quase_iguais'] for p in planos if p['quase_iguais'] and p['maior_que_3']},
                  giz_por_fase_inicial={str(i):round(float(np.mean([g['diferenca_media'] for g in giz if g['fase_inicial']==i])),4) for i in (0,1)})
    print(json.dumps(resumo,ensure_ascii=False),flush=True)
    original = assinatura_video(video)
    amostra = assinatura_video(recorte)
    if original != amostra:
        raise ValueError('Os pixels do recorte não correspondem ao vídeo fornecido')
    resumo['sha256_yuv420p_min1'] = original
    (out/'conferencia.json').write_text(json.dumps(resumo,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


if __name__ == '__main__':
    if len(sys.argv)!=4:
        sys.exit("Uso: python ferramentas/conferir_planos.py VIDEO MIN1 PASTA_NOVA")
    conferir(*(Path(p) for p in sys.argv[1:]))

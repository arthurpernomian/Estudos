"""Repete as medidas definidas nos estudos E e F em pares selecionados da v4."""
import argparse
import csv
import hashlib
from io import BytesIO
from pathlib import Path
import sys

import cv2
import numpy as np
from PIL import Image
from skimage.color import rgb2lab, deltaE_ciede2000
from skimage.metrics import structural_similarity

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "producao-visual/recriacao/what-if-1000-pound-weights-min1/referencias-originais"
E = ROOT / "validacao/what-if/edicoes"
SHA = 'ac4f8c4b88af6d963118cbf40ad93176d092abbedfcb752601ae1866352656e6'
ORIGINAIS = {'juiz': 47, 'elenco': 40, 'maru': 4}


def original(n):
    return np.asarray(Image.open(P / f'plano_{n:02}.jpg').convert('RGB'))


def salvar(p, rows):
    with p.open('x', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def carregar_clip(p):
    import torch
    import open_clip
    if p:
        with p.open('rb') as f:
            if hashlib.file_digest(f,'sha256').hexdigest() != SHA:
                raise ValueError('Os pesos não coincidem com os da rodada')
    torch.set_num_threads(1)
    model, _, pre = open_clip.create_model_and_transforms('ViT-B-32', pretrained=str(p) if p else 'laion2b_s34b_b79k')
    model.eval()

    def cosseno(a, b):
        with torch.no_grad():
            v = model.encode_image(torch.stack([pre(Image.fromarray(x)) for x in (a,b)]))
            return round(float(torch.nn.functional.cosine_similarity(v[0], v[1],dim=0)),5)
    return cosseno


def medir(nome, regiao, a, b, clip):
    lum = [cv2.cvtColor(x,cv2.COLOR_RGB2GRAY) for x in (a,b)]
    s = structural_similarity(*lum, data_range=255, gaussian_weights=True, sigma=1.5, win_size=11,
                              use_sample_covariance=False, K1=.01, K2=.03)
    mse = np.mean((a.astype(np.float64)-b)**2)
    psnr = float(10*np.log10(255**2/mse)) if mse else float('inf')
    d = deltaE_ciede2000(rgb2lab(a),rgb2lab(b))
    return dict(par=nome,regiao=regiao,ssim_luma=round(float(s),6),psnr_rgb_db=round(psnr,4),
                delta_e2000=round(float(d.mean()),5),cosseno_clip=clip(a,b) if clip else '')


def fora(nome, a, editada):
    # A linha de base inclui o JPEG do ensaio do estudo F.
    area={'juiz':(0,0,700,720),'maru':(0,0,650,720),'elenco':(0,0,1280,200)}[nome]
    x,y,x2,y2=area
    recorte=np.s_[y:y2,x:x2]
    filtro = Image.Resampling.LANCZOS
    tmp=BytesIO()
    Image.fromarray(a).resize(editada.size,filtro).save(tmp,format='JPEG',quality=85)
    tmp.seek(0)
    orig=a[recorte].astype(float)
    b=np.asarray(editada.resize((1280,720),filtro))[recorte].astype(float)
    base=np.asarray(Image.open(tmp).convert('RGB').resize((1280,720),filtro))[recorte].astype(float)
    err=np.abs(orig-b)
    ctrl=np.abs(orig-base)
    return dict(par=nome, x0=x,y0=y,x1_exclusivo=x2,y1_exclusivo=y2,
                media_abs=round(float(err.mean()),4),p95=float(np.percentile(err,95)),
                base_media=round(float(ctrl.mean()),4),base_p95=float(np.percentile(ctrl,95)),
                fator=round(float(err.mean()/ctrl.mean()),3),
                **{f'delta_{canal}':round(float((b-orig)[...,i].mean()),3) for i,canal in enumerate('RGB')})


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('saida',type=Path)
    ap.add_argument('--pesos',type=Path,help='open_clip_model.safetensors da revisão indicada no guia')
    ap.add_argument('--sem-clip',action='store_true')
    a=ap.parse_args()
    a.saida.mkdir(parents=True,exist_ok=False)
    cv2.setNumThreads(1)
    clip=None if a.sem_clip else carregar_clip(a.pesos)
    dados, preservacao=[],[]
    for nome,n in ORIGINAIS.items():
        src=original(n)
        ed=Image.open(E/f'{nome}.png').convert('RGB')
        if ed.size != (1672,941) or src.shape != (720,1280,3):
            raise ValueError('Dimensões do par incompatíveis com a v4')
        b=cv2.resize(np.asarray(ed),(1280,720),interpolation=cv2.INTER_AREA)
        preservacao.append(fora(nome,src,ed))
        dados.append(medir(nome,'quadro',src,b,clip))
        if nome=='juiz':
            for reg,(x,y,x2,y2) in [('juiz',(.55,.25,.98,.95)),('cabeca_estimada',(.58,.27,.74,.47))]:
                box=np.s_[int(y*720):int(y2*720),int(x*1280):int(x2*1280)]
                dados.append(medir(nome,reg,src[box],b[box],clip))
        if nome!='maru':
            ok, enc=cv2.imencode('.jpg',cv2.cvtColor(src,cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,35])
            if not ok:
                raise ValueError('Falha no controle JPEG')
            jpeg=cv2.cvtColor(cv2.imdecode(enc,cv2.IMREAD_COLOR),cv2.COLOR_BGR2RGB)
            dados.append(medir(f'jpeg35_{n}','quadro',src,jpeg,clip))
            dados.append(medir(f'vizinhos_{n-1}_{n}','quadro',src,original(n-1),clip))
        print(nome, dados[-1],preservacao[-1],flush=True)
    salvar(a.saida/'similaridade.csv',dados)
    salvar(a.saida/'preservacao.csv',preservacao)


if __name__=='__main__':
    main()

#!/usr/bin/env python3
"""Teste real do estudo E (21/12/2026): métricas de referência completa nas edições v4 x quadros originais.
SSIM de Wang et al. 2004 (janela gaussiana 11x11, sigma 1,5, K1=0,01, K2=0,03) sobre a luminância Y (BT.601),
PSNR, ΔE2000 médio (CIEDE2000, Sharma et al. 2005) e cosseno CLIP ViT-B-32 (laion2b_s34b_b79k, o mesmo do estilo.py).
A imagem gerada (1672x941) é reduzida para 1280x720 (INTER_AREA) para alinhar com o original.
Âncoras: original x ele mesmo recodificado em JPEG q35 (só técnica) e original x plano vizinho (conteúdo diferente).
Uso: python3 medir_v4.py  (rodar na raiz do repositório)"""
import csv, sys
import cv2, numpy as np
D = "producao-visual/recriacao/what-if-1000-pound-weights-min1/"
def ld(p): 
    im = cv2.imread(p); assert im is not None, p
    return cv2.resize(im, (1280, 720), interpolation=cv2.INTER_AREA) if im.shape[:2] != (720, 1280) else im
def Y(b): return (0.114*b[...,0] + 0.587*b[...,1] + 0.299*b[...,2]).astype(np.float64)
def ssim(a, b):
    x, y = Y(a), Y(b); C1, C2 = (0.01*255)**2, (0.03*255)**2
    g = lambda z: cv2.GaussianBlur(z, (11, 11), 1.5)
    mx, my = g(x), g(y); sxx = g(x*x)-mx*mx; syy = g(y*y)-my*my; sxy = g(x*y)-mx*my
    m = ((2*mx*my+C1)*(2*sxy+C2))/((mx*mx+my*my+C1)*(sxx+syy+C2))
    return float(m[5:-5, 5:-5].mean())
def psnr(a, b):
    e = np.mean((a.astype(float)-b.astype(float))**2); return 99.0 if e == 0 else float(10*np.log10(255**2/e))
def lab(b):
    f = b[..., ::-1].astype(np.float64)/255; f = np.where(f > 0.04045, ((f+0.055)/1.055)**2.4, f/12.92)
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = f @ M.T / np.array([0.95047, 1.0, 1.08883])
    t = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787*xyz+16/116)
    return np.stack([116*t[..., 1]-16, 500*(t[..., 0]-t[..., 1]), 200*(t[..., 1]-t[..., 2])], -1)
def de2000(l1, l2):
    L1, a1, b1 = np.moveaxis(l1, -1, 0); L2, a2, b2 = np.moveaxis(l2, -1, 0)
    C1 = np.hypot(a1, b1); C2 = np.hypot(a2, b2); Cm = (C1+C2)/2
    G = 0.5*(1-np.sqrt(Cm**7/(Cm**7+25**7))); a1p, a2p = (1+G)*a1, (1+G)*a2
    C1p, C2p = np.hypot(a1p, b1), np.hypot(a2p, b2)
    h1 = np.degrees(np.arctan2(b1, a1p)) % 360; h2 = np.degrees(np.arctan2(b2, a2p)) % 360
    dL = L2-L1; dC = C2p-C1p; dh = h2-h1
    dh = np.where(C1p*C2p == 0, 0, np.where(dh > 180, dh-360, np.where(dh < -180, dh+360, dh)))
    dH = 2*np.sqrt(C1p*C2p)*np.sin(np.radians(dh/2))
    Lm = (L1+L2)/2; Cmp = (C1p+C2p)/2; hs = h1+h2
    hm = np.where(C1p*C2p == 0, hs, np.where(np.abs(h1-h2) <= 180, hs/2, np.where(hs < 360, (hs+360)/2, (hs-360)/2)))
    T = 1-0.17*np.cos(np.radians(hm-30))+0.24*np.cos(np.radians(2*hm))+0.32*np.cos(np.radians(3*hm+6))-0.20*np.cos(np.radians(4*hm-63))
    dth = 30*np.exp(-((hm-275)/25)**2); RC = 2*np.sqrt(Cmp**7/(Cmp**7+25**7))
    SL = 1+0.015*(Lm-50)**2/np.sqrt(20+(Lm-50)**2); SC = 1+0.045*Cmp; SH = 1+0.015*Cmp*T; RT = -np.sin(np.radians(2*dth))*RC
    return np.sqrt((dL/SL)**2+(dC/SC)**2+(dH/SH)**2+RT*(dC/SC)*(dH/SH))
def crop(im, c): h, w = im.shape[:2]; return im[int(c[1]*h):int(c[3]*h), int(c[0]*w):int(c[2]*w)]
_clip = None
def clipcos(a, b):
    global _clip
    import torch, open_clip
    from PIL import Image
    if _clip is None:
        m, _, pre = open_clip.create_model_and_transforms("ViT-B-32", pretrained="laion2b_s34b_b79k"); m.eval(); _clip = (m, pre)
    m, pre = _clip
    with torch.no_grad():
        e = [m.encode_image(pre(Image.fromarray(x[..., ::-1])).unsqueeze(0)) for x in (a, b)]
        e = [v/v.norm() for v in e]
    return float((e[0]@e[1].T).item())
def jpeg(im, q=35): return cv2.imdecode(cv2.imencode(".jpg", im, [cv2.IMWRITE_JPEG_QUALITY, q])[1], cv2.IMREAD_COLOR)
# regiões (x0,y0,x1,y1 normalizados)
J_OFICIAL = (0.55, 0.25, 0.98, 0.95)   # dado pelo coordenador: juiz no plano 47
J_CABECA = (0.58, 0.27, 0.74, 0.47)    # minha estimativa visual: só a cabeça (a parte que o modelo redesenhou)
E = {"alta": (0.15, 0.2481, 0.2516, 0.9361), "bruto": (0.3026, 0.2676, 0.5, 0.9343),
     "colosso": (0.5417, 0.3324, 0.6651, 0.9361), "veloz": (0.776, 0.3176, 0.9099, 0.9407)}  # v5/plano40/caixas.json
casos = [
    ("juiz_v4 x plano_47 (usuário: próximo)", D+"imagens-geradas/juiz_ref_v4.png", D+"referencias-originais/plano_47.jpg",
     {"quadro": (0, 0, 1, 1), "juiz (caixa oficial)": J_OFICIAL, "juiz só cabeça (estimada)": J_CABECA}),
    ("elenco_v4 x plano_40 (usuário: fora)", D+"imagens-geradas/elenco_ref_v4.png", D+"referencias-originais/plano_40.jpg",
     dict({"quadro": (0, 0, 1, 1), "4 atletas (união das caixas)": (0.15, 0.2481, 0.9099, 0.9407)}, **E)),
    ("âncora: plano_47 x plano_47 JPEG q35", "JPEG:"+D+"referencias-originais/plano_47.jpg", D+"referencias-originais/plano_47.jpg",
     {"quadro": (0, 0, 1, 1), "juiz (caixa oficial)": J_OFICIAL}),
    ("âncora: plano_40 x plano_40 JPEG q35", "JPEG:"+D+"referencias-originais/plano_40.jpg", D+"referencias-originais/plano_40.jpg",
     {"quadro": (0, 0, 1, 1), "4 atletas (união das caixas)": (0.15, 0.2481, 0.9099, 0.9407)}),
    ("âncora: plano_46 x plano_47 (vizinho, mesmo estilo)", D+"referencias-originais/plano_46.jpg", D+"referencias-originais/plano_47.jpg",
     {"quadro": (0, 0, 1, 1)}),
    ("âncora: plano_39 x plano_40 (vizinho, mesmo estilo)", D+"referencias-originais/plano_39.jpg", D+"referencias-originais/plano_40.jpg",
     {"quadro": (0, 0, 1, 1)}),
]
w = csv.writer(sys.stdout); w.writerow(["caso", "regiao", "ssim", "psnr_db", "dE2000_medio", "clip_cos"])
for nome, pa, pb, regs in casos:
    a = jpeg(ld(pa[5:])) if pa.startswith("JPEG:") else ld(pa); b = ld(pb)
    la, lb = lab(a), lab(b)
    for rn, c in regs.items():
        ca, cb = crop(a, c), crop(b, c)
        w.writerow([nome, rn, f"{ssim(ca, cb):.4f}", f"{psnr(ca, cb):.2f}", f"{de2000(crop(la, c), crop(lb, c)).mean():.2f}", f"{clipcos(ca, cb):.4f}"])

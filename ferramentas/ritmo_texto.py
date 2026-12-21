"""Medidas locais de roteiro. Cada intervalo representa uma palavra revisada."""
from unicodedata import normalize
from math import isfinite

def cps(texto, duracao):
    if not isfinite(duracao) or duracao<=0: raise ValueError("Duração inválida")
    return len(normalize("NFC","".join(texto.splitlines())))/duracao

def medir(a,b,intervalos):
    if not all(map(isfinite,(a,b))) or b<=a: raise ValueError("Janela inválida")
    n=0
    blocos=[]
    for x,y in sorted(intervalos):
        if not all(map(isfinite,(x,y))) or y<=x: raise ValueError("Intervalo inválido")
        n+=int(a<=x<b)
        x,y=max(x,a),min(y,b)
        if y<=x: continue
        if blocos and x<=blocos[-1][1]: blocos[-1][1]=max(y,blocos[-1][1])
        else: blocos.append([x,y])
    d=sum(y-x for x,y in blocos)
    pausas=[round(j[0]-i[1],9) for i,j in zip(blocos,blocos[1:])]
    return dict(palavras=n,ppm=60*n/(b-a),fracao=d/(b-a),ppm_ativo=60*n/d if d else None,
                pausas_internas=pausas,acima_03=sum(x>.3 for x in pausas),acima_1=sum(x>1 for x in pausas))

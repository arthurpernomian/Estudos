"""Confronta as marcações, os instantes dos quadros e duas transcrições da referência."""
import argparse
import csv
import json
from pathlib import Path
import re

from conferir_planos import cortes, gravar
from extrair import _scores_de_cena, metadados
from ritmo_texto import medir


def ler(path):
    return json.loads(path.read_text(encoding='utf-8'))


def palavras(tr):
    return [w for s in tr['segmentos'] for w in s['palavras']]


def ocupacao(intervalos,a,b):
    validos = [(i,f) for i,f in intervalos if f>i]
    return medir(a,b,validos)


def resumo(tr, a, b):
    tokens = palavras(tr)
    falas = [s for s in tr['segmentos'] if a<=s['inicio']<b]
    blocos = ocupacao([(s['inicio'],s['fim']) for s in tr['segmentos']], a,b)
    p = ocupacao([(w['i'],w['f']) for w in tokens],a,b)
    selecionadas = [w for w in tokens if a<=w['i']<b]
    n = len(selecionadas)
    return dict(inicio_s=a, fim_s=b, segmentos_iniciados=len(falas),
                itens_com_tempo=n, intervalos_de_duracao_nula=sum(w['f']<=w['i'] for w in selecionadas),
                itens_por_minuto=round(n*60/(b-a),3), ocupacao_segmentos_pct=round(blocos['fracao']*100,3),
                ocupacao_palavras_pct=round(p['fracao']*100,3),
                pausas_acima_03=p['acima_03'],pausas_acima_1=p['acima_1'],
                maior_pausa_interna_s=max(p['pausas_internas'],default=None),
                you_your=sum(len(re.findall(r"\b(?:you|your)\b",w['p'],flags=re.I)) for w in selecionadas))


def relatorio(tr,duracao):
    r=resumo(tr,0,duracao)
    n=sum(len(s['texto'].split()) for s in tr['segmentos'])
    r['palavras_por_espacos']=n
    r['ppm_janela']=round(n*60/duracao,3)
    for k in ('segmentos','palavras'):
        r['ppm_sobre_'+k]=round(n*60/(duracao*r['ocupacao_'+k+'_pct']/100),3)
    return r


def medidas_cortes(t, palavras):
    return {f'dentro_margem_{ms}ms':int(any(w['i']+ms/1000<t<w['f']-ms/1000 for w in palavras)) for ms in (0,30,50,100)}


def conferir(video,recorte,pasta,inteiro,saida):
    saida.mkdir(parents=True,exist_ok=False)
    itens,lim=cortes()
    vis=ler(pasta/'visual.json')
    auto=vis['cortes_detectados']
    marcados={float(l['tempo']) for l in itens if l['conferido']=='sim'}
    rejeitados={float(l['tempo']) for l in itens if l['conferido']=='nao'}
    luma=_scores_de_cena(recorte,'',.07)
    antigo={round(t,3) for t,v in luma.items() if v>.30 and .05<t<59.95}
    if len(set(auto))!=len(auto) or not antigo:
        raise ValueError("Detecções duplicadas ou sem controle inicial")
    def desempenho(conj):
        tp,fp,fn=len(conj&marcados),len(conj&rejeitados),len(marcados-conj)
        return dict(detectados=len(conj),aceitos=tp,rejeitados=fp,perdidos=fn,
                    sem_rotulo=sorted(conj-marcados-rejeitados),
                    precisao_nos_rotulados_pct=round(100*tp/(tp+fp),3) if tp+fp else None,
                    cobertura_dos_marcados_pct=round(100*tp/len(marcados),3))
    tr=ler(pasta/'transcricao.json')
    full=ler(inteiro)
    dur=float(metadados(video)['format']['duration'])
    ps=palavras(tr)
    aval=[]
    for item in itens:
        t=float(item['tempo'])
        aval.append(dict(**item,quadro=round(t*30),luma_030=int(t in antigo),padrao=int(t in auto),
                         **medidas_cortes(t,ps)))
    gravar(saida/'cortes.csv',aval)
    referencia=[]
    for ms in (0,30,50,100):
        intervalos=[(w['i']+ms/1000,w['f']-ms/1000) for w in ps]
        r=ocupacao(intervalos,0,60)
        n=sum(l[f'dentro_margem_{ms}ms'] for l in aval if l['conferido']=='sim')
        referencia.append(dict(margem_ms=ms, internos=n, total=len(marcados), observados_pct=round(100*n/len(marcados),3),
                               tempo_elegivel_pct=round(r['fracao']*100,3),itens_elegiveis=r['palavras']))
    gravar(saida/'margens.csv',referencia)
    pp=vis['quadros_chave']
    if len(pp)!=len(lim)-1:
        raise ValueError('Quantidade de quadros-chave incompatível com o CSV')
    for i,(q,a,b) in enumerate(zip(pp,lim,lim[1:]),1):
        if q['plano']!=i or not a<=q['quadro_base_zero']<b or abs(q['quadro_base_zero']/30-q['t'])>1e-6:
            raise ValueError(f'Verifique o quadro do plano {i}')
    gravar(saida/'quadros_chave.csv',pp)
    linha=[resumo(full,a,min(a+60,dur)) for a in range(0,int(dur),60)]
    gravar(saida/'por_minuto.csv',linha)
    gravar(saida/'tempos_das_palavras.csv',[dict(indice=i,inicio_s=w['i'],fim_s=w['f'],confianca=w['conf']) for i,w in enumerate(ps,1)])
    resultado={'luma_030':desempenho(antigo),'padrao':desempenho(set(auto)),
               'quadros_nos_limites':len(pp),'sem_amostra_de_5hz':[q['plano'] for q in pp if not q['amostras_regulares']],
               'minuto_isolado':relatorio(tr,60),'minuto_na_transcricao_integral':linha[0],
               'filme_inteiro':relatorio(full,dur),
               'cortes_internos_a_palavras':{k:sum(l[k] for l in aval if l['conferido']=='sim') for k in medidas_cortes(0,ps)}}
    (saida/'resultados.json').write_text(json.dumps(resultado,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(resultado,ensure_ascii=False,indent=1))


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for arg in ('video','recorte','extracao','transcricao_integral','saida'):
        ap.add_argument(arg,type=Path)
    a=ap.parse_args()
    conferir(a.video,a.recorte,a.extracao,a.transcricao_integral,a.saida)

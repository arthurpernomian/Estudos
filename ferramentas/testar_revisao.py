"""Controles independentes do pacote. Executar sem -O, a partir da raiz."""
import subprocess, math, tempfile, yaml, sys
from pathlib import Path
from collections import Counter
from auditar_midia import analisar
from ritmo_texto import medir,cps
from portao import pendencias
import extrair, comparar, verificar_ficha
if not __debug__: raise RuntimeError("Executar sem -O")
T=Path(__file__).resolve().parent
R=T.parent
B=R/'producao-visual/referencias'
S=B/'estudos'
M=B.parent/'modelos'
def main(d):
    for p in R.rglob('*.py'):
        compile(p.read_bytes(),str(p),'exec')
    modelo=yaml.safe_load((M/'checklist.yaml').read_text())
    itens=modelo['itens']
    ids={x['id'] for x in itens}
    assert len(ids)==len(itens)==94
    assert Counter(x['como'] for x in itens)==dict(auto=7,semi=28,manual=59)   # 21/12: CTX.06 e AUD.13 voltaram a auto
    refs={y.strip() for x in itens for y in x['biblia'].split(';')}
    assert not {f'{c}{i:02}' for c,n in [('A',30),('B',20)] for i in range(1,n+1)}-refs,refs
    deps={x['id']:x.get('depende_de',[]) for x in itens}
    def walk(k,path):
        assert k in ids and k not in path
        for j in deps[k]:walk(j,path+[k])
    for k in ids:walk(k,[])
    for file in (B/'catalogo-de-itens.md',S/'anexo-medicao.md'):
        s=file.read_text()
        assert all(k in s for k in ids)
    print('01 Estrutura, referências e dependências dos 94 itens')
    a={'aprovado':True,'nome':'Teste','data':'2026-12-21','conferencia_manual':{'voz':True}}
    assert not pendencias(a,['voz'])
    for erro in ({'conferencia_manual':{}},{'aprovado':'false'},{'data':None},{'nome':None},{'conferencia_manual':{'voz':'false'}}):
        assert pendencias(a|erro,['voz'])
    assert round(sum(math.comb(30,i) for i in range(21,31))/2**30,6)==.021387
    print('02 Aprovação humana e cálculo binomial')
    assert medir(0,4,[(0,2),(1,3)])['fracao']==.75
    assert medir(0,1,[])['ppm_ativo'] is None
    assert medir(0,5,[(0,1),(2.2,3)])['acima_1']==1
    assert cps('a\u0301 b',1)==3
    print('03 Sobreposição, silêncio, pausas e caracteres')
    video=d/'amostra.mkv'
    subprocess.run(['ffmpeg','-loglevel','error','-f','lavfi','-i','color=s=64x48:r=10:d=4','-f','lavfi','-i','sine=frequency=440:duration=4','-f','lavfi','-i','sine=frequency=880:duration=4','-map','0:v','-map','1:a','-map','2:a','-filter:v','select=not(eq(n\\,5))','-fps_mode','vfr','-c:v','ffv1','-c:a','pcm_s16le',str(video)],check=True)
    q=analisar(video,1)
    assert q['indice_global_audio']==2 and len(q['quadros_v0'])==39
    assert float(q['quadros_v0'][5]['pts_time'])==.6
    assert all(-24<q[k]<-19 for k in ['max_M','max_S'])
    print('04 PTS irregulares, escolha da segunda faixa e curvas M/S')
    for i,w in enumerate((80,60)):
        (d/str(i)).write_bytes(f'P5\n{w} 48\n255\n'.encode()+bytes(range(w))*48)
    assert comparar.ssim_imagens(d/'0',d/'0')==1
    assert comparar.ssim_imagens(d/'0',d/'1') is None          # proporção diferente: sem medida
    (d/'2').write_bytes(b'P5\n40 24\n255\n'+bytes(range(0,80,2))*24)
    assert comparar.ssim_imagens(d/'0',d/'2') is not None      # mesma proporção, metade do tamanho: redimensiona
    print('05 SSIM de cópia, proporção incompatível e redimensionamento')
    corr=extrair.correlacoes([1],[],None,None,None,2,30)
    assert corr['corte_x_fala']['por_corte'][0]['onde']=='sem faixa de áudio'
    corr=extrair.correlacoes([1,2],[],{'batidas':[.5,1,1.5,2],'silencios':[],'onsets':[]},None,None,4,10)
    assert corr['corte_x_batida']['tolerancia_s']==.15
    print('06 Ausência de áudio e janela de 1,5 quadro')
    tec=dict(duracao=4,largura=80,altura=48,proporcao='5:3',fps=10,vfr_suspeito=True,container='mkv',codec_video='ffv1',tem_audio=False,legendas_embutidas=0,capitulos=0)
    vis=dict(crop=[80,48],paleta_geral=[],cortes_fracos=[],pretos=[],repetidos=[],congelamentos=[])
    tr=dict(idioma='pt',prob_idioma=1,segmentos=[dict(palavras=[dict(i=0,f=2),dict(i=1,f=3)])])
    extrair.montar_ficha(d,video,tec,[dict(luma=2,duracao=4,movimento=None,texto_ocr='')],[],None,tr,vis,{},[dict(luma=2,contraste=1,saturacao=1)],{})
    path=d/'ficha.yaml'
    f=yaml.safe_load(path.read_text())
    values={x['id']:x for x in f['itens']}
    # 21/12: CTX.06 (taxa de quadros) é medida determinística: volta a 'auto' e sai 'feito'; a interpretação fica no texto
    assert values['CTX.06']['status']=='feito' and '75.0%' in values['CON.10']['dados_auto']
    feitos=sum(x['status']=='feito' for x in f['itens'])
    assert feitos==sum(1 for x in itens if x['como']=='auto' and x['id']!='AUD.13'), feitos   # vídeo de teste sem áudio
    for x in f['itens']:x.update(status='feito',conferencia='controle',valor=0,evidencia='0:01')
    def check():
        path.write_text(yaml.safe_dump(f))
        return verificar_ficha.verificar(path)[2]
    assert not check()
    values['AUD.15'].update(origem='automático',conferencia='')
    assert any('conferencia' in x for x in check())
    f['itens'].append(values['AUD.15'])
    assert any('duplicado' in x for x in check())
    print('07 Geração da ficha, zero, conferência obrigatória e duplicidade')
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as dr:main(Path(dr))

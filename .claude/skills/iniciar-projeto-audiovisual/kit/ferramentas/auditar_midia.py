"""Uso: python ferramentas/auditar_midia.py arquivo --audio 0 > auditoria.json
Índice relativo às faixas de áudio, começando em zero. Sem --audio, só inventário e tempos.
"""
import json, subprocess, argparse, re, math
def analisar(path, audio=None):
    def probe(*args):
        return json.loads(subprocess.check_output(['ffprobe','-v','error','-of','json',*args,str(path)]))
    out=probe('-show_streams')
    if any(x['codec_type']=='video' for x in out['streams']):
        frames=probe('-select_streams','v:0','-show_frames','-show_entries','frame=pts_time,best_effort_timestamp_time')['frames']
        out['quadros_v0']=frames
    if audio is None: return out
    streams=[s for s in out['streams'] if s['codec_type']=='audio']
    if not 0<=audio<len(streams): raise ValueError('Faixa ausente')
    out['indice_global_audio']=streams[audio]['index']
    cmd=['ffmpeg','-hide_banner','-nostats','-i',str(path),'-map',f'0:a:{audio}','-af','ebur128=peak=true','-f','null','-']
    log=subprocess.run(cmd,capture_output=True,text=True,check=True).stderr
    out['ffmpeg']=subprocess.check_output(['ffmpeg','-version'],text=True).splitlines()[0]
    out['resumo']=log.rsplit('Summary:',1)[-1].strip()
    out['curva']=[]
    for x,y,z in re.findall(r't:\s*([\d.e+-]+).*?M:\s*([-\d.]+)\s+S:\s*([-\d.]+)',log):
        sec=float(x)
        out['curva'].append(dict(t=sec,M=float(y) if sec>=.399 else None,S=float(z) if sec>=2.999 else None))
    if not out['curva'] or 'Summary:' not in log:raise RuntimeError('Saída do medidor não reconhecida ou sinal curto demais')
    for k in ('M','S'):
        out['max_'+k]=max((pt[k] for pt in out['curva'] if pt[k] is not None),default=None)
    return out
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('arquivo');a.add_argument('--audio',type=int)
    args=a.parse_args()
    print(json.dumps(analisar(args.arquivo,args.audio),ensure_ascii=False,indent=2,allow_nan=False))

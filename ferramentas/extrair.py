#!/usr/bin/env python3
"""Extração automática de uma produção audiovisual, camada por camada.

Uso:
    python3 ferramentas/extrair.py VIDEO PASTA_DE_SAIDA [--limiar 0.3] [--sem-transcricao]

Gera na pasta de saída:
    metadados.json        dados técnicos (ffprobe)
    planos.csv            um plano por linha: tempos, cor, brilho, movimento, texto (OCR)
    quadros/              um quadro-chave por plano (meio do plano)
    folha-de-contato.jpg  todos os quadros-chave numa grade, com número e tempo
    linha-do-tempo.png    camadas alinhadas no tempo (cortes, som, batidas, cor, movimento, fala)
    forma-de-onda.png, espectrograma.png
    audio.json            loudness, silêncios, BPM, batidas, tonalidade, onsets, estéreo
    transcricao.json/.srt fala com tempos (faster-whisper, local; nada sai da máquina)
    correlacoes.json      cruzamentos automáticos entre camadas
    ficha.yaml            checklist pré-preenchido (itens automáticos já feitos)
    relatorio.md          resumo + verificação da própria extração

Tudo roda localmente. Nenhum dado é enviado para serviços externos
(o modelo de transcrição é baixado uma vez do Hugging Face).
"""
import argparse
import csv
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

VERSAO = "1.3"
RAIZ = Path(__file__).resolve().parent.parent
MODELO = RAIZ / "producao-visual" / "modelos" / "checklist.yaml"


# ----------------------------------------------------------------- utilidades
def rodar(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, errors="replace", **kw)


def ffmpeg_log(args):
    """Roda ffmpeg descartando a saída e devolve o log (stderr)."""
    r = rodar(["ffmpeg", "-hide_banner", "-nostats", *args, "-f", "null", "-"])
    return r.stderr


def tc(seg):
    """Segundos -> 'm:ss.ss'."""
    seg = max(0.0, float(seg))
    return f"{int(seg // 60)}:{seg % 60:05.2f}"


def hexcor(rgb):
    return "#%02x%02x%02x" % tuple(int(round(c)) for c in rgb)


def sha256(caminho):
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


# ----------------------------------------------------------------- 0. técnico
def metadados(video):
    r = rodar(["ffprobe", "-v", "error", "-print_format", "json",
               "-show_format", "-show_streams", "-show_chapters", str(video)])
    if r.returncode != 0:
        sys.exit(f"ffprobe falhou: {r.stderr.strip()}")
    return json.loads(r.stdout)


def fracao(s):
    try:
        a, b = s.split("/")
        return float(a) / float(b) if float(b) else 0.0
    except Exception:
        return 0.0


def resumo_tecnico(meta):
    v = next((s for s in meta["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in meta["streams"] if s["codec_type"] == "audio"), None)
    subs = [s for s in meta["streams"] if s["codec_type"] == "subtitle"]
    fmt = meta["format"]
    dur = float(fmt.get("duration") or (v or {}).get("duration") or 0)
    r = {"duracao": dur, "container": fmt.get("format_name"),
         "bitrate_total_kbps": round(int(fmt.get("bit_rate", 0)) / 1000) if fmt.get("bit_rate") else None,
         "tags": fmt.get("tags", {}), "capitulos": len(meta.get("chapters", [])),
         "legendas_embutidas": len(subs)}
    if v:
        w, h = int(v["width"]), int(v["height"])
        rot = 0
        for sd in v.get("side_data_list", []):
            if "rotation" in sd:
                rot = abs(int(sd["rotation"]))
        if rot in (90, 270):
            w, h = h, w
        g = np.gcd(w, h)
        fps_r, fps_m = fracao(v.get("r_frame_rate", "0/1")), fracao(v.get("avg_frame_rate", "0/1"))
        r.update({"largura": w, "altura": h, "proporcao": f"{w // g}:{h // g}",
                  "proporcao_decimal": round(w / h, 4),
                  "fps": round(fps_m or fps_r, 3),
                  "vfr_suspeito": bool(fps_r and fps_m and abs(fps_r - fps_m) > 0.01),
                  "codec_video": v.get("codec_name"), "perfil": v.get("profile"),
                  "pix_fmt": v.get("pix_fmt"),
                  "bitrate_video_kbps": round(int(v["bit_rate"]) / 1000) if v.get("bit_rate") else None,
                  "espaco_de_cor": v.get("color_space"), "transferencia": v.get("color_transfer"),
                  "tags_video": v.get("tags", {})})
    if a:
        r.update({"tem_audio": True, "codec_audio": a.get("codec_name"),
                  "canais": a.get("channels"), "layout": a.get("channel_layout"),
                  "amostragem_hz": int(a.get("sample_rate", 0)),
                  "bitrate_audio_kbps": round(int(a["bit_rate"]) / 1000) if a.get("bit_rate") else None})
    else:
        r["tem_audio"] = False
    return r


# ----------------------------------------------------------------- 4. cortes
def _scores_de_cena(video, fmt, minimo):
    log = ffmpeg_log(["-i", str(video), "-an", "-vf",
                      f"scale=320:-2{fmt},select='gt(scene,{minimo})',metadata=print"])
    tempos, scores = [], []
    for linha in log.splitlines():
        m = re.search(r"pts_time:([\d.]+)", linha)
        if m:
            tempos.append(float(m.group(1)))
        m = re.search(r"lavfi\.scene_score=([\d.]+)", linha)
        if m:
            scores.append(float(m.group(1)))
    return dict(zip(tempos, scores))


def detectar_cortes(video, limiar, limiar_cor):
    """Duas medidas de mudança de cena: em luminância (padrão do ffmpeg) e em RGB.
    A de RGB pega cortes entre planos de brilho parecido e cor diferente, que a de
    luminância perde (achado na calibração de 21/12/2026). Devolve
    [(tempo, score_luma, score_cor, é_corte)] com todos os candidatos."""
    luma = _scores_de_cena(video, "", min(0.15, limiar / 2))
    cor = _scores_de_cena(video, ",format=gbrp", min(0.25, limiar_cor / 2))
    saida = []
    for t in sorted(set(luma) | set(cor)):
        l, c = luma.get(t, 0.0), cor.get(t, 0.0)
        saida.append((t, l, c, l > limiar or c > limiar_cor))
    return saida


def detectores_visuais(video):
    """Tarjas (cropdetect), telas pretas (blackdetect) e congelamentos (freezedetect)."""
    log = ffmpeg_log(["-i", str(video), "-an", "-vf",
                      "cropdetect=limit=24:round=2:reset=0,scale=320:-2,"
                      "blackdetect=d=0.08:pix_th=0.10,freezedetect=n=-50dB:d=0.5"])
    crop = re.findall(r"crop=(\d+):(\d+):(\d+):(\d+)", log)
    pretos = [{"inicio": float(a), "fim": float(b), "duracao": float(c)} for a, b, c in
              re.findall(r"black_start:([\d.]+) black_end:([\d.]+) black_duration:([\d.]+)", log)]
    ini = [float(x) for x in re.findall(r"freeze_start: ([\d.]+)", log)]
    fim = [float(x) for x in re.findall(r"freeze_end: ([\d.]+)", log)]
    congel = [{"inicio": a, "fim": b, "duracao": round(b - a, 3)} for a, b in zip(ini, fim)]
    if len(ini) > len(fim):  # congelado até o fim do vídeo
        congel.append({"inicio": ini[-1], "fim": None, "duracao": None})
    return {"crop": [int(x) for x in crop[-1]] if crop else None, "pretos": pretos, "congelamentos": congel}


# ----------------------------------------------------------------- 3. visual
def para_bgr(quadro):
    frame = quadro.to_ndarray(format="bgr24")
    rotacao = quadro.rotation % 360
    if rotacao in (90, 180, 270):
        frame = np.rot90(frame, int(rotacao // 90)).copy()
    return frame


def amostrar_visual(video, fps_amostra=5.0, *, limites=None, pasta=None, chaves=None):
    """Usa o PTS do quadro apresentado. Amostra o primeiro quadro de cada janela, sem inventar tempos."""
    import av
    import cv2
    if not np.isfinite(fps_amostra) or fps_amostra <= 0:
        raise ValueError("A taxa de amostragem precisa ser positiva e finita")
    from bisect import bisect_right
    serie, anterior, ultimo, janela = [], None, None, None
    melhor = None
    if limites is not None and (pasta is None or chaves is None or chaves):
        raise ValueError("O registro dos quadros-chave exige pasta e uma lista vazia")

    def salvar(candidato):
        n, distancia, i, t, quadro = candidato
        if not cv2.imwrite(str(Path(pasta) / f"q{n}.png"), para_bgr(quadro)):
            raise OSError(f"Falha na gravação do quadro-chave do plano {n}")
        chaves.append({"plano": n, "quadro_base_zero": i, "t": t, "distancia_ao_meio_s": round(distancia, 9)})

    with av.open(str(video)) as container:
        origem = (container.start_time or 0) / av.time_base
        for i, quadro in enumerate(container.decode(video=0)):
            if quadro.pts is None or quadro.time_base is None:
                raise ValueError(f"Quadro {i} sem tempo de apresentação. Audite a linha do tempo antes de medir.")
            pts = float(quadro.pts * quadro.time_base)
            t = round(pts - origem, 9)
            if ultimo is not None and t < ultimo:
                raise ValueError(f"Tempo de apresentação regressivo no quadro {i}")
            ultimo = t
            if t < 0:
                continue
            # O CSV guarda milissegundos. Tolera até meio milissegundo de arredondamento no corte.
            if limites is not None:
                n = bisect_right(limites, t + 0.0005)
                if 0 < n < len(limites):
                    if melhor is not None and melhor[0] != n:
                        salvar(melhor)
                        melhor = None
                    d = abs(t - (limites[n-1] + limites[n]) / 2)
                    if melhor is None or d < melhor[1] - 1e-8:
                        melhor = (n, d, i, t, quadro)
            atual = int(np.floor(t * fps_amostra + 1e-8))
            if janela == atual:
                continue
            janela = atual
            frame = para_bgr(quadro)
            h, w = frame.shape[:2]
            peq = cv2.resize(frame, (160, max(2, int(160 * h / w))), interpolation=cv2.INTER_AREA)
            cinza = cv2.cvtColor(peq, cv2.COLOR_BGR2GRAY)
            hsv = cv2.cvtColor(peq, cv2.COLOR_BGR2HSV)
            mov = None
            if anterior is not None:
                flow = cv2.calcOpticalFlowFarneback(anterior, cinza, None, 0.5, 3, 15, 3, 5, 1.2, 0)
                mov = float(np.linalg.norm(flow, axis=2).mean())
            # matiz média circular, ponderada pela saturação (ignora cinzas)
            ang = hsv[..., 0].astype(float) * 2 * np.pi / 180
            peso = hsv[..., 1].astype(float) + 1e-6
            matiz = (np.degrees(np.arctan2((np.sin(ang) * peso).sum(), (np.cos(ang) * peso).sum())) + 360) % 360
            serie.append({"t": t, "quadro_base_zero": i, "pts_s": pts,
                          "intervalo_s": round(t - serie[-1]["t"], 9) if serie else None,
                          "luma": float(cinza.mean()), "contraste": float(cinza.std()),
                          "saturacao": float(hsv[..., 1].mean()), "matiz": float(matiz), "movimento": mov})
            anterior = cinza
        if melhor is not None:
            salvar(melhor)
    if limites is not None:
        sem_quadro = set(range(1, len(limites))) - {q["plano"] for q in chaves}
        if sem_quadro:
            raise ValueError(f"Planos sem quadro de apresentação. Confira a lista de cortes e os PTS de {sorted(sem_quadro)}")
    if not serie:
        raise ValueError("Nenhum quadro com tempo de apresentação utilizável")
    return serie


def paleta(img_rgb, k=5, amostras=6000, semente=0):
    from sklearn.cluster import KMeans
    px = img_rgb.reshape(-1, 3).astype(float)
    if len(px) > amostras:
        px = px[np.random.default_rng(semente).choice(len(px), amostras, replace=False)]
    k = min(k, len(np.unique(px, axis=0)))
    km = KMeans(n_clusters=max(1, k), n_init=4, random_state=semente).fit(px)
    cont = np.bincount(km.labels_, minlength=k)
    ordem = np.argsort(-cont)
    return [(hexcor(km.cluster_centers_[j]), round(cont[j] / cont.sum(), 3)) for j in ordem]


def assinatura(img_bgr):
    """Miniatura 16x16 colorida: dois planos são 'o mesmo' se as miniaturas quase coincidem."""
    import cv2
    return cv2.resize(img_bgr, (16, 16), interpolation=cv2.INTER_AREA).astype(float)


def ocr(caminho):
    """Texto na tela de um quadro. Tenta a imagem em cinza e invertida e fica com a maior confiança média."""
    if not shutil.which("tesseract"):
        return None
    import cv2
    img = cv2.imread(str(caminho), cv2.IMREAD_GRAYSCALE)
    if img is None:
        return ""
    if img.shape[1] < 600:  # só amplia quadros pequenos; ampliar texto grande piora a leitura
        img = cv2.resize(img, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    melhor, melhor_conf = "", -1.0
    for variante in (img, 255 - img):
        # Solicita TSV diretamente. Algumas instalações contêm os idiomas mas não o arquivo configs/tsv.
        ok, png = cv2.imencode(".png", variante)
        if not ok:
            raise RuntimeError(f"Falha ao preparar {caminho} para o OCR")
        r = subprocess.run(["tesseract", "stdin", "stdout", "-l", "por+eng", "--psm", "11",
                            "-c", "tessedit_create_tsv=1"], input=png.tobytes(), capture_output=True)
        linhas = r.stdout.decode("utf-8", errors="replace").splitlines()
        if r.returncode or not linhas or not linhas[0].startswith("level\tpage_num"):
            msg = r.stderr.decode("utf-8", errors="replace").strip()
            raise RuntimeError(f"Tesseract sem saída TSV válida. Confira os idiomas por e eng. {msg}")
        palavras, confs = [], []
        for linha in linhas[1:]:
            c = linha.split("\t")
            if len(c) == 12 and len(re.sub(r"\W", "", c[11])) >= 2:
                try:
                    conf = float(c[10])
                except ValueError:
                    continue
                if conf >= 20:
                    palavras.append(c[11].strip()); confs.append(conf)
        # fica com a variante (normal ou invertida) em que o OCR tem mais confiança
        media = float(np.mean(confs)) if confs else -1.0
        if media > melhor_conf:
            melhor, melhor_conf = " ".join(palavras), media
    return melhor


# ----------------------------------------------------------------- 2. áudio
def analisar_audio(video, tmp, tem_audio, duracao):
    if not tem_audio:
        return None, None
    wav = Path(tmp) / "audio.wav"
    rodar(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-vn", "-ac", "2", "-ar", "22050", str(wav)])
    log = ffmpeg_log(["-i", str(video), "-vn", "-af", "silencedetect=n=-40dB:d=0.5,ebur128=peak=true"])
    ini = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
    fim = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    sil = [{"inicio": round(max(0, a), 3), "fim": round(b, 3), "duracao": round(b - max(0, a), 3)}
           for a, b in zip(ini, fim)]
    if len(ini) > len(fim):
        sil.append({"inicio": round(ini[-1], 3), "fim": round(duracao, 3), "duracao": round(duracao - ini[-1], 3)})

    def ultimo(padrao):
        v = re.findall(padrao, log)
        return float(v[-1]) if v else None
    loud = {"integrado_lufs": ultimo(r"I:\s+(-?[\d.]+) LUFS"),
            "lra_lu": ultimo(r"LRA:\s+(-?[\d.]+) LU"),
            "pico_real_dbtp": ultimo(r"Peak:\s+(-?[\d.]+|-inf) dBFS")}

    import librosa
    y2, sr = librosa.load(str(wav), sr=22050, mono=False)
    if y2.ndim == 1:
        y2 = np.vstack([y2, y2])
    y = y2.mean(axis=0)
    # estéreo
    l, r = y2[0], y2[1]
    if np.allclose(l, r, atol=1e-4):
        estereo = {"tipo": "mono (canais idênticos)", "correlacao": 1.0, "lado_sobre_meio_db": None}
    else:
        corr = float(np.corrcoef(l, r)[0, 1])
        meio, lado = (l + r) / 2, (l - r) / 2
        ratio = 20 * np.log10((np.sqrt((lado ** 2).mean()) + 1e-9) / (np.sqrt((meio ** 2).mean()) + 1e-9))
        estereo = {"tipo": "estéreo quase mono" if corr > 0.95 else "estéreo",
                   "correlacao": round(corr, 3), "lado_sobre_meio_db": round(float(ratio), 1)}
    hop = 512
    rms = librosa.feature.rms(y=y, hop_length=hop)[0]
    rms_t = librosa.times_like(rms, sr=sr, hop_length=hop)
    rms_db = librosa.amplitude_to_db(rms, ref=1.0)
    tempo, beats = librosa.beat.beat_track(y=y, sr=sr, units="time")
    tempo = float(np.atleast_1d(tempo)[0])
    onsets = librosa.onset.onset_detect(y=y, sr=sr, units="time", backtrack=False)
    # tonalidade (estimativa por perfis de Krumhansl-Kessler)
    chroma = librosa.feature.chroma_cqt(y=y, sr=sr).mean(axis=1)
    maior = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
    menor = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])
    notas = ["Dó", "Dó#", "Ré", "Ré#", "Mi", "Fá", "Fá#", "Sol", "Sol#", "Lá", "Lá#", "Si"]
    melhores = []
    for i in range(12):
        for nome, perfil in (("maior", maior), ("menor", menor)):
            melhores.append((float(np.corrcoef(chroma, np.roll(perfil, i))[0, 1]), f"{notas[i]} {nome}"))
    melhores.sort(reverse=True)
    # espectro médio por faixa
    S = np.abs(librosa.stft(y, n_fft=2048, hop_length=hop)) ** 2
    freqs = librosa.fft_frequencies(sr=sr, n_fft=2048)
    tot = S.sum() + 1e-12
    faixas = {"graves_20_250hz": (20, 250), "medios_250_4khz": (250, 4000), "agudos_4k_11khz": (4000, 11025)}
    espectro = {k: round(float(S[(freqs >= a) & (freqs < b)].sum() / tot), 3) for k, (a, b) in faixas.items()}
    centroide = float(librosa.feature.spectral_centroid(y=y, sr=sr).mean())

    # curva de energia reduzida a 10 pontos por segundo (usada pelo comparador)
    passo = max(1, int(round((sr / hop) / 10)))
    curva = {"t": [round(float(x), 2) for x in rms_t[::passo]], "db": [round(float(x), 1) for x in rms_db[::passo]]}
    audio = {"loudness": loud, "silencios": sil, "estereo": estereo, "curva_energia_10hz": curva,
             "bpm": round(tempo, 1), "batidas": [round(float(b), 3) for b in beats],
             "tonalidade_estimada": melhores[0][1], "tonalidade_confianca": round(melhores[0][0], 2),
             "tonalidade_alternativa": melhores[1][1],
             "onsets": [round(float(o), 3) for o in onsets],
             "espectro_energia": espectro, "centroide_espectral_hz": round(centroide)}
    curvas = {"t": rms_t, "rms_db": rms_db, "y": y, "sr": sr, "wav": wav}
    return audio, curvas


def transcrever(wav, modelo="small", idioma=None):
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        return None, "faster-whisper não instalado"
    import librosa
    m = WhisperModel(modelo, device="cpu", compute_type="int8")
    # passa o áudio já decodificado (16 kHz mono): evita depender da versão do PyAV
    y16, _ = librosa.load(str(wav), sr=16000, mono=True)
    segs, info = m.transcribe(y16.astype("float32"), word_timestamps=True, vad_filter=True, language=idioma)
    saida = {"idioma": info.language, "prob_idioma": round(info.language_probability, 3), "segmentos": []}
    for s in segs:
        saida["segmentos"].append({
            "inicio": round(s.start, 2), "fim": round(s.end, 2), "texto": s.text.strip(),
            "palavras": [{"p": w.word.strip(), "i": round(w.start, 2), "f": round(w.end, 2),
                          "conf": round(w.probability, 2)} for w in (s.words or [])]})
    return saida, None


def srt(transc):
    def t(s):
        ms = int(round(s * 1000))
        return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    return "\n".join(f"{i}\n{t(s['inicio'])} --> {t(s['fim'])}\n{s['texto']}\n"
                     for i, s in enumerate(transc["segmentos"], 1))


# ----------------------------------------------------------------- 5. correlações
def correlacoes(cortes, planos, audio, curvas, transc, duracao, fps):
    c = {}
    tol = max(0.08, 1.5 / (fps or 30))
    beats = np.array(audio["batidas"]) if audio and audio["batidas"] else np.array([])
    if len(cortes) and len(beats) >= 4:
        dist = np.array([np.min(np.abs(beats - t)) for t in cortes])
        na_batida = float((dist <= tol).mean())
        rng = np.random.default_rng(0)
        aleat = rng.uniform(0.0, duracao, 5000)
        base = float((np.array([np.min(np.abs(beats - t)) for t in aleat]) <= tol).mean())
        c["corte_x_batida"] = {
            "controle": "5000 instantes uniformes na duração total, semente 0; comparação descritiva", "tolerancia_s": round(tol, 3), "cortes_na_batida_pct": round(100 * na_batida, 1),
            "esperado_pelo_acaso_pct": round(100 * base, 1),
            "vezes_acima_do_acaso": round(na_batida / base, 2) if base else None,
            "leitura": ("coincidência elevada neste controle uniforme, conferir por bloco" if base and na_batida >= 0.5 and na_batida >= 2 * base
                        else "sem relação clara com a batida")}
    if len(cortes):
        sil = audio["silencios"] if audio else []
        palavras = [w for s in (transc or {}).get("segmentos", []) for w in s["palavras"]]
        classe = []
        for t in cortes:
            if any(s["inicio"] - tol <= t <= s["fim"] + tol for s in sil):
                classe.append("no silêncio")
            elif palavras and any(w["i"] + 0.03 < t < w["f"] - 0.03 for w in palavras):
                classe.append("no meio de uma palavra")
            elif palavras and any(abs(t - w["f"]) <= tol or abs(t - w["i"]) <= tol for w in palavras):
                classe.append("entre palavras")
            elif palavras:
                classe.append("fora da fala")
            else:
                classe.append("sem faixa de áudio" if audio is None else "sem palavra localizada")
        cont = {k: classe.count(k) for k in sorted(set(classe))}
        c["corte_x_fala"] = {"contagem": cont, "por_corte": [{"t": round(t, 3), "onde": k} for t, k in zip(cortes, classe)]}
        if audio and audio["onsets"]:
            on = np.array(audio["onsets"])
            com = float(np.mean([np.min(np.abs(on - t)) <= 0.1 for t in cortes]))
            c["corte_x_ataque_sonoro"] = {"cortes_com_ataque_ate_100ms_pct": round(100 * com, 1),
                                          "obs": "indício de efeito sonoro ou batida marcando o corte; confirmar no ouvido"}
    if curvas is not None and len(planos) >= 5:
        from scipy.stats import spearmanr
        en = []
        for p in planos:
            m = (curvas["t"] >= p["inicio"]) & (curvas["t"] < p["fim"])
            en.append(float(curvas["rms_db"][m].mean()) if m.any() else np.nan)
        dur = np.array([p["duracao"] for p in planos])
        ok = ~np.isnan(en)
        if ok.sum() >= 5 and np.ptp(np.array(en)[ok]) > 0 and np.ptp(dur[ok]) > 0:
            rho, pv = spearmanr(np.array(en)[ok], dur[ok])
            c["energia_x_duracao_do_plano"] = {
                "spearman_rho": round(float(rho), 2), "p_valor": round(float(pv), 3),
                "leitura": ("som mais intenso, planos mais curtos" if rho < -0.3 and pv < 0.05 else
                            "som mais intenso, planos mais longos" if rho > 0.3 and pv < 0.05 else
                            "sem sinal pelo critério exploratório")}
    return c


# ----------------------------------------------------------------- gráficos
def graficos(saida, planos, cortes, serie, audio, curvas, transc, duracao):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    linhas = 5 + (1 if transc else 0)
    fig, ax = plt.subplots(linhas, 1, figsize=(16, 2.0 * linhas), sharex=True)
    # planos coloridos pela cor dominante
    for p in planos:
        ax[0].axvspan(p["inicio"], p["fim"], color=p["paleta"][0][0] if p["paleta"] else "#888")
        ax[0].text((p["inicio"] + p["fim"]) / 2, 0.5, str(p["n"]), ha="center", va="center", fontsize=7,
                   color="white", bbox=dict(facecolor="black", alpha=.4, pad=1, lw=0))
    ax[0].set_yticks([]); ax[0].set_ylabel("planos\n(cor dom.)")
    ax[1].step([p["inicio"] for p in planos] + [duracao], [p["duracao"] for p in planos] + [planos[-1]["duracao"]],
               where="post", color="#333")
    ax[1].set_ylabel("duração\nplano (s)")
    if curvas is not None:
        ax[2].plot(curvas["t"], curvas["rms_db"], lw=.7, color="#1f5fa8")
        for b in audio["batidas"]:
            ax[2].axvline(b, color="#e8a33d", lw=.5, alpha=.6)
        for s in audio["silencios"]:
            ax[2].axvspan(s["inicio"], s["fim"], color="#ccc", alpha=.6)
        ax[2].set_ylabel("som dB\n(batidas, silêncio)")
    t = [s["t"] for s in serie]
    ax[3].plot(t, [s["luma"] for s in serie], label="brilho", color="#444")
    ax[3].plot(t, [s["saturacao"] for s in serie], label="saturação", color="#c0392b")
    ax[3].legend(loc="upper right", fontsize=7); ax[3].set_ylabel("imagem")
    ax[4].plot(t, [s["movimento"] if s["movimento"] is not None else np.nan for s in serie], color="#27ae60")
    ax[4].set_ylabel("movimento\n(fluxo óptico)")
    if transc:
        for s in transc["segmentos"]:
            ax[5].axvspan(s["inicio"], s["fim"], color="#8e44ad", alpha=.5)
        ax[5].set_yticks([]); ax[5].set_ylabel("fala")
    for a in ax:
        for c in cortes:
            a.axvline(c, color="black", lw=.6, ls=":")
    ax[-1].set_xlabel("tempo (s)"); ax[-1].set_xlim(0, duracao)
    fig.tight_layout(); fig.savefig(saida / "linha-do-tempo.png", dpi=110); plt.close(fig)

    if curvas is not None:
        rodar(["ffmpeg", "-y", "-loglevel", "error", "-i", str(curvas["wav"]), "-filter_complex",
               "showwavespic=s=1600x300:split_channels=1", "-frames:v", "1", str(saida / "forma-de-onda.png")])
        rodar(["ffmpeg", "-y", "-loglevel", "error", "-i", str(curvas["wav"]), "-lavfi",
               "showspectrumpic=s=1600x500:legend=1:scale=log", str(saida / "espectrograma.png")])


def folha_de_contato(saida, planos, colunas=6, largura=300):
    from PIL import Image, ImageDraw, ImageFont
    imgs = [Image.open(saida / p["quadro"]).convert("RGB") for p in planos]
    alt = max(int(largura * im.height / im.width) for im in imgs)
    barra = 22
    linhas = (len(imgs) + colunas - 1) // colunas
    folha = Image.new("RGB", (colunas * largura, linhas * (alt + barra)), "white")
    try:
        fonte = ImageFont.truetype("DejaVuSans.ttf", 13)
    except OSError:
        fonte = ImageFont.load_default()
    d = ImageDraw.Draw(folha)
    for i, (im, p) in enumerate(zip(imgs, planos)):
        x, y = (i % colunas) * largura, (i // colunas) * (alt + barra)
        im = im.resize((largura, int(largura * im.height / im.width)))
        folha.paste(im, (x, y + barra))
        d.text((x + 4, y + 3), f"#{p['n']}  {tc(p['inicio'])}  ({p['duracao']:.2f}s)", fill="black", font=fonte)
    folha.save(saida / "folha-de-contato.jpg", quality=85)


# ----------------------------------------------------------------- ficha
def montar_ficha(saida, video, tec, planos, cortes, audio, transc, vis, corr, serie, arquivos):
    import yaml
    modelo = yaml.safe_load(MODELO.read_text(encoding="utf-8"))
    dur = tec["duracao"]
    feito, dados = {}, {}

    def f(i, valor, evid):
        feito[i] = (valor, evid)

    f("CTX.04", f"{dur:.2f} s ({tc(dur)})", "metadados.json")
    if "largura" in tec:
        f("CTX.05", f"{tec['largura']}x{tec['altura']} ({tec['proporcao']})", "metadados.json")
        f("CTX.06", f"{tec['fps']} fps" + (" — possivelmente variável (VFR)" if tec["vfr_suspeito"] else ""), "metadados.json")
        f("CTX.07", f"{tec['container']}, vídeo {tec['codec_video']} {tec.get('perfil') or ''} "
                    f"{tec.get('bitrate_video_kbps') or '?'} kbps, total {tec.get('bitrate_total_kbps') or '?'} kbps", "metadados.json")
    f("CTX.08", (f"{tec['codec_audio']}, {tec['canais']} canal(is), {tec['amostragem_hz']} Hz"
                 if tec["tem_audio"] else "sem faixa de áudio"), "metadados.json")
    tags = {**tec.get("tags", {}), **tec.get("tags_video", {})}
    f("CTX.09", f"legendas embutidas: {tec['legendas_embutidas']}; capítulos: {tec['capitulos']}; "
                f"tags: {', '.join(f'{k}={v}' for k, v in list(tags.items())[:6]) or 'nenhuma'}", "metadados.json")
    if vis["crop"] and "largura" in tec:
        cw, ch = vis["crop"][0], vis["crop"][1]
        tarja = cw < tec["largura"] - 8 or ch < tec["altura"] - 8
        f("CTX.10", f"área útil {cw}x{ch} de {tec['largura']}x{tec['altura']}" + (" — há tarjas" if tarja else " — sem tarjas"),
          "metadados.json")
    if audio:
        s = audio["silencios"]
        f("AUD.12", f"{len(s)} silêncio(s) abaixo de -40 dB por ≥0,5 s, total {sum(x['duracao'] for x in s):.1f} s"
                    + (": " + ", ".join(f"{tc(x['inicio'])}–{tc(x['fim'])}" for x in s[:8]) if s else ""), "audio.json")
        L = audio["loudness"]
        f("AUD.13", f"{L['integrado_lufs']} LUFS integrado, LRA {L['lra_lu']} LU, pico real {L['pico_real_dbtp']} dBTP", "audio.json")
        e = audio["estereo"]
        f("AUD.15", f"{e['tipo']} (correlação L/R {e['correlacao']}"
                    + (f", lado/meio {e['lado_sobre_meio_db']} dB" if e["lado_sobre_meio_db"] is not None else "") + ")", "audio.json")
    lum = np.array([s["luma"] for s in serie]); con = np.array([s["contraste"] for s in serie])
    f("VIS.09", f"brilho médio {lum.mean():.0f}/255 (planos de {min(p['luma'] for p in planos):.0f} a "
                f"{max(p['luma'] for p in planos):.0f}); contraste médio {con.mean():.0f}", "planos.csv; linha-do-tempo.png")
    f("VIS.10", "paleta geral: " + ", ".join(f"{h} ({p:.0%})" for h, p in vis["paleta_geral"]),
      "planos.csv; folha-de-contato.jpg")

    # dados para itens semi (pessoa confere e interpreta)
    durs = np.array([p["duracao"] for p in planos])
    fr = vis["cortes_fracos"]
    dados["MON.01"] = (f"{len(cortes)} corte(s) detectado(s): " + ", ".join(tc(t) for t in cortes[:40])
                       + (" ..." if len(cortes) > 40 else "") + " — ver planos.csv e folha-de-contato.jpg"
                       + (f". CONFERIR {len(fr)} candidato(s) fraco(s) (podem ser cortes entre planos parecidos): "
                          + ", ".join(f"{tc(c['t'])} (luma {c['score']}, cor {c['score_cor']})" for c in fr[:20]) if fr else ""))
    dados["MON.02"] = (f"{len(planos)} planos; média {durs.mean():.2f} s, mediana {np.median(durs):.2f} s, "
                       f"mín {durs.min():.2f} s, máx {durs.max():.2f} s")
    dados["MON.03"] = "ver linha-do-tempo.png (linha 'duração plano')"
    dados["MON.05"] = (f"{len(vis['pretos'])} tela(s) preta(s): " + ", ".join(f"{tc(b['inicio'])}–{tc(b['fim'])}" for b in vis["pretos"])
                       if vis["pretos"] else "nenhuma tela preta detectada (outras transições: conferir no olho)")
    dados["MON.08"] = (", ".join(f"#{a} ≈ #{b}" for a, b in vis["repetidos"]) if vis["repetidos"] else "nenhum plano repetido detectado")
    dados["MON.09"] = (", ".join(f"{tc(c['inicio'])} ({c['duracao']} s)" for c in vis["congelamentos"] if c["duracao"]) or "nenhum congelamento ≥0,5 s")
    dados["MON.11"] = f"primeiro corte em {tc(cortes[0])}" if cortes else "nenhum corte detectado (plano único?)"
    mov = [p["movimento"] for p in planos if p["movimento"] is not None]
    if mov:
        dados["VIS.04"] = (f"movimento médio por plano de {min(mov):.2f} a {max(mov):.2f} px/amostra; "
                           f"mais parado: #{planos[int(np.argmin([p['movimento'] or 0 for p in planos]))]['n']}, "
                           f"mais agitado: #{planos[int(np.argmax([p['movimento'] or 0 for p in planos]))]['n']} — tipo de movimento é manual")
    sat = np.array([s["saturacao"] for s in serie])
    dados["VIS.11"] = f"saturação média {sat.mean():.0f}/255; matiz dominante por plano em planos.csv"
    com_texto = [p for p in planos if p["texto_ocr"]]
    dados["CON.12"] = (f"OCR achou texto em {len(com_texto)} de {len(planos)} planos: "
                       + " | ".join(f"#{p['n']}: {p['texto_ocr'][:60]}" for p in com_texto[:12])) if com_texto else "OCR não achou texto (conferir: OCR erra em fontes estilizadas)"
    dados["VIS.16"] = "planos com texto: " + (", ".join(f"#{p['n']}" for p in com_texto) or "nenhum (conferir)")
    if audio:
        dados["AUD.06"] = f"{audio['bpm']} BPM estimado, {len(audio['batidas'])} batidas (conferir: pode ser o dobro ou a metade)"
        dados["AUD.07"] = "curva de energia em linha-do-tempo.png"
        dados["AUD.08"] = f"{audio['tonalidade_estimada']} (confiança {audio['tonalidade_confianca']}; alternativa {audio['tonalidade_alternativa']})"
        dados["AUD.10"] = f"{len(audio['onsets'])} ataques sonoros candidatos em audio.json (onsets)"
        dados["AUD.14"] = "curva RMS em linha-do-tempo.png; comparar trechos com e sem fala"
        dados["AUD.16"] = f"energia: {audio['espectro_energia']}; centroide {audio['centroide_espectral_hz']} Hz; ver espectrograma.png"
    if transc:
        from ritmo_texto import medir
        palavras = [w for seg in transc["segmentos"] for w in seg["palavras"]]
        validas = [(w["i"], w["f"]) for w in palavras if w["f"] > w["i"]]
        dados["CON.01"] = f"{len(transc['segmentos'])} segmentos, {len(palavras)} palavras, idioma {transc['idioma']} (prob. {transc['prob_idioma']}) — transcricao.srt; conferir nomes e termos"
        if validas and dur > 0:
            ritmo = medir(0, dur, validas)
            ativo = ritmo["ppm_ativo"]
            dados["CON.10"] = (f"{ritmo['ppm']:.1f} ppm na janela, {ativo:.1f} ppm na união de palavras, "
                               f"cobertura {100*ritmo['fracao']:.1f}%, {len(palavras)-len(validas)} intervalos inválidos excluídos."
                               if ativo is not None else "sem palavras alinhadas na janela")
        else:
            dados["CON.10"] = "sem intervalos válidos para estimar taxa"
        dados["AUD.03"] = "conferir pausas na escuta. Intervalos de palavras e trechos de baixa amplitude são indícios distintos."
    if "corte_x_batida" in corr:
        k = corr["corte_x_batida"]
        dados["ENC.01"] = f"{k['cortes_na_batida_pct']}% dos cortes na batida (acaso: {k['esperado_pelo_acaso_pct']}%) → {k['leitura']}"
    if "corte_x_fala" in corr:
        dados["ENC.02"] = "; ".join(f"{k}: {v}" for k, v in corr["corte_x_fala"]["contagem"].items())
    if "energia_x_duracao_do_plano" in corr:
        k = corr["energia_x_duracao_do_plano"]
        dados["ENC.05"] = f"Spearman {k['spearman_rho']} (p={k['p_valor']}) → {k['leitura']}"
    if "corte_x_ataque_sonoro" in corr:
        dados["ENC.04"] = f"{corr['corte_x_ataque_sonoro']['cortes_com_ataque_ate_100ms_pct']}% dos cortes têm ataque sonoro até 100 ms"

    itens = []
    for it in modelo["itens"]:
        i = it["id"]
        e = {"id": i, "item": it["item"], "como": it["como"]}
        if i in feito and it["como"] != "auto":
            valor, evidencia = feito.pop(i)
            dados[i] = str(valor) + " | consultar " + evidencia
        if i in feito:
            e.update(status="feito", valor=feito[i][0], evidencia=feito[i][1], origem="automático")
        else:
            e.update(status="pendente", valor="", evidencia="")
            if i in dados:
                e["dados_auto"] = dados[i]
            if it["como"] == "semi":
                e["conferencia"] = ""
        if it.get("depende_de"):
            e["depende_de"] = it["depende_de"]
        itens.append(e)
    ficha = {"video": str(Path(video).name), "duracao_s": round(dur, 3), "gerado_em": dt.datetime.now().isoformat(timespec="seconds"),
             "extrator_versao": VERSAO, "modelo_versao": modelo["versao"],
             "arquivos_extracao": arquivos, "itens": itens}
    cab = ("# Ficha de desmontagem. Preencha status (pendente | feito | nao_se_aplica), valor e evidencia.\n"
           "# evidencia = tempos (m:ss ou m:ss-m:ss) e/ou arquivos desta pasta.\n"
           "# Itens 'semi' marcados como feito exigem 'conferencia' (o que foi conferido e os erros achados).\n"
           "# 'nao_se_aplica' exige 'justificativa'. Verifique com: python3 ferramentas/verificar_ficha.py <esta ficha>\n")
    (saida / "ficha.yaml").write_text(cab + yaml.safe_dump(ficha, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
    return len(feito), len(dados)


# ----------------------------------------------------------------- principal
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video"); ap.add_argument("saida")
    ap.add_argument("--limiar", type=float, default=0.15, help="sensibilidade da detecção de corte (0-1; menor = mais cortes)")
    ap.add_argument("--limiar-cor", type=float, default=0.3,
                    help="sensibilidade da detecção de corte por cor/RGB (0-1); ainda não calibrada em vídeo real")
    ap.add_argument("--cortes-conferidos", help="CSV (tempo, conferido=sim/nao) com os cortes conferidos por pessoa; "
                    "substitui a detecção automática na divisão em planos (a detecção continua registrada em visual.json)")
    ap.add_argument("--sem-transcricao", action="store_true")
    ap.add_argument("--modelo-whisper", default=os.environ.get("WHISPER_MODEL") or "small", help="Nome do modelo ou diretório local. Aceita também WHISPER_MODEL.")
    ap.add_argument("--idioma", default=None, help="idioma da fala (pt, en, es...); sem isso, detecta sozinho")
    a = ap.parse_args()
    video, saida = Path(a.video), Path(a.saida)
    if not video.exists():
        sys.exit(f"vídeo não encontrado: {video}")
    (saida / "quadros").mkdir(parents=True, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix="extrair-")
    etapas = []

    def etapa(nome):
        print(f"→ {nome}", flush=True); etapas.append(nome)

    etapa("metadados")
    meta = metadados(video)
    tec = resumo_tecnico(meta)
    if "largura" not in tec:
        sys.exit("o arquivo não tem faixa de vídeo")
    dur = tec["duracao"]
    (saida / "metadados.json").write_text(json.dumps({"resumo": tec, "ffprobe": meta}, ensure_ascii=False, indent=2), encoding="utf-8")

    etapa("cortes")
    det = detectar_cortes(video, a.limiar, a.limiar_cor)
    cortes = [t for t, l, c, e in det if 0.05 < t < dur - 0.05 and e]
    # candidatos fracos: mudança de imagem abaixo dos limiares (corte entre planos parecidos, ou flash/movimento)
    vis_fracos = [{"t": round(t, 3), "score": round(l, 3), "score_cor": round(c, 3)}
                  for t, l, c, e in det if 0.05 < t < dur - 0.05 and not e]
    etapa("tarjas, telas pretas, congelamentos")
    vis = detectores_visuais(video)
    vis["cortes_fracos"] = vis_fracos
    vis["cortes_detectados"] = [round(t, 3) for t in cortes]
    if a.cortes_conferidos:
        conf = [float(r["tempo"]) for r in csv.DictReader(open(a.cortes_conferidos, encoding="utf-8"))
                if r.get("conferido", "sim").strip().lower() in ("sim", "s", "1", "true")]
        vis["cortes_conferidos_de"] = str(a.cortes_conferidos)
        cortes = sorted(t for t in conf if 0.05 < t < dur - 0.05)
    etapa("série visual (brilho, cor, movimento)")
    limites = [0.0] + cortes + [dur]
    vis["quadros_chave"] = []
    serie = amostrar_visual(video, limites=limites, pasta=tmp, chaves=vis["quadros_chave"])
    vis["amostragem_visual"] = {"taxa_alvo_hz": 5.0, "origem": "PTS menos início do contêiner",
                               "metodo": "primeiro quadro de cada janela com imagem",
                               "movimento": "magnitude média do fluxo em pixels entre amostras, largura de 160 px",
                               "amostras": serie}

    etapa("planos e quadros-chave (+ OCR)")
    import cv2
    planos, hashes, pix_geral = [], [], []
    for n, (ini, fim) in enumerate(zip(limites[:-1], limites[1:]), 1):
        cheio = Path(tmp) / f"q{n}.png"
        nome = f"quadros/plano_{n:03d}.jpg"
        img = cv2.imread(str(cheio))
        if img is None:
            raise OSError(f"Quadro-chave ilegível no plano {n}")
        h, w = img.shape[:2]
        cv2.imwrite(str(saida / nome), cv2.resize(img, (480, int(480 * h / w))), [cv2.IMWRITE_JPEG_QUALITY, 85])
        rgb = cv2.cvtColor(cv2.resize(img, (160, int(160 * h / w))), cv2.COLOR_BGR2RGB)
        pal = paleta(rgb)
        pix_geral.append((rgb, fim - ini))
        hashes.append(assinatura(img))
        am = [s for s in serie if ini <= s["t"] + 0.0005 < fim]
        vis["quadros_chave"][n-1]["amostras_regulares"] = len(am)
        if not am:
            # Um plano mais curto que a janela pode não ter amostra. Usar a própria imagem, sem fluxo entre planos.
            g = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
            hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
            ang = hsv[..., 0].astype(float) * 2 * np.pi / 180
            peso = hsv[..., 1].astype(float) + 1e-6
            matiz = np.degrees(np.arctan2((np.sin(ang) * peso).sum(), (np.cos(ang) * peso).sum())) % 360
            am = [{"luma": float(g.mean()), "contraste": float(g.std()), "saturacao": float(hsv[..., 1].mean()),
                   "matiz": float(matiz), "movimento": None}]
        movs = [s["movimento"] for s in am[1:] if s["movimento"] is not None]  # ignora a amostra que cruza o corte
        planos.append({"n": n, "inicio": round(ini, 3), "fim": round(fim, 3), "duracao": round(fim - ini, 3),
                       "quadro": nome, "luma": round(float(np.mean([s["luma"] for s in am])), 1),
                       "contraste": round(float(np.mean([s["contraste"] for s in am])), 1),
                       "saturacao": round(float(np.mean([s["saturacao"] for s in am])), 1),
                       "matiz": round(float(np.median([s["matiz"] for s in am])), 0),
                       "movimento": round(float(np.mean(movs)), 3) if movs else None,
                       "paleta": pal, "texto_ocr": ocr(cheio) or ""})
    # paleta geral ponderada pela duração dos planos
    rng = np.random.default_rng(0)
    amostra = np.vstack([p.reshape(-1, 3)[rng.choice(p.shape[0] * p.shape[1], max(50, int(4000 * d / dur)))] for p, d in pix_geral])
    vis["paleta_geral"] = paleta(amostra.reshape(-1, 1, 3), k=6, amostras=20000)
    vis["repetidos"] = [(planos[i]["n"], planos[j]["n"]) for i in range(len(hashes)) for j in range(i + 2, len(hashes))
                        if np.abs(hashes[i] - hashes[j]).mean() < 8]
    with open(saida / "planos.csv", "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh)
        wr.writerow(["plano", "inicio", "fim", "duracao", "inicio_tc", "brilho", "contraste", "saturacao", "matiz_graus",
                     "movimento", "paleta", "texto_ocr", "quadro"])
        for p in planos:
            wr.writerow([p["n"], p["inicio"], p["fim"], p["duracao"], tc(p["inicio"]), p["luma"], p["contraste"],
                         p["saturacao"], p["matiz"], p["movimento"], " ".join(f"{h}:{x}" for h, x in p["paleta"]),
                         p["texto_ocr"], p["quadro"]])
    folha_de_contato(saida, planos)

    etapa("áudio (loudness, silêncios, batidas, tonalidade, espectro)")
    audio, curvas = analisar_audio(video, tmp, tec["tem_audio"], dur)
    transc, aviso_tr = None, None
    if audio and not a.sem_transcricao:
        etapa("transcrição (faster-whisper, local)")
        transc, aviso_tr = transcrever(curvas["wav"], a.modelo_whisper, a.idioma)
        if transc:
            (saida / "transcricao.json").write_text(json.dumps(transc, ensure_ascii=False, indent=1), encoding="utf-8")
            (saida / "transcricao.srt").write_text(srt(transc), encoding="utf-8")
    if audio:
        (saida / "audio.json").write_text(json.dumps(audio, ensure_ascii=False, indent=1), encoding="utf-8")

    etapa("correlações")
    corr = correlacoes(cortes, planos, audio, curvas, transc, dur, tec.get("fps"))
    (saida / "correlacoes.json").write_text(json.dumps(corr, ensure_ascii=False, indent=1), encoding="utf-8")
    (saida / "visual.json").write_text(json.dumps({k: v for k, v in vis.items()}, ensure_ascii=False, indent=1), encoding="utf-8")

    etapa("gráficos")
    graficos(saida, planos, cortes, serie, audio, curvas, transc, dur)

    # ---------- verificação da própria extração
    etapa("verificação da extração")
    esperados = ["metadados.json", "planos.csv", "folha-de-contato.jpg", "linha-do-tempo.png", "visual.json", "correlacoes.json"]
    esperados += [p["quadro"] for p in planos]
    if tec["tem_audio"]:
        esperados += ["audio.json", "forma-de-onda.png", "espectrograma.png"]
        if not a.sem_transcricao:
            esperados += ["transcricao.json", "transcricao.srt"]
    checagens = []

    def chk(nome, ok, det=""):
        checagens.append((nome, bool(ok), det))
    faltando = [e for e in esperados if not (saida / e).exists() or (saida / e).stat().st_size == 0]
    chk("todos os arquivos esperados existem e não estão vazios", not faltando, ", ".join(faltando))
    chk("planos cobrem o vídeo inteiro sem buraco", abs(sum(p["duracao"] for p in planos) - dur) < 0.01
        and all(abs(planos[i]["fim"] - planos[i + 1]["inicio"]) < 1e-6 for i in range(len(planos) - 1)))
    chk("cortes em ordem e dentro da duração", all(0 < t < dur for t in cortes) and cortes == sorted(cortes))
    chk("série visual cobre o vídeo", serie and serie[-1]["t"] >= dur - 1.0, f"última amostra {serie[-1]['t']:.1f}s" if serie else "vazia")
    if audio:
        dur_audio = len(curvas["y"]) / curvas["sr"]
        chk("duração do áudio bate com a do vídeo (±0,5 s)", abs(dur_audio - dur) <= 0.5, f"áudio {dur_audio:.2f}s, vídeo {dur:.2f}s")
        chk("loudness lido", audio["loudness"]["integrado_lufs"] is not None)
        chk("BPM em faixa plausível (40–220)", 40 <= audio["bpm"] <= 220 or not audio["batidas"], f"{audio['bpm']}")
        if not a.sem_transcricao:
            chk("transcrição gerada", transc is not None, aviso_tr or "")
    taxa = len(cortes) / dur * 60 if dur else 0
    chk("taxa de cortes plausível (< 120/min)", taxa < 120, f"{taxa:.0f} cortes/min — se alta demais, aumente --limiar")

    import yaml  # noqa
    arquivos = {e: sha256(saida / e) for e in esperados if (saida / e).exists()}
    n_auto, n_semi = montar_ficha(saida, video, tec, planos, cortes, audio, transc, vis, corr, serie, arquivos)

    rel = [f"# Extração automática — {video.name}", "",
           f"Gerado em {dt.datetime.now():%d/%m/%Y %H:%M} pelo extrator v{VERSAO}.", "",
           "## Verificação da extração", "", "| checagem | ok | detalhe |", "|---|---|---|"]
    rel += [f"| {n} | {'✅' if ok else '❌'} | {d} |" for n, ok, d in checagens]
    rel += ["", "## Resumo", "",
            f"- Duração {tc(dur)} · {tec['largura']}x{tec['altura']} ({tec['proporcao']}) · {tec['fps']} fps",
            f"- {len(planos)} planos, duração média {np.mean([p['duracao'] for p in planos]):.2f} s",
            f"- Paleta geral: {' '.join(h for h, _ in vis['paleta_geral'])}"]
    if audio:
        rel += [f"- Loudness {audio['loudness']['integrado_lufs']} LUFS · {audio['bpm']} BPM · tonalidade estimada {audio['tonalidade_estimada']}",
                f"- {len(audio['silencios'])} silêncio(s)"]
    for k, v in corr.items():
        if "leitura" in v:
            rel.append(f"- Correlação {k.replace('_', ' ')}: {v['leitura']}")
    rel += ["", "## Ficha", "", f"`ficha.yaml` gerada: {n_auto} itens preenchidos automaticamente, "
            f"{n_semi} com dados automáticos para conferir; o resto é manual.", "",
            "Próximo passo: conferir as detecções na `folha-de-contato.jpg` e na `linha-do-tempo.png`, "
            "preencher a ficha e rodar `python3 ferramentas/verificar_ficha.py` nela."]
    (saida / "relatorio.md").write_text("\n".join(rel) + "\n", encoding="utf-8")
    shutil.rmtree(tmp, ignore_errors=True)
    falhas = [n for n, ok, _ in checagens if not ok]
    print(f"\nPronto: {saida}/relatorio.md — {len(checagens) - len(falhas)}/{len(checagens)} checagens ok")
    for n in falhas:
        print(f"  ❌ {n}")
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()

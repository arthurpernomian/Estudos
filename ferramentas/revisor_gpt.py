#!/usr/bin/env python3
"""Revisor externo: o GPT (OpenAI) compara um render nosso com o ORIGINAL e lista os erros.

Pedido do usuário (21/12/2026): "Quero conectar você em outra IA para ela ir corrigindo os seus erros enquanto você faz".
Escolha do usuário: "GPT da OpenAI". Gasta créditos da conta OpenAI dele (uso registrado em cada relatório).

Regras do revisor (no prompt): comparar com o original, não com versões anteriores; só erros concretos, com lugar e
correção; sem elogios; nota de aderência 0-10; "aprovado" só se nada grave restar. O revisor NÃO aprova entrega:
quem aprova é o usuário. É um segundo par de olhos para eu corrigir antes de entregar.

Uso:
  python3 ferramentas/revisor_gpt.py --original orig.png [--original orig2.png] --render nosso.png [--render ...] \
      --foco "caminhada; roupas; cabelos; rostos" --saida relatorio.md [--modelo gpt-5.5] [--contexto "texto"]
"""
import argparse, base64, io, json, os, sys, time, urllib.request, urllib.error
from datetime import datetime

try:
    from PIL import Image
except ImportError:
    Image = None

PROMPT = """Você é um revisor rigoroso de animação 3D com visual de desenho (cel shading). Seu trabalho é achar ERROS,
não elogiar. Compare as imagens do NOSSO render com as imagens do ORIGINAL (a referência que queremos alcançar).

=== BRIEFING (tudo o que você precisa saber) ===
{briefing}

=== O QUE VOCÊ JÁ ERROU ANTES (não repita) ===
{correcoes}

=== ESTA REVISÃO ===
Contexto: {contexto}
Foco: {foco}
Medidas feitas pelo executor (confie nelas; você não mede pixels): {medidas}

Regras:
- Compare sempre com o ORIGINAL. Não diga "melhorou"; diga o que ainda está diferente do original.
- Cada erro: onde (personagem, parte do corpo, quadro), EVIDÊNCIA (qual imagem e o que se vê nela), o que está errado,
  como corrigir de forma concreta e QUAL PARÂMETRO da lista do briefing muda (ou "fora da lista").
- Cubra a checklist inteira do foco; diga o que NÃO dá para avaliar com o material recebido.
- Gravidade: "grave" (qualquer pessoa nota na hora), "media" (nota olhando com atenção), "leve" (detalhe).
- Não invente: se algo não dá para ver nas imagens, diga que não dá para avaliar.
- Diferenças de DESIGN que são intencionais (nossos personagens são outros, com outras cores e figurinos) não são erro;
  o que importa é o ESTILO, a QUALIDADE e o MOVIMENTO: forma das roupas, volume do cabelo, rosto, proporções, linha,
  sombra, naturalidade do andar, peso, ritmo.
- Responda SOMENTE em JSON, em português, neste formato:
{{"erros": [{{"gravidade": "grave|media|leve", "onde": "...", "evidencia": "...", "o_que": "...", "como_corrigir": "...",
  "parametro": "...", "confianca": "alta|media|baixa"}}],
  "nao_avaliavel": ["..."], "nota_aderencia": 0-10, "aprovado": true/false, "resumo": "uma frase"}}
"""


def img_data_url(caminho, largura_max=1280):
    if Image is None:
        dados = open(caminho, "rb").read(); tipo = "png" if caminho.endswith(".png") else "jpeg"
        return f"data:image/{tipo};base64," + base64.b64encode(dados).decode()
    im = Image.open(caminho).convert("RGB")
    if im.width > largura_max:
        im = im.resize((largura_max, round(im.height * largura_max / im.width)))
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=88)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


AQUI = os.path.dirname(os.path.abspath(__file__))


def ler(caminho, padrao=""):
    return open(caminho).read() if caminho and os.path.exists(caminho) else padrao


def revisar(originais, renders, foco, contexto, modelo, briefing="", correcoes="", medidas="nenhuma"):
    conteudo = [{"type": "input_text", "text": PROMPT.format(foco=foco, contexto=contexto, briefing=briefing,
                                                            correcoes=correcoes, medidas=medidas)}]
    for i, c in enumerate(originais, 1):
        conteudo += [{"type": "input_text", "text": f"ORIGINAL {i}: {os.path.basename(c)}"},
                     {"type": "input_image", "image_url": img_data_url(c)}]
    for i, c in enumerate(renders, 1):
        conteudo += [{"type": "input_text", "text": f"NOSSO RENDER {i}: {os.path.basename(c)}"},
                     {"type": "input_image", "image_url": img_data_url(c)}]
    corpo = json.dumps({"model": modelo, "input": [{"role": "user", "content": conteudo}]}).encode()
    req = urllib.request.Request("https://api.openai.com/v1/responses", data=corpo, headers={
        "Content-Type": "application/json",
        # a chave real é posta pelo proxy do ambiente; este valor é só um marcador
        "Authorization": "Bearer " + os.environ.get("OPENAI_API_KEY", "proxy")})
    for tentativa in range(6):      # 429 (limite de uso) visto em 21/12: espera crescente
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                resp = json.load(r); break
        except urllib.error.HTTPError as e:
            corpo_erro = e.read().decode(errors="replace")
            if "insufficient_quota" in corpo_erro or "credit_balance_exhausted" in corpo_erro:
                # achado em 21/12: o 429 era falta de crédito, não limite de uso; tentar de novo não adianta
                sys.exit("ERRO: a conta da OpenAI está sem créditos (insufficient_quota). Adicione créditos em "
                         "platform.openai.com > Settings > Billing e rode de novo.")
            if e.code not in (429, 500, 502, 503) or tentativa == 5:
                raise RuntimeError(f"OpenAI respondeu {e.code}: {corpo_erro[:300]}")
            time.sleep(15 * (tentativa + 1))
    texto = "".join(c.get("text", "") for item in resp.get("output", []) if item.get("type") == "message"
                    for c in item.get("content", []))
    ini, fim = texto.find("{"), texto.rfind("}")
    try:
        dados = json.loads(texto[ini:fim + 1])
    except Exception:
        dados = {"erros": [], "nota_aderencia": None, "aprovado": False, "resumo": "resposta fora do formato", "bruto": texto}
    return dados, resp.get("usage", {}), resp.get("model", modelo)


def relatorio(dados, uso, modelo, originais, renders, foco):
    linhas = [f"# Revisão externa (GPT) — {datetime.now():%d/%m/%Y %H:%M}", "",
              f"- Modelo: `{modelo}`; uso: {uso.get('input_tokens', '?')} tokens de entrada, {uso.get('output_tokens', '?')} de saída.",
              f"- Original: {', '.join(os.path.basename(o) for o in originais)}",
              f"- Nosso render: {', '.join(os.path.basename(r) for r in renders)}",
              f"- Foco: {foco}",
              f"- **Nota de aderência: {dados.get('nota_aderencia')} / 10; aprovado pelo revisor: {dados.get('aprovado')}**",
              f"- Resumo: {dados.get('resumo', '')}", "",
              "_O revisor não aprova entrega: a aprovação é do usuário._", "",
              "| gravidade | onde | o que está errado | como corrigir |", "|---|---|---|---|"]
    ordem = {"grave": 0, "media": 1, "média": 1, "leve": 2}
    linhas[-2:] = ["| gravidade | onde | evidência | o que está errado | como corrigir | parâmetro | confiança |",
                   "|---|---|---|---|---|---|---|"]
    for e in sorted(dados.get("erros", []), key=lambda e: ordem.get(e.get("gravidade", "leve"), 3)):
        linhas.append("| " + " | ".join(str(e.get(k, "")).replace("|", "/").replace("\n", " ") for k in
                      ("gravidade", "onde", "evidencia", "o_que", "como_corrigir", "parametro", "confianca")) + " |")
    if dados.get("nao_avaliavel"):
        linhas += ["", "Não avaliável com o material: " + "; ".join(map(str, dados["nao_avaliavel"]))]
    if dados.get("bruto"):
        linhas += ["", "Resposta bruta:", "", "```", dados["bruto"], "```"]
    return "\n".join(linhas) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--original", action="append", required=True)
    ap.add_argument("--render", action="append", required=True)
    ap.add_argument("--foco", default="tudo")
    ap.add_argument("--contexto", default="Recriação do plano 40 do vídeo 'What If You Wore 1,000-Pound Weights for 10 Years?': "
                    "4 atletas caminham para a câmera num estádio. Personagens 3D com sombra de 2 tons e contorno.")
    ap.add_argument("--modelo", default="gpt-5.5")
    ap.add_argument("--saida", required=True)
    ap.add_argument("--briefing", default=os.path.join(AQUI, "revisor", "briefing-plano40.md"))
    ap.add_argument("--correcoes", default=os.path.join(AQUI, "revisor", "correcoes-ao-revisor.md"))
    ap.add_argument("--medidas", default="nenhuma", help="texto ou caminho de arquivo com medidas original x nosso")
    a = ap.parse_args()
    medidas = ler(a.medidas, a.medidas)
    dados, uso, modelo = revisar(a.original, a.render, a.foco, a.contexto, a.modelo,
                                 ler(a.briefing), ler(a.correcoes), medidas)
    texto = relatorio(dados, uso, modelo, a.original, a.render, a.foco)
    os.makedirs(os.path.dirname(os.path.abspath(a.saida)), exist_ok=True)
    open(a.saida, "w").write(texto)
    json.dump(dados, open(os.path.splitext(a.saida)[0] + ".json", "w"), ensure_ascii=False, indent=1)
    print(texto)
    graves = sum(1 for e in dados.get("erros", []) if e.get("gravidade") == "grave")
    sys.exit(0 if dados.get("aprovado") and graves == 0 else 1)


if __name__ == "__main__":
    main()

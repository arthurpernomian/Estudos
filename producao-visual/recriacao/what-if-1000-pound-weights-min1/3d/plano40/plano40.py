# Plano 40 (What If, 51,70–53,57 s): 4 atletas caminhando para a câmera no estádio.
# Tarefa T03 (docs/QUADRO.md). Feito pela sessão da nuvem em 21/12/2026. PROPOSTA: aguarda o usuário.
#
# Base: Estudo C §9 (Bíblia 1.1) e o teste de visual 3d/teste_toon.py.
#   - personagens 3D com sombra de 2 tons e borda dura + contorno (Line Art) só nos personagens (C §9.3, §9.4);
#   - cenário 3D sem contorno, névoa pela distância, desfoque de fundo (C §9.4, §9.5);
#   - cadência: o plano 40 foi medido "em uns" (~30 poses/s, C §9.2) -> 1 pose por quadro;
#   - cor da linha: nos planos de pôr do sol (37–48) a linha medida fica avermelhada (#603a36; C §9.5, conferência humana pendente).
# Personagens: corpos-base do MPFB (MakeHuman para Blender) vestidos por código (3d/personagens.py), com os designs
# próprios do projeto (gerar_prompts.py). PROPOSTA: a aparência final é aprovada pelo usuário.
# Movimento: captura de movimento da CMU (sujeito 08, tomada 01, caminhada), conversão BVH de B. Hahne.
#
# Compatível com Blender 4.5 LTS (testado aqui) e 5.x (escrito para ele; testar na sessão local):
#   - motor EEVEE pelo nome que existir (BLENDER_EEVEE_NEXT no 4.x, BLENDER_EEVEE no 5.x);
#   - SEM compositor (a API mudou no 5.0): a névoa é calculada dentro do material, pela distância à câmera;
#   - o BVH é lido por este script (não depende do importador do Blender).
#
# Requisitos: extensão MPFB instalada e ativa; arquivo BVH 08_01.bvh.
# Uso (sem tela):
#   blender -b --python plano40.py -- --bvh 08_01.bvh --saida pasta/ [--escala 100] [--quadros 1,28,56] [--blend cena.blend]
#   --quadros vazio = renderiza o plano inteiro (56 quadros a 30 qps). --escala = % de 1920x1080.
import bpy, math, sys, os, argparse
from mathutils import Vector, Matrix, Quaternion

# ---------------------------------------------------------------- argumentos
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("--bvh", required=True)
ap.add_argument("--saida", default="render_plano40/")
ap.add_argument("--escala", type=int, default=100)
ap.add_argument("--quadros", default="")
ap.add_argument("--amostras", type=int, default=16)
ap.add_argument("--blend", default="")
ap.add_argument("--retrato", default="", help="nome do personagem: câmera de perto no rosto (conferência)")
ap.add_argument("--externo", action="append", default=[], help="NOME=arquivo.blend: personagem pronto (ex.: Character Creator) "
                "numa coleção NOME, com esqueleto e caminhada; substitui o corpo do MPFB desse personagem (piloto, 21/12)")
ap.add_argument("--externo_vel", type=float, default=1.1, help="m/s, se a caminhada externa for no lugar (sem deslocamento)")
ap.add_argument("--contorno", default="lineart", choices=["lineart", "casco", "nenhum"])
A = ap.parse_args(argv)

QPS = 30
N_QUADROS = 56            # 51,70–53,57 s = 56 quadros (planos.csv)
CAM_DIST = 8.0            # m; 1ª estimativa (6,5) deixava os atletas grandes demais: no original ocupam ~2/3 da altura (lado a lado, 21/12)
CAM_ALTURA = 1.15         # m; o centro do quadro cai a ~1,1 m nos corpos da referência
CRESCIMENTO = 1.2         # quanto os atletas crescem na tela do 1º ao último quadro (estimado em C04; conferir com o usuário).
                          # A câmera recua o necessário para isso: recuo = caminhada média - aproximação. 1,0 = câmera acompanha
LENTE = 50
F_STOP = 1.4              # desfoque de fundo forte (nitidez personagem 1379 x fundo 242, medida de 21/12)

def srgb(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)

COR_LINHA = srgb("#603a36")
COR_NEVOA = srgb("#e6dccb")
COR_PELE = {"clara": srgb("#e0b48f"), "morena": srgb("#c48a5c"), "escura": srgb("#6b4128")}

# ---------------------------------------------------------------- cena vazia, motor, cor
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
for nome in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
    try:
        sc.render.engine = nome; break
    except TypeError:
        pass
print("MOTOR", sc.render.engine)
sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
sc.render.resolution_percentage = A.escala
sc.render.fps = QPS
sc.frame_start, sc.frame_end = 1, N_QUADROS
try:
    sc.eevee.taa_render_samples = A.amostras
except AttributeError:
    pass
# "Standard": as cores dos materiais saem como os hex definidos (AgX/Filmic dessaturam)
sc.view_settings.view_transform = "Standard"

# ---------------------------------------------------------------- material de desenho (2 tons + névoa no próprio material)
def toon(nome, cor, sombra=None, nevoa=True, corte=0.45):
    if sombra is None:   # sombra: mais escura e puxada para violeta (linha e sombra medidas tendem a ~258°; C §9.5)
        sombra = tuple(0.42 * c * 0.8 + 0.2 * v * 0.42 for c, v in zip(cor, (0.30, 0.22, 0.45)))
    m = bpy.data.materials.new(nome); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear(); L = nt.links.new
    d = nt.nodes.new("ShaderNodeBsdfDiffuse"); s2r = nt.nodes.new("ShaderNodeShaderToRGB")
    bw = nt.nodes.new("ShaderNodeRGBToBW")
    div = nt.nodes.new("ShaderNodeMath"); div.operation = "DIVIDE"; div.inputs[1].default_value = 1.5
    rampa = nt.nodes.new("ShaderNodeValToRGB"); rampa.color_ramp.interpolation = "CONSTANT"
    rampa.color_ramp.elements[0].color = (*sombra, 1)
    rampa.color_ramp.elements[1].position = corte; rampa.color_ramp.elements[1].color = (*cor, 1)
    L(d.outputs[0], s2r.inputs[0]); L(s2r.outputs[0], bw.inputs[0]); L(bw.outputs[0], div.inputs[0]); L(div.outputs[0], rampa.inputs[0])
    saida_cor = rampa.outputs[0]
    if nevoa:   # névoa linear pela distância à câmera: 0 até 4 m, máximo 0,6 a 44 m (mesmos valores do teste_toon)
        cam = nt.nodes.new("ShaderNodeCameraData")
        mr = nt.nodes.new("ShaderNodeMapRange"); mr.clamp = True
        mr.inputs[1].default_value, mr.inputs[2].default_value = 4.0, 44.0
        mr.inputs[3].default_value, mr.inputs[4].default_value = 0.0, 0.6
        mix = nt.nodes.new("ShaderNodeMixRGB"); mix.inputs[2].default_value = (*COR_NEVOA, 1)
        L(cam.outputs["View Distance"], mr.inputs[0]); L(mr.outputs[0], mix.inputs[0]); L(saida_cor, mix.inputs[1])
        saida_cor = mix.outputs[0]
    em = nt.nodes.new("ShaderNodeEmission"); out = nt.nodes.new("ShaderNodeOutputMaterial")
    L(saida_cor, em.inputs[0]); L(em.outputs[0], out.inputs[0])
    return m

def caixa(nome, loc, dim, mat, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot); o = bpy.context.object
    o.name = nome; o.scale = (dim[0] / 2, dim[1] / 2, dim[2] / 2); o.data.materials.append(mat); return o

def cilindro(nome, loc, r, h, mat, verts=24):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, vertices=verts); o = bpy.context.object
    o.name = nome; o.data.materials.append(mat); return o

# ---------------------------------------------------------------- cenário (sem contorno). Medidas em metros; câmera em -Y olhando +Y
cen = bpy.data.collections.new("CENARIO"); sc.collection.children.link(cen)
lc = bpy.context.view_layer.layer_collection.children["CENARIO"]; bpy.context.view_layer.active_layer_collection = lc
M = {k: toon(k, srgb(v)) for k, v in {
    "grama": "#5f9e3c", "linha_campo": "#eef0e6", "concreto": "#b9b6ae", "tijolo": "#9a5a48",
    "telhado": "#4b5363", "arquibancada": "#7d8ba3", "estrutura": "#3d4a6b", "poste": "#9aa0a8",
    "trave": "#e8e8e8", "arvore": "#5b8a46", "banco": "#5a6a8a"}.items()}
bpy.ops.mesh.primitive_plane_add(size=400); g = bpy.context.object; g.name = "gramado"; g.data.materials.append(M["grama"])
caixa("linha_lateral", (0, 3.0, 0.003), (60, 0.08, 0.006), M["linha_campo"])
caixa("linha_fundo", (9, -2.5, 0.003), (0.08, 30, 0.006), M["linha_campo"])
caixa("muro_fundo", (8, 24, 1.3), (44, 0.4, 2.6), M["concreto"])
# arquibancada à direita: degraus + cobertura + placar
for i in range(8):
    caixa(f"degrau_{i}", (20, 16 + i * 1.2, 0.5 + i * 0.6), (24, 1.2, 1.0 + i * 1.2), M["arquibancada"])
caixa("cobertura", (20, 21, 9.5), (25, 12, 0.5), M["estrutura"])
for x in (8.5, 31.5):
    caixa(f"pilar_{x}", (x, 26, 5), (0.5, 0.5, 10), M["estrutura"])
caixa("placar", (9.5, 15, 4.5), (1.2, 0.4, 3.2), M["telhado"])
# prédio de tijolos ao fundo, à esquerda (o mesmo prédio aparece nos planos 4, 20, 27 e 36; C §9.4)
caixa("predio", (-14, 45, 6), (24, 12, 12), M["tijolo"])
caixa("predio_telhado", (-14, 45, 12.6), (25, 13, 1.2), M["telhado"])
caixa("predio_janelas", (-14, 38.9, 5), (20, 0.1, 1.2), M["telhado"])
for i, (x, y) in enumerate([(-28, 38), (-24, 33), (2, 40), (-5, 36)]):
    bpy.ops.mesh.primitive_ico_sphere_add(radius=3.2, location=(x, y, 4), subdivisions=2); a = bpy.context.object
    a.name = f"arvore_{i}"; a.data.materials.append(M["arvore"])
    cilindro(f"tronco_{i}", (x, y, 1), 0.3, 2, M["tijolo"])
# traves de rúgbi e postes de luz
for x in (2.2, 5.0):
    cilindro(f"trave_{x}", (x, 20, 4.5), 0.09, 9, M["trave"], 12)
caixa("travessao", (3.6, 20, 3.0), (2.8, 0.12, 0.12), M["trave"])
for x, y, h in ((-1.0, 28, 13), (13.5, 30, 16)):
    cilindro(f"poste_{x}", (x, y, h / 2), 0.15, h, M["poste"], 12)
    caixa(f"refletor_{x}", (x, y, h + 0.8), (2.6, 0.3, 1.6), M["poste"])
caixa("banco_reservas", (10, 18, 0.5), (4, 0.8, 1.0), M["banco"])

# figurantes (torcida perto da câmera, nas laterais): formas simples, ficam desfocados. PROVISÓRIOS.
def figurante(nome, x, y, h, cor_roupa, cor_pele, guarda_chuva=None):
    roupa = toon(nome + "_roupa", srgb(cor_roupa)); pele = toon(nome + "_pele", COR_PELE[cor_pele])
    c = cilindro(nome + "_corpo", (x, y, h * 0.42), h * 0.13, h * 0.84, roupa); bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_uv_sphere_add(radius=h * 0.09, location=(x, y, h * 0.92)); cab = bpy.context.object
    cab.name = nome + "_cabeca"; cab.data.materials.append(pele); bpy.ops.object.shade_smooth()
    if guarda_chuva:
        bpy.ops.mesh.primitive_cone_add(radius1=0.75, depth=0.35, location=(x + 0.2, y, h + 0.35)); u = bpy.context.object
        u.name = nome + "_guarda_chuva"; u.data.materials.append(toon(nome + "_gc", srgb(guarda_chuva))); bpy.ops.object.shade_smooth()
        cilindro(nome + "_cabo", (x + 0.2, y, h + 0.0), 0.015, 0.7, M["poste"], 8)
for i, (x, y, h, roupa, pele, gc) in enumerate([
        (-4.2, 3.5, 1.70, "#3f8f4a", "clara", None), (-3.4, 5.0, 1.55, "#e8c84a", "clara", "#f2c230"),
        (-2.9, 6.2, 1.60, "#5a73b8", "morena", None), (-4.9, 6.8, 1.65, "#2f4f8f", "clara", None),
        (3.6, 5.4, 1.72, "#4a5e8c", "morena", None), (4.5, 4.6, 1.68, "#2f9a9a", "escura", "#d9483b"),
        (5.2, 6.4, 1.60, "#7a6aa0", "clara", None)]):
    figurante(f"torcedor_{i}", x, y, h, roupa, pele, gc)

# ---------------------------------------------------------------- céu: cinza-azulado no alto, faixa amarela no horizonte (referência)
w = bpy.data.worlds.new("ceu"); sc.world = w; w.use_nodes = True; wn = w.node_tree
tc = wn.nodes.new("ShaderNodeTexCoord"); sep = wn.nodes.new("ShaderNodeSeparateXYZ"); rp = wn.nodes.new("ShaderNodeValToRGB")
rp.color_ramp.elements[0].position = 0.0; rp.color_ramp.elements[0].color = (*srgb("#f1d79a"), 1)
rp.color_ramp.elements[1].position = 0.25; rp.color_ramp.elements[1].color = (*srgb("#9aa6b8"), 1)
wn.links.new(tc.outputs["Generated"], sep.inputs[0]); wn.links.new(sep.outputs[2], rp.inputs[0])
wn.links.new(rp.outputs[0], wn.nodes["Background"].inputs[0]); wn.nodes["Background"].inputs[1].default_value = 1.0

# ---------------------------------------------------------------- luz (sol da frente-esquerda e de cima; lado direito dos corpos na sombra, como na referência)
bpy.ops.object.light_add(type="SUN"); sol = bpy.context.object; sol.data.energy = 3; sol.data.angle = math.radians(0.5)
sol.data.color = srgb("#fff1dc")
sol.rotation_euler = Vector((0.55, 0.75, -0.6)).to_track_quat("-Z", "Y").to_euler()

# ---------------------------------------------------------------- leitura do BVH (próprio, independe da versão do Blender)
def ler_bvh(caminho):
    toks = open(caminho).read().split(); i = 0; juntas = []; pilha = []
    def junta(nome, pai):
        juntas.append({"nome": nome, "pai": pai, "offset": None, "canais": [], "fim": None}); return len(juntas) - 1
    while toks[i] != "MOTION":
        t = toks[i]
        if t in ("ROOT", "JOINT"):
            pilha.append(junta(toks[i + 1], pilha[-1] if pilha else None)); i += 2
        elif t == "End":
            off = [float(x) for x in toks[i + 4:i + 7]]; juntas[pilha[-1]]["fim"] = off; i += 8
        elif t == "OFFSET":
            juntas[pilha[-1]]["offset"] = [float(x) for x in toks[i + 1:i + 4]]; i += 4
        elif t == "CHANNELS":
            n = int(toks[i + 1]); juntas[pilha[-1]]["canais"] = toks[i + 2:i + 2 + n]; i += 2 + n
        elif t == "}":
            pilha.pop(); i += 1
        else:
            i += 1
    n_q = int(toks[i + 2]); dt = float(toks[i + 5]); i += 6
    n_c = sum(len(j["canais"]) for j in juntas)
    quadros = [[float(x) for x in toks[i + k * n_c:i + (k + 1) * n_c]] for k in range(n_q)]
    return juntas, quadros, dt

Y2Z = Matrix(((1, 0, 0), (0, 0, -1), (0, 1, 0)))   # BVH (Y para cima) -> Blender (Z para cima)

def fk_bvh(juntas, valores):
    """Posição (Blender) de cada junta e da ponta, e rotação de mundo de cada junta, num quadro."""
    pos, rot, ponta = {}, {}, {}; k = 0; mundo = {}
    for idx, j in enumerate(juntas):
        loc = Vector(j["offset"]); R = Matrix.Identity(3)
        for c in j["canais"]:
            v = valores[k]; k += 1
            if c == "Xposition": loc.x += v
            elif c == "Yposition": loc.y += v
            elif c == "Zposition": loc.z += v
            else:
                R = R @ Matrix.Rotation(math.radians(v), 3, c[0])
        local = Matrix.Translation(loc) @ R.to_4x4()
        mundo[idx] = (mundo[j["pai"]] @ local) if j["pai"] is not None else local
        pos[j["nome"]] = Y2Z @ mundo[idx].to_translation()
        rot[j["nome"]] = Y2Z @ mundo[idx].to_3x3() @ Y2Z.inverted()
        if j["fim"]:
            ponta[j["nome"]] = Y2Z @ (mundo[idx] @ Vector(j["fim"]))
    return pos, rot, ponta

juntas, quadros_bvh, dt_bvh = ler_bvh(A.bvh)
PASSO = max(1, round(1 / (QPS * dt_bvh)))     # 120 qps -> 4: uma pose por quadro de 30 qps (cadência "em uns")
print(f"BVH: {len(quadros_bvh)} quadros a {1/dt_bvh:.0f} qps; passo {PASSO}")
bvh = [fk_bvh(juntas, q) for q in quadros_bvh]

# alvo (osso do MPFB "game_engine") <- direção origem->destino na captura.
# ATENÇÃO (achado em 21/12): nesta conversão Neck, LeftShoulder e LeftFingerBase têm deslocamento ZERO em relação ao pai;
# uma direção entre juntas no mesmo ponto vira vetor nulo e dobra o osso. Por isso Spine1->Neck1 e Hand->HandIndex1.
MAPA = {
    "spine_01": ("LowerBack", "Spine"), "spine_02": ("Spine", "Spine1"), "spine_03": ("Spine1", "Neck1"),
    # pescoço e cabeça ficam na pose de repouso: copiados da captura, as cabeças olhavam para o chão (olhos quase
    # fechados no retrato de 21/12); no original os atletas olham para a frente.
}
for lado, L_ in (("l", "Left"), ("r", "Right")):
    MAPA.update({
        f"thigh_{lado}": (f"{L_}UpLeg", f"{L_}Leg"), f"calf_{lado}": (f"{L_}Leg", f"{L_}Foot"),
        f"foot_{lado}": (f"{L_}Foot", f"{L_}ToeBase"), f"ball_{lado}": (f"{L_}ToeBase", f"@{L_}ToeBase"),
        f"upperarm_{lado}": (f"{L_}Arm", f"{L_}ForeArm"), f"lowerarm_{lado}": (f"{L_}ForeArm", f"{L_}Hand"),
        # clavícula e mão ficam na pose de repouso do MPFB (em relação ao pai): copiadas da captura, erguiam os ombros
        # e abriam as mãos para fora (teste de 21/12). Para ligar de novo: clavicle <- (Shoulder, Arm); hand <- (Hand, HandIndex1)
    })

def direcao(q, par):
    pos, rot, ponta = bvh[q]
    b = ponta[par[1][1:]] if par[1].startswith("@") else pos[par[1]]
    v = b - pos[par[0]]
    return v.normalized() if v.length > 1e-6 else Vector((0, 0, 0))

# rumo da caminhada na captura -> alinhar para -Y (em direção à câmera)
p0, p1 = bvh[1][0]["Hips"], bvh[-1][0]["Hips"]
rumo = Vector((p1.x - p0.x, p1.y - p0.y, 0)).normalized()
R_ALINHA = rumo.rotation_difference(Vector((0, -1, 0))).to_matrix()
perna_bvh = (bvh[0][0]["LeftLeg"] - bvh[0][0]["LeftUpLeg"]).length + (bvh[0][0]["LeftFoot"] - bvh[0][0]["LeftLeg"]).length

# ---------------------------------------------------------------- personagens (MPFB)
import addon_utils
mod_mpfb = next((m.__name__ for m in addon_utils.modules() if m.__name__.split(".")[-1] == "mpfb"), None)
if not mod_mpfb:
    sys.exit("ERRO: extensão MPFB não encontrada. Instale: blender --online-mode --command extension install -s mpfb "
             "(ou o .zip de extensions.blender.org/add-ons/mpfb) e rode de novo.")
addon_utils.enable(mod_mpfb, default_set=True)
HumanService = __import__(mod_mpfb + ".services.humanservice", fromlist=["HumanService"]).HumanService
TargetService = __import__(mod_mpfb + ".services.targetservice", fromlist=["TargetService"]).TargetService

per = bpy.data.collections.new("PERSONAGENS"); sc.collection.children.link(per)
bpy.context.view_layer.active_layer_collection = bpy.context.view_layer.layer_collection.children["PERSONAGENS"]

# designs próprios do projeto (gerar_prompts.py). x = posição lateral tirada das caixas do v5/plano40 (caixas.json).
# Figurino modelado por código (3d/personagens.py; decisão do usuário "Modelar por codigo", 21/12/2026). PROPOSTA.
ELENCO = [
    dict(nome="ALTA", abrir=0.22, abrir_pernas=0.04, x=-1.40, fase=0, macro=dict(gender=0.0, height=0.8, weight=0.25, muscle=0.45, proportions=0.9,
         race=dict(african=1.0, asian=0.0, caucasian=0.0)), pele="#6b4128",
         fig=dict(blusa="#1f8a8a", faixa="#e8822e", short="#1f8a8a", short_comp=0.35, tenis="#f0f0f0",
                  cabelo="#1b1b1f", estilo="coque", debrum_blusa="#e8822e", debrum_short="#e8822e", folga=0.014)),
    dict(nome="BRUTO", abrir=0.3, abrir_pernas=0.1, x=-0.47, fase=70, macro=dict(gender=1.0, height=0.55, weight=0.85, muscle=1.0, proportions=0.6,
         race=dict(african=0.0, asian=0.0, caucasian=1.0)), pele="#c48a5c",
         fig=dict(blusa="#5f7a3a", short="#5f7a3a", short_comp=0.4, cinto="#6b4226", tenis="#f0f0f0",
                  barba="#1b1b1f", debrum_blusa="#e9e4d4", debrum_short="#e9e4d4", boca=0.035, folga=0.02)),
    dict(nome="COLOSSO", abrir=0.28, abrir_pernas=0.09, x=0.47, fase=140, macro=dict(gender=1.0, height=0.75, weight=1.0, muscle=0.9, proportions=0.5,
         race=dict(african=0.6, asian=0.0, caucasian=0.4)), pele="#a8714a",
         fig=dict(blusa="#5a616c", calca="#2e3440", tenis="#2e3440", cabelo="#1b1b1f", estilo="topete_reto",
                  debrum_blusa="#7a818c", folga=0.022)),
    dict(nome="VELOZ", abrir=0.24, abrir_pernas=0.05, x=1.62, fase=200, macro=dict(gender=1.0, height=0.55, weight=0.35, muscle=0.7, proportions=0.7,
         race=dict(african=0.0, asian=0.0, caucasian=1.0)), pele="#e0b48f",
         fig=dict(blusa="#6b3fa0", manga=True, calca="#2b2b33", tenis="#6b3fa0", debrum_blusa="#ffffff",
                  cabelo="#ece6c8", sobrancelha="#b8ad8a", folga=0.016)),
]

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import personagens
def _mat_linha_fina():
    m = bpy.data.materials.new("linha_fina"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value = (*COR_LINHA, 1)
    out = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(em.outputs[0], out.inputs[0])
    m.use_backface_culling = True
    return m
MAT_LINHA_FINA = _mat_linha_fina()   # contorno fino dos detalhes (casco invertido)

def montar(e):
    md = TargetService.get_default_macro_info_dict(); md.update(e["macro"])
    corpo = HumanService.create_human(macro_detail_dict=md, feet_on_ground=True)
    corpo.name = e["nome"]
    try:
        TargetService.bake_targets(corpo)          # fixa a forma (as cores dependem das coordenadas finais)
    except Exception as ex:
        print("aviso: bake_targets", ex)
    rig = HumanService.add_builtin_rig(corpo, "game_engine"); rig.name = e["nome"] + "_rig"
    for o in (corpo, rig):
        for col in list(o.users_collection): col.objects.unlink(o)
        per.objects.link(o)
    bpy.context.view_layer.objects.active = corpo
    for p in corpo.data.polygons: p.use_smooth = True
    pecas = personagens.vestir(corpo, rig, per, lambda n, h: toon(n, srgb(h)), srgb, e["pele"], e["fig"],
                              material_linha=MAT_LINHA_FINA)
    print(f"FIGURINO {e['nome']}: {len(pecas)} peças: " + ", ".join(p.name.split("_", 1)[1] for p in pecas))
    return corpo, rig

def animar(rig, e, cam_y):
    """Redireciona a caminhada: cada osso aponta na direção do osso correspondente da captura (giro do osso não é copiado)."""
    ossos = rig.data.bones; pb = rig.pose.bones
    rest = {b.name: b.matrix_local.copy() for b in ossos}
    ordem = []
    def visita(b):
        ordem.append(b); [visita(c) for c in b.children]
    for b in ossos:
        if b.parent is None: visita(b)
    perna_alvo = ossos["thigh_l"].length + ossos["calf_l"].length
    s = perna_alvo / perna_bvh
    # calcanhar no espaço do osso do pé (para manter um pé no chão)
    pe_l = {lado: rest[f"foot_{lado}"].inverted() @ Vector((rest[f"foot_{lado}"].translation.x, rest[f"foot_{lado}"].translation.y + 0.03, 0.0))
            for lado in "lr"}
    for b in pb: b.rotation_mode = "QUATERNION"
    q_ini = 1 + e["fase"]
    hip0 = bvh[q_ini][0]["Hips"]; rot0 = bvh[0][1]["Hips"]   # quadro 0 = pose T
    for f in range(N_QUADROS):
        q = q_ini + f * PASSO
        if q >= len(bvh): q = len(bvh) - 1
        P = {}
        for b in ordem:
            if b.parent:
                base = P[b.parent.name] @ (rest[b.parent.name].inverted() @ rest[b.name])
            else:
                base = rest[b.name].copy()
            alvo = base
            if b.name == "pelvis":
                D = R_ALINHA @ (bvh[q][1]["Hips"] @ rot0.inverted())
                alvo = Matrix.Translation(base.to_translation()) @ (D @ base.to_3x3()).to_4x4()
            elif b.name in MAPA:
                d = R_ALINHA @ direcao(q, MAPA[b.name])
                if d.length < 0.5: raise ValueError(f"direção nula na captura para {b.name}")
                if b.name.startswith(("thigh", "calf")):
                    # base dos pés: no original os pés ficam na largura do quadril e nunca cruzam (medido em 21/12);
                    # a captura é de um ator estreito e, nos corpos largos, os pés cruzavam a linha do meio
                    lado = 1 if b.name.endswith("_l") else -1
                    if d.x * lado < e.get("abrir_pernas", 0.0):
                        d.x = lado * e.get("abrir_pernas", 0.0); d.normalize()
                if b.name.startswith(("upperarm", "lowerarm")):
                    # o ator da captura é mais estreito que os atletas: sem isto a mão entra na barriga (teste de 21/12).
                    # Garante um mínimo de abertura do braço para fora (x positivo no lado esquerdo).
                    lado = 1 if b.name.endswith("_l") else -1
                    if d.x * lado < e.get("abrir", 0.12):
                        d.x = lado * e.get("abrir", 0.12); d.normalize()
                atual = base.col[1].to_3d().normalized()
                giro = atual.rotation_difference(d).to_matrix()
                alvo = Matrix.Translation(base.to_translation()) @ (giro @ base.to_3x3()).to_4x4()
            P[b.name] = alvo
            local = rest[b.name] if not b.parent else rest[b.parent.name].inverted() @ rest[b.name]
            pai = P[b.parent.name] if b.parent else Matrix.Identity(4)
            basis = local.inverted() @ pai.inverted() @ alvo
            pb[b.name].rotation_quaternion = basis.to_quaternion()
            pb[b.name].keyframe_insert("rotation_quaternion", frame=f + 1)
        # deslocamento: o da captura, na escala do personagem; altura: o ponto mais baixo do pé encosta no chão
        desl = R_ALINHA @ (bvh[q][0]["Hips"] - hip0) * s
        pts = []
        for lado in "lr":
            pts.append((P[f"foot_{lado}"] @ pe_l[lado]).z)
            pts.append(P[f"ball_{lado}"].translation.z)
            pts.append((P[f"ball_{lado}"] @ Vector((0, ossos[f"ball_{lado}"].length, 0))).z)
        rig.location = (e["x"] + desl.x, desl.y, -min(pts) + 0.005)
        rig.keyframe_insert("location", frame=f + 1)
    return s

def curvas(obj):
    """Curvas de animação do objeto. 5.x: Action.fcurves saiu; elas ficam no channelbag do slot (achado no 5.3.1, 21/12/2026)."""
    ad = obj.animation_data; ac = ad.action
    if hasattr(ac, "fcurves"): return ac.fcurves
    return ac.layers[0].strips[0].channelbag(ad.action_slot).fcurves

EXTERNOS = dict(x.split("=", 1) for x in A.externo)

def toon_de_material(m):
    """Converte o material de um personagem pronto (Principled + textura) para o desenho de 2 tons da cena:
    mesma regra de luz do toon() (corte 0,45), sombra = cor x 0,45 puxada para violeta, névoa pela distância."""
    if not m or not m.use_nodes: return
    nt = m.node_tree; L = nt.links.new
    bsdf = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if bsdf is None:
        # risco registrado (21/12): o Auto Setup do CC pode montar os materiais em grupos de nós; aqui eles não são convertidos
        print(f"AVISO: material '{m.name}' sem Principled BSDF: não convertido para o desenho (conferir no render)"); return
    entrada = bsdf.inputs["Base Color"]
    cor_link = entrada.links[0].from_socket if entrada.is_linked else None
    alfa_link = bsdf.inputs["Alpha"].links[0].from_socket if bsdf.inputs["Alpha"].is_linked else None
    cor_fixa = tuple(entrada.default_value)
    out = next((n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"), None) or nt.nodes.new("ShaderNodeOutputMaterial")
    d = nt.nodes.new("ShaderNodeBsdfDiffuse"); s2r = nt.nodes.new("ShaderNodeShaderToRGB"); bw = nt.nodes.new("ShaderNodeRGBToBW")
    div = nt.nodes.new("ShaderNodeMath"); div.operation = "DIVIDE"; div.inputs[1].default_value = 1.5
    rp = nt.nodes.new("ShaderNodeValToRGB"); rp.color_ramp.interpolation = "CONSTANT"
    rp.color_ramp.elements[0].color = (0, 0, 0, 1); rp.color_ramp.elements[1].position = 0.45; rp.color_ramp.elements[1].color = (1, 1, 1, 1)
    L(d.outputs[0], s2r.inputs[0]); L(s2r.outputs[0], bw.inputs[0]); L(bw.outputs[0], div.inputs[0]); L(div.outputs[0], rp.inputs[0])
    sombra = nt.nodes.new("ShaderNodeMixRGB"); sombra.blend_type = "MULTIPLY"; sombra.inputs[0].default_value = 1.0
    sombra.inputs[2].default_value = (0.42 * 0.8 + 0.2 * 0.30 * 0.42 / 0.4, 0.42 * 0.8 + 0.2 * 0.22 * 0.42 / 0.4, 0.42 * 0.8 + 0.2 * 0.45 * 0.42 / 0.4, 1)
    tons = nt.nodes.new("ShaderNodeMixRGB")
    if cor_link: L(cor_link, sombra.inputs[1]); L(cor_link, tons.inputs[2])
    else: sombra.inputs[1].default_value = cor_fixa; tons.inputs[2].default_value = cor_fixa
    L(rp.outputs[0], tons.inputs[0]); L(sombra.outputs[0], tons.inputs[1])
    cam_ = nt.nodes.new("ShaderNodeCameraData"); mr = nt.nodes.new("ShaderNodeMapRange"); mr.clamp = True
    mr.inputs[1].default_value, mr.inputs[2].default_value, mr.inputs[3].default_value, mr.inputs[4].default_value = 4.0, 44.0, 0.0, 0.6
    nev = nt.nodes.new("ShaderNodeMixRGB"); nev.inputs[2].default_value = (*COR_NEVOA, 1)
    L(cam_.outputs["View Distance"], mr.inputs[0]); L(mr.outputs[0], nev.inputs[0]); L(tons.outputs[0], nev.inputs[1])
    em = nt.nodes.new("ShaderNodeEmission"); L(nev.outputs[0], em.inputs[0])
    final = em.outputs[0]
    if alfa_link:   # cabelo em cartões com transparência
        tr = nt.nodes.new("ShaderNodeBsdfTransparent"); mx = nt.nodes.new("ShaderNodeMixShader")
        L(alfa_link, mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(em.outputs[0], mx.inputs[2]); final = mx.outputs[0]
        for attr, val in (("surface_render_method", "DITHERED"), ("blend_method", "HASHED")):
            try: setattr(m, attr, val)
            except Exception: pass
    L(final, out.inputs[0])
    return bool(alfa_link)

def importar_externo(e, caminho):
    with bpy.data.libraries.load(caminho, link=False) as (src, dst):
        if e["nome"] not in src.collections:
            sys.exit(f"ERRO: {caminho} não tem a coleção '{e['nome']}' (coleções: {list(src.collections)})")
        dst.collections = [e["nome"]]
    col = dst.collections[0]; per.children.link(col)
    rig = next((o for o in col.all_objects if o.type == "ARMATURE"), None)
    if rig is None: sys.exit(f"ERRO: a coleção {e['nome']} não tem esqueleto")
    malhas = [o for o in col.all_objects if o.type == "MESH"]
    vistos = set(); com_alfa = 0
    for o in malhas:
        for m in o.data.materials:
            if m and m.name not in vistos:
                vistos.add(m.name); com_alfa += bool(toon_de_material(m))
        if any(m and m.name in vistos and toon_de_material is not None and m.node_tree and
               any(n.type == "BSDF_TRANSPARENT" for n in m.node_tree.nodes) for m in o.data.materials):
            o.lineart.usage = "EXCLUDE"   # cartões de cabelo: sem linha nas bordas dos cartões (limite conhecido)
    # posição: lado a lado como os outros; deslocamento: o da própria animação ou, se for no lugar, velocidade fixa
    ad = rig.animation_data
    fc = curvas(rig).find("location", index=1) if ad and ad.action else None
    anda = abs(fc.evaluate(N_QUADROS) - fc.evaluate(1)) if fc else 0.0
    y0 = fc.evaluate(1) if fc else rig.location.y
    if anda < 0.3:
        for f in (1, N_QUADROS):
            rig.location = (e["x"], -A.externo_vel * (f - 1) / QPS, rig.location.z); rig.keyframe_insert("location", frame=f)
        for c in curvas(rig):
            if c.data_path == "location":
                for k in c.keyframe_points: k.interpolation = "LINEAR"
    else:
        fx = curvas(rig).find("location", index=0)
        dx = e["x"] - (fx.evaluate(1) if fx else rig.location.x)
        for c, desloc in ((fx, dx), (fc, -y0)):     # leva o início para a posição x do personagem e y = 0
            if c is None: continue
            for k in c.keyframe_points:
                k.co.y += desloc; k.handle_left.y += desloc; k.handle_right.y += desloc
    corpo = max(malhas, key=lambda o: len(o.data.vertices))
    print(f"EXTERNO {e['nome']}: {len(malhas)} malhas, {len(vistos)} materiais convertidos ({com_alfa} com transparência); "
          f"anda {anda:.2f} m na própria animação")
    return corpo, rig

elenco = []
for e in ELENCO:
    if e["nome"] in EXTERNOS:
        corpo, rig = importar_externo(e, EXTERNOS[e["nome"]]); elenco.append((e, corpo, rig)); continue
    corpo, rig = montar(e); s = animar(rig, e, 0); elenco.append((e, corpo, rig))
    print(f"PERSONAGEM {e['nome']}: altura {corpo.dimensions.z:.2f} m, escala da captura {s:.4f}")

# ---------------------------------------------------------------- câmera: lente 50, na altura do peito, recuando devagar
bpy.ops.object.camera_add(location=(0, -CAM_DIST, CAM_ALTURA), rotation=(math.radians(90), 0, 0)); cam = bpy.context.object
sc.camera = cam; cam.data.lens = LENTE; cam.data.sensor_width = 36
cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = F_STOP
andado = sum(-curvas(r).find("location", index=1).evaluate(N_QUADROS) for _, _, r in elenco) / len(elenco)
CAM_RECUO = andado - CAM_DIST * (1 - 1 / CRESCIMENTO)
print(f"CAMERA: atletas andam {andado:.2f} m; câmera recua {CAM_RECUO:.2f} m (negativo = avança)")
for f in (1, N_QUADROS):
    t = (f - 1) / (N_QUADROS - 1)
    cam.location.y = -CAM_DIST - CAM_RECUO * t; cam.keyframe_insert("location", frame=f)
    ys = [curvas(r).find("location", index=1).evaluate(f) for _, _, r in elenco]
    cam.data.dof.focus_distance = sum(ys) / len(ys) - cam.location.y
    cam.data.dof.keyframe_insert("focus_distance", frame=f)
for fc in curvas(cam):
    for k in fc.keyframe_points: k.interpolation = "LINEAR"

# ---------------------------------------------------------------- contorno só nos personagens
LINHA_GROSSA = 0.0096   # m: silhueta e roupa (~4 px com o personagem a ~900 px; Estudo C)

def contorno_lineart():
    """Linha grossa: Line Art na cena toda, com o cenário excluído (cenário sem contorno) e os detalhes só tapando."""
    cen.lineart_usage = "EXCLUDE"
    bpy.context.view_layer.active_layer_collection = bpy.context.view_layer.layer_collection
    bpy.ops.object.grease_pencil_add(type="LINEART_SCENE")
    gp = bpy.context.object; gp.name = "contorno"
    ok = False
    for mod in gp.modifiers:
        if "LINEART" in mod.type:
            try:
                mod.use_intersection = False   # sem linhas onde roupa e pele se cruzam (manchas no teste de 21/12)
            except AttributeError:
                pass
            mod.radius = LINHA_GROSSA   # METROS (achado em 21/12: com 3 a tela fica preta)
            ok = True
    for mat in gp.data.materials:
        if mat and mat.grease_pencil: mat.grease_pencil.color = (*COR_LINHA, 1)
    return ok

def contorno_casco():
    m = bpy.data.materials.new("casco"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value = (*COR_LINHA, 1)
    out = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(em.outputs[0], out.inputs[0])
    m.use_backface_culling = True
    for _, corpo, _ in elenco:
        corpo.data.materials.append(m)
        sol_ = corpo.modifiers.new("casco", "SOLIDIFY"); sol_.thickness = -0.012; sol_.use_flip_normals = True
        sol_.material_offset = len(corpo.data.materials) - 1
    return True

if A.contorno == "lineart":
    try:
        ok = contorno_lineart(); print("CONTORNO lineart", "ok" if ok else "sem modificador -> casco")
        if not ok: contorno_casco()
    except Exception as ex:
        print("CONTORNO lineart falhou:", ex, "-> casco invertido"); contorno_casco()
elif A.contorno == "casco":
    contorno_casco(); print("CONTORNO casco")

# ---------------------------------------------------------------- retrato (conferência de rosto e cabelo)
if A.retrato:
    alvo = next(r for e, c, r in elenco if e["nome"] == A.retrato)
    f0 = ([int(x) for x in A.quadros.split(",") if x.strip()] or [1])[0]
    sc.frame_set(f0)
    cab = alvo.matrix_world @ alvo.pose.bones["head"].head
    cam.animation_data_clear(); cam.data.animation_data_clear()
    cam.location = cab + Vector((0, -1.1, 0.08)); cam.rotation_euler = (math.radians(90), 0, 0)
    cam.data.dof.use_dof = False; cam.data.lens = 50

# ---------------------------------------------------------------- salvar e renderizar
if A.blend:
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(A.blend)); print("BLEND", A.blend)
os.makedirs(A.saida, exist_ok=True)
quadros = [int(x) for x in A.quadros.split(",") if x.strip()] or list(range(1, N_QUADROS + 1))
import time
for f in quadros:
    t0 = time.time(); sc.frame_set(f)
    sc.render.filepath = os.path.join(os.path.abspath(A.saida), f"plano40_{f:04d}.png")
    bpy.ops.render.render(write_still=True)
    print(f"QUADRO {f} ok em {time.time() - t0:.1f} s -> {sc.render.filepath}")
print("FIM")

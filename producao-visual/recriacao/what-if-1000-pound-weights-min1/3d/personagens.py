# Personagens modelados por código sobre o corpo-base do MPFB. PROPOSTA (21/12/2026): aguarda aprovação do usuário.
# Decisão do usuário (T07, 21/12/2026): "Modelar por codigo".
#
# Ideia: cada peça (blusa, short, calça, tênis, cinto, cabelo, barba, sobrancelha, olho) é uma malha própria, tirada
# de uma região do corpo e afastada da pele. Como a peça é cópia do corpo, herda os pesos do esqueleto e se move junto.
# Resultado: bordas de roupa reais (o contorno desenha a barra da blusa, a cava, o cinto), cores chapadas por peça.
#
# Regiões usadas:
#   - osso dominante de cada vértice (pesos do esqueleto "game_engine" do MPFB): tronco, braço, perna, pé, cabeça;
#   - juntas do MPFB (grupos "joint-*"): alturas de joelho, quadril, pescoço, olhos, boca;
#   - geometrias auxiliares do MPFB: "helper-tights" (meia-calça: calça e short), "helper-hair" (casca de cabelo),
#     "helper-l-eye"/"helper-r-eye" (globos oculares).
# Nada aqui é "o ideal": cores e formas vêm dos designs do projeto (gerar_prompts.py) e mudam com o usuário.
import bpy, bmesh, math
from mathutils import Vector

TRONCO = {"pelvis", "spine_01", "spine_02", "spine_03", "clavicle_l", "clavicle_r"}
BRACO_SUP = {"upperarm_l", "upperarm_r"}
BRACO = BRACO_SUP | {"lowerarm_l", "lowerarm_r"}
PE = {"foot_l", "foot_r", "ball_l", "ball_r"}
PERNA = {"pelvis", "thigh_l", "thigh_r", "calf_l", "calf_r"}


def _junta(corpo, nome):
    g = corpo.vertex_groups.get(nome)
    if g is None:
        return None
    vs = [v.co for v in corpo.data.vertices if any(x.group == g.index and x.weight > 0.5 for x in v.groups)]
    return sum(vs, Vector()) / len(vs) if vs else None


def _dominante(corpo, ossos):
    idx = {g.index: g.name for g in corpo.vertex_groups if g.name in ossos}
    dom = {}
    for v in corpo.data.vertices:
        melhor = max(((x.weight, idx[x.group]) for x in v.groups if x.group in idx), default=(0, None))
        dom[v.index] = melhor[1]
    return dom


def _grupo(corpo, nome):
    g = corpo.vertex_groups.get(nome)
    if g is None:
        return set()
    return {v.index for v in corpo.data.vertices if any(x.group == g.index and x.weight > 0.5 for x in v.groups)}


class Alfaiate:
    """Mede o corpo uma vez e corta as peças."""

    def __init__(self, corpo, rig, colecao, material, fig=None):
        self.corpo, self.rig, self.col, self.material = corpo, rig, colecao, material
        self.fig = fig or {}
        self.folga = self.fig.get("folga", 0.018)     # m entre pele e tecido (antes 0,004-0,007: "tinta no corpo")
        self.alisar = self.fig.get("alisar", 12)      # passadas de alisamento do tecido
        self.cor_labios = self.fig.get("cor_labios", "#9a5a4c")
        self.dom = _dominante(corpo, {b.name for b in rig.data.bones})
        self.aux = _grupo(corpo, "HelperGeometry")
        J = lambda n: _junta(corpo, n)
        self.j = {k: J(v) for k, v in dict(
            joelho="joint-l-knee", quadril="joint-l-upper-leg", pelve="joint-pelvis", pescoco="joint-neck",
            olho_l="joint-l-eye", olho_r="joint-r-eye", boca="joint-mouth", cabeca="joint-head", cabeca2="joint-head-2",
            tornozelo="joint-l-ankle", ombro="joint-l-shoulder", coluna1="joint-spine-1", coluna2="joint-spine-2").items()}
        corpo_vs = [v.co for v in corpo.data.vertices if v.index not in self.aux]
        self.topo = max(c.z for c in corpo_vs)
        self.centro_cabeca = self.j["cabeca"] if self.j["cabeca"] else Vector((0, 0, self.topo - 0.1))

    # ------------------------------------------------------------------ utilitário central
    def peca(self, nome, cor, cond, afastar=0.006, espessura=0.004, fonte="corpo", suave=True,
             alisar=0, debrum=None, largura_debrum=0.014, boca=0.0):
        """Copia as faces que satisfazem cond(face, centro) e afasta da pele pela normal."""
        ob = self.corpo.copy(); ob.data = self.corpo.data.copy(); ob.name = f"{self.corpo.name}_{nome}"
        self.col.objects.link(ob)
        for m in list(ob.modifiers):
            if m.type == "MASK":
                ob.modifiers.remove(m)
        bm = bmesh.new(); bm.from_mesh(ob.data); bm.verts.ensure_lookup_table(); bm.faces.ensure_lookup_table()
        apagar = []
        for f in bm.faces:
            vids = [v.index for v in f.verts]
            eh_aux = all(i in self.aux for i in vids)
            if (fonte == "corpo" and eh_aux) or (fonte != "corpo" and not all(i in fonte for i in vids)):
                apagar.append(f); continue
            if not cond(f, vids):
                apagar.append(f)
        bmesh.ops.delete(bm, geom=apagar, context="FACES")
        sobra = [v for v in bm.verts if not v.link_faces]
        bmesh.ops.delete(bm, geom=sobra, context="VERTS")
        if not bm.faces:
            bm.free(); bpy.data.objects.remove(ob); print("aviso: peça vazia", nome); return None
        bm.normal_update()
        # borda lisa: a seleção por face deixa a barra serrilhada; alisa só os vértices da borda, ao longo da própria borda
        borda = [v for v in bm.verts if any(e.is_boundary for e in v.link_edges)]
        for _ in range(8):
            novo = {}
            for v in borda:
                viz = [e.other_vert(v) for e in v.link_edges if e.is_boundary]
                if len(viz) == 2:
                    novo[v] = v.co * 0.5 + (viz[0].co + viz[1].co) * 0.25
            for v, c in novo.items():
                v.co = c
        bm.normal_update()
        for v in bm.verts:
            v.co += v.normal * afastar
        if alisar:
            # tecido, não pele: alisa o interior (some o desenho dos músculos) e devolve parte da folga perdida no alisamento.
            # Pedido do usuário (21/12): "as roupas estão parecendo tinta no corpo"
            interior = [v for v in bm.verts if not any(e.is_boundary for e in v.link_edges)]
            for _ in range(alisar):
                bmesh.ops.smooth_vert(bm, verts=interior, factor=0.6, use_axis_x=True, use_axis_y=True, use_axis_z=True)
            bm.normal_update()
            for v in bm.verts:
                v.co += v.normal * afastar * 0.6
        if boca:
            # boca da perna mais larga: a barra de baixo se afasta do eixo da perna (bermuda larga do original)
            borda = [v for v in bm.verts if any(e.is_boundary for e in v.link_edges)]
            zmed = sum(v.co.z for v in bm.verts) / len(bm.verts)
            for lado in (1, -1):
                barra = [v for v in borda if v.co.z < zmed and v.co.x * lado > 0]
                if not barra: continue
                cx = sum(v.co.x for v in barra) / len(barra); cy = sum(v.co.y for v in barra) / len(barra)
                for v in barra:
                    d = Vector((v.co.x - cx, v.co.y - cy, 0))
                    if d.length > 1e-6: v.co += d.normalized() * boca
        tubo = []
        if debrum:
            # friso (debrum) contínuo ao longo de cada borda: um tubo fino que segue a barra, a gola e a cava.
            # Tentativas anteriores (21/12): anéis de faces -> blocos; pintura por distância -> zigue-zague.
            deform = bm.verts.layers.deform.verify()
            visit = set()
            for e0 in [e for e in bm.edges if e.is_boundary]:
                if e0 in visit: continue
                laco = [e0.verts[0]]; atual = e0.verts[1]; visit.add(e0)
                while atual is not laco[0]:
                    laco.append(atual)
                    prox = [e for e in atual.link_edges if e.is_boundary and e not in visit]
                    if not prox: break
                    visit.add(prox[0]); atual = prox[0].other_vert(atual)
                if len(laco) < 4: continue
                n = len(laco); lados = 6; r = largura_debrum / 2
                aneis = []
                for k, v in enumerate(laco):
                    tang = (laco[(k + 1) % n].co - laco[k - 1].co).normalized()
                    a_ = v.normal.normalized() if v.normal.length > 0 else tang.orthogonal()
                    a_ = (a_ - tang * a_.dot(tang)).normalized(); b_ = tang.cross(a_)
                    anel = []
                    for jj in range(lados):
                        ang = 2 * math.pi * jj / lados
                        nv = bm.verts.new(v.co + (a_ * math.cos(ang) + b_ * math.sin(ang)) * r)
                        for g, w in v[deform].items(): nv[deform][g] = w
                        anel.append(nv)
                    aneis.append(anel)
                for k in range(n):
                    A_, B_ = aneis[k], aneis[(k + 1) % n]
                    for jj in range(lados):
                        f = bm.faces.new((A_[jj], A_[(jj + 1) % lados], B_[(jj + 1) % lados], B_[jj]))
                        tubo.append(f)
            bm.faces.ensure_lookup_table()
            tubo = {f.index for f in tubo}
        bm.to_mesh(ob.data); bm.free()
        ob.data.materials.clear(); ob.data.materials.append(self.material(f"{self.corpo.name}_{nome}", cor))
        if debrum:
            ob.data.materials.append(self.material(f"{self.corpo.name}_{nome}_debrum", debrum))
        for p in ob.data.polygons:
            p.use_smooth = suave; p.material_index = 1 if p.index in tubo else 0
        if espessura:
            s = ob.modifiers.new("espessura", "SOLIDIFY"); s.thickness = espessura; s.offset = 1
        return ob

    def media_z(self, vids):
        return sum(self.corpo.data.vertices[i].co.z for i in vids) / len(vids)

    def ossos(self, vids):
        return {self.dom.get(i) for i in vids}

    # ------------------------------------------------------------------ peças
    def blusa(self, cor, manga=False, gola=0.035, barra=None):
        """Regata (manga=False) ou blusa/jaqueta de manga longa (manga=True)."""
        z_pesc = self.j["pescoco"].z - gola
        z_barra = barra if barra is not None else self.j["pelve"].z + 0.02
        permitidos = TRONCO | (BRACO if manga else set())
        meia = _grupo(self.corpo, "helper-tights")   # casca do corpo inteiro, já afastada da pele (achado de 21/12)
        def cond(f, vids):
            if not self.ossos(vids) <= permitidos:
                return False
            z = self.media_z(vids)
            return z_barra < z < z_pesc
        return self.peca("blusa", cor, cond, afastar=self.folga, espessura=0.005, fonte=meia, alisar=self.alisar,
                         debrum=self.fig.get("debrum_blusa"))

    def faixa(self, nome, cor, z_baixo, z_cima, permitidos=TRONCO, afastar=0.012):
        def cond(f, vids):
            return self.ossos(vids) <= permitidos and z_baixo < self.media_z(vids) < z_cima
        return self.peca(nome, cor, cond, afastar=afastar, espessura=0.006)

    def short(self, cor, comprimento=0.45):
        """Short a partir da meia-calça auxiliar do MPFB; comprimento = fração entre quadril (0) e joelho (1)."""
        meia = _grupo(self.corpo, "helper-tights")
        zq, zj = self.j["quadril"].z, self.j["joelho"].z
        z_corte = zq - comprimento * (zq - zj)
        z_cos = self.j["pelve"].z + 0.07
        cond = lambda f, vids: self.ossos(vids) <= PERNA and z_corte < self.media_z(vids) < z_cos
        return self.peca("short", cor, cond, afastar=self.folga, espessura=0.005, fonte=meia, alisar=self.alisar,
                         debrum=self.fig.get("debrum_short"), boca=self.fig.get("boca", 0.025))

    def calca(self, cor):
        meia = _grupo(self.corpo, "helper-tights")
        z_barra = self.j["tornozelo"].z + 0.03
        z_cos = self.j["pelve"].z + 0.07
        cond = lambda f, vids: self.ossos(vids) <= PERNA | PE and z_barra < self.media_z(vids) < z_cos
        return self.peca("calca", cor, cond, afastar=self.folga, espessura=0.005, fonte=meia, alisar=self.alisar,
                         boca=self.fig.get("boca", 0.015))

    def tenis(self, cor, cano=0.05):
        z_cano = self.j["tornozelo"].z + cano
        def cond(f, vids):
            os_ = self.ossos(vids)
            return os_ <= PE | {"calf_l", "calf_r"} and self.media_z(vids) < z_cano
        ob = self.peca("tenis", cor, cond, afastar=0.010, espessura=0)
        if ob:   # casca fechada em volta de cada pé: sem dedos, forma de calçado
            bm = bmesh.new(); bm.from_mesh(ob.data)
            for lado in (1, -1):
                vs = [v for v in bm.verts if v.co.x * lado > 0]
                if len(vs) > 4:
                    bmesh.ops.convex_hull(bm, input=vs, use_existing_faces=False)
            # as faces originais ficam dentro do casco (não aparecem)
            bm.to_mesh(ob.data); bm.free()
            for p in ob.data.polygons: p.use_smooth = True
            sub = ob.modifiers.new("arredondar", "SUBSURF"); sub.levels = sub.render_levels = 2
        return ob

    def cabelo(self, cor, estilo="curto", volume=0.012):
        """Casca de cabelo do MPFB recortada. estilo: curto, topete_reto (flat-top), coque (casca rente + coque alto)."""
        couro = _grupo(self.corpo, "scalp")      # couro cabeludo do corpo: touca rente, sem "franja de cuia"
        ob = self.peca("cabelo", cor, lambda f, vids: True, afastar=volume, espessura=0.006, fonte=couro)
        if ob and estilo == "topete_reto_antigo":
            # achata o alto da cabeça num plano: o "flat-top"
            z_plano = self.topo + 0.025
            for v in ob.data.vertices:
                if v.co.z > z_plano - 0.05:
                    v.co.z = max(v.co.z, z_plano)
        if ob and estilo == "coque_antigo":
            c = self.centro_cabeca
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.065, location=(c.x, c.y + 0.03, self.topo + 0.05), segments=24, ring_count=12)
            coque = bpy.context.object; coque.name = f"{self.corpo.name}_coque"
            for col in list(coque.users_collection): col.objects.unlink(coque)
            self.col.objects.link(coque); coque.data.materials.append(ob.data.materials[0])
            for p in coque.data.polygons: p.use_smooth = True
            self.prender_na_cabeca(coque)
        return ob

    def barba(self, cor):
        zb, zo = self.j["boca"].z, self.j["olho_l"].z
        cy = self.centro_cabeca.y
        def cond(f, vids):
            if self.ossos(vids) - {"head", "neck_01"}:
                return False
            c = f.calc_center_median()
            return c.y < cy + 0.02 and c.z < zo - 0.045 and c.z > zb - 0.085 and not (abs(c.x) < 0.022 and abs(c.z - zb) < 0.012)
        return self.peca("barba", cor, cond, afastar=0.006, espessura=0.006)

    def sobrancelhas(self, cor):
        ze = self.j["olho_l"].z; xs = (self.j["olho_l"].x, self.j["olho_r"].x)
        def cond(f, vids):
            if self.ossos(vids) != {"head"}:
                return False
            c = f.calc_center_median()
            return ze + 0.014 < c.z < ze + 0.026 and min(abs(c.x - x) for x in xs) < 0.024 and c.y < self.centro_cabeca.y
        return self.peca("sobrancelhas", cor, cond, afastar=0.002, espessura=0.003)

    def olhos(self, cor_iris="#3a2618"):
        """Olhos de desenho (pedido de 21/12: rostos). O olho realista do MPFB ficava pequeno e coberto pela pálpebra.
        Cada olho: branco (elipsoide achatado saindo da órbita), íris, pupila, brilho e a linha grossa da pálpebra de cima."""
        import mathutils
        obs = []
        vs = self.corpo.data.vertices
        for lado, junta in (("l", "olho_l"), ("r", "olho_r")):
            c = self.j[junta]
            if c is None: continue
            frente = min((v.co.y for v in vs if abs(v.co.x - c.x) < 0.012 and abs(v.co.z - c.z) < 0.010
                          and v.index not in self.aux), default=c.y - 0.012)
            centro = Vector((c.x, frente + 0.0035, c.z + 0.001))
            bm = bmesh.new()
            def elipse(raio, escala, pos, mat_idx):
                m = mathutils.Matrix.Translation(pos) @ mathutils.Matrix.Diagonal((*escala, 1.0))
                r = bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=raio, matrix=m)
                for f in {f for v in r["verts"] for f in v.link_faces}: f.material_index = mat_idx
            elipse(1.0, (0.0155, 0.0060, 0.0115), centro, 0)                                     # branco
            elipse(1.0, (0.0075, 0.0020, 0.0080), centro + Vector((0, -0.0048, -0.0005)), 1)    # íris
            elipse(1.0, (0.0035, 0.0012, 0.0038), centro + Vector((0, -0.0062, -0.0005)), 2)    # pupila
            elipse(1.0, (0.0016, 0.0008, 0.0016), centro + Vector((0.002, -0.0072, 0.003)), 0)  # brilho
            # pálpebra de cima: arco grosso escuro por cima do branco
            pts = []
            for k in range(9):
                t = math.pi * (0.08 + 0.84 * k / 8)
                pts.append(centro + Vector((math.cos(t) * 0.0165, -0.0045 - 0.002 * math.sin(t), math.sin(t) * 0.0095)))
            for a_, b_ in zip(pts, pts[1:]):
                _cone_curvo(bm, a_, b_ - a_, b_ - a_, (b_ - a_).length, 0.0019, lados=6, aneis=1, afinar=0.0)
            for f in bm.faces:
                if f.material_index == 0 and all((v.co - centro).length > 0.012 for v in f.verts) and False: pass
            n_antes = len(bm.faces)
            malha = bpy.data.meshes.new(f"{self.corpo.name}_olho_{lado}"); bm.to_mesh(malha); bm.free()
            ob = bpy.data.objects.new(f"{self.corpo.name}_olho_{lado}", malha); self.col.objects.link(ob)
            for nome_m, cor in (("branco", "#f6f3ec"), ("iris", cor_iris), ("pupila", "#120c0a"), ("palpebra", "#2a1512")):
                malha.materials.append(self.material(f"{self.corpo.name}_olho_{nome_m}", cor))
            # faces do arco da pálpebra (criadas por _cone_curvo, índice 0 por padrão) ficam com o material 3
            for poly in malha.polygons:
                poly.use_smooth = True
                if poly.material_index == 0 and (Vector(poly.center) - centro).length > 0.0105 and poly.center[2] > centro.z:
                    poly.material_index = 3
            self.prender_na_cabeca(ob)
            obs.append(ob)
        return obs

    def rosto(self, fig):
        """Linha da pálpebra (cílios auxiliares do MPFB), lábios e linha da boca."""
        obs = []
        labios = _grupo(self.corpo, "lips")
        if labios:
            zb = self.j["boca"].z
            ob = self.peca("labios", fig.get("cor_labios", self.cor_labios), lambda f, v: True, afastar=0.0012, espessura=0,
                           fonte=labios)
            if ob:
                ob.data.materials.append(self.material(f"{self.corpo.name}_linha_boca", "#2a1512"))
                for p in ob.data.polygons:
                    if abs(p.center.z - zb) < 0.0035:
                        p.material_index = 1
                obs.append(ob)
        return obs

    def prender_na_cabeca(self, ob):
        ob.parent = self.rig; ob.parent_type = "BONE"; ob.parent_bone = "head"
        cab = self.rig.data.bones["head"]
        ob.matrix_parent_inverse = (self.rig.matrix_world @ cab.matrix_local @ __import__("mathutils").Matrix.Translation((0, cab.length, 0))).inverted()



def _cone_curvo(bm, base, direcao, curva, comprimento, raio, lados=5, aneis=4, afinar=1.0):
    """Mecha: tubo afinado (raio -> 0) que sai de 'base' na 'direcao' e entorta para 'curva'."""
    direcao = direcao.normalized(); curva = curva.normalized()
    eixo_a = direcao.orthogonal().normalized(); eixo_b = direcao.cross(eixo_a).normalized()
    anel_ant = None; p = base.copy(); d = direcao.copy()
    passo = comprimento / aneis
    for k in range(aneis + 1):
        t = k / aneis
        r = raio * (1 - afinar * t) ** 0.8
        if k == aneis and afinar < 0.5:      # ponta cortada reta (cabelo aparado)
            anel = [bm.verts.new(p + (d.orthogonal().normalized() * math.cos(2 * math.pi * j / lados)
                                      + d.cross(d.orthogonal().normalized()) * math.sin(2 * math.pi * j / lados)) * r)
                    for j in range(lados)]
            for j in range(lados):
                bm.faces.new((anel_ant[j], anel_ant[(j + 1) % lados], anel[(j + 1) % lados], anel[j]))
            bm.faces.new(anel)
            break
        if k == aneis:
            ponta = bm.verts.new(p)
            for j in range(lados):
                bm.faces.new((anel_ant[j], anel_ant[(j + 1) % lados], ponta))
            break
        a = d.orthogonal().normalized(); b = d.cross(a).normalized()
        anel = [bm.verts.new(p + (a * math.cos(2 * math.pi * j / lados) + b * math.sin(2 * math.pi * j / lados)) * r)
                for j in range(lados)]
        if anel_ant:
            for j in range(lados):
                bm.faces.new((anel_ant[j], anel_ant[(j + 1) % lados], anel[(j + 1) % lados], anel[j]))
        anel_ant = anel
        d = (d + curva * (1.6 / aneis)).normalized()
        p = p + d * passo


def _amostrar(pontos, espaco):
    """Amostra pontos com distância mínima 'espaco' (disco de Poisson simples, determinístico)."""
    escolhidos = []
    for p, n in pontos:
        if all((p - q).length >= espaco for q, _ in escolhidos):
            escolhidos.append((p, n))
    return escolhidos


def mechas(alf, nome, cor, estilo, couro, espaco=0.016, comprimento=0.07, raio=0.02):
    """Cabelo em mechas sobre o couro cabeludo (pedido do usuário: 'cabelos simples que parecem um bloco único')."""
    me = alf.corpo.data
    pts = []
    for v in me.vertices:
        if v.index in couro:
            pts.append((v.co.copy(), v.normal.copy()))
    pts.sort(key=lambda pn: (-pn[0].z, pn[0].x, pn[0].y))
    pts = _amostrar(pts, espaco)
    c = alf.centro_cabeca; topo = alf.topo
    bm = bmesh.new()
    for p, n in pts:
        # 1ª tentativa (21/12): mechas finas e afinadas viraram ESPETOS. Agora: mais grossas, deitadas, pouco afinadas,
        # densas o bastante para formar volume com linhas de mecha por dentro.
        if estilo == "curto":           # penteado para trás, deitado sobre a cabeça
            _cone_curvo(bm, p - n * 0.006, n * 0.8 + Vector((0, 0.9, 0.5)), Vector((0, 1, -0.5)), comprimento * 1.2,
                        raio * 1.15, afinar=0.7)
        elif estilo == "topete_reto":   # em pé, aparado num plano: topo reto; laterais curtas
            alvo = topo + 0.04
            if n.z > 0.35:
                _cone_curvo(bm, p - n * 0.006, Vector((0, 0, 1)) + n * 0.15, Vector((0, 0, 1)), max(0.015, alvo - p.z),
                            raio, aneis=2, afinar=0.1)
            else:
                _cone_curvo(bm, p - n * 0.004, n + Vector((0, 0, 0.4)), Vector((0, 0, 1)), 0.012, raio, aneis=2, afinar=0.3)
        elif estilo == "coque":         # rente ao crânio, penteado na direção do coque
            alvo = Vector((c.x, c.y + 0.03, topo + 0.04))
            t = (alvo - p); t = t - n * t.dot(n)
            _cone_curvo(bm, p - n * 0.004, t + n * 0.1, t, comprimento, raio, afinar=0.7)
        elif estilo == "barba":          # para baixo e um pouco para a frente
            _cone_curvo(bm, p - n * 0.003, n * 0.6 + Vector((0, -0.2, -1)), Vector((0, 0, -1)), comprimento, raio)
    if estilo == "coque":               # coque: mechas enroladas em volta de um centro
        cc = Vector((c.x, c.y + 0.03, topo + 0.05))
        for k in range(18):
            ang = 2 * math.pi * k / 18
            base = cc + Vector((math.cos(ang), math.sin(ang), 0.012 * (k % 3))) * 0.04
            _cone_curvo(bm, base, Vector((-math.sin(ang), math.cos(ang), 0.15)), Vector((-math.cos(ang), -math.sin(ang), 0.4)),
                        0.08, 0.026, afinar=0.6)
        bmesh.ops.create_icosphere(bm, subdivisions=2, radius=0.042, matrix=__import__("mathutils").Matrix.Translation(cc))
    malha = bpy.data.meshes.new(f"{alf.corpo.name}_{nome}"); bm.to_mesh(malha); bm.free()
    ob = bpy.data.objects.new(f"{alf.corpo.name}_{nome}", malha); alf.col.objects.link(ob)
    malha.materials.append(alf.material(f"{alf.corpo.name}_{nome}", cor))
    for poly in malha.polygons: poly.use_smooth = True
    alf.prender_na_cabeca(ob)
    print(f"  {nome}: {len(pts)} mechas")
    return ob

def mechas_de_objeto(alf, base, nome, cor):
    """Mechas de barba a partir da casca da barba (pontos e normais da própria peça)."""
    pts = _amostrar(sorted(((v.co.copy(), v.normal.copy()) for v in base.data.vertices), key=lambda pn: pn[0].z), 0.016)
    bm = bmesh.new()
    for p, n in pts:
        _cone_curvo(bm, p - n * 0.003, n * 0.5 + Vector((0, -0.25, -1)), Vector((0, 0, -1)), 0.035, 0.013, aneis=3)
    # trança (design do BRUTO): contas encadeadas abaixo do queixo
    q = min((v.co for v in base.data.vertices), key=lambda c: c.z)
    for k in range(5):
        _cone_curvo(bm, q + Vector((0, -0.01, -0.022 * k)), Vector((0.3 if k % 2 else -0.3, 0, -1)), Vector((0, 0, -1)), 0.03, 0.012, aneis=2)
    malha = bpy.data.meshes.new(f"{alf.corpo.name}_{nome}"); bm.to_mesh(malha); bm.free()
    ob = bpy.data.objects.new(f"{alf.corpo.name}_{nome}", malha); alf.col.objects.link(ob)
    malha.materials.append(alf.material(f"{alf.corpo.name}_{nome}", cor))
    for poly in malha.polygons: poly.use_smooth = True
    alf.prender_na_cabeca(ob)
    return ob


DETALHE = ("olho", "cilios", "labios", "sobrancelhas", "mechas", "barba")


def marcar_detalhes(pecas, material_linha=None, espessura=0.0022):
    """Detalhes pequenos (olhos, cílios, lábios, sobrancelhas, mechas): não geram a linha GROSSA da silhueta (só tapam o que
    está atrás) e ganham contorno FINO próprio, por casco invertido. Achados de 21/12: com a linha grossa, olhos e mechas
    viravam borrões; a máscara de material do Line Art (4.5) apaga também a silhueta, por isso não foi usada."""
    for ob in pecas:
        if not any(k in ob.name for k in DETALHE):
            continue
        ob.lineart.usage = "OCCLUSION_ONLY"
        if material_linha is not None and "olho" not in ob.name and "cilios" not in ob.name:
            ob.data.materials.append(material_linha)
            m = ob.modifiers.new("linha_fina", "SOLIDIFY"); m.thickness = -espessura; m.use_flip_normals = True
            m.material_offset = len(ob.data.materials) - 1; m.use_rim = False


def vestir(corpo, rig, colecao, material, srgb, pele, fig, material_linha=None):
    """Aplica o figurino 'fig' (dicionário do elenco). material(nome, cor_hex) -> material de desenho."""
    a = Alfaiate(corpo, rig, colecao, material, fig)
    if "cor_labios" not in fig:   # lábio = pele um pouco mais escura e avermelhada (discreto; a linha da boca marca)
        h = pele.lstrip("#"); r, g, b_ = (int(h[i:i + 2], 16) for i in (0, 2, 4))
        a.cor_labios = "#%02x%02x%02x" % (int(r * 0.86), int(g * 0.70), int(b_ * 0.70))
    corpo.data.materials.clear(); corpo.data.materials.append(material(corpo.name + "_pele", pele))
    for p in corpo.data.polygons:
        p.material_index = 0
    pecas = []
    if fig.get("calca"):
        pecas.append(a.calca(fig["calca"]))
    if fig.get("short"):
        pecas.append(a.short(fig["short"], fig.get("short_comp", 0.45)))
    pecas.append(a.blusa(fig["blusa"], manga=fig.get("manga", False), barra=fig.get("barra")))
    if fig.get("gola"):
        zp = a.j["pescoco"].z
        pecas.append(a.faixa("gola", fig["gola"], zp - 0.07, zp - 0.025, TRONCO, afastar=0.020))
    if fig.get("faixa"):
        z0 = a.j["coluna2"].z
        pecas.append(a.faixa("faixa", fig["faixa"], z0 - 0.03, z0 + 0.03, TRONCO, afastar=0.022))
    if fig.get("cinto"):
        zc = a.j["pelve"].z + 0.06
        pecas.append(a.faixa("cinto", fig["cinto"], zc - 0.045, zc + 0.045, TRONCO, afastar=0.020))
    pecas.append(a.tenis(fig["tenis"]))
    if fig.get("cabelo"):
        pecas.append(a.cabelo(fig["cabelo"], "base", volume=0.004))      # base rente: não deixa ver o couro entre mechas
        pecas.append(mechas(a, "mechas", fig["cabelo"], fig.get("estilo", "curto"), _grupo(corpo, "scalp"),
                            **fig.get("mechas", {})))
    if fig.get("barba"):
        base = a.barba(fig["barba"])
        pecas.append(base)
        if base:
            couro_barba = {i for i, v in enumerate(base.data.vertices)}
            pecas.append(mechas_de_objeto(a, base, "barba_mechas", fig["barba"]))
    pecas += a.rosto(fig)
    pecas.append(a.sobrancelhas(fig.get("sobrancelha", fig.get("cabelo") or fig.get("barba") or "#2a211c")))
    pecas += a.olhos()
    pecas = [p for p in pecas if p]
    marcar_detalhes(pecas, material_linha)
    return pecas

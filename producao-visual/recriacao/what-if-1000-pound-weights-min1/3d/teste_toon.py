# Teste: o Blender renderiza aqui (sem GPU) com sombreamento de desenho + contorno + névoa + desfoque?
import bpy, math, sys, time
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
V5 = bpy.app.version >= (5, 0, 0)
# o EEVEE se chama BLENDER_EEVEE_NEXT no 4.5 e BLENDER_EEVEE no 5.x (testado no 5.3.1 em 21/12/2026)
sc.render.engine = "BLENDER_EEVEE" if V5 else "BLENDER_EEVEE_NEXT"
sc.render.resolution_x, sc.render.resolution_y = 960, 540
sc.render.filepath = sys.argv[-1]

def toon(nome, cor, sombra):
    m = bpy.data.materials.new(nome); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    d = nt.nodes.new("ShaderNodeBsdfDiffuse"); s2r = nt.nodes.new("ShaderNodeShaderToRGB")
    rampa = nt.nodes.new("ShaderNodeValToRGB"); rampa.color_ramp.interpolation = "CONSTANT"
    rampa.color_ramp.elements[0].color = (*sombra, 1); rampa.color_ramp.elements[1].position = 0.45
    rampa.color_ramp.elements[1].color = (*cor, 1)
    em = nt.nodes.new("ShaderNodeEmission"); out = nt.nodes.new("ShaderNodeOutputMaterial")
    # Difuso no Blender ≈ albedo × luz / π: sol 3 → ~0,76 no máximo; céu → ~0,3-0,4. Divide por 1,5 e corta em 0,45:
    # face voltada ao sol fica clara, lado oposto e sombra projetada ficam no tom de sombra (calibrado no teste)
    bw = nt.nodes.new("ShaderNodeRGBToBW"); div = nt.nodes.new("ShaderNodeMath"); div.operation = "DIVIDE"; div.inputs[1].default_value = 1.5
    nt.links.new(d.outputs[0], s2r.inputs[0]); nt.links.new(s2r.outputs[0], bw.inputs[0])
    nt.links.new(bw.outputs[0], div.inputs[0]); nt.links.new(div.outputs[0], rampa.inputs[0])
    nt.links.new(rampa.outputs[0], em.inputs[0]); nt.links.new(em.outputs[0], out.inputs[0])
    return m

bpy.ops.mesh.primitive_plane_add(size=60); chao = bpy.context.object
chao.data.materials.append(toon("grama", (0.25, 0.5, 0.15), (0.12, 0.25, 0.12)))
bpy.ops.mesh.primitive_cube_add(location=(0, 18, 4)); pr = bpy.context.object; pr.scale = (10, 2, 4)
pr.data.materials.append(toon("tijolo", (0.55, 0.22, 0.18), (0.3, 0.12, 0.14)))
bpy.ops.mesh.primitive_cylinder_add(radius=0.35, depth=1.6, location=(0, 0, 0.8), vertices=64); corpo = bpy.context.object
bpy.ops.object.shade_smooth()
corpo.data.materials.append(toon("camisa", (0.1, 0.45, 0.45), (0.05, 0.22, 0.28)))
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.3, location=(0, 0, 1.9), segments=64, ring_count=32); cab = bpy.context.object
bpy.ops.object.shade_smooth()
cab.data.materials.append(toon("pele", (0.8, 0.6, 0.45), (0.45, 0.3, 0.32)))
import mathutils
bpy.ops.object.light_add(type="SUN"); sol = bpy.context.object; sol.data.energy = 3
# luz vindo da frente-esquerda e de cima (viaja para +Y, para a direita e para baixo)
sol.rotation_euler = mathutils.Vector((0.6, 0.6, -0.55)).to_track_quat("-Z", "Y").to_euler()
bpy.ops.object.camera_add(location=(0, -6, 1.6), rotation=(math.radians(88), 0, 0)); cam = bpy.context.object
sc.camera = cam; cam.data.lens = 35
cam.data.dof.use_dof = True; cam.data.dof.focus_object = corpo; cam.data.dof.aperture_fstop = 1.4
# céu e névoa
w = bpy.data.worlds.new("mundo"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.55, 0.65, 0.8, 1)
# névoa pela distância (passo "mist" + composição); volume no mundo escurece tudo até o infinito (testado)
vl = sc.view_layers[0]; vl.use_pass_mist = True
w.mist_settings.start = 4; w.mist_settings.depth = 40; w.mist_settings.falloff = "LINEAR"
# 5.x: scene.node_tree saiu; a composição é um grupo de nós, com nós de Shader (Mix/Math) e saída de grupo
if V5:
    ct = bpy.data.node_groups.new("composicao", "CompositorNodeTree"); sc.compositing_node_group = ct
    ct.interface.new_socket(name="Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    N_MIX, N_MATH, N_SAIDA = "ShaderNodeMixRGB", "ShaderNodeMath", "NodeGroupOutput"
else:
    sc.use_nodes = True; ct = sc.node_tree; ct.nodes.clear()
    N_MIX, N_MATH, N_SAIDA = "CompositorNodeMixRGB", "CompositorNodeMath", "CompositorNodeComposite"
rl = ct.nodes.new("CompositorNodeRLayers"); mix = ct.nodes.new(N_MIX); comp = ct.nodes.new(N_SAIDA)
mix.inputs[2].default_value = (0.85, 0.82, 0.78, 1)   # cor da névoa
mul = ct.nodes.new(N_MATH); mul.operation = "MULTIPLY"; mul.inputs[1].default_value = 0.6
ct.links.new(rl.outputs["Mist"], mul.inputs[0]); ct.links.new(mul.outputs[0], mix.inputs[0])
ct.links.new(rl.outputs["Image"], mix.inputs[1]); ct.links.new(mix.outputs[0], comp.inputs[0])
# contorno: Line Art (Grease Pencil) na cena toda
try:
    bpy.ops.object.grease_pencil_add(type="LINEART_SCENE")
    gp = bpy.context.object
    # ATENÇÃO: no Blender 4.5 a espessura da linha (radius) é em METROS. Com 3, a linha cobre a tela inteira
    # de preto (achado no teste de 21/12/2026). 0,012 m ≈ 3-4 px a 1080p para um personagem a ~6 m.
    for mod in gp.modifiers:
        if mod.type == "LINEART": mod.radius = 0.012
    for mat in gp.data.materials:
        if mat and mat.grease_pencil: mat.grease_pencil.color = (0.25, 0.235, 0.26, 1)  # ~#413c42, medido no original
    print("LINEART ok")
except Exception as e:
    print("LINEART falhou:", e)
t0 = time.time()
bpy.ops.render.render(write_still=True)
print(f"TEMPO do render: {time.time() - t0:.2f} s")
try:
    import gpu
    print("GPU:", gpu.platform.backend_type_get(), "|", gpu.platform.vendor_get(), "|", gpu.platform.renderer_get())
except Exception as e:
    print("GPU: não consegui ler:", e)
print("RENDER ok", sc.render.filepath)

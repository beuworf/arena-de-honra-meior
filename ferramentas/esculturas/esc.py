# Oficina dos chefes: esculpe por formas, pinta a textura (luz, sombra, desgaste) no Cycles e exporta para o jogo.
# Eixos do autor: x = esquerda do boneco, y = cima, z = frente. No Blender: (x, -z, y). No arquivo do jogo: (-x, y, -z).
import bpy, bmesh, math, random, json, base64, os, sys, time, numpy as np
from mathutils import Vector as V, Matrix, Quaternion as Q, noise
AQUI = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.join(AQUI, '..', '..') if os.path.exists(os.path.join(AQUI, '..', '..', 'index.html')) else os.path.join(AQUI, '..', '..', 'Arena-de-honra-'); PI = math.pi
sys.path.insert(0, os.path.join(AQUI, '..', 'combate'))
b_ = lambda p: V((p[0], -p[2], p[1])); a_ = lambda p: V((p[0], p[2], -p[1]))
def lin(c): c /= 255; return c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4
def rgb(h, k=1): return tuple(min(1, lin((h >> s) & 255)*k) for s in (16, 8, 0))+(1,)
def limpa():
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = 6; s.cycles.use_denoising = False; s.render.threads_mode = 'FIXED'; s.render.threads = max(2, (os.cpu_count() or 4)-1)
    s.view_settings.view_transform = 'Standard'
# ---------- materiais pintados: cor clara, cor escura (sombra), brilho da quina, textura
MT = {}; CEL = [0]   # CEL[0] = corte da sombra marcada (0 = sombra macia, como nos outros chefes)
def mat(nome, c, esc=None, quina=None, q=.6, rug=.5, esca=9, tipo='ruido', brilho=0, met=0, var=.25, img=None, tom=None, mancha=None, glow=None, pinta=0, proj=None, bord=None, emb=None, trama=0, grad=0, barro=None):
    """c = cor; esc = cor na sombra; quina = cor do desgaste nas pontas; rug = força do relevo; brilho>0 = parte que brilha no jogo; mancha = (cor, quanto, escala);
    tipo 'mecha' (pelo) e 'cristal' usam o atributo 'mec' = (0 raiz..1 ponta, sorteio, 1 no meio): esc na raiz, c no meio, quina na ponta; pinta=1 mistura a cor pintada nos pontos (atributo 'pin', ver pinta());
    bord = (desenho, cor, brilho) bordado que se repete (atributo 'brd' = metros/largura da faixa, 0..1 na faixa, quanto); emb = igual, para o emblema (atributo 'emb'); trama = fios do tecido; grad = escurece para baixo; barro = (cor, até que altura)"""
    if nome in MT: return MT[nome]
    m = bpy.data.materials.new(nome); m.use_nodes = True; n = m.node_tree; n.nodes.clear(); N, L = n.nodes.new, n.links.new; MT[nome] = m
    def mm(op, a, b, cl=False):
        x = N('ShaderNodeMath'); x.operation = op; x.use_clamp = cl
        for i, v in enumerate((a, b)):
            if v is None: continue
            if isinstance(v, (int, float)): x.inputs[i].default_value = v
            else: L(v, x.inputs[i])
        return x.outputs[0]
    def mix(f, a, b, bl='MIX'):
        x = N('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = bl; x.clamp_result = True
        for s, v in (('Factor', f), ('A', a), ('B', b)):
            i = next(k for k in x.inputs if k.name == s and k.enabled)
            if isinstance(v, (int, float, tuple)): i.default_value = v
            else: L(v, i)
        return next(o for o in x.outputs if o.enabled)
    co = N('ShaderNodeTexCoord').outputs['Object']; ge = N('ShaderNodeNewGeometry')
    def ns(e, d=5, r=.55): x = N('ShaderNodeTexNoise'); x.inputs['Scale'].default_value = e; x.inputs['Detail'].default_value = d; x.inputs['Roughness'].default_value = r; L(co, x.inputs['Vector']); return x.outputs['Fac'] if 'Fac' in x.outputs else x.outputs[0]
    def alonga(sx, sy, sz): mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (sx, sy, sz); L(co, mp.inputs['Vector']); return mp.outputs[0]
    if tipo == 'pelo': x = N('ShaderNodeTexNoise'); x.inputs['Scale'].default_value = esca; x.inputs['Detail'].default_value = 6; x.inputs['Roughness'].default_value = .7; L(alonga(5, 1.6, 1.0), x.inputs['Vector']); h = x.outputs[0]
    elif tipo == 'martelado': x = N('ShaderNodeTexVoronoi'); x.inputs['Scale'].default_value = esca*3; L(co, x.inputs['Vector']); h = mm('ADD', mm('MULTIPLY', x.outputs['Distance'], .5), mm('MULTIPLY', ns(esca*2), .6))
    elif tipo in ('pano', 'dobra'): x = N('ShaderNodeTexNoise'); x.inputs['Scale'].default_value = esca; x.inputs['Detail'].default_value = 5; L(alonga(4, 4, .55), x.inputs['Vector']); h = x.outputs[0]
    elif tipo == 'placa': h = mm('ADD', mm('MULTIPLY', ns(esca*3, 3), .35), mm('MULTIPLY', ns(2.2, 2), .3))
    elif tipo == 'escama': x = N('ShaderNodeTexVoronoi'); x.inputs['Scale'].default_value = esca*3; L(alonga(1, 1, .7), x.inputs['Vector']); h = x.outputs['Distance']
    elif tipo == 'couro':   # grão miúdo do couro com vincos compridos
        x = N('ShaderNodeTexVoronoi'); x.inputs['Scale'].default_value = esca*11; L(co, x.inputs['Vector']); y = N('ShaderNodeTexNoise'); y.inputs['Scale'].default_value = esca*1.6; y.inputs['Detail'].default_value = 7; y.inputs['Roughness'].default_value = .72; L(alonga(1, 1, 2.6), y.inputs['Vector']); h = mm('ADD', mm('MULTIPLY', x.outputs['Distance'], .35), y.outputs[0])
    else: h = ns(esca)
    bp = N('ShaderNodeBump'); bp.inputs['Strength'].default_value = rug; bp.inputs['Distance'].default_value = .02; L(h, bp.inputs['Height']); nr = bp.outputs[0]
    def dot(v, k): x = N('ShaderNodeVectorMath'); x.operation = 'DOT_PRODUCT'; L(v, x.inputs[0]); x.inputs[1].default_value = k; return x.outputs['Value']
    luz = mm('ADD', mm('MULTIPLY', dot(nr, tuple(V((-.35, -.55, .76)).normalized())), .40), .60, True)
    ao = N('ShaderNodeAmbientOcclusion'); ao.samples = 6; ao.inputs['Distance'].default_value = .16; L(nr, ao.inputs['Normal']); aof = mm('POWER', ao.outputs['AO'], 1.25)
    bv = N('ShaderNodeBevel'); bv.samples = 6; bv.inputs['Radius'].default_value = .011; x = N('ShaderNodeVectorMath'); x.operation = 'DOT_PRODUCT'; L(bv.outputs[0], x.inputs[0]); L(ge.outputs['Normal'], x.inputs[1]); ed = mm('MULTIPLY', mm('SUBTRACT', 1, x.outputs['Value']), 7*q, True)
    ed = mm('MULTIPLY', ed, mm('MULTIPLY', aof, mm('ADD', ns(14), .35)), True)
    if img:   # pintura de origem (UV 'orig'); com tom, só o claro/escuro dela é usado, na cor pedida
        t = N('ShaderNodeTexImage'); t.image = img; uvm = N('ShaderNodeUVMap'); uvm.uv_map = 'orig'; L(uvm.outputs[0], t.inputs[0]); base = t.outputs['Color']
        if tom: pb = N('ShaderNodeRGBToBW'); L(base, pb.inputs[0]); cb = N('ShaderNodeCombineColor'); k = mm('POWER', mm('DIVIDE', pb.outputs[0], img.get('media', .2)), img.get('forca', 1)); [L(k, cb.inputs[i]) for i in range(3)]; base = mix(1.0, cb.outputs[0], rgb(tom), 'MULTIPLY')
    else: base = rgb(c)
    if img and not isinstance(base, tuple): pass
    v1 = mm('MULTIPLY', mm('SUBTRACT', ns(2.6, 3), .5), var*4); bs = N('ShaderNodeHueSaturation'); L(mm('ADD', 1, v1), bs.inputs['Value'])
    if isinstance(base, tuple): bs.inputs['Color'].default_value = base
    else: L(base, bs.inputs['Color'])
    cor = bs.outputs[0]
    if mancha: cor = mix(mm('MULTIPLY', mm('MULTIPLY', mm('SUBTRACT', ns(mancha[2], 6, .65), .48), 9, True), mancha[1]), cor, rgb(mancha[0]))
    if trama:   # fios do tecido nos dois sentidos, com falhas
        def fio_(sx, sz): x = N('ShaderNodeTexNoise'); x.inputs['Scale'].default_value = 1; x.inputs['Detail'].default_value = 2; L(alonga(sx, sx, sz), x.inputs['Vector']); return x.outputs[0]
        fi = mm('ADD', mm('SUBTRACT', fio_(190, 14), .5), mm('SUBTRACT', fio_(12, 190), .5)); q_ = N('ShaderNodeHueSaturation'); L(cor, q_.inputs['Color']); L(mm('ADD', 1, mm('MULTIPLY', fi, trama*2.6)), q_.inputs['Value']); cor = q_.outputs[0]
    brl = []
    for at_, B_ in (('brd', bord), ('emb', emb)):   # bordado: linha clara com fiapo, e um contorno escuro em volta
        if not B_: continue
        at = N('ShaderNodeAttribute'); at.attribute_name = at_; sp = N('ShaderNodeSeparateXYZ'); L(at.outputs['Vector'], sp.inputs[0]); cb = N('ShaderNodeCombineXYZ'); L(mm('DIVIDE', sp.outputs[0], B_[0].size[0]/B_[0].size[1]) if at_ == 'brd' else sp.outputs[0], cb.inputs[0]); L(sp.outputs[1], cb.inputs[1]); tx = N('ShaderNodeTexImage'); tx.image = B_[0]; tx.extension = 'REPEAT'; L(cb.outputs[0], tx.inputs[0]); pb = N('ShaderNodeRGBToBW'); L(tx.outputs[0], pb.inputs[0])
        den = mm('MULTIPLY', mm('MULTIPLY', mm('GREATER_THAN', sp.outputs[1], .004), mm('LESS_THAN', sp.outputs[1], .996)), mm('GREATER_THAN', sp.outputs[2], .5)); mk = mm('MULTIPLY', pb.outputs[0], den)
        if at_ == 'emb': mk = mm('MULTIPLY', mk, mm('MULTIPLY', mm('GREATER_THAN', sp.outputs[0], .004), mm('LESS_THAN', sp.outputs[0], .996)))
        elif len(B_) < 4: cor = mix(mm('MULTIPLY', den, .42), cor, rgb(esc))   # fundo da faixa mais escuro
        fi = N('ShaderNodeTexNoise'); fi.inputs['Scale'].default_value = 1; L(alonga(150, 150, 60), fi.inputs['Vector']); cor = mix(mk, cor, mix(mm('MULTIPLY', mm('SUBTRACT', fi.outputs[0], .38), 2.2, True), mix(.45, rgb(B_[1]), rgb(esc)), rgb(B_[1])))
        if len(B_) > 2 and B_[2]: brl.append((mk, B_))
    if grad or barro:
        sp = N('ShaderNodeSeparateXYZ'); L(co, sp.inputs[0]); z_ = sp.outputs[2]
        if grad: q_ = N('ShaderNodeHueSaturation'); L(cor, q_.inputs['Color']); L(mm('ADD', 1-grad*.9, mm('MULTIPLY', mm('MULTIPLY', z_, .62, True), grad*1.5)), q_.inputs['Value']); cor = q_.outputs[0]
        if barro: cor = mix(mm('MULTIPLY', mm('MULTIPLY', mm('SUBTRACT', barro[1], mm('ADD', z_, mm('MULTIPLY', mm('SUBTRACT', ns(9, 5), .5), .34))), 1/barro[1]*1.6, True), .62), cor, rgb(barro[0]))
    som = rgb(esc) if esc is not None else mix(1.0, cor, (.16, .15, .22, 1), 'MULTIPLY')
    sh = mm('MULTIPLY', aof, luz, True)
    if CEL[0]: sh = mm('ADD', mm('MULTIPLY', mm('SUBTRACT', sh, CEL[0]-.05), 10, True), 0)   # sombra marcada, de desenho
    cor = mix(sh, som, cor)
    if met and tipo != 'placa': cor = mix(mm('MULTIPLY', mm('POWER', mm('MAXIMUM', dot(nr, tuple(V((-.3, -.75, .6)).normalized())), 0), 9), met, True), cor, rgb(quina if quina is not None else 0xffffff))
    if tipo == 'placa':   # metal de desenho: chão escuro embaixo, faixa clara cortada seca, risco fino ao lado dela, luz de volta na beirada de baixo e arranhões
        cl_ = rgb(quina); d1 = dot(nr, tuple(V((-.30, -.62, .72)).normalized())); fx = lambda x, a, b, d=30: mm('MULTIPLY', mm('MULTIPLY', mm('SUBTRACT', x, a), d, True), mm('MULTIPLY', mm('SUBTRACT', b, x), d, True))
        cor = mix(mm('MULTIPLY', mm('MULTIPLY', mm('SUBTRACT', .12, dot(nr, (0, 0, 1))), 2.6, True), .72), cor, som); lz = mm('MULTIPLY', sh, met); cor = mix(mm('MULTIPLY', mm('MULTIPLY', mm('SUBTRACT', d1, .60), 2.2, True), .16), cor, cl_)
        cor = mix(mm('MULTIPLY', fx(d1, .915, 2), lz), cor, cl_); cor = mix(mm('MULTIPLY', fx(d1, .80, .86), mm('MULTIPLY', lz, .55)), cor, cl_); cor = mix(mm('MULTIPLY', fx(dot(nr, tuple(V((.62, -.25, -.72)).normalized())), .80, 2, 14), .38), cor, cl_)
        ri = N('ShaderNodeTexNoise'); ri.inputs['Scale'].default_value = 16; ri.inputs['Detail'].default_value = 3; L(alonga(9, 9, .8), ri.inputs['Vector']); cor = mix(mm('MULTIPLY', mm('MULTIPLY', mm('SUBTRACT', ri.outputs[0], .66), 14, True), .45), cor, som)
    if tipo == 'dobra':   # pano com dobras de verdade: fundo da dobra escuro, crista clara
        pt = ge.outputs['Pointiness']; cor = mix(mm('MULTIPLY', mm('SUBTRACT', .492, pt), 9, True), cor, som); cor = mix(mm('MULTIPLY', mm('MULTIPLY', mm('SUBTRACT', pt, .512), 7, True), .55), cor, rgb(quina if quina is not None else 0xffffff))
    if quina is not None: cor = mix(ed, cor, rgb(quina))
    if pinta: at = N('ShaderNodeAttribute'); at.attribute_name = 'pin'; cor = mix(at.outputs['Alpha'], cor, mix(1.0, mix(.35, cor, (1, 1, 1, 1)), at.outputs['Color'], 'MULTIPLY') if pinta == 2 else at.outputs['Color'])
    gl = (0, 0, 0, 1)
    if proj:   # desenho projetado (atributo 'prj' = u, v, quanto; ver heroi.projeta); proj = (imagem, brilho do que é azul aceso)
        at = N('ShaderNodeAttribute'); at.attribute_name = 'prj'; sp = N('ShaderNodeSeparateXYZ'); L(at.outputs['Vector'], sp.inputs[0]); tx = N('ShaderNodeTexImage'); tx.image = proj[0]; tx.extension = 'EXTEND'; L(at.outputs['Vector'], tx.inputs[0]); oc = mm('ADD', .70, mm('MULTIPLY', aof, .30)); hs = N('ShaderNodeHueSaturation'); L(tx.outputs[0], hs.inputs['Color']); L(oc, hs.inputs['Value']); cor = mix(sp.outputs[2], cor, hs.outputs[0])
        if proj[1]: sc = N('ShaderNodeSeparateColor'); L(tx.outputs[0], sc.inputs[0]); az = mm('MULTIPLY', mm('SUBTRACT', mm('SUBTRACT', sc.outputs[2], sc.outputs[0]), .22), 3.5, True); gl = mix(mm('MULTIPLY', mm('MULTIPLY', az, sp.outputs[2]), proj[1]), (0, 0, 0, 1), tx.outputs[0])
    for mk, B_ in brl: gl = mix(mm('MULTIPLY', mk, B_[2]), (0, 0, 0, 1), rgb(B_[1]))
    if tipo in ('mecha', 'cristal'):
        at = N('ShaderNodeAttribute'); at.attribute_name = 'mec'; sp = N('ShaderNodeSeparateXYZ'); L(at.outputs['Vector'], sp.inputs[0]); t, sr, me_ = sp.outputs; rp = N('ShaderNodeValToRGB'); e = rp.color_ramp.elements; e[0].position = .04; e[0].color = rgb(esc); e[1].position = .97; e[1].color = rgb(quina); k = e.new(.42 if tipo == 'mecha' else .58); k.color = rgb(c)
        if tipo == 'mecha':   # fio: raiz funda, meio na cor, ponta clara; beirada mais escura separa uma mecha da outra
            L(mm('ADD', t, mm('MULTIPLY', mm('SUBTRACT', ns(esca*3, 3), .5), .35)), rp.inputs[0]); k = mm('MULTIPLY', mm('ADD', .70, mm('MULTIPLY', me_, .36)), mm('ADD', 1-var*.5, mm('MULTIPLY', sr, var))); k = mm('MULTIPLY', k, mm('ADD', .45, mm('MULTIPLY', ao.outputs['AO'], .55)))
        else:   # cristal: cada face com o seu tom, quina acesa e ponta que brilha
            L(mm('ADD', t, mm('MULTIPLY', mm('SUBTRACT', ns(7, 3), .5), .25)), rp.inputs[0]); k = mm('ADD', .62, mm('MULTIPLY', dot(ge.outputs['Normal'], tuple(V((-.35, -.55, .76)).normalized())), .55)); k = mm('MULTIPLY', mm('MAXIMUM', k, .22), mm('ADD', .5, mm('MULTIPLY', ao.outputs['AO'], .5)))
        hs = N('ShaderNodeHueSaturation'); L(rp.outputs[0], hs.inputs['Color']); L(k, hs.inputs['Value']); cor = hs.outputs[0]
        if tipo == 'cristal': cor = mix(mm('MULTIPLY', ed, .85), cor, rgb(quina)); gl = mix(mm('MULTIPLY', mm('POWER', t, 3), .30), (0, 0, 0, 1), rgb(quina))
    if tipo == 'lava' or glow:   # rachaduras acesas
        gc, ge_, gw = glow or (0xff5a10, 5, .05); vo = N('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = ge_; di = N('ShaderNodeMix'); di.data_type = 'VECTOR'; nz = N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 5; L(co, nz.inputs['Vector'])
        i = [k for k in di.inputs if k.enabled]; i[0].default_value = .12; L(co, i[1]); L(nz.outputs['Color'], i[2]); L(next(o for o in di.outputs if o.enabled), vo.inputs['Vector']); f = mm('SUBTRACT', 1, mm('DIVIDE', vo.outputs['Distance'], gw), True); f = mm('MULTIPLY', mm('POWER', f, 1.6), mm('MULTIPLY', mm('SUBTRACT', ns(2.2, 2), .46), 9, True), True)
        gl = mix(f, (0, 0, 0, 1), rgb(gc)); cor = mix(f, cor, rgb(gc))
    if brilho: gl = mix(mm('MULTIPLY', luz, 1, True), rgb(c, .5), rgb(c)); gl = mix(1.0, gl, (brilho,)*3+(1,), 'MULTIPLY'); cor = mix(mm('MULTIPLY', luz, 1, True), rgb(c, .6), rgb(c))
    e1, e2, o = N('ShaderNodeEmission'), N('ShaderNodeEmission'), N('ShaderNodeOutputMaterial'); e1.name, e2.name = 'COR', 'LUZ'
    for e, v in ((e1, cor), (e2, gl)):
        if isinstance(v, tuple): e.inputs[0].default_value = v
        else: L(v, e.inputs[0])
    L(e1.outputs[0], o.inputs[0]); return m
# ---------- formas (devolvem objeto do Blender)
VIR = [0]
def obj(nome, bm, m=None, liso=True):
    me = bpy.data.meshes.new(nome)
    if bm.faces:
        bm.normal_update(); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
        if all(e.is_manifold for e in bm.edges) and bm.calc_volume(signed=True) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:]); VIR[0] += 1   # chapinhas saíam do avesso (pretas)
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o)
    for f in me.polygons: f.use_smooth = liso
    if m: me.materials.append(MT[m] if isinstance(m, str) else m)
    return o
def ativo(o):
    for x in bpy.context.selected_objects: x.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active = o
def mods(o, *L):
    ativo(o)
    for t, d in L:
        m = o.modifiers.new('m', t)
        for k, v in d.items(): setattr(m, k, v)
        bpy.ops.object.modifier_apply(modifier=m.name)
    return o
def junta(L, nome=None):
    L = [o for o in L if o]; ativo(L[0])
    for o in L: o.select_set(True)
    if len(L) > 1: bpy.ops.object.join()
    if nome: L[0].name = nome
    return L[0]
def capsula(bm, p0, r0, p1=None, r1=None, e=(1, 1, 1), sub=2):
    vs = []
    for p, r in ((p0, r0),)+(((p1, r1 if r1 is not None else r0),) if p1 is not None else ()):
        v = bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1)['verts']
        for x in v: x.co = b_(V(p))+b_(V((x.co.x*r*e[0], x.co.z*r*e[1], -x.co.y*r*e[2])))
    if p1 is not None: 
        bmesh.ops.delete(bm, geom=bm.faces[:], context='FACES_ONLY'); bmesh.ops.delete(bm, geom=bm.edges[:], context='EDGES_FACES'); bm.verts.ensure_lookup_table(); bmesh.ops.convex_hull(bm, input=bm.verts[:]); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
def carne(nome, L, m, vox=.02, liso=8, tris=3000, rug=0, res=None):
    """funde cápsulas (p0,r0,p1,r1,(esc)) num corpo só; p com 's' no fim = espelha"""
    obs = []
    for c in L:
        esp = c[-1] == 's'; c = c[:-1] if esp else c
        for sg in ((1, -1) if esp else (1,)):
            f = lambda p: None if p is None else (p[0]*sg, p[1], p[2]); bm = bmesh.new(); capsula(bm, f(c[0]), c[1], f(c[2]) if len(c) > 2 else None, c[3] if len(c) > 3 else None, c[4] if len(c) > 4 else (1, 1, 1)); obs.append(obj('c', bm))
    o = junta(obs, nome); mods(o, ('REMESH', dict(mode='VOXEL', voxel_size=vox)), ('SMOOTH', dict(factor=.5, iterations=liso)))
    if rug:
        for v in o.data.vertices: q = v.co*7; v.co += v.normal*rug*(noise.noise(q)+.5*noise.noise(q*2.3))
    n = len(o.data.polygons)*2; mods(o, ('DECIMATE', dict(ratio=min(1, tris/n))))
    o.data.materials.clear(); o.data.materials.append(MT[m])
    for f in o.data.polygons: f.use_smooth = True
    return o
def quadro(pts, i, ref=None):
    a = V(pts[max(0, i-1)]); b = V(pts[min(len(pts)-1, i+1)]); t = (b-a).normalized(); r = V(ref or (0, 1, 0)); r = r if abs(r.dot(t)) < .95 else V((1, 0, 0)); u = (r-t*r.dot(t)).normalized(); return t, u, t.cross(u)
def suave(pts, n):
    """curva Catmull-Rom pelos pontos (tuplas de qualquer tamanho)"""
    P = [pts[0]]+list(pts)+[pts[-1]]; o = []
    for i in range(n):
        x = i/(n-1)*(len(pts)-1); k = min(int(x), len(pts)-2); u = x-k; a, b, c, d = P[k:k+4]; o.append(tuple(.5*((2*b[j])+(-a[j]+c[j])*u+(2*a[j]-5*b[j]+4*c[j]-d[j])*u*u+(-a[j]+3*b[j]-3*c[j]+d[j])*u**3) for j in range(len(b))))
    return o
def tubo(nome, pts, m, n=8, seg=None, ach=1, ref=None, aneis=0, tampa=True, torce=0):
    """pts = [(x,y,z,raio)]; ach = achatamento; aneis = relevo em anéis (chifres)"""
    P = suave(pts, seg) if seg else pts; bm = bmesh.new(); R = []; C = [p[:3] for p in P]
    for i, p in enumerate(P):
        t, u, w = quadro(C, i, ref); r = max(p[3], 1e-4)*(1+(aneis*(1 if i % 2 else -1))); R.append([bm.verts.new(b_(V(p[:3])+(u*math.cos(a)*ach+w*math.sin(a))*r)) for a in (2*PI*k/n+torce*i for k in range(n))])
    for a, b in zip(R, R[1:]):
        for k in range(n): bm.faces.new((a[k], a[(k+1) % n], b[(k+1) % n], b[k]))
    if tampa: bm.faces.new(R[0]); bm.faces.new(R[-1])
    return obj(nome, bm, m)
def torno(nome, prof, m, n=20, c=(0, 0, 0), e=(1, 1), arco=(0, 2*PI), eixo=None, esp=0):
    """prof = [(raio, altura)]; arco parcial aberto; e = escala em x e z; esp = espessura"""
    bm = bmesh.new(); ch = abs(arco[1]-arco[0]) > 2*PI-1e-3; R = []; k = n if ch else n+1; q = V((0, 1, 0)).rotation_difference(V(eixo)) if eixo else Q()
    for r, y in prof: R.append([bm.verts.new(b_(V(c)+q@V((math.sin(a)*r*e[0], y, math.cos(a)*r*e[1])))) for a in (arco[0]+(arco[1]-arco[0])*i/n for i in range(k))])
    for a, b in zip(R, R[1:]):
        for i in range(n): bm.faces.new((a[i], a[(i+1) % k], b[(i+1) % k], b[i]))
    o = obj(nome, bm, m)
    if esp: mods(o, ('SOLIDIFY', dict(thickness=esp, offset=0)))
    return o
def prisma(nome, pol, esp, m, M=None, bis=.006, seg=1, curva=None):
    """polígono 2D (x,y) com espessura em z; M = matriz do autor; curva(x,y,z)->ponto"""
    bm = bmesh.new(); vs = [bm.verts.new((x, y, -esp/2)) for x, y in pol]; f = bm.faces.new(vs); r = bmesh.ops.extrude_face_region(bm, geom=[f])['geom']
    for v in r:
        if isinstance(v, bmesh.types.BMVert): v.co.z += esp
    if bis: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bis, segments=seg, affect='EDGES', profile=.6)
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    for v in bm.verts: p = V(v.co); p = V(curva(*p)) if curva else p; v.co = b_(M@p if M else p)
    return obj(nome, bm, m, False)
def pano(nome, f, nu, nv, m, esp=.012, rasgo=0, seed=1):
    """f(u,v) -> ponto do autor, u,v em 0..1; v=1 é a barra; rasgo = pontas irregulares"""
    rd = random.Random(seed); bm = bmesh.new(); G = [[None]*(nu+1) for _ in range(nv+1)]; dr = [1-rasgo*rd.random()*(1 if i % 2 else .25) for i in range(nu+1)]
    for j in range(nv+1):
        for i in range(nu+1): v = j/nv; G[j][i] = bm.verts.new(b_(V(f(i/nu, v*(dr[i] if rasgo else 1)))))
    for j in range(nv):
        for i in range(nu): bm.faces.new((G[j][i], G[j][i+1], G[j+1][i+1], G[j+1][i]))
    o = obj(nome, bm, m); return mods(o, ('SOLIDIFY', dict(thickness=esp, offset=0))) if esp else o
def pelos(nome, pts, m, comp=.12, r=.03, dirf=None, n=4, seed=1, jit=.35):
    """tufos: pts = [(ponto, direção)]"""
    rd = random.Random(seed); L = []
    for p, d in pts:
        d = (V(d).normalized()+V((rd.uniform(-1, 1), rd.uniform(-1, 1), rd.uniform(-1, 1)))*jit*.5).normalized(); c = comp*rd.uniform(.7, 1.3); p = V(p); g = V((0, -1, 0))*c*.28
        L.append(tubo('p', [(*(p-d*c*.15), r*.8), (*(p+d*c*.35), r), (*(p+d*c*.75+g*.5), r*.55), (*(p+d*c+g), .002)], m, n, None, .55))
    return junta(L, nome)
def esfera(nome, p, r, m, e=(1, 1, 1), sub=2): bm = bmesh.new(); capsula(bm, p, r, e=e, sub=sub); return obj(nome, bm, m)
def caveira(nome, m, M=None, tris=700, mand=True, dentes=True, canino=0):
    """crânio com órbitas fundas, centro na base; altura ~1, olhando para +z"""
    o = carne(nome, [((0, .62, -.08), .36, (0, .62, .02), .34, (.95, 1, 1)), ((0, .40, .22), .20, (0, .52, .16), .24), ((.20, .42, .20), .10, (.24, .46, -.02), .08, 's'), ((0, .22, .26), .15, None, None, (1.1, .8, 1)), ((.13, .60, .30), .075, (.05, .56, .34), .06, 's')]+([((0, .04, .22), .11, None, None, (1.25, .7, 1)), ((.18, .10, .06), .055, (.12, .03, .22), .07, 's')] if mand else []), m, .035, 3, 100000)
    corta = []
    for s in (-1, 1): corta.append(esfera('x', (s*.125, .475, .385), .105, m, (1, .95, 1.4)))
    corta.append(tubo('x', [(0, .40, .50, .008), (0, .29, .47, .065), (0, .28, .30, .05)], m, 6)); c = junta(corta); ativo(o); b = o.modifiers.new('b', 'BOOLEAN'); b.object = c; b.operation = 'DIFFERENCE'; b.solver = 'EXACT'; bpy.ops.object.modifier_apply(modifier='b'); bpy.data.objects.remove(c)
    mods(o, ('SMOOTH', dict(factor=.4, iterations=1)), ('DECIMATE', dict(ratio=min(1, tris/max(1, len(o.data.polygons)*2))))); o.data.materials.clear(); o.data.materials.append(MT[m])
    if dentes:
        D = []
        for i in range(-4, 5):
            a = i*.21; x, z = math.sin(a)*.165, .245+math.cos(a)*.165; k = canino if abs(i) == 3 else 0; D.append(tubo('d', [(x, .16, z, .02), (x*1.02, .105-k, z*1.01, .012 if not k else .002)], m, 4))
            if mand: D.append(tubo('d', [(x*.95, .03, z*.98, .018), (x*.96, .085, z*.99, .012)], m, 4))
        o = junta([o]+D, nome)
    for f in o.data.polygons: f.use_smooth = True
    return poe(o, M) if M else o
def poe(o, M):   # aplica uma matriz do autor
    A = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1))); o.data.transform(A@M@A.inverted()); o.data.update()
    if M.to_3x3().determinant() < 0: o.data.flip_normals()
    return o
def TM(p=(0, 0, 0), y=0, x=0, z=0, e=1): return Matrix.Translation(p)@Matrix.Rotation(math.radians(y), 4, 'Y')@Matrix.Rotation(math.radians(x), 4, 'X')@Matrix.Rotation(math.radians(z), 4, 'Z')@(Matrix.Scale(e, 4) if isinstance(e, (int, float)) else Matrix.Diagonal((*e, 1)))
ESP = Matrix.Diagonal((-1, 1, 1, 1))
def esp(o, nome=None):
    c = o.copy(); c.data = o.data.copy(); bpy.context.scene.collection.objects.link(c); c.name = nome or o.name+'_e'; poe(c, ESP); a = c.data.attributes.get('nrm')
    if a:
        for d in a.data: d.vector = (-d.vector[0], d.vector[1], d.vector[2])
    return c
def pinta(o, f):
    """pinta nos pontos: f(ponto do autor, normal) -> (cor 0xRRGGBB, quanto 0..1) ou None (materiais com pinta=1)"""
    a = o.data.attributes.get('pin') or o.data.attributes.new('pin', 'FLOAT_COLOR', 'POINT')
    for i, v in enumerate(o.data.vertices):
        q = f(a_(v.co), a_(v.normal))
        a.data[i].color = (*rgb(q[0])[:3], q[1]) if q else (0, 0, 0, 0)
    return o
# ---------- modelo: esqueleto {osso: (pai, posição no mundo)} + partes com pesos
class Chefe:
    def __init__(s, nome, J): s.nome, s.J, s.P = nome, J, []; s.seg = {}
    def fim(s, b):
        f = [V(q[1]) for q in s.J.values() if q[0] == b]; return sum(f, V((0, 0, 0)))/len(f) if f else None
    def peso(s, o, w):
        """w = 'Osso' | lista de ossos (mistura pela distância) | função(ponto)->{osso:peso}"""
        W = []
        if isinstance(w, (list, tuple)):
            sg = []
            for b in w:
                a = V(s.J[b][1]); e = s.fim(b); e = e if e is not None else a+(a-V(s.J[s.J[b][0]][1])).normalized()*.12 if s.J[b][0] else a; sg.append((b, a, e))
        for v in o.data.vertices:
            p = a_(v.co)
            if isinstance(w, str): W.append({w: 1}); continue
            if callable(w): d = w(p)
            else:
                d = {}
                for b, a, e in sg: l = e-a; t = max(0, min(1, (p-a).dot(l)/max(1e-9, l.length_squared))); d[b] = 1/(((p-a-l*t).length+.012)**5)
            t = sum(d.values()); L = sorted(((k, x/t) for k, x in d.items() if x/t > .03), key=lambda x: -x[1])[:4]; t = sum(x for _, x in L); W.append({k: x/t for k, x in L})
        return W
    def poe(s, o, w): s.P.append((o, s.peso(o, w))); return o
    def par(s, o, w):   # peça e a espelhada (Left <-> Right)
        s.poe(o, w); e = esp(o); tr = lambda n: n.replace('Left', '§').replace('Right', 'Left').replace('§', 'Right')
        if isinstance(w, str): w2 = tr(w)
        elif callable(w): w2 = lambda p: {tr(k): x for k, x in w(V((-p.x, p.y, p.z))).items()}
        else: w2 = [tr(b) for b in w]
        return o, s.poe(e, w2)
    def fecha(s, tam=1024, luz=512, q=84, prev=True, clipes=None, extra=None, zoom=None):
        t0 = time.time(); base = 0; WT = []
        for o, w in s.P: WT += w
        for o, _ in s.P:
            for u in [u.name for u in o.data.uv_layers if u.name != 'orig']: o.data.uv_layers.remove(o.data.uv_layers[u])   # 'orig' = UV da pintura do herói (heroi.py)
        o = junta([p[0] for p in s.P], s.nome); assert len(o.data.vertices) == len(WT), (len(o.data.vertices), len(WT))
        mods(o, ('TRIANGULATE', {})); ativo(o); o.data.uv_layers.active = o.data.uv_layers.new(name='forno'); o.data.uv_layers['forno'].active_render = True; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(62), island_margin=.004, area_weight=.0, scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT')
        if zoom:   # zoom(centro, normal, material) -> aumento da pintura naquela parte (rosto)
            uv = o.data.uv_layers['forno'].data
            for f in o.data.polygons:
                k = zoom(a_(f.center), a_(f.normal), o.data.materials[f.material_index].name)
                if k != 1:
                    for li in f.loop_indices: uv[li].uv = uv[li].uv*k
            bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=.004, rotate=True); bpy.ops.object.mode_set(mode='OBJECT')
        print(s.nome, 'tris', len(o.data.polygons), 'verts', len(o.data.vertices)); A = {}
        for k, t in (('COR', tam), ('LUZ', luz)):
            im = bpy.data.images.new(k, t, t); im.colorspace_settings.name = 'sRGB'
            for m in {m.name: m for m in o.data.materials if m}.values():
                n = m.node_tree; x = n.nodes.get('IMG') or n.nodes.new('ShaderNodeTexImage'); x.name = 'IMG'; x.image = im; n.nodes.active = x; out = next(y for y in n.nodes if y.type == 'OUTPUT_MATERIAL'); n.links.new(n.nodes[k].outputs[0], out.inputs[0])
            bpy.context.scene.cycles.samples = 5 if k == 'COR' else 1; bpy.ops.object.bake(type='EMIT', margin=6, use_clear=True); f = os.path.join(AQUI, 'tmp_%s_%s.jpg' % (s.nome, k)); sc = bpy.context.scene; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = q if k == 'COR' else 72; im.save_render(f); A[k] = f
        print('pintura', round(time.time()-t0, 1), 's', [os.path.getsize(f) for f in A.values()]); s.exporta(o, WT, A, clipes, extra)
        if prev: s.previa(o, A["COR"])
    def exporta(s, o, WT, A, clipes, extra):
        me = o.data; uv = me.uv_layers.active.data; nl = me.loops; bn = list(s.J); ix = {b: i for i, b in enumerate(bn)}; key, P, N, U, I, W, X = {}, [], [], [], [], [], []
        cn = me.corner_normals; nr = me.attributes.get('nrm')   # 'nrm' = normal escolhida (mechas usam a da superfície embaixo: luz lisa, sem facetas)
        for f in me.polygons:
            for li in f.loop_indices:
                vi = nl[li].vertex_index; no = a_(cn[li].vector); no = V(nr.data[vi].vector) if nr and V(nr.data[vi].vector).length > .5 else no; u = uv[li].uv; k = (vi, round(u.x*4096), round(u.y*4096), round(no.x*6), round(no.y*6), round(no.z*6))
                if k not in key:
                    key[k] = len(P)//3; p = a_(me.vertices[vi].co); P += [round(-p.x*1e4), round(p.y*1e4), round(-p.z*1e4)]; N += [round(-no.x*127), round(no.y*127), round(-no.z*127)]; U += [round(max(0, min(1, u.x))*65535), round(max(0, min(1, 1-u.y))*65535)]; L = list(WT[vi].items())+[(bn[0], 0)]*4; q = [round(x*255) for _, x in L[:4]]; q[0] += 255-sum(q); I += [ix[b] for b, _ in L[:4]]; W += q
                X.append(key[k])
        e = lambda a, t: base64.b64encode(np.array(a, dtype=t).tobytes()).decode(); im = lambda f: 'data:image/jpeg;base64,'+base64.b64encode(open(f, 'rb').read()).decode()
        D = dict(J=[[b, ix.get(q[0], -1), round(-q[1][0], 4), round(q[1][1], 4), round(-q[1][2], 4)] for b, q in s.J.items()], p=e(P, 'int16'), n=e(N, 'int8'), u=e(U, 'uint16'), i=e(I, 'uint8'), w=e(W, 'uint8'), x=e(X, 'uint16'), tex=im(A['COR']), luz=im(A['LUZ'])); D.update(extra or {})
        if clipes: D['fps'] = 30; D['c'] = clipes
        f = os.path.join(REPO, 'modelos', 'chefe_'+s.nome+'.json'); json.dump(D, open(f, 'w', newline=''), separators=(',', ':')); print('EXPORTOU', s.nome, len(P)//3, 'verts', os.path.getsize(f)//1024, 'KB')
    def previa(s, o, tex, vistas=(0, 35, 90, 180), W=430, H=520, foco=None):
        m = bpy.data.materials.new('pv'); m.use_nodes = True; n = m.node_tree; n.nodes.clear(); t = n.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(tex); e = n.nodes.new('ShaderNodeEmission'); u = n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(t.outputs[0], e.inputs[0]); n.links.new(e.outputs[0], u.inputs[0]); o.data.materials.clear(); o.data.materials.append(m)
        for f in o.data.polygons: f.material_index = 0
        sc = bpy.context.scene; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.32, .36, .42, 1); sc.cycles.samples = 4; bb = [a_(V(c)) for c in o.bound_box]; mn = V([min(c[i] for c in bb) for i in range(3)]); mx = V([max(c[i] for c in bb) for i in range(3)]); ce = (mn+mx)/2; al = max(mx.y-mn.y, (mx.x-mn.x)*H/W*.9, (mx.z-mn.z)*H/W*.9)*1.12
        cd = bpy.data.cameras.new('c'); cd.type = 'ORTHO'; cd.ortho_scale = al; c = bpy.data.objects.new('c', cd); sc.collection.objects.link(c); sc.camera = c; sc.render.resolution_x, sc.render.resolution_y = W, H; IM = []
        for i, a in enumerate(vistas):
            a = math.radians(a); d = V((math.sin(a), .12, math.cos(a))); c.location = b_(ce+d*8); c.rotation_euler = (-b_(d)).to_track_quat('-Z', 'Y').to_euler(); f = os.path.join(AQUI, 'tmp_v%d.png' % i); sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = f; bpy.ops.render.render(write_still=True); im = bpy.data.images.load(f, check_existing=False); x = np.empty(W*H*4, dtype=np.float32); im.pixels.foreach_get(x); IM.append(x.reshape(H, W, 4)); bpy.data.images.remove(im); os.remove(f)
        g = np.concatenate(IM, 1); im = bpy.data.images.new('g', g.shape[1], H); im.pixels.foreach_set(g.ravel()); im.file_format = 'JPEG'; im.filepath_raw = os.path.join(AQUI, 'previa_'+s.nome+'.jpg'); im.save()

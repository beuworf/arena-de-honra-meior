# Biblioteca das armas do jogador: esculpe por formas, pinta tudo de uma classe numa textura só e exporta modelos/armas_c<classe>.json
# Eixos do autor: y = ponta, x = fio, z = grossura. Escudo e arco: y = cima; escudo olha para +z; arco: x = para a frente (a corda fica em -x)
import sys, os; A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, '..', 'combate')]
from esc import *
import traceback
EIX = {'arma': lambda p: (p.x, -p.z, p.y), 'garra': lambda p: (-p.z, -p.x, p.y), 'frente': lambda p: (p.z, p.x, p.y), 'costas': lambda p: (-p.x, p.z, p.y), 'escudo': lambda p: (-p.z, p.y, p.x), 'arco': lambda p: (-p.z, p.y, p.x), 'punho': lambda p: (p.x, p.y, p.z)}
def tubo(nome, pts, m, n=8, seg=None, ach=1, ref=None, aneis=0, tampa=True, torce=0):   # igual ao da oficina, mas a seção acompanha a curva sem torcer
    P = suave(pts, seg) if seg else pts; C = [V(p[:3]) for p in P]; T = [(C[min(i+1, len(C)-1)]-C[max(i-1, 0)]).normalized() for i in range(len(C))]
    if len(C) > 3 and (C[0]-C[-1]).length < 1e-5: T[0] = T[-1] = (C[1]-C[-2]).normalized()
    bm = bmesh.new(); R = []; t, u, w = quadro([tuple(c) for c in C], 0, ref); u = (u-T[0]*u.dot(T[0])).normalized(); w = T[0].cross(u) if T[0].cross(u).dot(w) > 0 else -T[0].cross(u); a0 = T[0]
    for i, p in enumerate(P):
        q = a0.rotation_difference(T[i]); u = q@u; w = q@w; a0 = T[i]; r = max(p[3], 1e-4)*(1+(aneis*(1 if i % 2 else -1))); R.append([bm.verts.new(b_(C[i]+(u*math.cos(a)*ach+w*math.sin(a))*r)) for a in (2*PI*k/n+torce*i for k in range(n))])
    for a, b in zip(R, R[1:]):
        for k in range(n): bm.faces.new((a[k], a[(k+1) % n], b[(k+1) % n], b[k]))
    if tampa: bm.faces.new(R[0]); bm.faces.new(R[-1])
    return obj(nome, bm, m)
def paleta():
    met = dict(met=.65)
    mat('aco', 0x93a4b8, 0x2c3650, 0xf4f9ff, 1, .35, 8, **met); mat('fio', 0xdde8f4, 0x8496b4, 0xffffff, .8, .15, 9, met=.8, var=.12); mat('ferro', 0x565c68, 0x14161e, 0xb8c2d0, 1, .7, 8, 'martelado', met=.45, mancha=(0x5a3a22, .35, 6))
    mat('negro', 0x30323e, 0x08080e, 0x98a0c4, 1, .5, 8, 'martelado', met=.5); mat('ouro', 0xd9a02e, 0x5e2c0a, 0xffeca0, 1, .35, 9, **met); mat('bronze', 0xa86a34, 0x34160a, 0xffd49a, 1, .5, 8, 'martelado', **met); mat('prata', 0xc4ccd8, 0x4c566c, 0xffffff, 1, .3, 9, **met)
    mat('couro', 0x6a3e22, 0x1c0e08, 0xb8845a, .7, .6, 10); mat('courov', 0x84201c, 0x240606, 0xd8604a, .6, .6, 10); mat('couroa', 0x264a7e, 0x0a1228, 0x6a9ad8, .6, .6, 10); mat('courop', 0x2a2228, 0x080608, 0x7a6a78, .6, .6, 10)
    mat('mad', 0x74482a, 0x22100a, 0xb8885a, .7, .8, 7, 'pelo'); mat('madc', 0xa8763e, 0x3c200e, 0xe8c088, .7, .7, 7, 'pelo'); mat('madn', 0x3c2a22, 0x0e0808, 0x86685a, .7, .8, 7, 'pelo')
    mat('osso', 0xe0d0aa, 0x5e4426, 0xfffbe8, .9, .6, 8, mancha=(0x8a6a40, .4, 7)); mat('pedra', 0x7c8088, 0x24262e, 0xc8ced8, 1, 1, 6, 'martelado', mancha=(0x4c5a44, .5, 5)); mat('jade', 0x3fa878, 0x0c3a2c, 0xc0ffe0, .9, .3, 6, met=.4); mat('gelo', 0x8fd8ff, 0x2a5ab0, 0xffffff, 1, .3, 6, met=.6)
    mat('magma', 0x33211e, 0x0a0505, 0x8a5a4a, .9, .9, 7, 'martelado', glow=(0xff6a14, 9, .05)); mat('abismo', 0x2c2238, 0x08050e, 0xa888d8, 1, .5, 8, 'martelado', met=.5, glow=(0xa040ff, 8, .035)); mat('toxico', 0x2c4030, 0x081008, 0x90c888, 1, .5, 8, met=.5, glow=(0x7cff3a, 9, .035))
    mat('pele', 0x9a7046, 0x2e180c, 0xe0bc88, .3, .9, 9, 'pelo'); mat('pano', 0xa82420, 0x2c0606, 0xe87058, .3, .7, 8, 'pano'); mat('panoa', 0x2458a8, 0x081638, 0x6a9ae8, .3, .7, 8, 'pano'); mat('panov', 0x2c7a48, 0x082414, 0x78c890, .3, .7, 8, 'pano'); mat('panob', 0xd8cdb4, 0x5e5242, 0xfffaf0, .3, .7, 8, 'pano')
    mat('corda', 0xe8e0c8, 0x8a7a5a, 0xffffff, .3, .3, 12); mat('penab', 0xe8e4dc, 0x6a6470, 0xffffff, .5, .8, 9, 'pelo'); mat('penav', 0xb0301e, 0x380a08, 0xf08a5a, .5, .8, 9, 'pelo'); mat('penaa', 0x2a8aa8, 0x0a2838, 0x8ae0f0, .5, .8, 9, 'pelo')
    for n, c in (('lazul', 0x5ccaff), ('llar', 0xffa22a), ('lverde', 0x74ff5a), ('lverm', 0xff3a26), ('lroxo', 0xb45aff), ('lsol', 0xffe070)): mat(n, c, brilho=1)
    mat('rubi', 0xc01a2a, 0x3c0410, 0xffa0a0, 1, .1, 6, met=.7); mat('safira', 0x2458d8, 0x081448, 0xa8d0ff, 1, .1, 6, met=.7); mat('ambar', 0xe08a1c, 0x5a2606, 0xfff0a8, 1, .1, 6, met=.7); mat('esmer', 0x1c9a50, 0x043018, 0xb0ffd0, 1, .1, 6, met=.7)
class Arma:
    def __init__(s, k, eixo='arma'): s.k, s.eixo, s.L = k, eixo, []
    def p(s, o): s.L.append(o); return o
    def dois(s, f):   # f(sinal) para os dois lados do fio (x) — devolve nada
        for e in (1, -1): f(e)
    # ---- cabo, anéis, pomo, guarda
    def cabo(s, y0, y1, r, m='couro', tr=None, volta=.030, inc=.06, n=9, x=0):
        k = max(5, int((y1-y0)/volta)*2+1); s.p(tubo('cabo', [(x, y0+(y1-y0)*i/(k-1), 0, r*(1+inc*(1 if i % 2 else -1))) for i in range(k)], m, n))
        if tr: s.anel(y0, r*1.25, tr, x=x); s.anel(y1, r*1.25, tr, x=x)
    def haste(s, y0, y1, r, m='mad', tr=None, n=9, torto=0, seed=1, seg=14):
        rd = random.Random(seed); P = [(rd.uniform(-1, 1)*torto*(0 < i < seg-1), y0+(y1-y0)*i/(seg-1), rd.uniform(-1, 1)*torto*(0 < i < seg-1), r*(1+rd.uniform(-.10, .10)*(torto > 0))) for i in range(seg)]; s.p(tubo('ha', P, m, n))
        for y in tr or []: s.anel(y[0], r*y[2] if len(y) > 2 else r*1.35, y[1])
        return P
    def anel(s, y, r, m='ouro', h=.022, x=0, z=0, n=12): s.p(torno('an', [(r*.80, y-h*.62), (r, y-h*.42), (r*1.06, y), (r, y+h*.42), (r*.80, y+h*.62)], m, n, (x, 0, z)))
    def pomo(s, y, r, m='ouro', gema=None, e=(1, 1, .8)):
        s.p(esfera('po', (0, y, 0), r, m, e)); s.anel(y+r*.8, r*.62, m, .014)
        if gema:
            for z in (1, -1): s.p(esfera('ge', (0, y, z*r*e[2]*.72), r*.55, gema, (1, 1, .6)))
    def guarda(s, w, y, m='ouro', r=.026, sobe=.0, ponta=.8, ach=1.0, bola=0, seg=9):
        s.p(tubo('gu', [(-w, y+sobe, 0, r*ponta), (-w*.62, y+sobe*.42, 0, r*.92), (0, y, 0, r*1.25), (w*.62, y+sobe*.42, 0, r*.92), (w, y+sobe, 0, r*ponta)], m, 8, seg, ach)); k = max(.58, min(1, w/.19)); s.p(prisma('gb', [(-.055*k, y-.03*k), (.055*k, y-.03*k), (.068*k, y+.012*k), (.03*k, y+.062*k), (-.03*k, y+.062*k), (-.068*k, y+.012*k)], .070*k, m, None, .010*k))
        if bola: s.dois(lambda e: s.p(esfera('b', (e*w, y+sobe, 0), bola, m)))
    # ---- lâminas
    def espada(s, eixo, esp=.020, m='aco', mf='fio', sulco=.72, ref=None):
        """dois gumes: eixo = [(y, meia largura, desvio x)]; canto fino claro, sulco no meio"""
        X = [(-1, 0), (-.70, .62), (-.25, 1), (0, sulco), (.25, 1), (.70, .62), (1, 0), (.70, -.62), (.25, -1), (0, -sulco), (-.25, -1), (-.70, -.62)]; bm = bmesh.new(); R = []; h0 = max(h for _, h, _ in eixo)
        for y, h, dx in eixo: q = esp*min(1, (h/h0)**.7+.02); R.append([bm.verts.new(b_(V((dx+a*h, y, b*q)))) for a, b in X])
        F = []
        for a, b in zip(R, R[1:]):
            for i in range(12): F.append((bm.faces.new((a[i], a[(i+1) % 12], b[(i+1) % 12], b[i])), i))
        bm.faces.new(R[0]); bm.faces.new(R[-1])
        for f, i in F: f.material_index = 1 if i in (0, 5, 6, 11) else 0
        o = obj('lamina', bm, m); o.data.materials.append(MT[mf]); return s.p(o)
    def folha(s, A, Bb, esp=.03, m='aco', mf='fio', n=14, perf=((0, .55), (.10, 1), (.45, .80), (.76, .52), (1, .0)), M=None, reto=False):
        """um gume: A = curva da raiz (costas), Bb = curva do fio; a grossura some até o fio"""
        A = A if reto else suave(A, n); Bb = Bb if reto else suave(Bb, n); n = len(A); bm = bmesh.new(); G = {}
        for z in (1, -1):
            for i in range(n):
                f = min(1, .25+3*min(i, n-1-i)/(n-1))
                for j, (t, k) in enumerate(perf):
                    if k == 0 and z < 0: G[z, i, j] = G[1, i, j]; continue
                    a, b = V((*A[i][:2], 0)), V((*Bb[i][:2], 0)); q = a.lerp(b, t); q.z = z*esp/2*k*f; q = M@q if M else q; G[z, i, j] = bm.verts.new(b_(q))
        k = len(perf)
        for z in (1, -1):
            for i in range(n-1):
                for j in range(k-1): f = bm.faces.new((G[z, i, j], G[z, i+1, j], G[z, i+1, j+1], G[z, i, j+1])); f.material_index = int(j == k-2)
        for i in range(n-1): bm.faces.new((G[1, i, 0], G[1, i+1, 0], G[-1, i+1, 0], G[-1, i, 0]))
        for i in (0, n-1):
            for j in range(k-1):
                L = [G[1, i, j], G[1, i, j+1], G[-1, i, j+1], G[-1, i, j]]; L = [v for q, v in enumerate(L) if v not in L[:q]]
                if len(L) > 2: bm.faces.new(L)
        o = obj('folha', bm, m); o.data.materials.append(MT[mf]); return s.p(o)
    def chapa(s, pol, esp, m, M=None, bis=.008): return s.p(prisma('ch', pol, esp, m, M, bis))
    def bloco(s, c, t, m, bis=.02, M=None):   # bloco com quinas chanfradas: c = centro, t = tamanho
        x, y, z = t[0]/2, t[1]/2, t[2]; return s.p(prisma('bl', [(-x, -y), (x, -y), (x, y), (-x, y)], z, m, Matrix.Translation(c)@(M or Matrix()), min(bis, x*.6, y*.6, z*.3), 2))
    # ---- enfeites
    def gema(s, p, r, m='rubi', e=(1, 1, .7), aro='ouro', dois=True):
        for z in ((1, -1) if dois else (1,)):
            q = (p[0], p[1], p[2]*z); s.p(esfera('ge', q, r, m, e))
            if aro: s.p(tubo('ar', [(q[0]+math.cos(a)*r*1.05, q[1]+math.sin(a)*r*1.05*e[1], q[2]-z*r*.10, r*.24) for a in (2*PI*i/12 for i in range(13))], aro, 5, tampa=False))
    def runas(s, P, z, m='lazul', t=.03, seed=1, e=.006):
        """letras acesas nos dois lados: P = pontos (x,y)"""
        rd = random.Random(seed); T = [((-.5, -1), (-.5, 1)), ((.5, -1), (.5, 1)), ((-.5, 1), (.5, .2)), ((-.5, .2), (.5, -.6)), ((-.5, -1), (.5, 0)), ((-.5, 0), (.5, 1)), ((0, -1), (0, 1)), ((-.5, .5), (.5, .5))]
        for x, y in P:
            for a, b in rd.sample(T, 3):
                for q in (z, -z): s.p(tubo('ru', [(x+a[0]*t, y+a[1]*t, q, t*.15), (x+b[0]*t, y+b[1]*t, q, t*.15)], m, 4))
    def veio(s, pts, z, m, r=.006):   # risco aceso ou de ouro correndo pela lâmina, nos dois lados
        for q in (1, -1): s.p(tubo('ve', [(x, y, q*(z if len(p) < 3 else p[2]), r) for p in pts for x, y in (p[:2],)], m, 5, max(6, len(pts)*3)))
    def espinho(s, p, d, c, r, m='aco', n=6, curva=0): p, d = V(p), V(d).normalized(); u = V((-d.y, d.x, 0)); s.p(tubo('es', [(*(p-d*c*.10), r), (*(p+d*c*.45+u*curva*.6), r*.68), (*(p+d*c+u*curva*2), .001)], m, n, 5))
    def caveira(s, p, e, m='osso', y=0, x=0, tris=420, mand=False, canino=0, olho=None):
        s.p(caveira('cv', m, TM(p, y=y, x=x, e=e), tris, mand, True, canino))
        if olho: M = TM(p, y=y, x=x, e=e); [s.p(esfera('ol', tuple(M@V((q*.125, .475, .30))), .055*e, olho)) for q in (1, -1)]
    def asa(s, p, m, comp=.2, n=5, e=1, inc=20, ab=70, larg=.028, esp=.012):   # leque de penas de metal para o lado e
        for i in range(n):
            a = math.radians(inc+ab*i/(n-1)); c = comp*(1-.10*i); d = V((math.cos(a)*e, math.sin(a), 0)); u = V((-d.y, d.x, 0)); q = V(p)+V((0, i*.012, 0)); pol = [q-u*larg*.35, q+d*c*.5-u*larg*.62, q+d*c, q+d*c*.55+u*larg*.5, q+u*larg*.35]
            s.chapa([(v.x, v.y) for v in pol], esp*(1+.5*(i % 2)), m, None, .003)
    def penas(s, p, m, n=3, comp=.16, seed=1, larg=.020, abre=.5):   # penas soltas penduradas
        rd = random.Random(seed)
        for i in range(n): a = 2*PI*i/n+rd.random(); d = V((math.cos(a)*abre*.4, -1, math.sin(a)*abre*.4)).normalized(); q = V(p); c = comp*rd.uniform(.8, 1.15); s.p(tubo('pe', [(*q, .004), (*(q+d*c*.35), larg*.8), (*(q+d*c*.75), larg), (*(q+d*c), .002)], m[i % len(m)] if isinstance(m, tuple) else m, 6, 8, .28))
    def fita(s, p, m='pano', comp=.3, larg=.05, lado=1, seed=1):   # tira de pano presa no cabo
        rd = random.Random(seed); f = rd.random()*3; p = V(p); s.p(pano('fi', lambda u, v: (p.x+lado*(.02+v*comp*.35)+math.sin(v*5+f)*.02, p.y-v*comp, p.z+(u-.5)*larg*(1-.2*v)+math.sin(v*6+f)*.018), 2, 8, m, .006, .18, seed))
    def cristal(s, p, d, c, r, m='gelo', n=6): p, d = V(p), V(d).normalized(); s.p(tubo('cr', [(*(p-d*c*.12), r*.7), (*(p+d*c*.18), r), (*(p+d*c*.62), r*.82), (*(p+d*c), .002)], m, n))
    def pelos(s, y, r, m='pele', n=22, comp=.10, seed=1, alt=.05): rd = random.Random(seed); s.p(pelos('pl', [((math.cos(a)*r, y+rd.uniform(-alt, alt), math.sin(a)*r), (math.cos(a), -.8, math.sin(a))) for a in (rd.random()*2*PI for _ in range(n))], m, comp, .020, seed=seed))
    def fim(s, pos):
        o = junta(s.L, s.k); o.data.set_sharp_from_angle(angle=math.radians(40))
        for f in o.data.polygons: f.use_smooth = True
        o.data.set_sharp_from_angle(angle=math.radians(40)); vs = [a_(v.co) for v in o.data.vertices]; s.lim = [min(v[i] for v in vs) for i in range(3)]+[max(v[i] for v in vs) for i in range(3)]; s.n = len(vs); return o
def fecha_classe(nome, AR, tam=1024, luz=512, q=84):
    """AR = [Arma...]: espalha lado a lado (a sombra não passa de uma para a outra), pinta e exporta"""
    t0 = time.time(); O = []; x = 0
    for a in AR: o = a.fim(0); a.dx = x-a.lim[0]; x += a.lim[3]-a.lim[0]+.30; poe(o, Matrix.Translation((a.dx, 0, 0))); O.append(o)
    ns_ = [a.n for a in AR]
    for o in O:
        while o.data.uv_layers: o.data.uv_layers.remove(o.data.uv_layers[0])
    o = junta(O, nome); assert len(o.data.vertices) == sum(ns_); me = o.data; mods(o, ('TRIANGULATE', {})); ativo(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=.003, area_weight=.0, scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT'); T = {}
    for k, t in (('COR', tam), ('LUZ', luz)):
        im = bpy.data.images.new(k, t, t); im.colorspace_settings.name = 'sRGB'
        for m in {m.name: m for m in me.materials if m}.values():
            n = m.node_tree; y = n.nodes.get('IMG') or n.nodes.new('ShaderNodeTexImage'); y.name = 'IMG'; y.image = im; n.nodes.active = y; out = next(z for z in n.nodes if z.type == 'OUTPUT_MATERIAL'); n.links.new(n.nodes[k].outputs[0], out.inputs[0])
        bpy.context.scene.cycles.samples = 5 if k == 'COR' else 1; bpy.ops.object.bake(type='EMIT', margin=4, use_clear=True); f = os.path.join(AQUI, 'tmp_%s_%s.jpg' % (nome, k)); sc = bpy.context.scene; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = q if k == 'COR' else 70; im.save_render(f); T[k] = f
    uv = me.uv_layers.active.data; nl = me.loops; cn = me.corner_normals; ini = np.cumsum([0]+ns_); de = np.searchsorted(ini, np.arange(ini[-1]), side='right')-1; M = [dict(key={}, P=[], N=[], U=[], X=[]) for _ in AR]
    for f in me.polygons:
        for li in f.loop_indices:
            vi = nl[li].vertex_index; g = de[vi]; m = M[g]; no = a_(cn[li].vector); u = uv[li].uv; k = (vi, round(u.x*4096), round(u.y*4096), round(no.x*6), round(no.y*6), round(no.z*6))
            if k not in m['key']: m['key'][k] = len(m['P'])//3; p = a_(me.vertices[vi].co); p.x -= AR[g].dx; E = EIX[AR[g].eixo]; m['P'] += [round(c*1e4) for c in E(p)]; m['N'] += [round(c*127) for c in E(no)]; m['U'] += [round(max(0, min(1, u.x))*65535), round(max(0, min(1, 1-u.y))*65535)]
            m['X'].append(m['key'][k])
    e = lambda a, t: base64.b64encode(np.array(a, dtype=t).tobytes()).decode(); im = lambda f: 'data:image/jpeg;base64,'+base64.b64encode(open(f, 'rb').read()).decode()
    D = dict(tex=im(T['COR']), luz=im(T['LUZ']), m={a.k: [e(m['P'], 'int16'), e(m['N'], 'int8'), e(m['U'], 'uint16'), e(m['X'], 'uint16')] for a, m in zip(AR, M)}); f = os.path.join(REPO, 'modelos', 'armas_'+nome+'.json'); json.dump(D, open(f, 'w', newline=''), separators=(',', ':'))
    print('EXPORTOU', nome, os.path.getsize(f)//1024, 'KB', round(time.time()-t0, 1), 's |', ' '.join('%s:%d' % (a.k, len(m['P'])//3) for a, m in zip(AR, M))); previa(o, nome, T['COR'])
def previa(o, nome, tex):
    m = bpy.data.materials.new('pv'); m.use_nodes = True; n = m.node_tree; n.nodes.clear(); t = n.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(tex); e = n.nodes.new('ShaderNodeEmission'); u = n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(t.outputs[0], e.inputs[0]); n.links.new(e.outputs[0], u.inputs[0]); o.data.materials.clear(); o.data.materials.append(m)
    for f in o.data.polygons: f.material_index = 0
    sc = bpy.context.scene; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.32, .36, .42, 1); sc.cycles.samples = 4; bb = [a_(V(c)) for c in o.bound_box]; mn = V([min(c[i] for c in bb) for i in range(3)]); mx = V([max(c[i] for c in bb) for i in range(3)]); ce = (mn+mx)/2; lx, ly = mx.x-mn.x+.2, mx.y-mn.y+.1; W = 1700; H = int(max(300, min(1100, W*ly/lx)))
    cd = bpy.data.cameras.new('c'); cd.type = 'ORTHO'; cd.ortho_scale = max(lx, ly*W/H) if W > H else ly; c = bpy.data.objects.new('c', cd); sc.collection.objects.link(c); sc.camera = c; sc.render.resolution_x, sc.render.resolution_y = W, H; d = V((.35, .12, 1)).normalized(); c.location = b_(ce+d*12); c.rotation_euler = (-b_(d)).to_track_quat('-Z', 'Y').to_euler()
    sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 88; sc.render.filepath = os.path.join(AQUI, 'previa_armas_'+nome+'.jpg'); bpy.ops.render.render(write_still=True)
CL = {}
def classe(nome):   # @classe('c0') em cima de uma função que devolve [Arma...]
    def d(f): CL[nome] = f; return f
    return d
def faz():
    for n in [x for x in os.environ.get('SO', '').split(',') if x] or list(CL):
        if n not in CL: continue
        try:
            limpa(); MT.clear(); paleta(); AR = []
            for f in CL[n]():
                try:
                    k, ex, g = f; a = Arma(k, ex); g(a); AR.append(a)
                except Exception: print('ERRO na arma', f[0]); traceback.print_exc(file=sys.stdout)
            fecha_classe(n, AR)
        except Exception: print('ERRO em', n); traceback.print_exc(file=sys.stdout)

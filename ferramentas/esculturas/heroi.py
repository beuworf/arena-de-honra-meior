# O corpo padrão do jogo (herois_m: corpo, mãos, rosto, olhos, cabelos) como peça de escultura: mesma malha, mesmos pesos e mesma pintura do herói,
# em outra cor de pele. Usado nos chefes humanos (Nicolau e Jack). Também: dedos dobrados, corpo mais largo e desenhos colados na pele.
import json, base64, struct, os, tempfile
from pecas import *
import urso_med
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
T_ = {5126: '<f4', 5123: '<u2', 5121: 'u1', 5125: '<u4'}; N_ = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4)
class Heroi:
    def __init__(s, c, arq='herois_m'):
        s.c = c; s.N, s.par, s.L, s.W, s.g = urso_med.esq(arq); b = base64.b64decode(json.load(open(os.path.join(urso_med.R, arq+'.json')))['b']); s.B = b[28+struct.unpack('<I', b[12:16])[0]:]; s.jn = [s.N[j]['name'] for j in s.g['skins'][0]['joints']]; s.ix = {x.get('name'): i for i, x in enumerate(s.N)}
        x = json.load(open(os.path.join(urso_med.R, 'corpo_inteiro.json')))['m']; s.cheio = np.frombuffer(base64.b64decode(x['x']), '<u2').reshape(-1, 3).astype(int); s.bvh = None
    def ler(s, i): a = s.g['accessors'][i]; v = s.g['bufferViews'][a['bufferView']]; n = N_[a['type']]; d = np.dtype(T_[a['componentType']]); st = v.get('byteStride') or d.itemsize*n; o = v.get('byteOffset', 0)+a.get('byteOffset', 0); return np.stack([np.frombuffer(s.B, d, n, o+k*st) for k in range(a['count'])]).astype(float if d.kind == 'f' else int)
    def img(s, mat_, forca=1):
        """pintura de um material do herói, com o brilho médio anotado (para trocar a cor)"""
        m = next(m for m in s.g['materials'] if m['name'] == mat_); i = s.g['images'][s.g['textures'][m['pbrMetallicRoughness']['baseColorTexture']['index']]['source']]; v = s.g['bufferViews'][i['bufferView']]; o = v.get('byteOffset', 0); f = os.path.join(tempfile.gettempdir(), 'hero_%s_%d.jpg' % (mat_, os.getpid())); open(f, 'wb').write(s.B[o:o+v['byteLength']]); im = bpy.data.images.load(f, check_existing=False)
        x = np.empty(im.size[0]*im.size[1]*4, dtype=np.float32); im.pixels.foreach_get(x); x = x.reshape(-1, 4)[:, :3]; l = np.where(x <= .04045, x/12.92, ((x+.055)/1.055)**2.4)@np.array([.2126, .7152, .0722]); im['media'] = float(np.median(l[l > .01])); im['forca'] = forca; im.pack(); os.remove(f); return im
    def junta_(s, n): t = s.W(s.ix[n]).translation; return V((-t.x, t.y, -t.z))
    def malha(s, nome, m, fica=None, cheio=False, move=None, red=1):
        """traz uma malha do arquivo do herói; fica(p, osso) = quais pontos entram; move(p, n, pesos) = ponto novo; m = material ou função(centro da face, osso) -> material"""
        i = s.ix[nome]; p = s.g['meshes'][s.N[i]['mesh']]['primitives'][0]; at = p['attributes']; M = s.W(i); P = s.ler(at['POSITION']); U = s.ler(at['TEXCOORD_0']); I = s.ler(p['indices']).reshape(-1, 3); I = np.concatenate([I, s.cheio]) if cheio else I
        P = [M@V(q) for q in P] if 'skin' not in s.N[i] else [V(q) for q in P]; P = [V((-q.x, q.y, -q.z)) for q in P]
        if 'JOINTS_0' in at: J, W = s.ler(at['JOINTS_0']), s.ler(at['WEIGHTS_0']); PW = [{} for _ in P]; [PW[k].__setitem__(s.jn[J[k][c]], PW[k].get(s.jn[J[k][c]], 0)+W[k][c]) for k in range(len(P)) for c in range(4) if W[k][c] > 0]
        else: PW = [{'Head': 1}]*len(P)
        ch = {}; nv, V0, W0 = [], [], []   # junta os pontos repetidos nas costuras da pintura
        for k, q in enumerate(P):
            t = tuple(round(x*20000) for x in q)
            if t not in ch: ch[t] = len(V0); V0.append(q); W0.append(PW[k])
            nv.append(ch[t])
        D = [max(d, key=d.get) for d in W0]; ok = [fica is None or fica(q, d) for q, d in zip(V0, D)]; bm = bmesh.new(); F, vis = [], set()
        for t in I:
            f = [nv[k] for k in t]
            if len(set(f)) == 3 and all(ok[k] for k in f) and tuple(sorted(f)) not in vis: vis.add(tuple(sorted(f))); F.append((f, t))
        us = sorted({k for f, _ in F for k in f}); mp = {k: i for i, k in enumerate(us)}; me = bpy.data.meshes.new(nome); me.from_pydata([b_(V0[k]) for k in us], [], [[mp[k] for k in f][::1] for f, _ in F]); me.update(); uv = me.uv_layers.new(name='orig')
        for pf, (f, t) in zip(me.polygons, F):
            for li, k in zip(pf.loop_indices, t): uv.data[li].uv = (U[k][0], 1-U[k][1])
        W1 = [W0[k] for k in us]; mt = [m] if isinstance(m, str) else list(dict.fromkeys(m(V(a_(pf.center)), D[f[0]]) for pf, (f, _) in zip(me.polygons, F)))
        for x in mt: me.materials.append(MT[x])
        for pf, (f, _) in zip(me.polygons, F): pf.use_smooth = True; pf.material_index = 0 if isinstance(m, str) else mt.index(m(V(a_(pf.center)), D[f[0]]))
        if move:
            nn = [a_(v.normal) for v in me.vertices]; np_ = [move(a_(v.co), nn[i], W1[i]) for i, v in enumerate(me.vertices)]
            for v, q in zip(me.vertices, np_): v.co = b_(q)
            me.update()
        o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o); W2 = [s.corpo_w(d) for d in W1]
        if red < 1:   # menos triângulos; os pesos vêm dos pontos originais mais próximos
            kd = KDTree(len(me.vertices)); [kd.insert(v.co, i) for i, v in enumerate(me.vertices)]; kd.balance(); mods(o, ('DECIMATE', dict(ratio=red))); W3 = []
            for v in o.data.vertices:
                d = {}
                for _, i, x in kd.find_n(v.co, 3):
                    for b, y in W2[i].items(): d[b] = d.get(b, 0)+y/(x+1e-4)
                L = sorted(d.items(), key=lambda x: -x[1])[:4]; t = sum(x for _, x in L); W3.append({b: x/t for b, x in L})
            W2 = W3
        s.c.P.append((o, W2)); return o
    def corpo_w(s, d):   # os dedos já vêm dobrados: seguem a mão
        r = {}
        for k, x in d.items(): k = k if k in s.c.J else (('Left' if k.startswith('Left') or k.endswith('_l') else 'Right')+('Toes' if 'ball' in k else 'Hand') if k != 'Root' else 'Hips'); r[k] = r.get(k, 0)+x
        L = sorted(r.items(), key=lambda x: -x[1])[:4]; t = sum(x for _, x in L); return {k: x/t for k, x in L}
    def dedos(s, graus=(22, 30, 24), polegar=(10, 14, 10), abre=0):
        """devolve move(p,n,pesos) que dobra os dedos das duas mãos (a pose em T tem os dedos esticados)"""
        X = {}
        for sd, sg in (('Left', 1), ('Right', -1)):
            for dn in ('Index', 'Middle', 'Ring', 'Little', 'Thumb'):
                A = Matrix()
                for k, seg in enumerate(('Proximal', 'Intermediate', 'Distal')):
                    b = sd+dn+seg; j = s.junta_(b)
                    if dn == 'Thumb': R = Matrix.Rotation(math.radians(polegar[k])*sg, 4, V((0, 1, .25)).normalized()) if k else Matrix.Rotation(math.radians(polegar[0]), 4, V((.6*1, 0, .5*sg)).normalized())
                    else: R = Matrix.Rotation(-math.radians(graus[k])*sg, 4, V((0, 0, 1)))@(Matrix.Rotation(math.radians(abre*(1.5-('Index', 'Middle', 'Ring', 'Little').index(dn)))*-sg, 4, V((0, 1, 0))) if k == 0 else Matrix())
                    A = A@Matrix.Translation(j)@R@Matrix.Translation(-j); X[b] = A
                X[{'Index': 'index', 'Middle': 'middle', 'Ring': 'ring', 'Little': 'pinky', 'Thumb': 'thumb'}[dn]+'_04_leaf_'+sd[0].lower()] = A
        s.X = X
        def f(p, n, w):
            q = V((0, 0, 0)); t = 0
            for b, x in w.items(): q += (X[b]@p if b in X else p)*x; t += x
            return q/t
        return f
    def ponta(s, lado, dn, r=0):
        """ponta e direção do dedo já dobrado"""
        lf = {'Index': 'index', 'Middle': 'middle', 'Ring': 'ring', 'Little': 'pinky', 'Thumb': 'thumb'}[dn]+'_04_leaf_'+lado[0].lower(); A = s.X[lado+dn+'Distal']; a, b = A@s.junta_(lado+dn+'Distal'), A@s.junta_(lf); return b, (b-a).normalized()
    # ---- desenhos na pele
    def alvo(s, *obs):
        """superfície onde os desenhos são colados"""
        vs, fs = [], []
        for o in obs:
            k = len(vs); vs += [a_(v.co) for v in o.data.vertices]; fs += [[k+i for i in f.vertices] for f in o.data.polygons]
        s.bvh = BVHTree.FromPolygons(vs, fs)
    def cola(s, p, eixo): q = s.bvh.ray_cast(V(p), (V(eixo)-V(p)).normalized(), 1); return (q[0], q[1]) if q[0] else (None, None)
    def risco(s, pts, larg, m, eixo, folga=.0022, passo=.012, afina=0, par=False, nome='risco'):
        """fita colada na pele: pts = pontos fora do corpo; eixo(p) = ponto do miolo para onde olhar"""
        Q_ = []
        for a, b in zip(pts, pts[1:]):
            a, b = V(a), V(b); n = max(1, int((b-a).length/passo)); Q_ += [a.lerp(b, i/n) for i in range(n)]
        Q_.append(V(pts[-1])); H = [s.cola(q, eixo(q)) for q in Q_]; bm = bmesh.new(); ant = None; N1 = len(Q_)-1
        for i, (h, no) in enumerate(H):
            if h is None: ant = None; continue
            no = no if no.dot(Q_[i]-h) > 0 else -no; a = H[max(0, i-1)][0] or h; b = H[min(N1, i+1)][0] or h; t = (b-a); t = t.normalized() if t.length > 1e-6 else V((0, 1, 0)); l = t.cross(no).normalized(); w = larg*(1-afina*abs(2*i/N1-1)**1.5)*.5; v = []
            for sd in (-1, 1):
                q = h+l*w*sd; z = s.bvh.find_nearest(q); r = z[0] if z[0] else q; r2 = z[1] if z[0] and z[1].dot(no) > 0 else no; v.append(bm.verts.new(b_(r+r2*folga)))
            if ant: bm.faces.new((ant[0], ant[1], v[1], v[0]))
            ant = v
        if not bm.faces: bm.free(); return None
        me = bpy.data.meshes.new(nome); bm.normal_update(); bm.to_mesh(me); bm.free(); me.materials.append(MT[m]); o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o)
        for f in me.polygons:   # sempre virada para fora
            c = a_(f.center); f.use_smooth = True
            if a_(f.normal).dot(c-V(eixo(c))) < 0: f.flip()
        return (s.c.par if par else s.c.poe)(o, s.c.wb)
def molda(c, J2, S):
    """Muda as proporções de tudo o que já foi esculpido: J2 = juntas novas (só as que mudam), S = osso -> (largura x, altura y, fundo z). Vale para o lado esquerdo e é espelhado."""
    A = {b: V(q[1]) for b, q in c.J.items()}; Z = dict(A); K = {}
    for b in A:
        e = b.replace('Right', 'Left'); f = -1 if b.startswith('Right') else 1
        if e in J2: q = J2[e]; Z[b] = V((q[0]*f, q[1], q[2]))
        K[b] = V(S.get(e, S['*']))
    for o, W in c.P:
        for v, d in zip(o.data.vertices, W):
            p = a_(v.co); q = V((0, 0, 0)); t = 0
            for b, x in d.items(): e = p-A[b]; k = K[b]; q += (Z[b]+V((e.x*k.x, e.y*k.y, e.z*k.z)))*x; t += x
            v.co = b_(q/t)
        o.data.update()
    c.J = {b: (q[0], tuple(Z[b])) for b, q in c.J.items()}

# ---- mechas: pelo, cabelo e barba. Cada mecha é uma folha comprida (beirada, meio, beirada) que segue uma curva; a luz vem da superfície embaixo dela
def mechas(nome, pts, m, comp=.12, larg=.03, cai=.35, jit=.22, seg=4, seed=1, vinco=.40, var=.35, sobe=.0):
    """pts = [(ponto, direção, normal da superfície[, escala])]; cai = quanto a ponta desce; sobe = quanto o meio se levanta da superfície"""
    rd = random.Random(seed); vs, fs, me_, no_ = [], [], [], []
    for q in pts:
        p, d, n = V(q[0]), V(q[1]).normalized(), V(q[2]).normalized(); k = q[3] if len(q) > 3 else 1; d = (d+V((rd.uniform(-1, 1), rd.uniform(-1, 1), rd.uniform(-1, 1)))*jit).normalized(); c = comp*k*rd.uniform(1-var, 1+var); w = larg*k*rd.uniform(.8, 1.2); s_ = d.cross(n); s_ = s_.normalized() if s_.length > .05 else d.cross(V((0, 1, .2))).normalized(); up = s_.cross(d).normalized(); up = up if up.dot(n) >= 0 else -up; s_ = d.cross(up); o = rd.random(); b = len(vs); lado = s_*rd.uniform(-.16, .16)
        for i in range(seg+1):
            t = i/seg; z = p+(d*(t-.10)+V((0, -cai, 0))*t*t+lado*math.sin(t*PI)+up*sobe*math.sin(t*PI*.8))*c
            if i == seg: vs.append(z); me_.append((1, o, .8)); no_.append(n); continue
            r = w*(.62+.38*math.sin(min(1, t/.35)*PI/2))*(1-max(0, (t-.35)/.65)**1.7*.98); vs += [z-s_*r, z+up*r*vinco*2, z+s_*r]; me_ += [(t, o, 0), (t, o, 1), (t, o, 0)]; no_ += [(n-s_*.55).normalized(), (n*.8+up*.4).normalized(), (n+s_*.55).normalized()]
        for i in range(seg):
            a = b+3*i
            if i < seg-1: fs += [(a, a+1, a+4, a+3), (a+1, a+2, a+5, a+4)]
            else: fs += [(a, a+1, a+3), (a+1, a+2, a+3)]
        f = fs[-2*seg]; A_, B_, C_ = (vs[j] for j in f[:3])
        if (B_-A_).cross(C_-B_).dot(up) < 0: fs[-2*seg:] = [g[::-1] for g in fs[-2*seg:]]
    me = bpy.data.meshes.new(nome); me.from_pydata([b_(v) for v in vs], [], fs); me.update(); me.materials.append(MT[m]); a = me.attributes.new('mec', 'FLOAT_VECTOR', 'POINT'); n_ = me.attributes.new('nrm', 'FLOAT_VECTOR', 'POINT')
    for i in range(len(vs)): a.data[i].vector = me_[i]; n_.data[i].vector = no_[i]
    for f in me.polygons: f.use_smooth = True
    o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o); return o
def lamina(P, m, seg=9, ach=.42, ref=(0, 0, 1), barriga=.30, n=4):
    """cristal em lâmina curva: P = [(x, y, z, raio)]; engrossa até 'barriga' e afina reto até a ponta; faces lisas e facetadas"""
    r = max(p[3] for p in P); Q_ = suave([p[:3] for p in P], seg+1); bm = bmesh.new(); R = []; T = []
    for i, q in enumerate(Q_):
        t = i/seg; e = r*(.70+.30*t/barriga if t < barriga else 1-(t-barriga)/(1-barriga)); t_, u, w = quadro(Q_, i, ref)
        if i == seg: v = bm.verts.new(b_(V(q))); T.append(1); R.append([v]); continue
        R.append([bm.verts.new(b_(V(q)+(u*math.cos(a)*ach+w*math.sin(a))*e)) for a in (2*PI*k/n for k in range(n))]); T += [t]*n
    for a, b in zip(R, R[1:]):
        for k in range(n): bm.faces.new((a[k], a[(k+1) % n], b[(k+1) % n], b[k]) if len(b) > 1 else (a[k], a[(k+1) % n], b[0]))
    bm.faces.new(R[0]); bm.verts.index_update(); o = obj('lam', bm, m, False); a = o.data.attributes.new('mec', 'FLOAT_VECTOR', 'POINT')
    for i, t in enumerate(T): a.data[i].vector = (t, .5, 1)
    return o
def ponta_(p, d, comp, r, m, n=5, ach=.8, curva=(0, 0, 0)):   # cristal reto que nasce de um ponto
    p, d, k = V(p), V(d).normalized(), V(curva); return lamina([(*(p-d*r*.8), r), (*(p+d*comp*.5+k*.3), r), (*(p+d*comp+k), r)], m, 4, ach, None, .25, n)
def trancas(P, r, m, n=6, voltas=.9):
    """trança: gomos cruzados que afinam; P = pontos da linha"""
    N_ = max(5, int(sum((V(a)-V(b)).length for a, b in zip(P, P[1:]))/(r*voltas))); Q_ = suave([tuple(p) for p in P], N_); L = []
    for i, q in enumerate(Q_):
        t, u, w = quadro(Q_, i, (0, 0, 1)); e = r*(1-.45*i/N_); sg = 1 if i % 2 else -1; L.append(tubo('g', [(*(V(q)-t*e*.9+w*sg*e*.75), e*.45), (*(V(q)+w*sg*e*.35), e*.95), (*(V(q)+t*e*1.0-w*sg*e*.55), e*.40)], m, n, 4))
    return junta(L, 'tranca')
def alisa(o, f, vezes=4):
    """alisa a malha onde f(ponto) -> 0..1 (cotovelo e pulso depois do molda)"""
    me = o.data; nb = [set() for _ in me.vertices]; [(nb[e.vertices[0]].add(e.vertices[1]), nb[e.vertices[1]].add(e.vertices[0])) for e in me.edges]; K = [f(a_(v.co)) for v in me.vertices]; P = [v.co.copy() for v in me.vertices]
    for _ in range(vezes): P = [p.lerp(sum((P[j] for j in nb[i]), V((0, 0, 0)))/len(nb[i]), .6*K[i]) if K[i] and nb[i] else p for i, p in enumerate(P)]
    for v, p in zip(me.vertices, P): v.co = p
    me.update()
def casca(c0, R, az, el):
    """ponto e normal num ovo: az = graus a partir da frente (positivo = esquerda dele), el = graus para cima"""
    a, e = math.radians(az), math.radians(el); n = V((math.sin(a)*math.cos(e), math.sin(e), math.cos(a)*math.cos(e))); return V(c0)+V((n.x*R[0], n.y*R[1], n.z*R[2])), V((n.x/R[0], n.y/R[1], n.z/R[2])).normalized()
def tang(n, d, fora=.2): d = V(d); return (d-n*d.dot(n)).normalized()+n*fora   # direção d deitada na superfície, levantando 'fora'

# ---- desenho original projetado no modelo
def arte(n, luz=0): return (bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'arte', n+'.jpg'), check_existing=True), luz)
def tabela(L, x):
    """interpola numa tabela [(x, valor ou tupla)] em ordem crescente"""
    if x <= L[0][0]: return L[0][1]
    for (a, u), (b, w) in zip(L, L[1:]):
        if x <= b: t = (x-a)/(b-a); return tuple(p+(q-p)*t for p, q in zip(u, w)) if isinstance(u, tuple) else u+(w-u)*t
    return L[-1][1]
def projeta(o, im, f):
    """f(ponto, normal) -> (px, py, quanto) no desenho, ou None. O material precisa de proj=arte(...)"""
    a = o.data.attributes.get('prj') or o.data.attributes.new('prj', 'FLOAT_VECTOR', 'POINT'); W, H_ = im[0].size
    for i, v in enumerate(o.data.vertices): q = f(a_(v.co), a_(v.normal)); a.data[i].vector = (q[0]/W, 1-q[1]/H_, q[2]) if q else (0, 0, 0)
    return o
def braco_arte(E, eixo, hw, hh=((.212, .078), (.30, .070), (.463, .061), (.55, .055), (.706, .026)), yc=((.212, 1.46), (.30, 1.434), (.463, 1.441), (.55, 1.45), (.706, 1.45))):
    """braço do herói (pose em T) -> braço do desenho (caído): eixo = [(x do herói, (px, py))], hw = meia largura no desenho; E = +1 quando o braço está do lado direito da imagem"""
    def f(p):
        x = abs(p.x); a, b = tabela(eixo, x-.03), tabela(eixo, x+.03); d = V((b[0]-a[0], b[1]-a[1], 0)).normalized(); c_ = tabela(eixo, x); k = (p.y-tabela(yc, x))/tabela(hh, x)*tabela(hw, x); n = (d.y, -d.x) if E > 0 else (-d.y, d.x); return c_[0]+n[0]*k, c_[1]+n[1]*k
    return f

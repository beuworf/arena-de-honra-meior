# Alfaiataria: pano de verdade nas roupas. Cada peça nasce no corpo em T, vai para a pose de guarda do jogo (braços baixos, pernas abertas), cai com a simulação de
# tecido do Blender por cima do corpo e volta para o T (skinning ao contrário); por isso as dobras ficam certas na pose em que o jogador vê a roupa.
# As receitas (roupas.py) só anotam as peças (Arm.tunica, manga, calca, robe, mantelete, capuz, tabardo); vestir() faz tudo no fim, já sabendo cinto, bracelete e bota.
from pecas import *
from mathutils import kdtree, bvhtree
BRACO, PERNA = 50, 8   # graus da pose de guarda
def rot(eixo, g, c): return Matrix.Translation(c)@Matrix.Rotation(math.radians(g), 4, eixo)@Matrix.Translation(-V(c))
def pose(s):
    M = {b: Matrix.Identity(4) for b in s.J}
    for L, e in (('Left', 1), ('Right', -1)):
        j = lambda b: s.j(L+b); a = rot('Z', -BRACO*e, j('UpperArm'))@rot('Y', -8*e, j('UpperArm')); f = a@rot('Y', -16*e, j('LowerArm')); p = rot('Z', PERNA*e, j('UpperLeg')); q = p@rot('Z', -PERNA*.6*e, j('LowerLeg'))
        M[L+'Shoulder'] = rot('Z', -5*e, j('Shoulder')); a = M[L+'Shoulder']@a; f = M[L+'Shoulder']@f
        for b, m in (('UpperArm', a), ('LowerArm', f), ('Hand', f), ('UpperLeg', p), ('LowerLeg', q), ('Foot', q), ('Toes', q)): M[L+b] = m
    return {b: np.array(m) for b, m in M.items()}
def pontos(o): return np.array([a_(v.co)[:] for v in o.data.vertices])
def grava(o, P):
    for v, p in zip(o.data.vertices, P): v.co = b_(p)
    o.data.update()
def mistura(s, W): return np.array([sum(s.M[b]*x for b, x in w.items()) for w in W])
def aplica(B, P, volta=False): B = np.linalg.inv(B) if volta else B; return np.einsum('nij,nj->ni', B, np.c_[P, np.ones(len(P))])[:, :3]
def vizinhos(o):
    E = np.array([e.vertices[:] for e in o.data.edges]); return E
def alisa(o, X, n, k=.5):
    """média com os vizinhos (serve para pontos e pesos)"""
    E = vizinhos(o); g = np.bincount(E.ravel(), minlength=len(X)).clip(1)[:, None]
    for _ in range(n): S = np.zeros_like(X); np.add.at(S, E[:, 0], X[E[:, 1]]); np.add.at(S, E[:, 1], X[E[:, 0]]); X = X*(1-k)+S/g*k
    return X
def corpo(s):
    """corpo que segura o pano: guarda a pose e as árvores de busca"""
    if hasattr(s, 'cp'): return
    s.M = pose(s); n = len(s.P); o = s.corpo('preto', .87, 'TBPN', 9000, .013, mao=False); h = s.HD+V((0, .10, .0)); c = junta([o, esfera('cab', tuple(h+V((0, -.005, .004))), 1, 'preto', (.098, .135, .118))]); s.P = s.P[:n]; W = s.peso(c, s.wb); P = aplica(mistura(s, W), pontos(c)); grava(c, P); s.cp, s.cpW = c, W; s.kd = kdtree.KDTree(len(P)); [s.kd.insert(p, i) for i, p in enumerate(P)]; s.kd.balance()
def simula(o, pino, cols, n=36, cresce=0, massa=.25, dobra=.05, rig=12, dist=.005, grav=1, ar=1, auto=False, corte=12):
    """deixa o pano cair; pino = lista de 0..1 (1 = preso)"""
    g = o.vertex_groups.new(name='pino')
    for i, x in enumerate(pino): x > 0 and g.add([i], float(x), 'REPLACE')
    for c in cols:
        if not any(m.type == 'COLLISION' for m in c.modifiers): c.modifiers.new('col', 'COLLISION')
        c.collision.thickness_outer = .004; c.collision.thickness_inner = .03; c.collision.cloth_friction = 8; c.collision.damping = .6
    m = o.modifiers.new('pano', 'CLOTH'); t = m.settings; t.quality = 7; t.mass = massa; t.air_damping = ar; t.tension_stiffness = t.compression_stiffness = rig; t.shear_stiffness = corte; t.bending_stiffness = dobra; t.tension_damping = t.compression_damping = 8; t.shear_damping = 8; t.vertex_group_mass = 'pino'; t.shrink_min = -cresce; t.effector_weights.gravity = grav; q = m.collision_settings; q.distance_min = dist; q.collision_quality = 3; q.use_self_collision = auto; q.self_distance_min = .004
    m.point_cache.frame_start = 1; m.point_cache.frame_end = n; sc = bpy.context.scene
    for f in range(1, n+1): sc.frame_set(f)
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); P = np.array([a_(v.co)[:] for v in e.data.vertices]); o.modifiers.remove(m); sc.frame_set(1); o.vertex_groups.clear(); assert np.isfinite(P).all(), 'simulação estourou'; return P
def pesos_perto(s, o, P, n=6, k=6):
    """pesos do ponto do corpo mais perto, alisados pelo pano"""
    bn = list(s.J); ix = {b: i for i, b in enumerate(bn)}; X = np.zeros((len(P), len(bn)))
    for i, p in enumerate(P):
        for _, j, d in s.kd.find_n(p, k):
            for b, x in s.cpW[j].items(): X[i, ix[b]] += x/(d+.01)**2
    X = alisa(o, X/X.sum(1)[:, None], n); W = []
    for r in X: t = np.argsort(-r)[:4]; t = t[r[t] > .02]; q = r[t].sum(); W.append({bn[i]: float(r[i]/q) for i in t})
    return W
def rigidas(s, menos=None):
    """cintos, corpetes, braceletes e botas: o pano passa por baixo deles"""
    L = [o for o, _ in s.P if o.name.startswith('loft') and not o.get('fora') and not (menos and menos(o))]; R = []
    for o in L: b = [a_(v.co) for v in o.data.vertices]; R.append((bvhtree.BVHTree.FromPolygons(b, [p.vertices[:] for p in o.data.polygons]), np.array(b).min(0)-.004, np.array(b).max(0)+.004))
    return R
def por_baixo(s, P, R, folga=.013):
    for i, p in enumerate(P):
        ax = abs(p[0]); e = 1 if p[0] > 0 else -1
        if ax > s.UA.x+.06 and p[1] > s.UA.y-.25: c = (p[0], s.UA.y, s.UA.z)
        elif p[1] < s.UL.y-.12: t = max(0, min(1, (s.UL.y-p[1])/(s.UL.y-s.FO.y))); c = ((s.UL.x+.02+(s.FO.x-s.UL.x-.01)*t)*e, p[1], s.LL.z*t)
        else: c = (0, p[1], -.010)
        c = V(c); d = V(p)-c; r = d.length
        if r < 1e-4: continue
        for t, mn, mx in R:
            if (p < mn-.05).any() or (p > mx+.05).any(): continue
            gl = mn[1] > s.UA.y-.10   # gola: só ajeita o pano do pescoço, não puxa o ombro para dentro dela
            h = t.ray_cast(c, d/r, .4)
            if h[0] is not None and h[3]-folga < r and not (gl and r-h[3] > .018): r = max(.02, h[3]-folga); P[i] = c+d.normalized()*r
    return P
def acaba(s, o, W, P, B, R=None, tris=None, liso=1):
    P = aplica(B, P, True); P = alisa(o, P, liso, .35) if liso else P
    if R: P = por_baixo(s, P, R)
    grava(o, P)
    for f in o.data.polygons: f.use_smooth = True
    if tris:   # reduz guardando os pesos
        g = {}
        for i, w in enumerate(W):
            for b, x in w.items(): g.setdefault(b, o.vertex_groups.get(b) or o.vertex_groups.new(name=b)).add([i], x, 'REPLACE')
        q = costura(o); q and o.vertex_groups.new(name='fixo').add(q, 1, 'REPLACE'); mods(o, ('DECIMATE', dict(ratio=min(1, tris/(sum(len(p.vertices)-2 for p in o.data.polygons))), **(dict(vertex_group='fixo', invert_vertex_group=True, vertex_group_factor=8) if q else {})))); nm = {q.index: q.name for q in o.vertex_groups}; W = []
        for v in o.data.vertices: L = sorted(((nm[q.group], q.weight) for q in v.groups if q.weight > .02 and nm[q.group] != 'fixo'), key=lambda x: -x[1])[:4]; t = sum(x for _, x in L); W.append({b: x/t for b, x in L})
        o.vertex_groups.clear()
        if R: grava(o, por_baixo(s, pontos(o), R))
    s.P.append((o, W)); return o
def malha_solta(o, tira):
    """abre a malha: tira(p) = True apaga o ponto"""
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if tira(a_(v.co))], context='VERTS'); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS'); bm.to_mesh(o.data); bm.free(); o.data.update(); return o
def corta(o, p, n, limpa=True):
    """corte reto de tesoura no plano (ponto, normal do autor); limpa = joga fora o lado da normal"""
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], dist=1e-5, plane_co=b_(p), plane_no=b_(n), clear_outer=limpa); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4]); bm.to_mesh(o.data); bm.free(); o.data.update(); return o
def copia(o, P):
    c = o.copy(); c.data = o.data.copy(); bpy.context.scene.collection.objects.link(c); grava(c, P); return c
def costura(o):
    """pontos na divisa entre dois materiais"""
    d = {}
    for f in o.data.polygons:
        for v in f.vertices: d.setdefault(v, set()).add(f.material_index)
    return [v for v, k in d.items() if len(k) > 1]
def borda(o):
    c = np.zeros(len(o.data.edges), int); ix = {tuple(sorted(e.vertices)): i for i, e in enumerate(o.data.edges)}
    for f in o.data.polygons:
        for k in f.edge_keys: c[ix[tuple(sorted(k))]] += 1
    return {v for e, n in zip(o.data.edges, c) if n == 1 for v in e.vertices}
def pinta_faces(o, m, f):
    """passa para o material m as faces em que f(centro) é verdade"""
    if m not in [q.name for q in o.data.materials]: o.data.materials.append(MT[m])
    k = [q.name for q in o.data.materials].index(m)
    for p in o.data.polygons:
        if f(a_(p.center)): p.material_index = k
# ---------- peças
def camisa(s, tn, mg, R):
    """túnica e mangas numa peça só; mg = None deixa sem mangas"""
    u, l, h = s.UA, s.LA, s.HA; yc = s.UC.y; dz = -.012; k = .90; y0 = s.HI.y+(.030 if any(a[0] == 'robe' for a in s.tec) else -.05); cl = [s.cp]
    L = [((.055, y0-.03, dz), .112*k, (-.055, y0-.03, dz), .112*k, (1.05, 1, .92)), ((0, s.HI.y+.05, dz), .122*k, (0, s.CH.y, dz), .130*k, (1.12, 1, .88)), ((.085, yc-.03, dz), .137*k, (-.085, yc-.03, dz), .137*k, (1, 1.05, .90)), ((.10, yc+.05, dz-.01), .117*k, (-.10, yc+.05, dz-.01), .117*k, (1, 1, .92)), ((.12, yc-.02, dz-.05), .085*k, (.09, s.CH.y-.02, dz-.02), .08*k, 's'), ((.05, s.NE.y+.01, -.045), .064, (.15, u.y+.030, -.05), .064*k, 's'), ((.085, yc+.03, .066), .070*k, (.13, yc+.055, .035), .055*k, (1, .85, .7), 's'), ((0, s.NE.y-.02, -.042), .066, (0, s.NE.y+.08, -.034), .062)]
    x1 = u.x+.012
    if mg:
        m, tr, r0, r1, xf, cai, dob = mg; x1 = xf or h.x-.02; xm = l.x; lg = x1+.02; q = lambda a, ra, b, rb, d0=0, d1=0: L.append(((a, u.y-d0, u.z), ra, (b, u.y-d1, u.z), rb, 's')); r0 = r0*.92 if cai else r0; curta = bool(xf) and not cai; q(u.x+.005, r0*(1.02 if curta else .98), min(xm, lg), r0*(.96 if curta else .80))
        if lg > xm: q(xm, r0*(.96 if curta else .80), lg, r1*(1.15 if curta else .92)) if not cai else (q(xm-.03, r0*.82, lg, r1+cai*.9, 0, cai*.60))
    o = carne('camisa', L, tn[0], .0118, 5, 30000); [corta(o, (e*x1, 0, 0), (e, 0, 0)) for e in (-1, 1)]; corta(o, (0, y0, 0), (0, -1, 0)); corta(o, (0, s.NE.y+.004, -.034), (0, 1, .36))
    if mg:
        xs = u.x-.050; [corta(o, (e*xs, u.y+.05, 0), (e, .30, 0), False) for e in (-1, 1)]; tr and [corta(o, (e*(x1-.020), 0, 0), (e, 0, 0), False) for e in (-1, 1)]; pinta_faces(o, m, lambda c: (abs(c.x)-xs)+.30*(c.y-u.y-.05) > 0); tr and pinta_faces(o, tr, lambda c: abs(c.x) > x1-.020)
    if getattr(s, 'aberta', None): x = .078; [corta(o, (e*x, 0, 0), (e, 0, 0), False) for e in (-1, 1)]; xs = s.UA.x-.050; pinta_faces(o, s.aberta, lambda c: (abs(c.x) > x or c.z < -.03) and (not mg or (abs(c.x)-xs)+.30*(c.y-s.UA.y-.05) <= 0))   # túnica de baixo aparece só na frente
    W = s.peso(o, s.wb); P0 = pontos(o); B = mistura(s, W); b = borda(o)
    solta = mg and mg[5]; pino = [(1 if i in b and not (solta and abs(p[0]) > s.LA.x) else .0) for i, p in enumerate(P0)]; pino = [max(x, .8*(1-sm(0, .035, abs(p[1]-(s.HI.y+.075))))*(abs(p[0]) < .25)) for x, p in zip(pino, P0)]
    
    if solta: fora = lambda o: min(abs(a_(v.co).x) for v in o.data.vertices) > l.x-.05; L = [(q, w) for q, w in s.P if q.name.startswith('loft') and fora(q)]; cl += [copia(q, aplica(mistura(s, w), pontos(q))) for q, w in L]; R = rigidas(s, fora)   # manga larga cai por cima do bracelete
    grava(o, aplica(B, P0)); P = simula(o, pino, cl, 30, .045 if not solta else .03, dobra=.03, grav=.55 if not solta else .8); c = copia(o, P); acaba(s, o, W, P, B, R, 5600 if mg else 2600); return c
def calcas(s, m, b, R):
    n = len(s.P); o = s.corpo(m, b*1.03, 'P', 26000, .0125, mao=False); s.P = s.P[:n]; c = s.HI.y; o = junta([o]); malha_solta(o, lambda p: p.y < s.FO.y+.05 or p.y > c-.03); W = s.peso(o, s.wb); P0 = pontos(o); B = mistura(s, W); bd = borda(o); grava(o, aplica(B, P0)); P = simula(o, [1 if i in bd else 0 for i in range(len(P0))], [], 24, .05, dobra=.03, grav=.5); acaba(s, o, W, P, B, R, 2600)
def saia(s, m, tr, comp, r, abre, dob, amp, vao, y0, rasgo, seed, saia_, x, cols, nu=88, nv=24):
    y0 = y0 or s.HI.y+.075; g = math.radians(vao); rd = random.Random(seed); nu = nu if comp > .3 else 72; nv = max(8, int(nv*min(1, .35+comp))); fz = [rd.uniform(.7, 1.3) for _ in range(40)]; nd = int(dob*1.7)
    def f(u, v):
        a = g+(2*PI-2*g)*u; w = a*nd+.9*math.sin(a*2+seed); q = r*.93+abre*.72*v**1.1+(amp*1.5)*math.sin(w)*fz[int(a/2/PI*nd) % 40]*(.10+.90*v**.8); return (math.sin(a)*(q*x+.052*sm(0, .11, comp*v)*(1-.45*v)), y0-comp*v, math.cos(a)*(q*.92+.016*sm(0, .11, comp*v))-.008)
    o = pano('saia', f, nu, nv, m, 0, rasgo, seed) if not rasgo else rasgada('saia', f, nu, nv, m, rasgo, seed); W = s.peso(o, lambda p: s.wb(p, saia_)); P0 = pontos(o); B = mistura(s, W); pino = [1 if p[1] > y0-.012 else 0 for p in P0]; grava(o, aplica(B, P0)); P = simula(o, pino, [s.cp]+cols, 34, .0, massa=.35, dobra=.08, rig=15, dist=.013)
    # pregas caídas na metade de trás (a simulação alisa o pano nas pernas, e é o lado que o jogador mais vê)
    if comp > .2:
        for i in range(len(P)):
            u, v = (i % (nu+1))/nu, (i//(nu+1))/nv; a = g+(2*PI-2*g)*u; b = sm(.25, -.45, math.cos(a))*sm(.04, .55, v); w = a*10+.8*math.sin(a*3+seed)
            d = b*(.013+.024*math.sin(w)*(.75+.25*math.sin(a*4+seed))+.005*math.sin(w*2.3+1)); P[i] = P[i]+np.array((math.sin(a)*d, 0, math.cos(a)*d))
    c = copia(o, P); acaba(s, o, W, P, B, None, None, 1); H = s.__dict__.get('bordas_', {}).get(m)
    if H:   # barra e beiradas da frente bordadas
        def mk(i):
            u, v = (i % (nu+1))/nu, (i//(nu+1))/nv; a = g+(2*PI-2*g)*u; dh = (1-v)*comp if not rasgo else 9; df = min(u, 1-u)*(2*PI-2*g)*(r+abre*v) if vao else 9; L = a*(r+abre*.9)
            if df < H*1.05 and dh > H: return (v*comp/H, df/H, 1)
            return (L/H, dh/H, 0 if df < H else 1)
        from detalhes import marca; marca(o, mk)
    if tr and H: o.data.materials.append(MT[tr]); fio(s, o, W, [nv*(nu+1)+i for i in range(nu+1)], tr); vao and [fio(s, o, W, [j*(nu+1)+k for j in range(2, nv+1)], tr) for k in (0, nu)]
    elif tr:
        nfl = (nu if not rasgo else nu)
        for i, pl in enumerate(o.data.polygons):
            j, k = divmod(i, nu)
            if j >= nv-1 or (vao and k in (0, nu-1)): pl.material_index = 1
        o.data.materials.append(MT[tr]); fio(s, o, W, [nv*(nu+1)+i for i in range(nu+1)], tr)
    return c
def rasgada(nome, f, nu, nv, m, rasgo, seed):
    """barra em trapos: rasgos fundos em bicos, sem encolher as colunas"""
    rd = random.Random(seed); d = []; i = 0
    while len(d) <= nu: n = rd.randint(4, 8); fd = rd.uniform(.35, 1)*rasgo; d += [1-fd*(1-abs(2*(j/n)-1))**1.0 if rd.random() < 2 else 1 for j in range(n)]
    return pano(nome, lambda u, v: f(u, v*d[int(round(u*nu))]), nu, nv, m, 0, 0, seed)
def fio(s, o, W, idx, m, r=.0045):
    """cordão fino na beirada, com os pesos do próprio pano"""
    P = [a_(o.data.vertices[i].co) for i in idx]; t = tubo('fio', [(*p, r) for p in P], m, 4, tampa=False); w = []
    for i in idx: w += [dict(W[i])]*4
    s.P.append((t, w[:len(t.data.vertices)]))
def capinha(s, m, tr, comp, rasgo, b, cols):
    """capinha nos ombros: cai em volta do pescoço por cima dos braços baixos"""
    nu, nv = 84, 13; y = s.UA.y+.115; L = (.125+comp*1.15)*b; rd = random.Random(5); d = [1-rasgo*(rd.random() if i % 3 else .1) for i in range(nu+1)]; d[-1] = d[0]
    def f(u, v): a = 2*PI*u; v = v*d[int(round(u*nu))]; e = L*v; w = 1+.05*math.sin(a*13+.8*math.sin(a*3))*v; return (math.sin(a)*(.092+e*.88*(1+.10*abs(math.sin(a))))*w, y+.012*math.cos(a*2)+.022*max(0, -math.cos(a))-.34*e-.022*(math.cos(a) > 0)*math.cos(a), math.cos(a)*(.090+e*.72)*w-.036)
    o = pano('capinha', f, nu, nv, m, 0); H = s.__dict__.get('bordas_', {}).get(m)
    if H:
        from detalhes import marca; marca(o, lambda i: ((i % (nu+1))/nu*round(6.283*(.092+L*.88)/H), (1-(i//(nu+1))/nv)*L/H, 0 if rasgo else 1))
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bm.to_mesh(o.data); bm.free(); P0 = pontos(o); mx = P0[:, 1].max(); pino = [1 if math.hypot(p[0], (p[2]+.036)) < .098 else 0 for p in P0]
    P = simula(o, pino, [s.cp]+cols, 40, .0, massa=.3, dobra=.06, rig=12, dist=.007); W = pesos_perto(s, o, P, 10); B = mistura(s, W)
    if tr: o.data.materials.append(MT[tr]); [setattr(p, 'material_index', 1) for i, p in enumerate(o.data.polygons) if i >= nu*(nv-1) and not H]
    acaba(s, o, W, P, B, None, None, 1)
    if tr and not rasgo: PP = pontos(o); b = [i for i in borda(o) if math.hypot(PP[i][0], PP[i][2]+.036) > .125]; b.sort(key=lambda i: math.atan2(PP[i][0], PP[i][2]+.036)); len(b) > 20 and fio(s, o, W, b+b[:1], tr, .0048)
    return o
def capuzes(s, m, tr, ab, folga, ponta):
    """capuz macio: boca em arco solta em volta do rosto, bico caído atrás e pregas no pescoço"""
    h = s.h; k = folga; nu, nv = 40, 34; g = math.radians(ab)
    # corte: u vai de uma beirada à outra passando por trás; v sobe do pescoço até o alto da cabeça
    def f(u, v):
        t = -.155+.3345*v; gt = g*.92*max(0, 1-(max(0, t+.005)/.066)**2)**.5; a = gt+(2*PI-2*gt)*u; al = max(0, 1-(max(0, t-.03)/.150)**2.2)**.5 if t > .03 else 1; bx = (.121-.010*sm(-.06, -.15, t))*k; bz = (.138-.016*sm(-.04, -.15, t))*k; at = max(0, -math.cos(a)); fr = sm(math.cos(gt*.8+.95), math.cos(gt), math.cos(a)); prega = .005*math.sin(a*9+t*22)*sm(.0, -.10, t)
        return (math.sin(a)*(bx*al+prega), h.y+t+.012*fr*sm(-.02, .12, t), h.z-.006+math.cos(a)*(bz*al+prega)+fr*.034*sm(-.13, .02, t)*(1-sm(.10, .165, t))-ponta*.55*at**3*sm(.02, .12, t)*al**.5)
    o = pano('capuz', f, nu, nv, m, 0); H = s.__dict__.get('bordas_', {}).get(m)
    if H: from detalhes import marca; marca(o, lambda i: ((i//(nu+1))/nv*.34/(H*.72), min((i % (nu+1))/nu, 1-(i % (nu+1))/nu)*.62/(H*.72), 1))
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.0012)
    # fecha o vão no alto da testa: a boca vira um arco
    bm.to_mesh(o.data); bm.free(); W = s.peso(o, lambda p: {'Head': sm(h.y-.15, h.y-.05, p.y), 'Neck': .6*(1-sm(h.y-.15, h.y-.05, p.y)), 'UpperChest': .4*(1-sm(h.y-.15, h.y-.05, p.y))}); P0 = pontos(o); bd = borda(o); B = mistura(s, W); P = simula(o, [1 if i in bd else .12 for i in range(len(P0))], [s.cp], 26, .05, dobra=.05, grav=.6, dist=.008); acaba(s, o, W, P, B, None, None, 1)
    bd = [i for i, p in enumerate(P0) if i in bd and p[1] > h.y-.150]; bd.sort(key=lambda i: math.atan2(P0[i][0], h.y+.02-P0[i][1])); fio(s, o, W, bd, tr or m, .0065)
    return o
def frente(s, m, tr, larg, comp, atras, rasgo, cols):
    for sg in ((1, -1) if atras else (1,)):
        nu, nv = 14, 22; rd = random.Random(4); d = [1-rasgo*(rd.random() if i % 2 else .2) for i in range(nu+1)]
        f = lambda u, v, sg=sg: ((u-.5)*(larg+.05*v)*(1 if sg > 0 else -1), s.HI.y+.075-comp*v*d[int(round(u*nu))], sg*(.156+.030*v)-.008+sg*.009*math.cos((u-.5)*15)*(.3+v)); o = pano('tabardo', f, nu, nv, m, 0); W = s.peso(o, lambda p: s.wb(p, .3)); P0 = pontos(o); B = mistura(s, W); pino = [1 if p[1] > s.HI.y+.06 else 0 for p in P0]; grava(o, aplica(B, P0)); P = simula(o, pino, [s.cp]+cols, 30, 0, massa=.35, dobra=.10, rig=15, dist=.018)
        H = s.__dict__.get('bordas_', {}).get(m); E = s.__dict__.get('embs_', {}).get('tabardo')
        if H or E:
            from detalhes import marca; H_ = H or .04; lg = larg+.03
            if H and not rasgo: marca(o, lambda i: (lambda u, v: ((v*comp/H_, min(u, 1-u)*lg/H_, 1) if min(u, 1-u)*lg < H_*.6 and (1-v)*comp > H_ else (u*lg/H_, (1-v)*comp/H_, 1)))((i % (nu+1))/nu, (i//(nu+1))/nv) if not E or (i//(nu+1))/nv > .55 else (0, 2, 0))
            if E: marca(o, lambda i: (.5+((i % (nu+1))/nu-.5)*lg/E[0], .5+(E[1]-(i//(nu+1))/nv*comp)/E[0], 1), 'emb')
            if tr: w_ = W; ix = [nv*(nu+1)+i for i in range(nu+1)]
        if tr and not rasgo: o.data.materials.append(MT[tr]); [setattr(p, 'material_index', 1) for i, p in enumerate(o.data.polygons) if not H and (i % nu in (0, nu-1) or i >= nu*(nv-1))]
        acaba(s, o, W, P, B, None, None, 1)
        if tr and not rasgo: [fio(s, o, W, ix, tr, .0042) for ix in ([nv*(nu+1)+i for i in range(nu+1)], [j*(nu+1) for j in range(2, nv+1)], [j*(nu+1)+nu for j in range(2, nv+1)])]
# ---------- anotações e montagem
class Alfaiate:
    def anota(s, *a): s.__dict__.setdefault('tec', []).append(a)
    def bordar(s, **k): s.__dict__.setdefault('bordas_', {}).update(k)   # pano='largura da faixa bordada' (o desenho vem do material: bord)
    def emblema(s, onde, tam, alt): s.__dict__.setdefault('embs_', {})[onde] = (tam, alt)   # 'capa' ou 'tabardo': tamanho e distância do centro até o alto da peça
    def tunica(s, m, tr=None, b=.99): s.anota('tunica', m, tr, b)
    def manga(s, m, tr=None, r0=.085, r1=.060, x1=None, cai=0, dob=.004): s.anota('manga', m, tr, r0, r1, x1, cai, dob)
    def calca(s, m, b=.95): s.anota('calca', m, b)
    def robe(s, m, tr=None, comp=.80, r=.150, abre=.20, dob=9, amp=.014, vao=0, y0=None, rasgo=0, seed=1, nu=36, saia=.5, x=1.05): s.anota('robe', m, tr, comp, r, abre, dob, amp, vao, y0, rasgo, seed, saia, x)
    def mantelete(s, m, tr=None, comp=.14, rasgo=0, b=1): s.anota('mantelete', m, tr, comp, rasgo, b)
    def capuz(s, m, tr=None, ab=58, folga=1.0, ponta=.05, manto=True, comp=.14, mt=None): s.anota('capuz', m, tr, ab, folga, ponta); manto and s.mantelete(mt or m, tr, comp)
    def tabardo(s, m, tr, larg=.17, comp=.50, atras=True, rasgo=0): s.anota('tabardo', m, tr, larg, comp, atras, rasgo)
    def vestir(s):
        T = getattr(s, 'tec', [])
        if not T: return
        t0 = time.time(); corpo(s); R = rigidas(s); g = lambda n: [a[1:] for a in T if a[0] == n]; tn, mg, cols = g('tunica'), g('manga'), []
        for a in g('calca'): calcas(s, *a, R)
        por = [camisa(s, tn[0], mg[0] if mg else None, R)] if tn else []; go = [copia(o, aplica(mistura(s, W), pontos(o)+(np.array([a_(v.normal)[:] for v in o.data.vertices])*.012 if o.get('fora') else 0))) for o, W in s.P if o.name.startswith(('ga', 'loft')) and a_(o.data.vertices[0].co).y > s.UA.y-.02 and a_(o.data.vertices[0].co).y < s.HD.y]
        for a in sorted(g('robe'), key=lambda a: a[3]): cols = [saia(s, *a, cols)]
        for a in g('tabardo'): frente(s, *a, cols)
        for a in g('mantelete'): capinha(s, *a, por+go)
        for a in g('capuz'): capuzes(s, *a)
        ok = {o.name for o, _ in s.P}; [bpy.data.objects.remove(o) for o in bpy.data.objects[:] if o.name not in ok]   # o que sobra sujaria a sombra da pintura
        print('PANO', s.nome, round(time.time()-t0, 1), 's', sum(len(o.data.polygons) for o, _ in s.P), 'faces')

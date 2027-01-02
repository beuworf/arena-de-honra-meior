# Acabamento das roupas dos heróis: peças presas na superfície já vestida (fitas, fivelas, rebites, filigrana) e os objetos de cada classe (chaves, livro, frascos, cordas…).
# Tudo entra depois da costura (Arm.depois), na pose T: sonda() acha o ponto da roupa por fora e copia os pesos dele, então a peça acompanha o movimento.
# Coordenada q = (onde, ângulo, altura): 'T' tronco (0 = frente, 90 = esquerda do boneco; altura em y), 'C' cabeça (ângulo, y), 'B' braço esquerdo (0 = frente, 90 = cima; altura = x), 'P' perna esquerda (0 = frente, 90 = lado de fora; y),
# 'O' ombro esquerdo (0 = frente, 90 = fora; elevação em graus), 'X+'/'X-' volta do boldrié por cima do ombro esquerdo/direito (0 = ombro, 90 = frente, 180 = quadril; desvio de lado).
from pecas import *
from mathutils import bvhtree
PAD = os.path.join(AQUI, 'padroes')
def desenho(n):
    n += '.png'; i = bpy.data.images.get(n) or bpy.data.images.load(os.path.join(PAD, n)); i.colorspace_settings.name = 'Non-Color'; return i
def marca(o, f, nome='brd'):
    """grava um vetor por ponto: f(i) -> (u, v, quanto)"""
    a = o.data.attributes.get(nome) or o.data.attributes.new(nome, 'FLOAT_VECTOR', 'POINT')
    for i, d in enumerate(a.data): d.vector = f(i)
    return o
tr_ = lambda n: n.replace('Left', '§').replace('Right', 'Left').replace('§', 'Right')
class Detalhe:
    def depois(s, f): s.__dict__.setdefault('dep', []).append(f); return f
    def arremate(s):
        for f in getattr(s, 'dep', []): f()
    def par2(s, f):
        """faz de um lado e espelha no outro"""
        k = len(s.P); f()
        for o, W in s.P[k:]: s.P.append((esp(o), [{tr_(b): x for b, x in w.items()} for w in W]))
    def arvores(s, so=None, menos='fr|fio|manto|pf|pg|cr$|capa$|bl$|bc$|bb$'):
        import re; A = s.__dict__.setdefault('_arv', {}); R = []
        for o, W in s.P:
            n = o.name.split('.')[0]
            if re.match(menos, n) or (so and not re.match(so, n)) or o.get('solto'): continue
            if o.name not in A: P = [a_(v.co) for v in o.data.vertices]; A[o.name] = (bvhtree.BVHTree.FromPolygons(P, [p.vertices[:] for p in o.data.polygons]), P, [p.vertices[:] for p in o.data.polygons], W)
            R.append(A[o.name])
        return R
    def sonda(s, q, so=None):
        w, a, h = q[:3]; a = math.radians(a)
        if w == 'T': c = V((0, h, -.010)); d = V((math.sin(a), 0, math.cos(a)))
        elif w == 'C': c = V((0, h, s.h.z-.004)); d = V((math.sin(a), 0, math.cos(a)))
        elif w == 'B': t = (h-s.UA.x)/(s.HA.x-s.UA.x); c = V((h, s.UA.y+(s.HA.y-s.UA.y)*t, s.UA.z+(s.HA.z-s.UA.z)*t)); d = V((0, math.sin(a), math.cos(a)))
        elif w == 'O': e = math.radians(h); c = s.UA+V((.035, .03, .002)); d = V((math.cos(e)*math.sin(a), math.sin(e), math.cos(e)*math.cos(a)))
        elif w[0] == 'X': g = 1 if w == 'X+' else -1; u = V((.62*g, .785, 0)); c = V((0, s.UC.y-.05, -.010))+V((.785*g, -.62, 0))*h; d = u*math.cos(a)+V((0, 0, 1))*math.sin(a)
        else: t = max(0, min(1, (s.UL.y-h)/(s.UL.y-s.FO.y))); c = V((s.UL.x+.02+(s.FO.x-s.UL.x-.012)*t, h, s.LL.z*min(1, t*2)+(s.FO.z-s.LL.z)*max(0, t*2-1))); d = V((math.sin(a), 0, math.cos(a)))
        R = .6 if w in ('T', 'X+', 'X-') else .24 if w in 'PB' else .32; m = None
        for t, P, F, W in s.arvores(so):
            r = t.ray_cast(c+d*R, -d, R); k = 0
            while w[0] == 'X' and r[0] is not None and k < 9 and sum(x for b, x in W[F[r[2]][0]].items() if 'Arm' in b or 'Shoulder' in b) > .55: q_ = r[0]-d*.002; r = t.ray_cast(q_, -d, max(.001, (q_-c).length)); r = (*r[:3], (r[0]-c-d*R).length) if r[0] is not None else r; k += 1   # o boldrié passa por baixo da ombreira
            if w == 'P' and r[0] is not None and r[0].x < .006:   # a outra perna não conta
                e = (c.x-.006)/max(1e-6, -d.x); r = t.ray_cast(c+d*e, -d, e); r = (*r[:3], R-e+r[3]) if r[0] is not None else r
            if r[0] is not None and (m is None or r[3] < m[0]): i = min(F[r[2]], key=lambda i: (P[i]-r[0]).length); n = V(r[1]); m = (r[3], V(r[0]), -n if n.dot(d) < 0 else n, W[i])
        if m is None: return (c+d*.10, d, s.wb(c+d*.10))
        n = (m[2]+d*.6).normalized(); return (m[1], n, m[3])   # normal um pouco alisada, para a faceta não aparecer
    def caminho(s, L, n=None, so=None):
        """pontos na superfície ao longo das coordenadas"""
        n = n or 4*(len(L)-1)+1; w = L[0][0]; return [s.sonda((w, *p), so) for p in suave([q[1:3] for q in L], n)]
    def fita(s, L, m, larg=.03, esp_=.006, n=None, so=None, sobe=.001, per=None, lisa=True):
        """tira chata colada na roupa; leva a medida para o pesponto (material com bord=('b_ponto', …))"""
        C = s.caminho(L, n, so); P = [c[0] for c in C]; N = [c[1] for c in C]
        if lisa: 
            for _ in range(2): P = [P[0]]+[(P[i-1]+P[i]*2+P[i+1])/4 for i in range(1, len(P)-1)]+[P[-1]]; P = [p+n_*max(0, (c[0]-p).dot(n_)) for p, n_, c in zip(P, N, C)]; N = [N[0]]+[((N[i-1]+N[i]*2+N[i+1])).normalized() for i in range(1, len(N)-1)]+[N[-1]]
        bm = bmesh.new(); R = []; A = []; W = []; u = 0
        for i, (p, q) in enumerate(zip(P, N)):
            t = (P[min(len(P)-1, i+1)]-P[max(0, i-1)]).normalized(); w = q.cross(t).normalized(); u += (p-P[i-1]).length if i else 0; l = larg/2
            R.append([bm.verts.new(b_(v)) for v in (p-w*l-q*.004, p-w*l*.96+q*(esp_*.7+sobe), p+q*(esp_+sobe), p+w*l*.96+q*(esp_*.7+sobe), p+w*l-q*.004)]); A += [(u/(per or larg), x, 1) for x in (0, .02, .5, .98, 1)]; W += [C[i][2]]*5
        for a, b in zip(R, R[1:]):
            for k in range(4): bm.faces.new((a[k], a[k+1], b[k+1], b[k]))
        bm.faces.new(R[0]); bm.faces.new(R[-1]); o = obj('fita', bm, m); marca(o, lambda i: A[i]); s.P.append((o, W)); return o
    def cordao(s, L, m, r=.005, n=None, so=None, sobe=.0, lados=5):
        C = s.caminho(L, n, so); o = tubo('cord', [(*(p+q*(r*.5+sobe)), r) for p, q, _ in C], m, lados); W = [c[2] for c in C for _ in range(lados)]; s.P.append((o, W)); return o
    def em(s, o, q, gira=0, off=0, so=None, w=None, x=0, y=0, prumo=0):
        """põe um objeto (x = lado, y = cima, z = para fora) no ponto q; prumo = 1 deixa pendurado reto"""
        p, n, W = s.sonda(q, so) if isinstance(q[0], str) else q; n = V((n.x, 0, n.z)).normalized() if prumo else n; u = V((0, 1, 0)) if abs(n.y) < .9 else V((0, 0, -1)); u = (u-n*u.dot(n)).normalized(); l = u.cross(n); M = Matrix(((l.x, u.x, n.x, 0), (l.y, u.y, n.y, 0), (l.z, u.z, n.z, 0), (0, 0, 0, 1)))
        poe(o, Matrix.Translation(p+n*off)@M@Matrix.Rotation(math.radians(gira), 4, 'Z')@TM((x, y, 0))); s.P.append((o, [dict(w or W)]*len(o.data.vertices))); o['solto'] = 1; return o
    def aneis(s, w, h, m, larg=.022, n=20, giro=0, esp_=.005, so=None, incl=0):   # tira que dá a volta inteira (bota, bracelete, coxa)
        return s.fita([(w, giro+360*k/8, h+incl*math.sin(math.radians(360*k/8))) for k in range(9)], m, larg, esp_, n, so)
    def boldrie(s, lado, m, fiv=None, larg=.042, desvio=0, fq=118):
        w = 'X+' if lado > 0 else 'X-'; s.fita([(w, 360*k/12, desvio) for k in range(13)], m, larg, .006, 34); fiv and s.fivelinha((w, fq, desvio), fiv, larg/.030, 52*lado)
    def rebites(s, Q, m, r=.006, so=None): [s.em(torno('reb', [(r, -.001), (r*.72, r*.55), (0, r*.8)], m, 7), q, 0, 0, so)for q in Q]
    def fivelinha(s, q, m, e=1, gira=0, so=None, w=None, lingua='fino'):
        a, b = .019*e, .016*e; o = junta([tubo('fv', [(-a, -b, 0, .0042*e), (a, -b, 0, .0042*e), (a, b, 0, .0042*e), (-a, b, 0, .0042*e), (-a, -b, 0, .0042*e)], m, 5, ref=(0, 0, 1)), tubo('fl', [(-a, 0, .003, .003*e), (0, 0, .007*e, .003*e), (a, 0, .004, .002*e)], m, 4)]); return s.em(o, q, gira, .008*e, so, w)
    # ---- fivela grande do cinto: placa lapidada com moldura, e um relevo da classe
    def placa(s, m, tr, rel=None, e=1, y=None, forma=8, mr=None, alt=1, off=.010):
        y = y or s.HI.y+.075; g = PI/forma; F = lambda r: [(math.sin(2*PI*k/forma+g)*r*1.12, math.cos(2*PI*k/forma+g)*r*alt) for k in range(forma)][::-1]; L = [prisma('pl', F(.050*e), .020, m, TM((0, 0, 0)), .004)]; q = F(.050*e); L.append(tubo('plm', [(*p, .008, .0062*e) for p in q+[q[0]]], tr, 5, ref=(0, 0, 1)))
        for p, t in (rel or []): L.append(prisma('plr', [(x*e, z*e) for x, z in p], t, mr or tr, TM((0, 0, .012)), .0016))
        o = junta(L, 'placa'); return s.em(o, ('T', 0, y), 0, off, None, {'Hips': 1})
# ---------- objetos (nascem pendurados na origem: y para baixo, z = para fora)
def elos(p0, p1, m, e=.007, n=None):
    """corrente de elos achatados"""
    a, b = V(p0), V(p1); d = b-a; n = n or max(2, int(d.length/(e*1.9))); L = []
    for i in range(n):
        c = a+d*((i+.5)/n); k = [(math.cos(t)*e*(.55), math.sin(t)*e*1.15, 0) for t in (2*PI*j/6 for j in range(7))]; Mx = Matrix.Translation(c)@d.to_track_quat('Y', 'Z').to_matrix().to_4x4()@Matrix.Rotation(PI/2*(i % 2), 4, 'Y'); L.append(tubo('elo', [(*(Mx@V(q)), e*.26) for q in k], m, 4, tampa=False))
    return junta(L, 'corr')
def argola(m, r=.016, g=.0035, p=(0, 0, 0), n=10): return tubo('arg', [(p[0]+math.sin(a)*r, p[1]+math.cos(a)*r, p[2], g) for a in [2*PI*k/n for k in range(n+1)]], m, 5, ref=(0, 0, 1), tampa=False)
def chaves(m, tr):
    L = [argola(tr, .024, .0035, (0, -.020, .006))]
    for i, (g, c) in enumerate(((-16, .088), (3, .105), (20, .080))):
        K = [tubo('ch', [(0, -.030, 0, .004), (0, -c, 0, .004)], m, 5), argola(m, .012, .0038, (0, -.022, 0), 8)]+[prisma('dt', [(0, 0), (.018, 0), (.018, -.008), (0, -.008)], .006, m, TM((0, -c+.006+.014*k, 0)), 0) for k in range(2)]; L.append(poe(junta(K), TM((0, -.030, .008+.005*i), y=12*i, z=g)))
    return junta(L, 'chaves')
def berrante(m, tr, e=1):
    P = [(-.075, .0, .008, .005), (-.055, -.040, .014, .010), (-.015, -.066, .020, .016), (.035, -.064, .024, .023), (.080, -.036, .026, .031)]; o = tubo('ber', P, m, 9, 9); A = [torno('ba', [(r, -.005), (r+.004, 0), (r, .005)], tr, 10, p, eixo=d) for r, p, d in ((.031, (.079, -.037, .026), (1, .7, 0)), (.019, (-.008, -.067, .0205), (1, -.15, 0)), (.008, (-.068, -.014, .010), (.5, -1, 0)))]
    return poe(junta([o]+A+[tubo('bc', [(-.066, -.012, .010, .0035), (-.02, .030, .006, .0035), (.072, -.022, .024, .0035)], 'couro', 4, 7)], 'ber'), TM(e=e))
def livro(m, tr, pag='osso', e=1, rel=None):
    L = [prisma('pg', [(-.036, -.050), (.038, -.050), (.038, .050), (-.036, .050)], .026, pag, TM((0, -.065, .020)), .002)]+[prisma('cp', [(-.042, -.056), (.043, -.056), (.043, .056), (-.042, .056)], .007, m, TM((0, -.065, z)), .002) for z in (.005, .036)]+[prisma('lb', [(-.046, -.056), (-.038, -.056), (-.038, .056), (-.046, .056)], .034, m, TM((0, -.065, .0205)), .003)]
    L += [prisma('cn', [(0, 0), (x*.018, 0), (0, z*.020)], .010, tr, TM((-.0405*-x if x < 0 else .043, -.065-z*.056, .0365)), .001) if False else esfera('cn', (x*.036, -.065+z*.049, .039), .0065, tr, (1, 1, .6), 1) for x in (-1, 1) for z in (-1, 1)]+[prisma('fc', [(-.008, -.009), (.014, -.009), (.014, .009), (-.008, .009)], .044, tr, TM((.036, -.065, .0205)), .002)]
    L += [prisma('rl', p, .008, tr, TM((-.002, -.065, .0395)), .001) for p in (rel or [[(0, .022), (.018, 0), (0, -.022), (-.018, 0)]])]+[tubo('al', [(x, .012, .012, .004), (x, -.02, .002, .004)], m, 4) for x in (-.022, .022)]
    return poe(junta(L, 'livro'), TM(e=e))
def rolo(m='osso', tr='couro', c=.11, r=.014, selo=None):   # pergaminho enrolado, deitado
    L = [torno('ro', [(r*.35, -c/2+.004), (r*.9, -c/2), (r, -c/2+.004), (r, c/2-.004), (r*.9, c/2), (r*.35, c/2-.004)], m, 9, eixo=(1, 0, 0)), torno('rt', [(r+.0005, -.008), (r+.003, -.005), (r+.003, .005), (r+.0005, .008)], tr, 9, eixo=(1, 0, 0))]
    if selo: L.append(torno('se', [(.011, 0), (.010, .005), (0, .005)], selo, 9, (0, 0, r), eixo=(0, 0, 1)))
    return junta(L, 'rolo')
def frasco(vidro, tr, e=1, gordo=1, rolha='couro'):
    L = [torno('fr', [(0, -.085), (.016*gordo, -.084), (.022*gordo, -.072), (.022*gordo, -.050), (.009, -.034), (.009, -.020), (.0115, -.018)], vidro, 9, (0, 0, .024)), torno('fa', [(.0095, -.034), (.0135, -.031), (.0135, -.026), (.0095, -.024)], tr, 9, (0, 0, .024)), torno('fo', [(.008, -.019), (.010, -.008), (0, -.007)], rolha, 7, (0, 0, .024)), tubo('ft', [(-.010, -.030, .024, .0028), (0, .006, .010, .0028), (.010, -.030, .024, .0028)], 'couro', 4, 6)]; return poe(junta(L, 'fras'), TM(e=e))
def adaga(lam, tr, cabo='couro', c=.13, bainha=None, e=1):   # cabo para cima, ponta para baixo
    L = [prisma('ld', [(-.011, 0), (.011, 0), (.010, -c*.72), (0, -c), (-.010, -c*.72)], .009 if not bainha else .018, bainha or lam, TM((0, 0, .012)), .003), prisma('lg', [(-.026, -.004), (.026, -.004), (.022, .007), (-.022, .007)], .016, tr, TM((0, .002, .012)), .003), tubo('lc', [(0, .008, .012, .0085), (0, .030, .012, .0095), (0, .055, .012, .008)], cabo, 6), esfera('lp', (0, .061, .012), .0115, tr, sub=1)]
    if bainha: L += [prisma('lb', [(-.014, -.006), (.014, -.006), (.014, -.020), (-.014, -.020)], .022, tr, TM((0, 0, .012)), .002), prisma('lp', [(-.0115, -c*.70), (.0115, -c*.70), (0, -c-.006)], .021, tr, TM((0, 0, .012)), .002)]
    return poe(junta(L, 'adaga'), TM(e=e))
def cabaca(m, tr, e=1): return poe(junta([torno('cb', [(0, -.120), (.024, -.117), (.036, -.100), (.037, -.082), (.024, -.062), (.016, -.052), (.021, -.040), (.020, -.026), (.008, -.016), (.007, -.006)], m, 10, (0, 0, .034)), torno('cr', [(.008, -.008), (.009, .002), (0, .003)], 'couro', 7, (0, 0, .034)), tubo('cf', [(math.sin(a)*.0185, -.052+.004*math.sin(a*2), .034+math.cos(a)*.0185, .004) for a in [2*PI*k/10 for k in range(11)]], tr, 4, tampa=False), tubo('cg', [(.015, -.050, .040, .003), (.012, .0, .012, .003), (-.015, -.050, .040, .003)], tr, 4, 7)], 'cabaca'), TM(e=e))
def rolocorda(m, r=.046, v=4, g=.0075):
    L = [tubo('rc', [(math.sin(a)*(r-.003*(j % 2))+.003*j, -r-.006+math.cos(a)*(r*1.15-.004*(j % 2)), .010+.009*j+.004*math.sin(a*3), g) for a in [2*PI*k/12 for k in range(13)]], m, 5, tampa=False) for j in range(v)]+[torno('rl', [(.016, -.014), (.022, -.008), (.022, .008), (.016, .014)], m, 7, (0, -.006, .022), e=(.7, 1.1), eixo=(1, 0, 0))]; return junta(L, 'corda')
def bolsinha(m, tr, e=1, aba=None):
    """bolsa de couro com aba e botão"""
    L = [carne('bo', [((-.022, -.052, .016), .019, (.022, -.052, .016), .019, (1, 1.1, .85)), ((-.021, -.028, .015), .017, (.021, -.028, .015), .017, (1, 1.1, .8))], m, .009, 1, 150), prisma('ab', [(-.040, .002), (.040, .002), (.041, -.026), (.022, -.046), (-.022, -.046), (-.041, -.026)], .006, aba or m, None, .002, curva=lambda x, y, z: (x, y, z+.035*(1-math.exp(y*55))-.10*x*x*8)), esfera('bb', (0, -.040, .036), .0068, tr, (1, 1, .6), 1)]+[prisma('ba', [(-.005, .016), (.005, .016), (.005, -.010), (-.005, -.010)], .006, m, TM((x, 0, .004)), .001) for x in (-.022, .022)]
    return poe(junta(L, 'bols'), TM(e=e))
def dentes(s, L, m, cord, c=.040, n=7, so=None, conta=None, menor=.6):
    """colar de dentes/garras seguindo a superfície"""
    s.cordao(L, cord, .0045, 15, so, .003); C = s.caminho(L, n, so)
    for i, (p, q, W) in enumerate(C):
        k = c*(menor+(1-menor)*math.sin(PI*(i+.5)/n)); s.em(tubo('dn', [(0, .004, .006, k*.19), (.001, -k*.5, .014, k*.17), (.002, -k, .008, .001)], m, 5), (p, q, W)); 
        if conta and i < n-1: a, b = C[i], C[i+1]; r = s.sonda((L[0][0], *suave([x[1:3] for x in L], 2*n-1)[2*i+1]), so); s.em(esfera('ct', (0, 0, .007), .0085, conta, sub=1), r)
def selo(s, q, cera, papel='osso', e=1, so=None):   # lacre de cera com tiras de papel escrito
    L = [torno('se', [(.018, 0), (.0185, .004), (.014, .007), (.012, .005), (0, .005)], cera, 11, eixo=(0, 0, 1))]+[prisma('pp', [(-.010, 0), (.010, 0), (.011, -c*.9), (.004, -c), (-.010, -c*.88)], .0025, papel, TM((x, -.004, .001+.002*i), z=g), 0) for i, (x, c, g) in enumerate(((-.006, .085, -7), (.007, .065, 9)))]; return s.em(poe(junta(L, 'selo'), TM(e=e)), q, 0, .004, so)
def caveirinha(s, q, m, e=.05, olho=None, so=None, gira=0, w=None, mand=False, tris=220):
    L = [poe(caveira('cv', m, None, tris, mand, mand), TM((0, -.5*e, 0), e=e))]+([esfera('co', (x*e, (.475-.5)*e, .33*e), .085*e, olho, sub=1) for x in (-.125, .125)] if olho else []); return s.em(junta(L, 'cvr'), q, gira, .0, so, w)
def medidor(m, tr, mostrador='osso', e=1): return poe(junta([torno('md', [(0, 0), (.026, 0), (.028, .012), (.024, .015), (.022, .011)], m, 12, eixo=(0, 0, 1)), torno('mm', [(0, .0115), (.022, .011)], mostrador, 12, eixo=(0, 0, 1)), prisma('mp', [(-.0022, -.005), (.0022, -.005), (0, .018)], .003, tr, TM((0, 0, .0135), z=-38), 0), esfera('me', (0, 0, .0135), .0035, tr, sub=1)], 'medidor'), TM(e=e))
def engrenagem(m, r=.030, n=9, esp_=.010, furo=None):
    L = [prisma('en', [(math.sin(2*PI*k/(4*n))*(r if k % 4 < 2 else r*.78), math.cos(2*PI*k/(4*n))*(r if k % 4 < 2 else r*.78)) for k in range(4*n)][::-1], esp_, m, TM((0, 0, esp_/2)), .001)]; furo and L.append(torno('ef', [(0, esp_+.002), (r*.30, esp_+.002), (r*.34, esp_-.001)], furo, 8, eixo=(0, 0, 1))); return junta(L, 'engr')
def chave_boca(m, tr, c=.13): return junta([prisma('cb', [(-.007, 0), (.007, 0), (.008, -c*.68), (.019, -c*.76), (.019, -c), (.007, -c), (.006, -c*.85), (-.006, -c*.85), (-.007, -c), (-.019, -c), (-.019, -c*.76), (-.008, -c*.68)], .010, m, TM((0, .012, .014)), .002), torno('ca', [(.006, -.006), (.011, -.005), (.011, .005), (.006, .006)], m, 9, (0, .018, .014), eixo=(0, 0, 1))], 'chboca')
def martelo(m, cabo, c=.14): return junta([tubo('mc', [(0, .030, .016, .007), (0, -c, .016, .0085)], cabo, 6), prisma('mm', [(-.034, -.013), (.022, -.013), (.034, -.005), (.034, .005), (.022, .013), (-.034, .013)], .024, m, TM((0, .030, .016)), .004)], 'mart')
def mandibula(m, tr, e=1):   # armadilha de dentes fechada, pendurada
    L = [elos((0, .010, .010), (0, -.022, .012), m, .008)]
    for g in (-1, 1):
        L.append(tubo('mj', [(math.cos(a)*.048, -.070+math.sin(a)*.046, .014+g*.006, .0055) for a in [PI*k/8+(PI if g < 0 else 0) for k in range(9)]], m, 5))
        for k in range(5): a = PI*(k+.7)/5.4+(PI if g < 0 else 0); p = V((math.cos(a)*.046, -.070+math.sin(a)*.044, .014)); L.append(tubo('mt', [(*p, .0062), (*(p+(V((0, -.070, .014))-p)*.42), .0008)], tr, 4))
    L += [prisma('mb', [(-.012, -.010), (.012, -.010), (.012, .010), (-.012, .010)], .020, m, TM((x, -.070, .014)), .003) for x in (-.050, .050)]; return poe(junta(L, 'mand'), TM(e=e))
def penduricalho(m, tr, e=1, conta='luz'):   # cordinha com contas e pena
    L = [tubo('pf', [(0, .004, .004, .003), (0, -.045, .010, .003)], 'couro', 4)]+[esfera('pc', (0, -.018-.014*k, .008), .0075, conta if k == 1 else tr, sub=1) for k in range(3)]+[prisma('pp', [(-.002, 0), (.002, 0), (.013, -.035), (.009, -.070), (0, -.088), (-.009, -.070), (-.013, -.035)], .004, m, TM((x, -.046, .010+.003*i), z=g), .001) for i, (x, g) in enumerate(((-.004, -12), (.005, 11)))]; return poe(junta(L, 'pend'), TM(e=e))
def incensario(m, tr, luz='luz'): return junta([elos((0, .004, .012), (0, -.050, .020), tr, .007), torno('in', [(0, -.118), (.012, -.114), (.026, -.096), (.027, -.082), (.030, -.080), (.027, -.076), (.018, -.060), (.006, -.050), (0, -.049)], m, 10, (0, 0, .024)), torno('il', [(.0275, -.0925), (.0283, -.088), (.0275, -.0835)], luz, 10, (0, 0, .024))], 'incen')
def vela(m, luz, h=.04, r=.011): return junta([torno('ve', [(r*1.3, 0), (r, .006), (r, h*.9), (r*.8, h), (0, h-.003)], m, 8), tubo('vf', [(0, h, 0, .004), (0, h+.010, 0, .006), (.001, h+.026, 0, .0006)], luz, 5)]+[tubo('vg', [(math.sin(a)*r, h*.95, math.cos(a)*r, .004), (math.sin(a)*r*1.1, h*(.5-.1*a % .3), math.cos(a)*r*1.1, .003)], m, 4) for a in (.5, 2.4, 4.4)], 'vela')
def estaca(m, tr=None, c=.15): return junta([tubo('et', [(0, .030, .012, .011), (0, -c*.6, .012, .012), (0, -c, .012, .001)], m, 6)]+([torno('ef', [(.011, .006), (.014, .010), (.014, .018), (.011, .022)], tr, 7, (0, 0, .012))] if tr else []), 'estaca')
def erva(m, m2, n=7):   # maço de ervas amarrado, de cabeça para baixo
    rd = random.Random(n); return junta([tubo('er', [(x*.3, .010, .014, .003), (x*.5, -.02, .014, .003), (x*1.9, -.065-rd.uniform(0, .02), .016+rd.uniform(-.008, .012), .0125*rd.uniform(.7, 1)), (x*2.3, -.095-rd.uniform(0, .02), .016, .001)], m if i % 3 else m2, 5) for i, x in enumerate([(k-(n-1)/2)*.0065 for k in range(n)])]+[torno('ea', [(.008, -.005), (.012, 0), (.008, .005)], 'couro', 7, (0, -.012, .014))], 'erva')
def tambor(m, couro_, tr, r=.06, h=.045): return junta([torno('tm', [(0, h/2), (r*.97, h/2), (r, h/2-.006), (r*.88, 0), (r, -h/2+.006), (r*.97, -h/2), (0, -h/2)], couro_, 14, eixo=(0, 0, 1)), torno('tc', [(r*.97, -h*.33), (r*.90, 0), (r*.97, h*.33)], m, 14, eixo=(0, 0, 1))]+[torno('ta', [(r*.99, y-.004), (r*1.05, y), (r*.99, y+.004)], tr, 14, eixo=(0, 0, 1)) for y in (-h*.36, h*.36)], 'tambor')

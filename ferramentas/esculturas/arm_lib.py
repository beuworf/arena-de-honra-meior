# Biblioteca das armaduras e roupas dos heróis, esculpidas sobre o esqueleto do herói; o jogo ajusta para a heroína e as raças. Saída: modelos/arm_<id>.json
import sys, os; A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, '..', 'combate')]
from pecas import *
from tecidos import Alfaiate
class Arm(Alfaiate, Hum):
    def __init__(s, nome): super().__init__(nome, 'homem'); s.h = s.HD+V((0, .10, .004)); s.yc = s.UC.y
    def exporta(s, o, WT, A, clipes, extra):   # eixos do autor (frente = +z), do jeito que o rigFit do jogo espera
        me = o.data; TG = [i for i, q in enumerate(o.data.materials) if q and q.name.startswith('pano')]; TP = [i for i, q in enumerate(o.data.materials) if q and q.name.startswith('carneh')]; T = []; uv = me.uv_layers.active.data; nl = me.loops; bn = list(s.J); ix = {b: i for i, b in enumerate(bn)}; key, P, N, U, I, W, X = {}, [], [], [], [], [], []; cn = me.corner_normals
        for f in me.polygons:
            for li in f.loop_indices:
                vi = nl[li].vertex_index; no = a_(cn[li].vector); u = uv[li].uv; k = (vi, round(u.x*4096), round(u.y*4096), round(no.x*6), round(no.y*6), round(no.z*6))
                if k not in key:
                    key[k] = len(P)//3; p = a_(me.vertices[vi].co); P += [round(p.x*1e4), round(p.y*1e4), round(p.z*1e4)]; N += [round(no.x*127), round(no.y*127), round(no.z*127)]; U += [round(max(0, min(1, u.x))*65535), round(max(0, min(1, 1-u.y))*65535)]; L = list(WT[vi].items())+[(bn[0], 0)]*4; q = [round(x*255) for _, x in L[:4]]; q[0] += 255-sum(q); I += [ix[b] for b, _ in L[:4]]; W += q; T.append(255 if f.material_index in TG else 128 if f.material_index in TP else 0)
                X.append(key[k])
        e = lambda a, t: base64.b64encode(np.array(a, dtype=t).tobytes()).decode(); im = lambda f: 'data:image/jpeg;base64,'+base64.b64encode(open(f, 'rb').read()).decode()
        D = dict(v=2, t=e(T, 'uint8'), J={b: [round(x, 4) for x in q[1]] for b, q in s.J.items()}, p=[dict(s='Tudo', b=bn, p=e(P, 'int16'), n=e(N, 'int8'), u=e(U, 'uint16'), i=e(I, 'uint8'), w=e(W, 'uint8'), x=e(X, 'uint16'))], tex=im(A['COR']), luz=im(A['LUZ'])); D.update(extra or {})
        f = os.path.join(REPO, 'modelos', 'arm_'+s.nome+'.json'); json.dump(D, open(f, 'w', newline=''), separators=(',', ':')); print('EXPORTOU', s.nome, len(P)//3, 'verts', os.path.getsize(f)//1024, 'KB')
    def sapato(s, m, tr=None, b=1, ponta=.0):
        f, t = s.FO, s.TO; x = f.x+.004; s.par(carne('sap', [((x, f.y+.045, f.z-.004), .056*b, (x, f.y-.02, f.z-.004), .058*b), ((x, f.y-.030, f.z-.012), .052*b, (x+.003, f.y-.036, f.z+.09), .050*b, (1, .85, 1)), ((x+.003, f.y-.038, f.z+.09), .050*b, (x+.006, t.y+.026, t.z+.062), .040*b, (1.08, .8, 1.1))], m, .0115, 2, 360), s.wb)
        s.par(tubo('sola', [(x-.036*b, .014, f.z-.03, .015), (x-.038*b, .014, t.z+.02, .015), (x-.026*b, .014, t.z+.070, .014), (x+.006, .014, t.z+.090, .013), (x+.036*b, .014, t.z+.066, .014), (x+.044*b, .014, t.z+.02, .015), (x+.036*b, .014, f.z-.03, .015), (x, .014, f.z-.044, .015), (x-.036*b, .014, f.z-.03, .015)], 'preto', 6, 20), s.wb)
        if tr: s.par(tubo('bq', [(x+.004+math.cos(a)*.047*b, t.y+.020+.036*b*math.sin(a), t.z+.040, .007) for a in [PI*k/10 for k in range(11)]], tr, 5), 'LeftToes'); s.par(tubo('tz', [(x+math.sin(a)*.060*b, f.y+.045, f.z-.004+math.cos(a)*.062*b, .008) for a in [2*PI*k/14 for k in range(15)]], tr, 5), 'LeftFoot')
    # elmo aberto (o rosto do herói aparece); ab = meia abertura em graus
    def elmo(s, m, tr, ab=56, fundo=-.105, nasal=0, bico=0, topo=.150):
        h = s.h; Y = h.y; z = h.z; cm = [(Y+.040, .112, .130, 0, z), (Y+.075, .106, .122, 0, z-.002), (Y+.108, .084, .098, 0, z-.004), (Y+topo-.012, .046, .054, 0, z-.006), (Y+topo, .004, .005, 0, z-.006)]; e = s.loft(cm, m, 26, esp=.010, rel=lambda a, y: bico*math.exp(-(math.sin(a)/.16)**2)*(math.cos(a) > 0)); s.poe(e, 'Head')
        s.poe(s.loft([(Y+fundo-.02, .108, .122, 0, z-.012), (Y+fundo+.03, .104, .122, 0, z-.004), (Y-.02, .110, .128, 0, z), (Y+.045, .112, .130, 0, z)], m, 22, (ab, 360-ab), .010), 'Head')
        if tr:
            for l in (0, -1): s.poe(s.frisoL(l, tr, .0085), 'Head')
            s.poe(s.friso(0, tr, .0085), 'Head'); s.poe(tubo('ba', [(math.sin(a)*.114, Y+.043+.010*(math.cos(a) > 0)*math.cos(a), z+math.cos(a)*.132, .010) for a in [2*PI*k/28 for k in range(29)]], tr, 5), 'Head')
        if nasal: s.poe(tubo('na', [(0, Y+.09, z+.118, .008), (0, Y+.045, z+.137, .013), (0, Y+.0, z+.139, .010), (0, Y-.03, z+.140, .004)], tr or m, 6, 8), 'Head')
    def crista(s, m, base, trans=False, alt=.11, n=17, seed=4):   # crina de guerra em leque
        h = s.h; T = []
        for k in range(n):
            a = math.radians((-78+156*k/(n-1)) if trans else (-52+172*k/(n-1))); d = V((math.sin(a), math.cos(a), 0)) if trans else V((0, math.cos(a), -math.sin(a))); p = V((h.x, h.y+.035, h.z))+V((d.x*.108, d.y*.118, d.z*.128))
            for j in range(2): T.append((p+V(((0 if trans else (j-.5)*.022), 0, ((j-.5)*.022 if trans else 0))), d))
        s.poe(pelos('cr', T, m, alt, .021, seed=seed, jit=.10), 'Head'); A = [math.radians((-80+160*k/14) if trans else (-54+176*k/14)) for k in range(15)]; s.poe(tubo('cb', [((math.sin(a)*.111, h.y+.035+math.cos(a)*.121, h.z, .013) if trans else (0, h.y+.035+math.cos(a)*.121, h.z-math.sin(a)*.131, .013)) for a in A], base, 6), 'Head')
    def asa(s, m, p, e=1, n=6, w='Head', inc=20, ab=16, tr=None):   # asa de penas de metal
        for k in range(n): L = (.20-.018*k)*e; s.par(prisma('pn', [(-.011*e, 0), (.013*e, 0), (.019*e, L*.6), (.004*e, L), (-.012*e, L*.7)], .009*e, m if k % 2 == 0 or not tr else tr, TM(V(p)+V((.004*k, -.013*k*e, -.010*k*e)), y=-62, z=0)@TM(z=0, x=0)@Matrix.Rotation(math.radians(inc+ab*k), 4, 'Z'), .003), w)
    def costas(s, m, b=1): s.par(carne('lv', [((s.HA.x+.012, s.HA.y+.010, s.HA.z), .034*b, (s.HA.x+.085, s.HA.y+.016, s.HA.z), .036*b, (1, .55, 1.15))], m, .010, 1, 140), 'LeftHand')   # placa nas costas da mão (os dedos do herói aparecem)
    def gola(s, m, tr, alto=.05): s.v(s.loft([(s.NE.y-.045, .118, .108, 0, -.040), (s.NE.y-.005, .098, .098, 0, -.036), (s.NE.y+alto-.02, .098, .102, 0, -.034)], m, 20, esp=.010), lambda p: {'UpperChest': .7, 'Neck': .3}); tr and s.v(s.friso(-1, tr, .008), lambda p: {'UpperChest': .7, 'Neck': .3})
    def base(s, malha, b=.93): s.corpo(malha, .80, 'T', 800, mao=False); s.corpo(malha, b, 'BP', 1300, mao=False)
    def membros(s, m, tr, b=1, coxa=True): s.braco_malha(m, tr, .96*b); s.cotoveleira(m, .98*b); s.bracal(m, tr, b); s.costas(m); coxa and s.coxote(m, tr, .93*b); s.joelheira(m, tr, .98*b, .03); s.greva(m, tr, .98*b)
    def peito_luz(s, m, tr, y=-.01, r=1, z=.172):
        s.poe(torno('pj', [(.060*r, -.006), (.058*r, .010), (.044*r, .014), (.040*r, .004)], tr, 16, (0, s.yc+y, z), eixo=(0, .05, 1)), 'UpperChest'); s.poe(esfera('pg', (0, s.yc+y, z+.004), .036*r, m, (1, 1, .55)), 'UpperChest')
    def pele(s, bracos=False):   # pescoço e ombros de pele (o herói do jogo só tem pele na cabeça); a cor vem da raça, no jogo
        mat('carneh', 0xc08a6a, 0x8a5a40, 0xe8b898, .25, .3, 6); y = s.NE.y; z = -.044; k = not any(a[0] == 'mantelete' for a in getattr(s, 'tec', []))   # com manto, só o pescoço (o resto furava o pano)
        o = s.poe(s.loft(([(y-.10, .135, .082, 0, z), (y-.055, .112, .080, 0, z), (y-.02, .094, .076, 0, z)] if k else [(y-.035, .078, .060, 0, z+.006), (y-.015, .084, .068, 0, z)])+[(y+.015, .086, .074, 0, z), (y+.05, .072, .066, 0, z+.004)], 'carneh', 22, esp=.006), lambda p: {'Neck': sm(y-.05, y+.01, p.y), 'UpperChest': 1-sm(y-.05, y+.01, p.y)}); o['fora'] = 1
        if bracos: s.corpo('carneh', .92, 'B', 900, mao=False)
    # ---- roupas de tecido
    def bota(s, m, tr=None, b=1, alto=.36):
        x = s.LL.x+.010; f = s.FO; y1 = f.y+alto; S = [(y1, .074*b, .078*b, x, s.LL.z-.006), (y1-.05, .070*b, .076*b, x, s.LL.z-.010), (f.y+.17, .060*b, .066*b, f.x+.006, f.z+.004), (f.y+.03, .056*b, .060*b, f.x+.004, f.z+.0)]; s.par(s.loft([tuple(q) for q in suave(S, 9)], m, 16, esp=.011, rel=lambda a, y: .003*math.sin(y*70)), 'LeftLowerLeg'); tr and s.par(s.friso(0, tr, .010), 'LeftLowerLeg'); s.sapato(m, tr, b)
    def faixa(s, m, tr=None, lado=1, larg=.07):   # faixa atravessada no peito
        P = [(-.150*lado, s.UA.y+.035, .040), (-.095*lado, s.yc+.075, .142), (.0, s.yc-.025, .172), (.095*lado, s.CH.y-.01, .150), (.150*lado, s.HI.y+.12, .060)]; Q_ = suave([(*p, 1) for p in P], 14); w = larg/2; f = lambda u, v: (Q_[int(round(u*13))][0]+(v-.5)*larg*.6*lado, Q_[int(round(u*13))][1]+(v-.5)*larg, Q_[int(round(u*13))][2]+.004); s.v(pano('fx', f, 13, 2, m, .012)); A = [(p[0], p[1], -p[2]-.030) for p in Q_]; g = lambda u, v: (A[int(round(u*13))][0]+(v-.5)*larg*.6*lado, A[int(round(u*13))][1]+(v-.5)*larg, A[int(round(u*13))][2]-.004); s.v(pano('fy', g, 13, 2, m, .012))
    def bolsa(s, a, m, tr=None, e=1, y=None):   # bolsa no cinto, no ângulo a
        a = math.radians(a); y = (y or s.HI.y+.045); c = V((math.sin(a)*.185, y, math.cos(a)*.165-.006)); M = TM(c, y=math.degrees(a)); s.poe(poe(carne('bo', [((-.022*e, -.010, 0), .026*e, (.022*e, -.010, 0), .026*e, (1, 1.2, .7))], m, .008, 1, 160), M), 'Hips'); tr and s.poe(poe(esfera('bt', (0, .004, .022*e), .008*e, tr, sub=1), M), 'Hips')
    def penas(s, _, m, dirs, w='Head', comp=.17, larg=.020):   # penas soltas: [(ponto, (rot y, x, z))]
        for i, (p, r) in enumerate(dirs): s.poe(prisma('pe', [(-.004, 0), (.004, 0), (larg, comp*.45), (larg*.7, comp*.85), (0, comp), (-larg*.8, comp*.8), (-larg, comp*.4)], .006, m[i % len(m)], TM(p, y=r[0], x=r[1], z=r[2]), .002), w)
import inspect, re, traceback, sys
def faz_todos(B, pre=''):
    q = [x for x in os.environ.get('SO', '').split(',') if x] or list(B)
    for a in q:
        if a not in B: continue
        try:
            c = Arm(pre+a); f = B[a](c) or {}; c.pele('A' in f.get('nu', '')); c.vestir(); T = {q[0]: q for q in getattr(c, 'tec', [])}; f['nu'] = f.get('nu', '')+('G' if 'tunica' in T else '')+('M' if 'manga' in T else ''); c.fecha(extra=dict(capa=int(any(o.name.startswith('capa') for o, _ in c.P)), tl=(lambda q: int(q.group(1), 16) if q else 0)(re.search(r"'pano', 0x(\w+)", inspect.getsource(B[a]))), **f))
        except Exception: print('ERRO em', pre+a); traceback.print_exc(file=sys.stdout)

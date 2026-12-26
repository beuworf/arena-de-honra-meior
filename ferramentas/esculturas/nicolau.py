# Nicolau Andarilho (F7) no corpo padrão do jogo, com as proporções do modelo antigo (2,2 m, tronco de barril, braços e mãos enormes, pernas curtas).
# O desenho original (arte/nicolau.jpg, já na versão de gelo) é projetado no rosto, nos braços e na armadura: ver heroi.projeta e arte.py.
# Tudo é esculpido no tamanho do herói e a função molda() leva para as medidas dele. python3 nicolau.py -> modelos/chefe_nicolau.json
import sys, os; A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, '..', 'combate')]
from heroi import *
import esc; esc.CEL[0] = .42
C = c = Hum('nicolau', 'homem'); ART = arte('nicolau', .75); H = Heroi(c); pel = H.img('Corpo', 1.5); rd = random.Random(7)
mat('pele', 0, 0x6e5054, None, img=pel, tom=0xc4a598, var=.06, rug=.12, pinta=1, proj=ART); mat('gelo', 0x2f8fe8, 0x1244a8, 0xc8f4ff, 1, .6, 7, 'martelado', met=.2, var=.25, glow=(0x7fe6ff, 6, .06), pinta=1, proj=ART); mat('gelo2', 0x2c8fe6, 0x0b2f86, 0xc4f4ff, .8, tipo='cristal')
mat('juba0', 0x30343e, 0x14161c, None, .6, .6, 10, 'pelo'); mat('juba', 0x565c6a, 0x181a22, 0xa4b2c4, tipo='mecha', var=.34); mat('barba', 0x646b7a, 0x1c1f28, 0xb6c4d4, tipo='mecha', var=.34)
mat('ferro', 0x5a6070, 0x2c303c, 0x9aa6ba, 1, .25, 8, 'martelado', var=.15, proj=ART); mat('aco', 0xc2cede, 0x76849c, 0xffffff, 1, .15, 8, var=.1, proj=ART); mat('runa', 0x3cbcff, brilho=.8); mat('aro', 0x6e7888, 0x343c4c, 0xb8c4d6, 1, .1, var=.1)
mat('couro', 0x7c4a30, 0x3c2018, 0xb87a54, .8, .3, 9, var=.18, proj=ART); mat('couro2', 0x4a2c24, 0x22120f, 0x7c4c3c, .8, .3, 9, var=.15, proj=ART); mat('verm', 0x74342c, 0x381614, 0xa85c4a, .7, .3, 9, var=.15, proj=ART); mat('calca', 0x38405e, 0x1c2036, 0x5c6890, .4, .4, 9, 'pano', var=.15)
mat('osso', 0xe0d4b4, 0x8c7a60, 0xfff8e4, .9, .15, 9, var=.12, proj=ART); mat('corr', 0x5e6676, 0x282c38, 0xb0bccc, 1, .2, var=.1); mat('bota', 0x70382c, 0x351814, 0xa86450, .9, .3, 9, var=.15, proj=ART); mat('sola', 0x7a4630, 0x3a2016, 0xb0724e, .8, .3, proj=ART); mat('branco', 0xd8dce4, 0x90a0b8, None, rug=.05, var=0, proj=ART); mat('preto', 0x10121a, 0x040408, None)
u, l, h, hd, yc, y = c.UA, c.LA, c.HA, c.HD, c.UC.y, c.HI.y; WC = lambda p: {'Chest': .6, 'UpperChest': .4}
# corpo do herói: rosto, pescoço, braços e mãos fechadas em garra de agarrar; o braço esquerdo vira gelo do cotovelo para baixo
gar = H.dedos((26, 38, 26), (8, 16, 14), 3); ang = lambda p: math.atan2(p.y-u.y, p.z-u.z)
serra = lambda p: .030*math.sin(ang(p)*4)+.016*math.sin(ang(p)*9+1)
def pm(p, d): return 'gelo' if p.x > l.x-.035+serra(p) and p.y > 1.2 else 'couro2' if abs(p.x) < .205 and p.y < 1.545 else 'pele'   # camisa de couro por baixo do colete
corpo = H.malha('Corpo', pm, lambda p, d: 'Leg' not in d and 'Foot' not in d and 'Toe' not in d and (p.y > 1.42 or abs(p.x) > .17), True, lambda p, n, w: gar(p, n, w)-n*(.016*sm(.15, .19, abs(p.x))*(1-sm(.25, .31, abs(p.x)))), .75); H.alvo(corpo); f = c.fc = c.HD+V((0, .105, .012))
def cor(p, n):   # nariz e bochechas com frio; gelo subindo pelo braço
    if p.x > .2: k = sm(l.x-.13, l.x-.02, p.x+serra(p)*.6); return (0x7cc0ee, .75*k) if p.x < l.x-.02 else (0xbdf2ff, .5*sm(h.x+.03, h.x+.16, p.x))
    if p.x < -.2: return (0xa87466, .35*sm(h.x+.05, h.x+.11, -p.x))
pinta(corpo, cor)
BD = braco_arte(-1, [(.212, (283, 470)), (.463, (190, 692)), (.706, (98, 905)), (.86, (70, 1040))], [(.212, 72), (.30, 80), (.463, 92), (.55, 82), (.706, 44)]); BE = braco_arte(1, [(.212, (757, 470)), (.463, (858, 692)), (.706, (942, 900)), (.86, (965, 1040))], [(.212, 72), (.30, 80), (.463, 90), (.55, 80), (.706, 44)])
RY = [(1.59, 285), (1.6235, 258), (1.652, 244), (1.6995, 221), (1.712, 211), (1.755, 206), (1.80, 204)]
def pj(p, n):   # rosto e braços do desenho
    if p.y > 1.585 and abs(p.x) < .12: return 520+p.x*(800-430*sm(1.715, 1.735, p.y)), tabela(RY, p.y), sm(.15, .45, n.z)
    if abs(p.x) > .19: x, y_ = (BE if p.x > 0 else BD)(p); return x, y_, sm(.05, .35, n.z)*(1-sm(.70, .76, abs(p.x)))
projeta(corpo, ART, pj); projeta(H.malha('Eyes', 'branco', red=.4), ART, lambda p, n: (520+p.x*800, tabela(RY, p.y), 1))
for sg in (1, -1): c.poe(esfera('iris', (sg*.0315, 1.6990, .0800), .0078, 'runa', (1.25, .62, .45)), 'Head')
# lascas de gelo que crescem no antebraço, no cotovelo e nos nós dos dedos
for x, a, q, r in ((.00, 150, .15, .034), (.05, 112, .16, .032), (.10, 165, .12, .027), (.045, 205, .11, .025), (.15, 128, .10, .021)): a = math.radians(a); c.poe(ponta_((l.x+x, l.y+math.sin(a)*.034, l.z+math.cos(a)*.034), (-.55, math.sin(a)+.15, math.cos(a)), q, r, 'gelo2'), 'LeftLowerArm')
for z in (.036, .012, -.012, -.034): c.poe(ponta_((h.x+.096, h.y+.008, h.z+z), (.45, 1, 0), .055, .015, 'gelo2', 4), 'LeftHand')
# antebraço direito peludo por fora
so = lambda o, w: (c.poe(esp(o), w), bpy.data.objects.remove(o))   # só do lado direito
P = []
for lin in range(6):
    for i in range(5): a = math.radians(48+24*i+rd.uniform(-6, 6)); x = l.x-.02+.042*lin; n = V((.1, math.sin(a), math.cos(a))); q, _ = H.cola(V((x, l.y, l.z))+n*.2, V((x, l.y, l.z))); q and P.append((q-n*.003, (1.4, n.y*.35, n.z*.35), n))
so(mechas('pa', P, 'juba', .080, .020, .08, .14, 4, seed=5, sobe=.12), 'RightLowerArm')
# colete de couro (barriga de barril), costuras e tiras nas costas
S = [(y+.075, .150, .128, 0, -.006), (y+.13, .160, .142, 0, .004), (c.CH.y-.01, .166, .148, 0, .006), (c.CH.y+.07, .172, .142, 0, .0), (yc+.01, .182, .134, 0, -.012), (yc+.08, .176, .122, 0, -.022), (yc+.14, .150, .112, 0, -.03), (yc+.185, .118, .098, 0, -.036), (yc+.225, .092, .086, 0, -.030)]
VST = c.v(c.loft([tuple(q) for q in suave(S, 14)], 'couro2', 32, esp=.012, rel=lambda a, y_: -.007*math.exp(-(math.sin(a)/.05)**2)+.004*math.cos(a*2)))
for sg in (1, -1):
    c.v(prisma('sus', [(-.016, .16), (.016, .16), (.020, -.20), (-.020, -.20)], .012, 'couro', None, .003, curva=lambda x, y_, z, sg=sg: (sg*(.05+.18*max(0, y_)*1.0)+x, yc-.02+y_, -.164+z+.18*max(0, y_)**1.4*2-.05*max(0, -y_-.1))))
c.v(carne('bol', [((-.045, y+.085, -.150), .042, (.045, y+.085, -.150), .042, (1, 1.05, .7)), ((0, y+.115, -.160), .034)], 'couro', .012, 3, 320)); c.v(tubo('bolt', [(-.075, y+.12, -.150, .008), (0, y+.085, -.196, .009), (.075, y+.12, -.150, .008)], 'couro2', 5, 8))
# tufos de pelo saindo por baixo das ombreiras
P = []
for i in range(58): a = rd.uniform(-.2, PI+.2); n = V((.25, math.sin(a), math.cos(a))).normalized(); P.append((V((u.x+rd.uniform(-.02, .035), u.y+math.sin(a)*.064, u.z+math.cos(a)*.070)), V((1.2, math.sin(a)*.5, math.cos(a)*.5)), n))
c.par(mechas('pel', P, 'juba', .105, .026, .30, .25, seed=3, sobe=.08), lambda p: {'LeftUpperArm': .7, 'LeftShoulder': .3}); # cabeça: juba penteada para trás e barba cheia de carvão com pontas de geada, duas tranças com anéis de aço
wh = lambda p: {'Head': sm(1.47, 1.62, p.y), 'UpperChest': 1-sm(1.47, 1.62, p.y)}; wr = lambda p: {'Head': .35+.65*sm(1.44, 1.62, p.y), 'UpperChest': .65*(1-sm(1.44, 1.62, p.y))}
c.poe(carne('jub', [((0, 1.752, -.034), .092, (0, 1.72, -.052), .098, (1, .92, 1.06)), ((.070, 1.69, -.040), .040, (.074, 1.60, -.030), .040, 's'), ((0, 1.62, -.085), .092, (0, 1.53, -.095), .080, (1.25, 1, .8))], 'juba0', .014, 3, 700), wh); P = []; O, R_ = (0, 1.728, -.030), (.104, .112, .116)
for el in (78, 60, 42, 24, 6, -12, -30):
    k = max(6, int(24*math.cos(math.radians(el))))
    for i in range(k):
        az = -180+360*(i+.5*(el % 36 == 6))/k+rd.uniform(-5, 5)
        if abs(az) < (62 if el < 50 else 34 if el < 70 else 0): continue
        p, n = casca(O, R_, az, el); P.append((p, tang(n, (math.sin(math.radians(az))*.25, -.30-.5*(el < 20), -1), .32), n, 1+.35*(el < 15)))
for i in range(21): az = -64+6.4*i; p, n = casca(O, R_, az, 44-.0040*az*az+rd.uniform(-2, 4)); P.append((p-n*.002, tang(n, (math.sin(math.radians(az))*.45, .55, -1), .38), n, 1.0))   # topete que nasce na testa
c.poe(mechas('juba', P, 'juba', .128, .024, .30, .16, 5, seed=11, sobe=.13), wh); P = []
for i in range(40): az = 180+rd.uniform(-95, 95); p, n = casca((0, 1.60, -.070), (.112, .10, .070), az, rd.uniform(-45, 25)); P.append((p, tang(n, (math.sin(math.radians(az))*.3, -1, -.25), .22), n))
c.poe(mechas('jubb', P, 'juba', .165, .027, .12, .15, 5, seed=13, sobe=.08), wh)
c.poe(carne('bb0', [((0, f.y-.085, f.z+.052), .052, (0, f.y-.19, f.z+.066), .046, (1.35, 1, .8)), ((0, f.y-.18, f.z+.066), .042, (0, f.y-.32, f.z+.070), .014, (1.3, 1, .8)), ((.062, f.y-.030, f.z+.018), .026, (.052, f.y-.095, f.z+.046), .036, 's')], 'juba0', .012, 2, 420), wr); P = []
for lin, (el, comp, k) in enumerate(((-70, 1.30, 10), (-54, 1.35, 13), (-39, 1.15, 16), (-25, .95, 17), (-12, .75, 16))):   # de baixo para cima: cada fileira cobre a raiz da outra
    for i in range(k):
        az = (-78+156*(i+.5)/k)+rd.uniform(-4, 4)
        if el > -30 and abs(az) < 26: continue
        p, n = casca((0, f.y-.030, f.z+.012), (.082, .092, .086), az, el); P.append((p, (math.sin(math.radians(az))*.30, -1, .20+.10*math.cos(math.radians(az))), (n+V((0, .2, .5))).normalized(), comp*(1.25-.5*abs(az)/80)))
for i in range(13): x = -.042+.007*i; P.append((V((x, f.y-.17-.02*(i % 2), f.z+.104-abs(x)*.4)), (x*2.5, -1, .06), (x*4, .1, 1), 1.15))
c.poe(mechas('barba', P, 'barba', .150, .024, .10, .10, 5, seed=4, sobe=.07), wr); P = []
for sg in (1, -1):   # bigode e sobrancelhas
    for k in range(6): k *= .62; P.append((V((sg*(.006+.013*k), f.y-.036-.004*k, f.z+.103-.006*k)), (sg*(1-.10*k), -.45-.24*k, .10-.05*k), (sg*.3, .4, 1), 1-.10*k))
c.poe(mechas('big', P, 'barba', .115, .019, .22, .04, 5, seed=2, sobe=.10), 'Head'); P = []
for sg in (1, -1):
    for k in range(4):
        x = .010+.013*k; q, n = H.cola(V((sg*x, f.y+.020+.0030*k, .4)), V((sg*x*.6, f.y+.018, 0))); q = q if q else V((sg*x, f.y+.02, f.z+.09)); P.append((q+V((0, 0, .008-.001*k)), (sg, .62-.08*k, -.14-.10*k), (0, .35, 1), 1+.10*k))
c.poe(mechas('sob', P, 'juba', .046, .0135, .0, .03, 4, seed=8, sobe=.10, var=.1), 'Head')
# calça (as pernas do corpo do herói), caneleiras de ferro, correntes e botas largas com biqueira de aço
o = H.malha('Corpo', 'calca', lambda p, d: .43 < p.y < 1.07 and abs(p.x) < .25 and 'Hand' not in d, True, lambda p, n, w: p+n*(.014+.006*math.sin(p.y*70+p.x*50)), .55)
# medidas do Nicolau
LA2, HA2 = V((.895, 1.60, -.055)), V((1.255, 1.60, -.05))
molda(c, {'Hips': (0, .975, -.03), 'Spine': (0, 1.115, -.01), 'Chest': (0, 1.255, 0), 'UpperChest': (0, 1.43, .02), 'Neck': (0, 1.75, .025), 'Head': (0, 1.87, .075), 'LeftShoulder': (.075, 1.64, .02), 'LeftUpperArm': (.475, 1.60, -.05), 'LeftLowerArm': tuple(LA2), 'LeftHand': tuple(HA2), 'LeftUpperLeg': (.235, .965, -.035), 'LeftLowerLeg': (.235, .505, -.035), 'LeftFoot': (.235, .118, -.10), 'LeftToes': (.235, .022, .115)},
    {'*': (2.05, 1.25, 2.2), 'Hips': (2.02, 1.16, 2.15), 'Spine': (2.05, 1.35, 2.3), 'Chest': (2.05, 1.33, 2.3), 'UpperChest': (2.05, 1.22, 2.15), 'Neck': (1.6, 1.15, 1.6), 'Head': (1.36, 1.28, 1.36), 'LeftShoulder': (2.0, 1.45, 2.05), 'LeftUpperArm': (1.68, 2.25, 2.3), 'LeftLowerArm': (1.48, 2.55, 2.5), 'LeftHand': (1.72, 2.1, 2.0), 'LeftUpperLeg': (1.95, 1.07, 1.95), 'LeftLowerLeg': (1.72, .85, 1.7), 'LeftFoot': (1.95, 1.36, 1.75), 'LeftToes': (1.95, 1.4, 1.75)})
alisa(corpo, lambda p: max(math.exp(-((abs(p.x)-LA2.x)/.10)**2), .8*math.exp(-((abs(p.x)-HA2.x)/.05)**2)) if p.y > 1.2 else 0, 5)
# ---- daqui para baixo, tudo já nas medidas finais e nas coordenadas do desenho: 1 m = 577 pontos, meio em x = 520, chão em y = 1420
E_ = 577; X_, Y_ = lambda px: (px-520)/E_, lambda py: (1420-py)/E_; lado = lambda n: {'Left': 'Right', 'Right': 'Left'}.get(n, n)
def F(o, a0=.10, a1=.40, dx=None, k=lambda p: 1): return projeta(o, ART, lambda p, n: (520+(p.x if dx is None else dx(p))*E_, 1420-p.y*E_, k(p)*sm(a0, a1, n.z)))   # projeção reta, de frente
def chapa(o):   # face lisa, de placa
    for f_ in o.data.polygons: f_.use_smooth = False
    return o
F(VST, dx=lambda p: math.copysign(min(abs(p.x), .27)+max(0, abs(p.x)-.27)*.35, p.x), k=lambda p: 1-sm(.18, .22, abs(p.x))*sm(1.30, 1.38, p.y)); H.alvo(VST)
def zf(x, y): q, _ = H.cola(V((x, y, 1.2)), V((x, y, 0))); return q.z if q else None
def zs(x, y): return next((z for z in (zf(x*k, y) for k in (1, .97, .94, .9, .8, .6, 0)) if z is not None), .3)
wt = c.wb if 0 else (lambda p: {'UpperChest': sm(1.25, 1.50, p.y), 'Chest': sm(1.05, 1.25, p.y)*(1-sm(1.25, 1.50, p.y)), 'Spine': 1-sm(1.05, 1.25, p.y)})
def fixo(p): p = V(p); return lambda q, d=wt(p): d   # peça dura: um peso só
# ombreiras do desenho: jugo de placas que sobe do peito, faz bico acima do ombro e cai para fora
G = [[(.075, 1.64, .33), (.13, 1.75, .30), (.175, 1.86, .16), (.195, 1.89, .0), (.18, 1.82, -.17), (.13, 1.62, -.30), (.11, 1.44, -.33)],
     [(.20, 1.63, .37), (.24, 1.77, .345), (.295, 1.94, .20), (.325, 2.03, .0), (.30, 1.94, -.20), (.24, 1.70, -.33), (.21, 1.42, -.35)],
     [(.34, 1.65, .36), (.40, 1.76, .345), (.46, 1.89, .20), (.50, 1.95, .0), (.46, 1.88, -.21), (.40, 1.68, -.34), (.34, 1.46, -.34)],
     [(.385, 1.66, .31), (.475, 1.76, .30), (.55, 1.87, .18), (.60, 1.90, -.01), (.55, 1.85, -.20), (.47, 1.70, -.31), (.38, 1.50, -.31)],
     [(.37, 1.65, .27), (.47, 1.73, .27), (.55, 1.80, .17), (.60, 1.81, -.01), (.55, 1.78, -.19), (.46, 1.67, -.28), (.37, 1.51, -.27)]]
def jugo(a, b): i, j = min(3, int(a*4)), min(5, int(b*6)); u_, w_ = a*4-i, b*6-j; q = lambda i_, j_: V(G[i_][j_]); return tuple((q(i, j)*(1-u_)+q(i+1, j)*u_)*(1-w_)+(q(i, j+1)*(1-u_)+q(i+1, j+1)*u_)*w_)
WJ = lambda p: {'LeftShoulder': .60, 'UpperChest': .28, 'LeftUpperArm': .12}
for o, _ in [(c.par(pano('jug', jugo, 4, 6, 'couro2', .045), WJ))]: pass
[projeta(chapa(o), ART, lambda p, n: (520+p.x*E_, 1420-p.y*E_, sm(.02, .25, n.z)*(1-sm(.24, .33, abs(p.x))*(1-sm(1.76, 1.86, p.y))))) for o, _ in c.P if o.name.startswith('jug')]
for q in ([jugo(i/4, 0) for i in range(5)], [jugo(1, i/6) for i in range(7)], [jugo(0, i/6) for i in range(7)], [jugo(i/4, 1) for i in range(5)], [jugo(.25, i/6) for i in range(1, 6)]): c.par(tubo('jub', [(*p, .016) for p in q], 'verm', 5), WJ)
# lascas de gelo atrás dos ombros (no lugar dos chifres do desenho: a mesma imponência, sem chifre)
for p, d, comp, r_ in (((.36, 1.72, -.26), (.62, 1, -.18), .62, .095), ((.46, 1.62, -.26), (1, .55, -.22), .50, .080), ((.24, 1.74, -.28), (.28, 1, -.22), .46, .075), ((.42, 1.50, -.28), (1, .10, -.30), .36, .062), ((.33, 1.80, -.22), (.95, 1, -.05), .30, .050)): c.par(ponta_(p, d, comp, r_, 'gelo2', 6, .75), WJ)
# caveira comprida do peito à cintura, com a coroa de aço por cima
zc = lambda py, k=0: zs(0, Y_(py))+k+.045
cv = carne('cav', [((0, Y_(545), zc(545, .01)), .115, (0, Y_(610), zc(610, .015)), .095, (1.05, 1, .75)), ((0, Y_(610), zc(610, .015)), .092, (0, Y_(765), zc(765, .045)), .050, (1.05, 1, .8)), ((X_(608), Y_(548), zc(548, -.005)), .040, (X_(600), Y_(605), zc(605)), .034, 's'), ((X_(560), Y_(700), zc(700, .02)), .040, (X_(540), Y_(775), zc(775, .04)), .026, 's')], 'osso', .016, 3, 900); c.poe(F(cv, -.1, .15), fixo((0, 1.38, 0)))
co = [(414, 462), (440, 442), (490, 486), (501, 428), (550, 428), (561, 486), (612, 442), (634, 462), (610, 500), (612, 530), (528, 614), (466, 546), (438, 520), (442, 497)]
o = prisma('cor', [(X_(a), Y_(b)) for a, b in co][::-1], .055, 'aco', None, .008, curva=lambda x, y_, z: (x, y_, zc(500, .10)+z-abs(x)*.42-max(0, y_-Y_(500))*.35)); c.poe(F(o, -.2, .1), fixo((0, 1.5, 0)))
# correias com rebites, medalhões de aço e as ferramentas presas na cintura
for px in (418, 629): x = X_(px); c.poe(F(tubo('cre', [(x, Y_(b), zs(x, Y_(b))+.012, .026) for b in range(530, 890, 40)], 'verm', 6, None, .5, (0, 0, 1)), 0, .3), wt)
for sg in (1, -1):
    for b in (502, 573): x = sg*.236; c.poe(F(torno('med', [(0, .022), (.026, .020), (.038, .008), (.038, -.010)], 'aco', 14, (x, Y_(b), zs(x, Y_(b))+(.055 if b < 550 else .03)), eixo=(sg*.25, .05, 1)), 0, .3), fixo((0, Y_(b), 0)))
def barra(x0, x1, y0, y1, r_, m='ferro', n=9): return F(tubo('bar', [(X_(x0+(x1-x0)*i/n), Y_(y0+(y1-y0)*i/n), max(zs(X_(x0+(x1-x0)*i/n), Y_(y0+(y1-y0)*i/n)), .18)+.022, r_) for i in range(n+1)], m, 6), -.1, .2)
for a in ((326, 655, 665, 676), (326, 650, 708, 712), (320, 660, 797, 803), (380, 705, 828, 842), (326, 668, 849, 846)): c.poe(barra(*a, .015), fixo((0, 1.12, 0)))
for px, py in ((697, 672), (703, 712)): q = V((X_(px), Y_(py), zs(X_(px), Y_(py))+.05)); c.poe(F(prisma('mar', [(-.040, .012), (.022, .012), (.022, .040), (.034, .040), (.034, -.040), (.022, -.040), (.022, -.012), (-.040, -.012)], .036, 'ferro', TM(q, y=32), .005), -.1, .2), fixo((0, 1.2, 0)))
xt, yt, rt = X_(728), Y_(822), .105; c.poe(tubo('ten', [(xt+math.cos(a)*rt*.9, yt+math.sin(a)*rt, zs(.28, yt)-.02-math.cos(a)*.05, .017) for a in [2*PI*i/20 for i in range(21)]], 'corr', 6), fixo((0, 1.05, 0))); c.poe(tubo('te2', [(xt+.095, yt+.004, zs(.28, yt)-.07, .022), (xt+.165, yt+.004, zs(.28, yt)-.10, .018)], 'corr', 6), fixo((0, 1.05, 0)))
c.poe(F(carne('bls', [((X_(300), Y_(840), .17), .085, (X_(275), Y_(882), .15), .075, (1, 1, .85))], 'couro', .018, 3, 320), 0, .3), 'Hips')
# avental comprido e rasgado, abas de couro dos lados
wa = lambda p: {'Hips': .64, 'LeftUpperLeg': .18, 'RightUpperLeg': .18}; za = lambda y_: .355+.055*sm(1.05, .50, y_)
av = lambda a, b: (X_(431)+(X_(621)-X_(431))*a, Y_(800)-(Y_(800)-Y_(1128))*b, za(Y_(800)-(Y_(800)-Y_(1128))*b)-.35*((a-.5)*.33)**2*4); c.poe(F(pano('ave', av, 14, 12, 'couro', .016, .16, 9), 0, .25), wa)
for sg in (1, -1):
    g = lambda x, y_, z, sg=sg: (sg*x, y_, za(y_)-.045-(x-.14)*.75+z); c.poe(F(prisma('aba', [(.13, Y_(840)), (.30, Y_(840)), (.285, Y_(930)), (.235, Y_(972)), (.13, Y_(995))][::sg], .022, 'verm', None, .004, curva=g), 0, .3, None if sg < 0 else None), lambda p, sg=sg: {'Hips': .55, ('Left' if sg > 0 else 'Right')+'UpperLeg': .45})
c.poe(tubo('cto', [(math.sin(a)*.345, 1.075, math.cos(a)*.315-.01, .030) for a in [2*PI*i/28 for i in range(29)]], 'verm', 6, None, .6, (0, 1, 0)), {'Hips': 1}.__class__ and (lambda p: {'Hips': .7, 'Spine': .3}))
# joelheira de couro, caneleira larga de aço com corrente e botas redondas (o desenho tem as pernas abertas: a projeção anda para o lado)
x0 = c.J['LeftLowerLeg'][1][0]; zl = c.J['LeftLowerLeg'][1][2]; CX = [(.0, 268), (.16, 288), (.30, 306), (.45, 322), (.62, 332), (.72, 334)]
def perna(o, w, a0=.05, a1=.35, k=1, topo=9):
    f_ = lambda s_: (lambda p, n: (tabela(CX, p.y)*(1 if s_ < 0 else 1)+(p.x+x0)*E_*k if s_ < 0 else 1040-(tabela(CX, p.y)-(p.x-x0)*E_*k), 1420-min(p.y, topo)*E_, sm(a0, a1, n.z))); e = c.par(o, w)[1]; e = c.P[-1][0]; projeta(o, ART, f_(1)); projeta(e, ART, f_(-1)); return o
def cano(S_, m, n=10, esp_=.022): return chapa(c.loft([(y_, a, b, x0+.012, zl+z) for y_, a, b, z in S_], m, n, esp=esp_))
perna(cano([(.42, .150, .160, .0), (.56, .172, .180, .005), (.70, .168, .172, .005), (.725, .150, .155, .0)], 'couro', 10), lambda p: {'LeftUpperLeg': .55, 'LeftLowerLeg': .45})
perna(cano([(.13, .118, .132, .004), (.20, .128, .142, .002), (.34, .154, .170, -.006), (.50, .180, .204, -.010), (.585, .168, .186, .004), (.60, .150, .160, .010)], 'aco', 10, .026), 'LeftLowerLeg')
def elos(n, y0, inc, f0):   # corrente de elos grossos em volta da caneleira
    L = []
    for i in range(n):
        a = 2*PI*i/n; e = V((math.sin(a), 0, math.cos(a))); t = V((math.cos(a), inc*math.cos(a+f0), -math.sin(a))).normalized(); o = V((x0+.012, y0+inc*math.sin(a+f0)*.16, zl-.003))+V((e.x*.172, 0, e.z*.184)); u_ = V((0, 1, 0)) if i % 2 else (e+V((0, .5, 0))).normalized()
        L.append(tubo('elo', [(*(o+t*math.cos(b)*.046+u_*math.sin(b)*.028), .0115) for b in [2*PI*j/9 for j in range(10)]], 'corr', 5))
    return junta(L, 'corrente')
c.par(elos(16, .275, .28, 0), 'LeftLowerLeg'); c.par(elos(16, .335, -.25, .6), 'LeftLowerLeg')
fo, to = c.J['LeftFoot'][1], c.J['LeftToes'][1]
perna(carne('bot', [((x0, .135, fo[2]-.01), .128, (x0, .21, fo[2]+.01), .125), ((x0, .092, fo[2]-.05), .108, (x0+.006, .098, .13), .122, (1.1, .95, 1)), ((x0+.006, .100, .13), .126, (x0+.012, .090, .235), .112, (1.2, .95, 1))], 'bota', .020, 3, 700), lambda p: {'LeftFoot': 1-sm(.10, .16, p.z), 'LeftToes': sm(.10, .16, p.z)}, .1, .4, .85, .095)
SO = [(-.115, -.23), (.115, -.23), (.125, .0), (.162, .18), (.135, .32), (.01, .365), (-.12, .32), (-.150, .18), (-.115, .0)]; perna(prisma('sol', SO, .050, 'sola', TM((x0+.004, .026, 0))@Matrix(((1, 0, 0, 0), (0, 0, 1, 0), (0, 1, 0, 0), (0, 0, 0, 1))), .010), lambda p: {'LeftFoot': 1-sm(.10, .16, p.z), 'LeftToes': sm(.10, .16, p.z)}, .1, .4, .85)
# mechas grossas dos lados da barba, presas em argolas de aço com pedra de gelo
hx, hy, hz = c.J['Head'][1]; wl = lambda p: {'Head': .62, 'UpperChest': .38}
for sg in (1, -1):
    T = [(sg*.105, hy+.115, hz+.085, .040), (sg*.135, hy+.030, hz+.155, .052), (sg*.150, hy-.040, hz+.195, .050), (sg*.160, hy-.130, hz+.215, .014)]; c.poe(tubo('lat', T, 'juba0', 9, 9), wl); eix = V((sg*.10, -1, .45)).normalized(); q = V((sg*.150, hy-.035, hz+.193))
    c.poe(torno('arg', [(.052, -.036), (.064, -.032), (.068, 0), (.064, .032), (.050, .036)], 'aro', 16, q, eixo=eix), wl)
    for a in (-22, 30): d = V((math.sin(math.radians(a)), .25, math.cos(math.radians(a)))); c.poe(esfera('ped', q+d*.066, .0125, 'runa', (1.2, 1, .7), 1), wl)
    P = [(V((sg*(.105+.05*t)+.018*math.cos(b), hy+.10-.12*t, hz+.10+.085*t+.030)), (sg*(.35+.2*math.cos(b)), -1, .55), (math.cos(b)*.8, .2, 1)) for t in (0, .3) for b in (0, 1.0, 2.1, 3.1)]; c.poe(mechas('laa', P, 'barba', .115, .040, .0, .06, 5, seed=7, sobe=.10), wl)
    P = [(q+V((.020*k, -.035, .012)), (sg*.12+.25*k, -1, .10), (k*.4, .1, 1)) for k in (-1.5, -.75, 0, .75, 1.5)]; c.poe(mechas('lab', P, 'barba', .125, .034, .0, .05, 5, seed=9, sobe=.12), wl)
ZR = lambda p, n, m: .42 if m in ('juba', 'barba', 'juba0', 'calca', 'corr', 'gelo2') else 2.2 if m in ('pele', 'branco') and abs(p.x) < .15 and p.y > hy+.03 and p.z > hz else .6 if n.z < -.1 else 1.25   # mais pintura no rosto e no desenho, menos no cabelo e nas costas
if __name__ == '__main__': C.fecha(2048, extra=dict(alt=2.3), zoom=ZR)

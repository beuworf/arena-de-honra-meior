# Jack Geisel, forma de homem-urso (F6u): o corpo padrão do jogo com as medidas do urso antigo (2,3 m curvado, tronco enorme, braços até o chão),
# a mesma roupa, runas e cristais do jack.py, cabeça de urso e pelagem. python3 fera.py -> modelos/chefe_fera.json; depois python3 urso.py refaz as animações.
import sys, os, runpy; A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, '..', 'combate')]
globals().update({k: v for k, v in runpy.run_path(os.path.join(A, 'jack.py'), init_globals=dict(FERA=1)).items() if not k.startswith('__')})
rd = random.Random(12); mat('cara', 0xe4dfe4, 0x6a6488, 0xffffff, .5, .8, 12, 'pelo', var=.12, pinta=1); mat('foc', 0xc89c8c, 0x5a3436, 0xf8e4d8, .6, .5, 10, var=.12, pinta=1); mat('nariz', 0x1c1a24, 0x050508, 0xa8b0d0, 1, .25, 14, met=.35); mat('boca', 0x7a1c2c, 0x28060e, None, rug=.2); mat('dente', 0xfaf0d4, 0x9a7c50, 0xffffff, .8, .15); mat('orelha', 0xb07078, 0x4a2830, None, rug=.3)
# ---- cabeça: crânio largo, focinho curto, boca entreaberta com presas (espaço do herói; o molda() aumenta depois)
Y = 1.715; hw = lambda p: {'Head': sm(1.48, 1.62, p.y), 'UpperChest': 1-sm(1.48, 1.62, p.y)}
c.poe(carne('cab', [((0, Y+.045, -.020), .098, (0, Y+.010, -.045), .104, (1.08, .95, 1)), ((.034, Y+.062, .045), .042, (.052, Y+.030, .040), .050, 's'), ((.076, Y-.030, .005), .056, (.066, Y-.075, .010), .052, 's'), ((0, 1.62, -.050), .092, (0, 1.53, -.060), .100, (1.25, 1, 1)), ((0, Y+.005, .060), .056, (0, Y-.010, .100), .047, (1.05, .95, 1))], 'cara', .0095, 3, 2300, .003), hw)
c.poe(carne('foc', [((0, Y-.012, .085), .047, (0, Y-.020, .150), .037, (1.12, .86, 1)), ((.020, Y-.036, .120), .024, (.017, Y-.036, .156), .021, 's')], 'foc', .0062, 3, 1000), 'Head')
c.poe(carne('man', [((0, Y-.088, .040), .045, (0, Y-.092, .128), .025, (1.1, .75, 1))], 'foc', .0062, 3, 480), 'Head'); c.poe(esfera('bo', (0, Y-.066, .092), .040, 'boca', (1.0, .52, 1.15)), 'Head')
c.poe(carne('nar', [((.012, Y+.006, .182), .0165, (-.012, Y+.006, .182), .0165), ((0, Y-.006, .186), .013, (0, Y-.018, .180), .008), ((.017, Y-.003, .182), .0105, None, None, 's')], 'nariz', .0042, 2, 420), 'Head'); [c.poe(esfera('nz', (sg*.0125, Y-.002, .1975), .0052, 'preto', (1.2, .8, .7), 1), 'Head') for sg in (1, -1)]; c.poe(tubo('fil', [(0, Y-.016, .188, .0022), (0, Y-.034, .182, .0026), (0, Y-.046, .172, .0018)], 'preto', 5), 'Head')
for sg in (1, -1):
    for x, y0, z, k in ((.024, Y-.046, .160, -.034), (.031, Y-.046, .128, -.018), (.012, Y-.048, .172, -.013)): c.poe(tubo('de', [(sg*x, y0+.006, z, .0075), (sg*x, y0+k*.5, z+.002, .0058), (sg*x*.98, y0+k, z-.002, .0008)], 'dente', 5), 'Head')
    c.poe(tubo('df', [(sg*.021, Y-.084, .140, .0068), (sg*.022, Y-.066, .144, .0050), (sg*.022, Y-.050, .143, .0008)], 'dente', 5), 'Head')
    c.poe(carne('or', [((sg*.088, Y+.105, -.030), .036, (sg*.100, Y+.128, -.034), .034, (1, 1, .55))], 'cara', .0065, 2, 420), 'Head'); c.poe(esfera('ori', (sg*.099, Y+.124, -.014), .025, 'orelha', (1, 1.15, .35)), 'Head'); c.poe(mechas('orp', [(V((sg*(.099+.024*math.sin(a)), Y+.126+.026*math.cos(a), -.028)), (math.sin(a)*.5*sg*sg, math.cos(a), .10), (0, .3, 1), 1) for a in [math.radians(-110+220*i/9) for i in range(10)]]+[(V((sg*(.090+.006*i), Y+.104, -.012)), (sg*.10*(i-1), 1, .25), (0, .2, 1), 1.1) for i in range(4)], 'cab', .040, .012, .05, .1, 4, seed=4, sobe=.1), 'Head')
# olho aceso, sobrancelhas fechadas e tapa-olho assentados na superfície do crânio
cab = next(o for o, _ in c.P if o.name.startswith('cab')); H.alvo(cab); zf = lambda x, y: H.cola(V((x, y, .5)), V((x, y, -.1)))[0].z
def no(x, y, f=0): return V((x, y, zf(x, y)+f))
q = no(.046, Y+.028); c.poe(esfera('olh', q-V((0, 0, .004)), .0215, 'preto', (1.30, .78, .60), 3), 'Head'); c.poe(esfera('iri', q+V((-.001, -.001, .0050)), .0150, 'runa', (1.25, .74, .50), 3), 'Head'); c.poe(tubo('pal', [(*no(.018, Y+.022, .010), .006), (*no(.034, Y+.040, .013), .0085), (*no(.056, Y+.046, .010), .0085), (*no(.074, Y+.038, .003), .005)], 'cara', 7, 9), 'Head'); P = []
for sg in (1, -1):   # sobrancelhas em mechas, fechadas no meio
    for k_ in range(5): x = .012+.013*k_; P.append((no(sg*x, Y+.038+.006*k_, .011-.0012*k_), (sg, .55-.10*k_, -.10-.10*k_), (0, .35, 1), 1.05-.05*k_))
c.poe(mechas('sob', P, 'cab', .058, .0165, .05, .04, 4, seed=8, sobe=.14, var=.1), 'Head')
fo_ = [o for o, _ in c.P if o.name.startswith('foc') or o.name.startswith('man')]; [pinta(o, lambda p, n: (0x4e2c34, .75*max(sm(Y-.030, Y-.050, p.y)*sm(.10, .13, p.z), .55*(math.sin(p.z*330) > .72)*(p.y > Y+.004)*sm(.165, .15, p.z)))) for o in fo_]
pinta(cab, lambda p, n: (0x4c4668, .60*max(math.exp(-((V((abs(p.x), p.y, 0))-V((.044, Y+.026, 0))).length/.030)**2)*(p.z > 0), .5*math.exp(-(p.x/.012)**2)*sm(Y+.03, Y+.07, p.y)*(p.z > 0))) if p.y > Y-.08 else None)
c.poe(prisma('tap', [(-.030, .022), (.026, .024), (.031, .002), (.012, -.030), (-.012, -.030), (-.030, -.004)], .010, 'preto', None, .003, curva=lambda x, y, z: (-.047+x, Y+.030+y, zf(max(-.074, min(-.020, -.047+x)), Y+.030+y)+.012+z)), 'Head')
def tira(a0, a1, y0, y1, n=20):
    P = []
    for i in range(n+1): a = math.radians(a0+(a1-a0)*i/n); y_ = y0+(y1-y0)*i/n; q, _ = H.cola(V((math.sin(a)*.3, y_, math.cos(a)*.3)), V((0, y_, -.01))); q and P.append((*(q+V((math.sin(a), 0, math.cos(a)))*.005), .0085))
    len(P) > 1 and c.poe(tubo('tira', P, 'preto', 5, ach=.45), 'Head')
tira(-16, 118, Y+.050, Y+.098); tira(-38, -118, Y+.034, Y+.040)
# juba branca: coroa penteada para trás, bochechas, barba em duas pontas amarradas e tranças (marcas do Jack)
P = []; O, R_ = (0, Y+.012, -.035), (.112, .118, .112)
for el, n_ in ((78, 8), (60, 14), (42, 18), (24, 20), (6, 21), (-14, 20), (-34, 18)):
    for i in range(n_):
        az = -180+360*(i+.5*(el % 36 == 6))/n_+rd.uniform(-4, 4)
        if abs(az) < (80 if el < 30 else 30 if el < 50 else 0): continue
        p, n = casca(O, R_, az, el); P.append((p, tang(n, (-p.x*.5, -.12-.6*(el < 15), -1), .30), n, 1+.25*(el < 15)))
for i in range(15): az = -49+7*i; p, n = casca(O, R_, az, 33+rd.uniform(-2, 3)-.004*az*az); q, m_ = H.cola(p+n*.1, p-n*.1); P.append(((q or p)-n*.002, tang(n, (-p.x*1.5, .55, -1), .16), n, .8))   # testa: franja curta penteada para trás
c.poe(mechas('jub', P, 'cab', .135, .029, .18, .12, 5, seed=5, sobe=.12), hw); P = []
for sg in (1, -1):   # bochechas: leque de mechas do olho até o queixo
    for lin in range(3):
        for i in range(8): v = i/7; P.append((V((sg*(.084+.010*lin-.030*v), Y+.040-.135*v, .034-.022*lin+.024*v)), (sg*(1-.45*v), -.35-1.1*v, -.42+.35*v), (sg*.8, 0, .6), 1+.12*lin))
c.poe(mechas('boc', P[::-1], 'cab', .092, .021, .12, .10, 5, seed=15, sobe=.10), hw)
c.poe(carne('bb0', [((0, Y-.110, .050), .040, (0, Y-.20, .070), .034, (1.3, 1, .8))], 'cab0', .011, 2, 260), lambda p: {'Head': sm(1.44, 1.60, p.y), 'UpperChest': 1-sm(1.44, 1.60, p.y)}); P = []
for el, comp, n_ in ((-66, 1.2, 10), (-48, 1.1, 14), (-30, .95, 16), (-12, .8, 16)):
    for i in range(n_): az = -84+168*(i+.5)/n_+rd.uniform(-3, 3); p, n = casca((0, Y-.078, .030), (.074, .062, .074), az, el); P.append((p, (math.sin(math.radians(az))*.25-p.x*.6, -1, .16), (n+V((0, .2, .5))).normalized(), comp*(1.1-.3*abs(az)/84)))
c.poe(mechas('bar', P, 'cab', .150, .025, .05, .08, 5, seed=9, sobe=.07), lambda p: {'Head': sm(1.44, 1.60, p.y), 'UpperChest': 1-sm(1.44, 1.60, p.y)})
wb_ = lambda p: {'Head': .35+.65*sm(1.42, 1.60, p.y), 'UpperChest': .65*(1-sm(1.42, 1.60, p.y))}
for sg in (1, -1):
    x = sg*.036; c.poe(torno('am', [(.015, -.018), (.022, -.013), (.020, 0), (.022, .013), (.015, .018)], 'couro', 12, (x, Y-.235, .124)), wb_)
    c.poe(mechas('pt', [(V((x+.006*k_, Y-.150, .108)), (-.03*k_, -1, .16), (k_*.5, .1, 1), .85) for k_ in (-2, -1, 0, 1, 2)]+[(V((x+.005*k_, Y-.242, .125)), (.10*k_, -1, .03), (k_*.5, .1, 1), .9) for k_ in (-2, -1, 0, 1, 2)], 'cab', .110, .018, .0, .03, 5, seed=7, sobe=.10), wb_)
    c.poe(trancas([(sg*.096, Y+.06, .020), (sg*.124, Y-.01, .024), (sg*.128, Y-.10, .046), (sg*.118, Y-.20, .078), (sg*.112, Y-.27, .092)], .0190, 'cabt', 6, .72), wb_); c.poe(torno('at', [(.009, -.011), (.017, -.008), (.017, .008), (.009, .011)], 'bronze', 10, (sg*.112, Y-.268, .092)), wb_)
H.alvo(corpo)
def no_braco(x, a, p0):   # ponto na pele do braço, na volta a
    e = V((x, p0.y-.004, p0.z)); n = V((0, math.sin(a), math.cos(a))); q, _ = H.cola(e+n*.2, e); return q if q else e+n*.055
# pelagem em fileiras: ombros e braços inteiros (branca que escurece no antebraço), peito e pés
P, Q1 = [], []; wu = lambda p: {'LeftUpperArm': 1-sm(l.x-.04, l.x+.04, p.x), 'LeftLowerArm': sm(l.x-.04, l.x+.04, p.x)}
for lin in range(7):
    x = u.x+.030+.040*lin
    for i in range(13): a = -.95+(PI+1.9)*(i+.5*(lin % 2))/13+rd.uniform(-.08, .08); n = V((.1, math.sin(a), math.cos(a))); P.append((no_braco(x, a, u), (1.3, n.y*.30, n.z*.30), n))
c.par(mechas('pu', P, 'pelo', .098, .0195, .06, .17, 4, seed=3, sobe=.12), wu)
for lin in range(5):
    x = l.x+.040+.038*lin
    for i in range(12): a = 2*PI*(i+.5*(lin % 2))/12+rd.uniform(-.1, .1); n = V((.1, math.sin(a), math.cos(a))); Q1.append((no_braco(x, a, l), (1.3, n.y*.28, n.z*.28), n))
c.par(mechas('pf', Q1, 'escura', .086, .0165, .06, .17, 4, seed=4, sobe=.12), 'LeftLowerArm')
P = [(V((h.x+.030+.022*(i % 3), h.y+.026-.002*(i % 3), h.z-.036+.0125*i*.55)), (1, .12, 0), (0, 1, 0), .8) for i in range(11)]; c.par(mechas('pm', P, 'escura', .058, .015, .05, .15, 4, seed=21, sobe=.10), 'LeftHand')
P = []
for lin in range(3):
    for sg in (1, -1):
        for i in range(7): P.append((V((sg*(.015+.024*i), 1.385+.030*lin+.004*i, .098-.004*i)), (sg*.35, -1.4, .40), (sg*.2, .2, 1)))
c.poe(mechas('pc', P, 'pelo', .092, .022, .08, .13, 4, seed=6, sobe=.10), 'UpperChest')
P = [(V((c.TO.x-.042+.021*(i % 5), .066-.010*(i//5), c.FO.z-.005+.036*(i//5))), (0, .12, 1), (0, 1, .2)) for i in range(20)]; c.par(mechas('pp2', P, 'escura', .056, .015, .15, .14, 4, seed=8, sobe=.12), 'LeftFoot')
molda(c, {'Hips': (0, 1.02, -.04), 'Spine': (0, 1.18, -.03), 'Chest': (0, 1.38, -.02), 'UpperChest': (0, 1.60, -.01), 'Neck': (0, 1.88, .03), 'Head': (0, 2.00, .05), 'LeftShoulder': (.10, 1.83, -.03), 'LeftUpperArm': (.54, 1.79, -.02), 'LeftLowerArm': (1.02, 1.79, -.025), 'LeftHand': (1.50, 1.79, -.02), 'LeftUpperLeg': (.25, .99, -.04), 'LeftLowerLeg': (.25, .55, -.02), 'LeftFoot': (.25, .150, -.07), 'LeftToes': (.25, .030, .17)},
    {'*': (2.3, 1.5, 2.4), 'Hips': (2.15, 1.30, 2.3), 'Spine': (2.25, 1.75, 2.45), 'Chest': (2.4, 1.70, 2.6), 'UpperChest': (2.45, 1.45, 2.5), 'Neck': (2.0, 1.4, 2.0), 'Head': (1.95, 1.80, 1.95), 'LeftShoulder': (2.3, 1.65, 2.3), 'LeftUpperArm': (1.91, 2.2, 2.3), 'LeftLowerArm': (1.97, 2.6, 2.6), 'LeftHand': (2.0, 2.4, 2.3), 'LeftUpperLeg': (2.1, 1.03, 2.1), 'LeftLowerLeg': (1.95, .88, 1.95), 'LeftFoot': (2.0, 1.75, 1.85), 'LeftToes': (2.0, 1.75, 1.85)})
C.fecha(extra=dict(alt=2.3), zoom=lambda p, n, m: .45 if m in ('pelo', 'cab', 'cab0', 'cabt', 'escura', 'pelb', 'calca', 'garra', 'cris') else 2 if m in ('cara', 'foc', 'boca', 'dente', 'nariz', 'olho', 'runa') else 1.2)

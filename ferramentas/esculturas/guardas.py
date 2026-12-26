# Sentinelas: guardiões celestes de armadura completa, um do Sol (ouro) e um da Lua (prata e azul)
import sys, os; A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, '..', 'combate')]
from pecas import *
esc.CEL[0] = .60
def laminas(c, k):   # barriga em lâminas sobrepostas, quilha no peito e gravação em volta do emblema
    yc = c.UC.y; y0 = c.SP.y-.015; y1 = yc-.075
    for i in range(4):
        a = y0+(y1-y0)*i/4; b = y0+(y1-y0)*(i+1)/4+.012; r_ = lambda y: (.150+.026*sm(c.CH.y-.02, yc-.02, y), .128+.026*sm(c.CH.y-.02, yc-.02, y)); S = [(a, r_(a)[0]*k+.016, r_(a)[1]*k+.020, 0, -.006), (b, r_(b)[0]*k+.006, r_(b)[1]*k+.008, 0, -.006)]
        c.v(c.loft(S, 'aco2' if i % 2 else 'aco', 30, (-115, 115), .012, rel=lambda a_, y: .012*math.exp(-(math.sin(a_)/.13)**2)*(math.cos(a_) > 0))); c.v(c.friso(0, 'fino', .0065, 4))
    for sg in (-1, 1):
        c.v(tubo('gv', [(sg*.022, yc+.125, .135, .004), (sg*.085, yc+.105, .152, .006), (sg*.150, yc+.040, .142, .006), (sg*.165, yc-.030, .125, .005), (sg*.120, yc-.075, .160, .004), (sg*.075, yc-.090, .176, .002)], 'fino', 5, 16))
        for j in range(3): c.v(esfera('rb', (sg*(.185+.004*j), yc+.035-.045*j, .098-.004*j), .009, 'fino', sub=1))
def crista(c, m, tr, b):   # quilha de três pontas por cima da ombreira e rebites na beirada
    q = V((c.UA.x+.035, c.UA.y+.03, c.UA.z+.002)); R = .125*b
    for dz, h in ((0, .030), (.052, .018), (-.052, .018)):
        P = []
        for i in range(9): t = math.radians(-52+136*i/8); P.append((*(q+V((math.sin(t)*R*1.10, math.cos(t)*R*1.13+.004, dz*(1-.25*abs(i-4)/4)))), .006+h*.55*math.sin(PI*(i+.6)/9.2)))
        c.par(tubo('cq', P, tr if dz else m, 5, 14, .55, ref=(0, 0, 1)), lambda p: {'LeftUpperArm': .30, 'LeftShoulder': .70})
def faz(sol):
    C = c = Hum('guarda_sol' if sol else 'guarda_lua')
    if sol: mat('aco', 0xc8821c, 0x4a1e08, 0xfff0b4, .8, .12, 8, 'placa', met=1, var=.10); mat('aco2', 0x7a2412, 0x2a0a08, 0xf0a060, .8, .12, 8, 'placa', met=.8, var=.10); mat('fino', 0xf4e8c8, 0x8a6434, 0xffffff, .6, .1, 9, 'placa', met=1, var=.06); mat('pano', 0xa82418, 0x4a0a0c, 0xe8704a, .3, .5, 8, 'pano', var=.15); mat('luz', 0xffb030, brilho=1)
    else: mat('aco', 0x687cae, 0x1c2650, 0xf4faff, .8, .12, 8, 'placa', met=1, var=.10); mat('aco2', 0x26346a, 0x0c1230, 0x9ab8f4, .8, .12, 8, 'placa', met=.8, var=.10); mat('fino', 0xe2eaf6, 0x5a6890, 0xffffff, .6, .1, 9, 'placa', met=1, var=.06); mat('pano', 0x283f98, 0x101a4c, 0x7a9aea, .3, .5, 8, 'pano', var=.15); mat('luz', 0x70c8ff, brilho=1)
    mat('malha', 0x3a3c44, 0x0c0c12, 0x9aa0ac, .6, .9, 14, 'escama'); mat('couro', 0x3a2418, 0x100806, 0x8a6040, .7, .6, 9); mat('preto', 0x08080c, 0x020204, None, rug=.1)
    c.corpo('malha', 1.04, 'TBPN', 2600); yc = c.UC.y; c.couraca('aco', 'fino', 1.10, abd=False); k_ = 1.10; laminas(c, k_); c.cinto('couro', 'fino', b=1.10)
    c.saia('aco', 'fino', 9, comp=.24, b=1.08, linhas=2, seed=2, vao=34, larg=1.2)
    c.poe(pano('tb', lambda u, v: ((u-.5)*(.20+.03*v), c.HI.y+.05-.62*v, .188+.06*v+.012*math.cos((u-.5)*10)), 6, 8, 'pano', .010, 0, 4), lambda p: c.wb(p, .3)); c.poe(tubo('tbb', [((u-.5)*.232, c.HI.y+.05-.615, .248+.012*math.cos((u-.5)*10), .010) for u in [k/6 for k in range(7)]], 'fino', 4), lambda p: c.wb(p, .3))
    # emblema no peito
    if sol:
        c.poe(torno('so', [(0,.024),(.035,.020),(.045,.008),(.045,-.01)], 'luz', 16, (0, yc-.02, .196), eixo=(0,.05,1)), 'UpperChest')
        for k in range(12): a = 2*PI*k/12; r = .105 if k % 2 == 0 else .080; c.poe(tubo('ra', [(math.sin(a)*.05, yc-.02+math.cos(a)*.05, .196, .013), (math.sin(a)*r, yc-.02+math.cos(a)*r, .186-.03*abs(math.sin(a)), .002)], 'fino', 4), 'UpperChest')
    else:
        c.poe(tubo('lu', [(math.sin(a)*.062+.010, yc-.02+math.cos(a)*.062, .192-.02*abs(math.sin(a)), .020*math.sin((a+2.5)/5*PI)**.8+.001) for a in [-2.5+5*k/14+PI/2*0 for k in range(15)]], 'luz', 6), 'UpperChest')
        for k in range(3): c.poe(esfera('es', (.0+(k-1)*.06, yc+.075-.012*abs(k-1), .172), .011, 'luz', sub=1), 'UpperChest')
    c.ombreira('aco', 'fino', 1.12, 4, alto=.01); u = c.UA; crista(c, 'aco2', 'fino', 1.12)
    for k in range(3): c.espinho((u.x+.02+.05*k, u.y+.165-.03*k, u.z), (.25+.3*k, 1, -.1), .10+.02*(k == 1), .022, 'fino', {'LeftUpperArm': .55, 'LeftShoulder': .45}.copy and (lambda p: {'LeftUpperArm': .55, 'LeftShoulder': .45}))
    c.braco_malha('aco', 'fino', 1.05); c.cotoveleira('aco', 1.1); c.bracal('aco', 'fino', 1.12); c.punho('aco', 1.12); c.coxote('aco', 'fino', 1.04); c.joelheira('aco', 'fino', 1.08, .06); c.greva('aco', 'fino', 1.08); c.capa('pano', 'fino', .12, .21, .42, 5, 0, fund=-.17)
    # gola e elmo fechado com fenda acesa
    c.v(c.loft([(c.NE.y-.045, .125, .112, 0, -.035), (c.NE.y+.02, .108, .102, 0, -.03), (c.NE.y+.055, .112, .108, 0, -.028)], 'aco', 20, esp=.012), 'UpperChest'); c.v(c.friso(-1, 'fino', .010), 'UpperChest')
    h = c.HD+V((0, .10, .0)); pr = lambda a, y: .022*math.exp(-(math.sin(a)/.22)**2)*(math.cos(a) > 0)*(1-sm(h.y+.05, h.y+.13, y)); e = c.loft([(h.y-.125, .088, .100, 0, h.z+.004), (h.y-.06, .104, .118, 0, h.z+.004), (h.y+.0, .108, .124, 0, h.z), (h.y+.06, .102, .116, 0, h.z-.003), (h.y+.105, .078, .090, 0, h.z-.006), (h.y+.135, .040, .046, 0, h.z-.008), (h.y+.145, .004, .005, 0, h.z-.008)], 'aco', 28, esp=.010, rel=pr); c.poe(e, 'Head'); c.poe(c.friso(0, 'fino', .011), 'Head')
    vs = c.loft([(h.y-.135, .092, .108, 0, h.z+.006), (h.y-.06, .110, .127, 0, h.z+.006), (h.y-.012, .114, .132, 0, h.z+.002)], 'aco2', 18, (-78, 78), .010, rel=pr); c.poe(vs, 'Head'); c.poe(c.friso(-1, 'fino', .006, 4), 'Head'); [c.poe(c.frisoL(q_, 'fino', .006, 4), 'Head') for q_ in (0, -1)]
    c.poe(tubo('cz', [(0, h.y+.12, h.z+.075, .009), (0, h.y+.05, h.z+.142, .011), (0, h.y-.05, h.z+.158, .011), (0, h.y-.130, h.z+.140, .008)], 'fino', 6, 9), 'Head')
    for sg in (-1, 1):
        c.poe(tubo('fe', [(sg*.016, h.y+.008, h.z+.142, .006), (sg*.045, h.y+.014, h.z+.120, .0105), (sg*.082, h.y+.026, h.z+.082, .004)], 'luz', 6, 8, .7), 'Head'); c.poe(tubo('so', [(sg*.010, h.y+.030, h.z+.148, .009), (sg*.048, h.y+.036, h.z+.123, .012), (sg*.095, h.y+.055, h.z+.070, .008)], 'fino', 6, 8), 'Head')
        for k in range(4): c.poe(tubo('re', [(sg*(.028+.017*k), h.y-.035-.004*k, h.z+.138-.010*k, .004), (sg*(.026+.016*k), h.y-.085, h.z+.134-.010*k, .004)], 'preto', 4), 'Head')
    if sol:   # coroa de raios + disco solar atrás
        for k in range(9): a = math.radians(-100+25*k); c.poe(prisma('rs', [(-.016, 0), (.016, 0), (0, .20 if k % 2 == 0 else .14)], .012, 'fino', TM((math.sin(a)*.10, h.y+.05+math.cos(a)*.085, h.z-.045), z=-math.degrees(a)), .003), 'Head')
        c.poe(tubo('ha', [(math.sin(a)*.155, h.y+.06+math.cos(a)*.155, h.z-.055, .011) for a in [math.radians(-118+236*k/20) for k in range(21)]], 'aco', 6), 'Head')
    else:   # crescente e pluma
        c.poe(tubo('cr', [(math.sin(a)*.185, h.y+.215-math.cos(a)*.150, h.z-.02, .003+.022*math.cos(a*.60)**1.2) for a in [math.radians(-145+290*k/22) for k in range(23)]], 'fino', 7), 'Head'); c.poe(esfera('jo', (0, h.y+.20, h.z-.02), .022, 'luz'), 'Head')
    rd = random.Random(3); c.poe(pelos('pl', [(V((rd.uniform(-.012, .012), h.y+.145-.020*k*.8-(k/14)**2*.10, h.z-.02-.011*k)), (rd.uniform(-.25, .25), .55-.09*k, -1)) for k in range(14) for _ in range(2)], 'pano', .20, .026, seed=4, jit=.2), 'Head')
    c.haste('couro', -.36, 1.20, .021, tr='fino')
    if sol:   # machado duplo do sol
        for sg in (1, -1): c.lam([(sg*x, 1.0+y) for x, y in ((.02,.06),(.10,.07),(.24,.24),(.31,.22),(.345,.10),(.35,0),(.345,-.10),(.31,-.22),(.24,-.24),(.10,-.07),(.02,-.06))][::sg], 'fino', .036, bis=.013); c.lam([(sg*x, 1.0+y) for x, y in ((.02,.045),(.10,.05),(.20,.15),(.24,0),(.20,-.15),(.10,-.05),(.02,-.045))][::sg], 'aco', .052)
        for sg in (1, -1): c.poe(poe(torno('di', [(0,.036),(.045,.034),(.060,.026),(.066,0)], 'luz', 14, eixo=(0,0,sg)), c.MW@TM((0, 1.0, 0))), 'LeftHand')
        c.lamina([(1.18,.030,0),(1.24,.034,0),(1.40,.001,0)], 'fino')
    else:   # martelo da lua
        c.poe(poe(junta([torno('ma', [(.0,-.245),(.115,-.245),(.130,-.225),(.130,-.165),(.090,-.145),(.082,0),(.090,.145),(.130,.165),(.130,.225),(.115,.245),(0,.245)], 'aco', 8, eixo=(1,0,0))]+[torno('mf', [(.133,x-.014),(.142,x-.008),(.142,x+.008),(.133,x+.014)], 'fino', 8, eixo=(1,0,0)) for x in (-.185, .185)]+[torno('mg', [(.0,.262*s),(.06,.258*s),(.075,.246*s)], 'luz', 12, eixo=(1,0,0)) for s in (-1, 1)]), c.MW@TM((0, 1.05, 0))), 'LeftHand')
        for sg in (1, -1): c.poe(poe(tubo('lm', [(math.sin(a)*.05+.0, math.cos(a)*.05, .088*sg, .014*math.cos(a*.55)+.001) for a in [-2.4+4.8*k/10 for k in range(11)]], 'luz', 5), c.MW@TM((0, 1.05, 0))), 'LeftHand')
        c.lamina([(1.16,.026,0),(1.22,.030,0),(1.36,.001,0)], 'fino')
    C.fecha(2048, zoom=lambda p, n, m: 2.0 if p.y > c.HD.y-.04 and p.z > -.03 and abs(p.x) < .16 else .55 if n.z < -.3 and m == 'pano' else 1.6 if p.z > .08 and p.y > c.HI.y else 1)
for a in (sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['sol', 'lua']): faz(a == 'sol')

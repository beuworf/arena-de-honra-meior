# Sentinelas: guardiões celestes de armadura completa, um do Sol (ouro) e um da Lua (prata e azul)
import sys, os; A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, '..', 'combate')]
from pecas import *
def faz(sol):
    C = c = Hum('guarda_sol' if sol else 'guarda_lua')
    if sol: mat('aco', 0xb98a3c, 0x3a1c0a, 0xffe6a0, 1, .45, 8, 'martelado', met=.7); mat('fino', 0xe8d8b0, 0x5a4020, 0xffffff, 1, .3, 9, met=.7); mat('pano', 0x9a2418, 0x2a0606, 0xe8704a, .3, .7, 8, 'pano'); mat('luz', 0xffb030, brilho=1)
    else: mat('aco', 0x7486a8, 0x161c34, 0xe8f2ff, 1, .45, 8, 'martelado', met=.7); mat('fino', 0xd8e2f0, 0x3a4664, 0xffffff, 1, .3, 9, met=.7); mat('pano', 0x243a8a, 0x080e2c, 0x7a9aea, .3, .7, 8, 'pano'); mat('luz', 0x70c8ff, brilho=1)
    mat('malha', 0x3a3c44, 0x0c0c12, 0x9aa0ac, .6, .9, 14, 'escama'); mat('couro', 0x3a2418, 0x100806, 0x8a6040, .7, .6, 9); mat('preto', 0x08080c, 0x020204, None, rug=.1)
    c.corpo('malha', 1.04, 'TBPN', 2600); yc = c.UC.y; c.couraca('aco', 'fino', 1.10); c.cinto('couro', 'fino', b=1.10)
    c.saia('aco', 'fino', 9, comp=.24, b=1.08, linhas=2, seed=2, vao=34, larg=1.2)
    c.poe(pano('tb', lambda u, v: ((u-.5)*(.20+.03*v), c.HI.y+.05-.62*v, .188+.06*v+.012*math.cos((u-.5)*10)), 6, 8, 'pano', .010, 0, 4), lambda p: c.wb(p, .3)); c.poe(tubo('tbb', [((u-.5)*.232, c.HI.y+.05-.615, .248+.012*math.cos((u-.5)*10), .010) for u in [k/6 for k in range(7)]], 'fino', 4), lambda p: c.wb(p, .3))
    # emblema no peito
    if sol:
        c.poe(torno('so', [(0,.024),(.035,.020),(.045,.008),(.045,-.01)], 'luz', 16, (0, yc-.02, .196), eixo=(0,.05,1)), 'UpperChest')
        for k in range(12): a = 2*PI*k/12; r = .105 if k % 2 == 0 else .080; c.poe(tubo('ra', [(math.sin(a)*.05, yc-.02+math.cos(a)*.05, .196, .013), (math.sin(a)*r, yc-.02+math.cos(a)*r, .186-.03*abs(math.sin(a)), .002)], 'fino', 4), 'UpperChest')
    else:
        c.poe(tubo('lu', [(math.sin(a)*.062+.010, yc-.02+math.cos(a)*.062, .192-.02*abs(math.sin(a)), .020*math.sin((a+2.5)/5*PI)**.8+.001) for a in [-2.5+5*k/14+PI/2*0 for k in range(15)]], 'luz', 6), 'UpperChest')
        for k in range(3): c.poe(esfera('es', (.0+(k-1)*.06, yc+.075-.012*abs(k-1), .172), .011, 'luz', sub=1), 'UpperChest')
    c.ombreira('aco', 'fino', 1.12, 4, alto=.01); u = c.UA
    for k in range(3): c.espinho((u.x+.02+.05*k, u.y+.165-.03*k, u.z), (.25+.3*k, 1, -.1), .10+.02*(k == 1), .022, 'fino', {'LeftUpperArm': .55, 'LeftShoulder': .45}.copy and (lambda p: {'LeftUpperArm': .55, 'LeftShoulder': .45}))
    c.braco_malha('aco', 'fino', 1.05); c.cotoveleira('aco', 1.1); c.bracal('aco', 'fino', 1.12); c.punho('aco', 1.12); c.coxote('aco', 'fino', 1.04); c.joelheira('aco', 'fino', 1.08, .06); c.greva('aco', 'fino', 1.08); c.capa('pano', 'fino', .12, .21, .42, 5, 0, fund=-.17)
    # gola e elmo fechado com fenda acesa
    c.v(c.loft([(c.NE.y-.045, .125, .112, 0, -.035), (c.NE.y+.02, .108, .102, 0, -.03), (c.NE.y+.055, .112, .108, 0, -.028)], 'aco', 20, esp=.012), 'UpperChest'); c.v(c.friso(-1, 'fino', .010), 'UpperChest')
    h = c.HD+V((0, .10, .0)); pr = lambda a, y: .022*math.exp(-(math.sin(a)/.22)**2)*(math.cos(a) > 0)*(1-sm(h.y+.05, h.y+.13, y)); e = c.loft([(h.y-.125, .088, .100, 0, h.z+.004), (h.y-.06, .104, .118, 0, h.z+.004), (h.y+.0, .108, .124, 0, h.z), (h.y+.06, .102, .116, 0, h.z-.003), (h.y+.105, .078, .090, 0, h.z-.006), (h.y+.135, .040, .046, 0, h.z-.008), (h.y+.145, .004, .005, 0, h.z-.008)], 'aco', 28, esp=.010, rel=pr); c.poe(e, 'Head'); c.poe(c.friso(0, 'fino', .011), 'Head')
    c.poe(tubo('cz', [(0, h.y+.12, h.z+.075, .009), (0, h.y+.05, h.z+.142, .011), (0, h.y-.05, h.z+.150, .011), (0, h.y-.125, h.z+.132, .008)], 'fino', 6, 9), 'Head')
    for sg in (-1, 1):
        c.poe(tubo('fe', [(sg*.016, h.y+.008, h.z+.142, .006), (sg*.045, h.y+.014, h.z+.120, .0105), (sg*.082, h.y+.026, h.z+.082, .004)], 'luz', 6, 8, .7), 'Head'); c.poe(tubo('so', [(sg*.010, h.y+.030, h.z+.148, .009), (sg*.048, h.y+.036, h.z+.123, .012), (sg*.095, h.y+.055, h.z+.070, .008)], 'fino', 6, 8), 'Head')
        for k in range(4): c.poe(tubo('re', [(sg*(.028+.017*k), h.y-.035-.004*k, h.z+.128-.010*k, .004), (sg*(.026+.016*k), h.y-.085, h.z+.124-.010*k, .004)], 'preto', 4), 'Head')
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
    C.fecha()
for a in (sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['sol', 'lua']): faz(a == 'sol')

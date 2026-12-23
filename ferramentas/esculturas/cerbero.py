import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from esc import *
import esc
limpa()
J = dict(Root=(None, (0,0,0)), Hips=('Root', (0,.98,-.52)), Spine=('Hips', (0,1.02,-.20)), Chest=('Spine', (0,1.03,.14)))
for i, (x, y, z) in enumerate([(0,1.12,.44), (.23,1.04,.36), (-.23,1.04,.36)]):   # 0 meio, 1 esquerda, 2 direita
    dx = [0, .20, -.20][i]; J['Neck%d' % i] = ('Chest', (x, y, z)); J['NeckB%d' % i] = ('Neck%d' % i, (x+dx*.55, y+.13+(.05 if i == 0 else 0), z+.20)); J['Head%d' % i] = ('NeckB%d' % i, (x+dx*1.15, y+.24+(.09 if i == 0 else 0), z+.36)); J['Jaw%d' % i] = ('Head%d' % i, (x+dx*1.3, y+.17+(.09 if i == 0 else 0), z+.42))
for s, g in (('Left', 1), ('Right', -1)):
    J[s+'Arm'] = ('Chest', (.27*g, .92, .30)); J[s+'Fore'] = (s+'Arm', (.30*g, .56, .18)); J[s+'Paw'] = (s+'Fore', (.30*g, .13, .28))
    J[s+'Thigh'] = ('Hips', (.20*g, .90, -.56)); J[s+'Shin'] = (s+'Thigh', (.25*g, .56, -.40)); J[s+'Hock'] = (s+'Shin', (.25*g, .34, -.74)); J[s+'Foot'] = (s+'Hock', (.25*g, .10, -.66))
tp = [(0,1.02,-.72), (0,1.06,-.92), (0,1.16,-1.08), (0,1.30,-1.18), (0,1.45,-1.20), (0,1.56,-1.12)]
for i, p in enumerate(tp): J['Tail%d' % i] = ('Hips' if i == 0 else 'Tail%d' % (i-1), p)
C = Chefe('cerbero', J)
mat('couro', 0x3a3134, 0x0a070c, 0x8a7468, .35, .8, 7, 'pelo', var=.3, mancha=(0x5a2a22, .5, 3), glow=(0xff4a0c, 5.5, .045))
mat('osso', 0xcdbb98, 0x3a2820, 0xf6ecd2, .8, .35, 9, var=.18, mancha=(0x8a6a48, .6, 5))
mat('garra', 0x2a2226, 0x050406, 0xa89880, .9, .2); mat('boca', 0x8a1a16, 0x2a0408, None, rug=.3); mat('dente', 0xf0e4c4, 0x6a4a30, 0xffffff, .5, .1)
mat('ferro', 0x565a64, 0x101218, 0xd8dce4, 1, .5, 8, 'martelado', met=.6); mat('ouro', 0xc8902c, 0x3a1c08, 0xffe9a0, 1, .4, 8, 'martelado', met=.7)
mat('juba', 0x1e1618, 0x040304, 0x5a4038, .3, .9, 8, 'pelo', mancha=(0x6a2010, .55, 4)); mat('cobra', 0x3e5a34, 0x0a140a, 0xb8c878, .5, .8, 9, 'escama')
OL = [0xc060ff, 0x70ff40, 0xffa020]; [mat('olho%d' % i, c, brilho=1) for i, c in enumerate(OL)]; [mat('goela%d' % i, c, brilho=.8) for i, c in enumerate([0x9a30ff, 0x40d020, 0xff5a10])]
# corpo: peito enorme, cintura fina, ombros e coxas de músculo
co = carne('corpo', [((0,1.00,-.50), .23, (0,1.02,-.18), .205), ((0,1.02,-.18), .21, (0,.98,.16), .31, (.92,1.02,1)), ((0,.90,.22), .30, None, None, (.95,1.1,1)), ((0,.80,.34), .17, (0,.92,.44), .19), ((.15,1.16,.22), .17, (.10,1.16,.02), .13, 's'), ((.13,1.06,-.56), .16, (.08,1.12,-.30), .11, 's'),
    ((.24,1.02,.26), .19, (.27,.80,.26), .155, 's'), ((.30,.86,.22), .125, (.30,.60,.17), .10, 's'), ((.30,.62,.16), .098, (.30,.36,.24), .072, 's'), ((.30,.36,.24), .068, (.30,.13,.27), .066, 's'), ((.30,.075,.33), .095, (.30,.055,.40), .075, (1,.72,1.05), 's'),
    ((.17,.96,-.56), .205, (.24,.70,-.46), .15, 's'), ((.25,.72,-.44), .13, (.25,.52,-.46), .085, 's'), ((.25,.55,-.46), .085, (.25,.36,-.72), .058, 's'), ((.25,.36,-.73), .055, (.25,.13,-.68), .052, 's'), ((.25,.07,-.62), .088, (.25,.05,-.55), .07, (1,.72,1.05), 's'),
    ((0,1.12,.36), .19, (0,1.32,.64), .145), ((.19,1.04,.30), .175, (.36,1.18,.58), .13, 's')], 'couro', .022, 5, 4600, .012)
def wc(p):
    d = {}; bs = ['Hips','Spine','Chest']+['Neck%d' % i for i in range(3)]+['NeckB%d' % i for i in range(3)]+['Head%d' % i for i in range(3)]; lado = 'Left' if p.x > 0 else 'Right'
    if p.y < .98 and abs(p.x) > .10: bs += [lado+b for b in (('Arm','Fore','Paw') if p.z > -.1 else ('Thigh','Shin','Hock','Foot'))]
    if p.z < .42: bs = [b for b in bs if 'Head' not in b]
    for b in bs:
        a = V(J[b][1]); f = C.fim(b) if not b.startswith('Head') else a+V((0,.02,.2)); f = f if f is not None else a+V((0,-.04,.12))
        if b == 'Chest': a, f = V((0,.98,.12)), V((0,.98,.34))
        if b == 'Hips': f = V((0,1.0,-.24))
        l = f-a; t = max(0, min(1, (p-a).dot(l)/max(1e-9, l.length_squared))); r = .20 if b in ('Hips','Spine','Chest') else .08; d[b] = 1/(max(.015, (p-a-l*t).length-r)+.03)**3.2
    return d
C.poe(co, wc)
# cabeças de mastim com máscara de caveira
def cabeca(i):
    h = V(J['Head%d' % i][1]); yw = [0, 24, -24][i]; M = TM(h, yw, [6, 10, 10][i], 0, [1.14, 1, 1][i]); L = []; T = lambda o: poe(o, M)
    cr = carne('cr', [((0,.03,-.02), .145, (0,.02,.06), .13, (1.05,.95,1)), ((0,-.005,.10), .10, (0,-.03,.28), .072, (1,.85,1)), ((0,-.02,.30), .062, None, None, (1.15,.8,.8)), ((.09,-.03,.04), .075, (.06,-.05,.14), .055, 's'), ((.075,.07,.10), .045, (.03,.05,.15), .04, 's'), ((0,.0,-.12), .14, (0,-.02,-.02), .13)], 'couro', .013, 3, 900, .004); L.append(('Head', cr))
    mk = carne('mk', [((0,.075,.02), .115, (0,.062,.09), .095, (1.02,.75,1)), ((0,.035,.14), .06, (0,.008,.31), .043, (1.15,.8,1)), ((.085,.085,.10), .034, (.03,.065,.155), .03, 's'), ((.105,.02,.03), .035, (.075,-.005,.16), .026, 's'), ((.055,-.01,.20), .026, (.035,-.012,.31), .026, 's')], 'osso', .010, 2, 1000)
    ct = junta([esfera('x', (s*.066, .036, .155), .034, 'osso', (1.1,.8,1.6)) for s in (-1, 1)]+[esfera('x', (s*.018, .012, .355), .016, 'osso', (1,1.4,1.5)) for s in (-1, 1)]); ativo(mk); b = mk.modifiers.new('b', 'BOOLEAN'); b.object = ct; b.operation = 'DIFFERENCE'; b.solver = 'EXACT'; bpy.ops.object.modifier_apply(modifier='b'); bpy.data.objects.remove(ct); mk.data.materials.clear(); mk.data.materials.append(MT['osso']); L.append(('Head', mk))
    for s in (-1, 1):
        L.append(('Head', esfera('ol', (s*.066, .034, .150), .023, 'olho%d' % i, (1.15,.8,1))))
        L.append(('Head', tubo('ch', [(s*.075,.13,.04,.036), (s*.15,.20,.0,.032), (s*.21,.29,-.07,.024), (s*.20,.38,-.15,.013), (s*.16,.43,-.20,.002)], 'garra', 7, 9, aneis=.09)))   # chifres
        L.append(('Head', tubo('or', [(s*.12,.07,-.06,.05), (s*.19,.13,-.13,.045), (s*.25,.14,-.23,.003)], 'couro', 6, 5, .4)))
        L.append(('Head', tubo('ca', [(s*.045,-.02,.30,.015), (s*.048,-.07,.315,.012), (s*.044,-.125,.31,.001)], 'dente', 5)))
        for k in range(4): L.append(('Head', tubo('de', [(s*(.052+.006*k),-.035,.26-.045*k,.010), (s*(.053+.006*k),-.072,.262-.045*k,.001)], 'dente', 4)))
    L.append(('Head', esfera('go', (0,-.055,.10), .062, 'goela%d' % i, (1,.7,1.6))))
    mb = carne('mb', [((0,-.115,.06), .062, (0,-.135,.24), .043, (1.25,.62,1)), ((.075,-.08,.02), .042, (.055,-.12,.14), .036, 's'), ((0,-.13,.27), .04, None, None, (1.2,.7,.8))], 'couro', .011, 2, 420); L.append(('Jaw', mb)); L.append(('Jaw', esfera('li', (0,-.105,.16), .036, 'boca', (1.05,.35,3))))
    for s in (-1, 1):
        L.append(('Jaw', tubo('ci', [(s*.036,-.11,.285,.013), (s*.040,-.065,.30,.010), (s*.036,-.02,.295,.001)], 'dente', 5)))
        for k in range(4): L.append(('Jaw', tubo('di', [(s*(.045+.006*k),-.105,.245-.045*k,.009), (s*(.046+.006*k),-.072,.247-.045*k,.001)], 'dente', 4)))
    for b, o in L: C.poe(T(o), b+str(i))
    # coleira de ferro com cravos e corrente partida
    n0, n1 = V(J['Neck%d' % i][1]), V(J['NeckB%d' % i][1]); ax = (V(J['Head%d' % i][1])-n1).normalized(); c = n1+ax*-.01; r = [.178, .160, .160][i]; C.poe(torno('col', [(r,-.045),(r+.018,-.035),(r+.012,0),(r+.018,.035),(r,.045),(r-.02,0),(r,-.045)], 'ferro', 16, c, eixo=ax), 'NeckB%d' % i); q = V((0,1,0)).rotation_difference(ax)
    for k in range(10):
        a = 2*PI*k/10; d = q@V((math.sin(a), 0, math.cos(a))); p = c+d*(r+.01); C.poe(tubo('cr', [(*p,.024), (*(p+d*.09),.001)], 'ouro' if k % 2 else 'ferro', 5), 'NeckB%d' % i)
    if i:
        p = c+q@V((0, 0, 1))*(r+.02)
        for k in range(5): C.poe(torno('elo', [(.026+.007*math.cos(t), .007*math.sin(t)) for t in (0, 2.1, 4.2, 6.283)], 'ferro', 8, (p.x, p.y-.045*k-.03, p.z+.01), eixo=(1,0,.2) if k % 2 else (0,.2,1)), 'NeckB%d' % i)
for i in range(3): cabeca(i)
# juba, crista de espinhos, costelas e placas de osso
rd = random.Random(4); T = []
for k in range(64):
    u = rd.random(); a = rd.uniform(-1.25, 1.25); z = .42-.62*u; r = .30-.09*u; T.append(((math.sin(a)*r*.9, 1.02+math.cos(a)*r*.82, z), (math.sin(a)*.8, math.cos(a)*.55+.1, -1.0)))
C.poe(pelos('juba', T, 'juba', .25, .042, seed=2), ['Chest','Spine'])
for i in range(3):
    a, b = V(J['Neck%d' % i][1]), V(J['Head%d' % i][1]); T = []
    for k in range(20): u = rd.uniform(.35, .95); an = rd.uniform(-1.5, 1.5); d = V((math.sin(an), math.cos(an), -.25)); T.append((a.lerp(b, u)+d*(.17-.05*u), d+V((0,0,-1.3))))
    C.poe(pelos('jb', T, 'juba', .19, .034, seed=5+i), ['Neck%d' % i, 'NeckB%d' % i])
for k in range(9):
    z = .22-.115*k; h = .17-.012*abs(k-3); y = 1.26-.012*k if k < 5 else 1.215-.018*(k-5); C.poe(tubo('es', [(0,y-.03,z,.042), (0,y+h*.55,z-.05,.026), (0,y+h,z-.13,.001)], 'osso', 6, 6, 1.0), ['Chest','Spine','Hips'])
for k in range(5):
    z = .10-.085*k; r = .295-.02*k
    C.par(tubo('cs', [(.05,1.235-.01*k,z,.018), (r*.72,1.16,z-.01,.021), (r*.98,1.0,z,.021), (r*.86,.84,z+.03,.017), (r*.52,.745,z+.06,.004)], 'osso', 5, 9, .7), ['Chest','Spine'])
om = lambda: carne('om', [((.36,1.02,.24), .13, None, None, (.55,1.05,1.05)), ((.40,1.08,.20), .05, (.44,1.16,.12), .02), ((.41,1.0,.22), .05, (.46,1.06,.13), .02)], 'osso', .016, 2, 420); C.par(om(), ['Chest','LeftArm'])
C.par(carne('jo', [((.285,.58,.21), .075, None, None, (.9,1.2,.6)), ((.285,.63,.24), .035, (.285,.70,.27), .012)], 'osso', .013, 2, 160), 'LeftFore'); C.par(carne('jt', [((.27,.60,-.35), .075, None, None, (.9,1.15,.6)), ((.27,.66,-.32), .032, (.27,.73,-.30), .012)], 'osso', .013, 2, 160), 'LeftShin')
for s, zz, b, x in (('f', .40, 'LeftPaw', .30), ('t', -.55, 'LeftFoot', .25)):
    for k in range(4): d = (k-1.5)*.042; C.par(tubo('ga', [(x+d,.065,zz+.02,.023), (x+d*1.15,.06,zz+.08,.017), (x+d*1.2,.008,zz+.125,.001)], 'garra', 5, 5), b)
# rabo de serpente
C.poe(tubo('rabo', [(*V(p)+V((0,0,0)), r) for p, r in zip(tp, (.075,.066,.056,.048,.044,.04))], 'cobra', 8, 18), ['Tail%d' % i for i in range(6)])
sn = carne('sn', [((0,1.57,-1.10), .055, (0,1.555,-1.0), .042, (1.25,.75,1)), ((.03,1.585,-1.07), .022, None, None, 's')], 'cobra', .010, 2, 320); C.poe(sn, 'Tail5')
for s in (-1, 1): C.poe(esfera('os', (s*.042,1.588,-1.045), .012, 'olho2', sub=1), 'Tail5'); C.poe(tubo('ds', [(s*.02,1.54,-.965,.007), (s*.02,1.50,-.96,.001)], 'dente', 4), 'Tail5')
C.fecha()

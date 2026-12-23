import sys, os; A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, "..", "combate")]
from pecas import *
C = c = Hum('infernal'); mat('osso', 0x2c2228, 0x060308, 0x9a7a80, .6, .8, 8, glow=(0xb050ff, 7, .055)); mat('aco', 0x241c30, 0x040208, 0x9a80c8, 1, .6, 8, 'martelado', met=.5); mat('fino', 0x5a4a28, 0x140c06, 0xf0d890, 1, .5, 9, 'martelado', met=.6); mat('pano', 0x240a34, 0x06020c, 0x7a40a0, .3, .8, 8, 'pano', glow=(0xa040ff, 4, .03)); mat('fogo', 0xb45aff, brilho=1); mat('fogo2', 0x5aff7a, brilho=1); mat('branco', 0xf0d8ff, brilho=1); mat('couro', 0x1c1418, 0x060304, 0x6a4a58, .7, .6); mat('preto', 0x08040c, 0x020104, None)
c.esqueleto('osso', 1.18); yc = c.UC.y; u = c.UA; h = c.HA; l = c.LA; c.poe(carne('nuc', [((0, yc-.02, .0), .072, (0, yc-.13, -.01), .05)], 'fogo', .02, 2, 260), 'Chest'); c.v(c.loft([(c.SP.y, .05, .04, 0, -.045), (yc, .10, .05, 0, -.05), (yc+.12, .10, .05, 0, -.04)], 'preto', 12, esp=0))
c.v(c.loft([(yc+.035, .196, .150, 0, -.014), (yc+.085, .194, .144, 0, -.020), (yc+.14, .160, .120, 0, -.03), (yc+.18, .112, .094, 0, -.036)], 'aco', 28, esp=.015, rel=lambda a, y: .012*max(0, math.cos(a)))); c.v(c.friso(0, 'fino', .013)); c.v(c.friso(-1, 'fino', .012))
for k in range(7): a = math.radians(-60+20*k); c.poe(tubo('dg', [(math.sin(a)*.200, yc+.04, math.cos(a)*.158-.010, .016), (math.sin(a)*.196, yc-.02-.03*(k % 2), math.cos(a)*.165-.008, .001)], 'fino', 5), 'UpperChest')
c.ombreira('aco', 'fino', 1.26, 4, alto=.015); W = lambda p: {'LeftUpperArm': .30, 'LeftShoulder': .70}; c.par(caveira('cv', 'osso', TM((u.x+.10, u.y+.050, u.z+.080), y=40, x=-8, e=.17), 500, True, True, .03), W)
for sg in (-1, 1): c.par(esfera('co', TM((u.x+.10, u.y+.050, u.z+.080), y=40, x=-8, e=.17)@V((sg*.122, .475, .33)), .012, 'fogo2', sub=1), W)
for k, (x, y, z, L) in enumerate([(-.01,.175,.0,.16), (.07,.150,-.02,.25), (.14,.085,-.03,.18)]): c.espinho((u.x+x, u.y+y, u.z+z), (.30+.35*k, 1-.25*k, -.3), L, .030, 'aco', W, 6, curva=.05)
for k in range(3): p = (u.x+.02+.05*k, u.y+.15-.03*k, u.z-.05); [c.poe(tubo('fo', [((x_ if s_ > 0 else -x_), y_, z_, r_) for x_, y_, z_, r_ in [(p[0], p[1], p[2], .020), (p[0]-.015, p[1]+.06, p[2]-.02, .028), (p[0]+.02, p[1]+.13+.02*k, p[2]-.05, .015), (p[0]+.0, p[1]+.20+.02*k, p[2]-.07, .001)]], 'fogo', 6, 8, .7), {('Left' if s_ > 0 else 'Right')+'Shoulder': 1}.copy and (lambda q, s_=s_: {('Left' if s_ > 0 else 'Right')+'Shoulder': 1})) for s_ in (1, -1)]
c.bracal('aco', 'fino', 1.14); c.cinto('couro', None, b=1.05, h=.07); c.poe(caveira('cb', 'osso', TM((0, c.HI.y+.020, .140), e=.13), 420, True, True, .02), 'Hips'); c.saia('aco', 'fino', 9, comp=.27, b=1.06, linhas=2, seed=3, vao=24); c.trapos('pano', 14, .165, comp=.80, b=1.05, seed=13, rasgo=.45, abre=.12, saia=.5, vao=16)
c.coxote('aco', 'fino', .95); c.joelheira('aco', None, 1.08, .09); c.greva('aco', 'fino', 1.06); c.capa('pano', None, .04, .23, .54, 6, .28, fund=-.16, seed=17)
c.cranio('osso', 'fogo2', 1.24, 1100, .05); f = c.fc
# coroa de ferro com labaredas
c.poe(c.loft([(f.y+.058, .120, .130, 0, f.z-.026), (f.y+.10, .128, .138, 0, f.z-.026)], 'aco', 24, esp=.018), 'Head'); c.poe(c.friso(0, 'fino', .012), 'Head')
for k in range(9): a = 2*PI*k/9; p = V((math.sin(a)*.124, f.y+.09, f.z-.026+math.cos(a)*.134)); H_ = .20 if k in (0,) else .13; c.poe(tubo('pt', [(*p, .024), (*(p+V((math.sin(a)*.03, H_*.5, math.cos(a)*.03))), .018), (*(p+V((math.sin(a)*.03, H_, math.cos(a)*.02))), .001)], 'aco', 5, 6), 'Head')
rd = random.Random(8)
for k in range(15): a = 2*PI*k/15; r = .085*(1 if k % 3 else .45); c.lingua((math.sin(a)*r, f.y+.095, f.z-.026+math.cos(a)*r), rd.uniform(.16, .30)*(1.25 if k % 3 == 0 else 1), .034, ['fogo', 'fogo', 'fogo2', 'branco'][k % 4] if k % 3 else 'fogo', 'Head', k)
c.chifre((.10, f.y+.045, f.z-.03), [(0,0,0), (.09,-.01,-.02), (.16,.05,-.03), (.175,.16,.0), (.14,.26,.05)], 'osso', .034, aneis=.08, seg=14)
# espadão em chamas
c.haste('couro', -.28, .10, .023, tr='fino'); c.poe(poe(junta([caveira('cg', 'fino', TM((0,.09,-.045), e=.13), 360, False, False), tubo('gd', [(-.25,.20,0,.002),(-.19,.13,0,.022),(-.08,.11,0,.028),(.08,.11,0,.028),(.19,.13,0,.022),(.25,.20,0,.002)], 'aco', 7, 13)]), c.MW), 'LeftHand')
E_ = [(.14,.070),(.24,.085),(.34,.060),(.50,.082),(.64,.058),(.80,.080),(.94,.056),(1.10,.078),(1.24,.056),(1.38,.050),(1.56,.001)]; c.lam([(w, y) for y, w in E_]+[(-w, y-.03) for y, w in E_[::-1]], 'aco', .036, bis=.013); c.lamina([(.16,.016,0),(.6,.022,0),(1.2,.014,0),(1.46,.001,0)], 'fogo', esp=.026)
for k in range(9): y = .26+.135*k; sg = 1 if k % 2 else -1; c.poe(poe(tubo('ff', [(sg*.03, y, 0, .018), (sg*.085, y+.055, .010*sg, .024), (sg*.080, y+.13, -.01, .014), (sg*.115, y+.20, .0, .001)], 'fogo2' if k % 3 == 0 else 'fogo', 5, 7, .6), c.MW), 'LeftHand')
C.fecha()

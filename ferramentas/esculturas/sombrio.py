import sys, os; A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, "..", "combate")]
from pecas import *
C = c = Hum('sombrio'); mat('aco', 0x2c2e3a, 0x050508, 0xaab2c8, 1, .55, 8, 'martelado', met=.5); mat('fino', 0x5a2024, 0x14040a, 0xe08070, 1, .4, 9, met=.5); mat('osso', 0xc8bca0, 0x3a2820, 0xfff4dc, .8, .4, 9, mancha=(0x7a5a40, .5, 5)); mat('malha', 0x1a1a20, 0x040406, 0x6a6a78, .6, .9, 14, 'escama'); mat('couro', 0x241814, 0x080404, 0x6a4a3a, .7, .6); mat('pano', 0x3a0c14, 0x0a0206, 0x8a3038, .3, .8, 8, 'pano'); mat('pele', 0x2a2428, 0x060406, 0x7a7078, .3, .9, 9, 'pelo'); mat('luz', 0xff3818, brilho=1)
c.corpo('malha', 1.04, 'TBPN', 2400); yc = c.UC.y; u = c.UA; c.couraca('aco', 'fino', 1.10); c.cinto('couro', None, b=1.10); c.poe(caveira('fv', 'osso', TM((0, c.HI.y+.028, .150), e=.095), 260, True, False), 'Hips')
# costelas de ferro sobre o peito e brasa no meio
for i in range(4): c.vp(tubo('rb', [(.018, yc+.055-.052*i, .186, .012), (.085, yc+.075-.052*i, .176, .012), (.150, yc+.060-.050*i, .120, .010), (.180, yc+.02-.05*i, .05, .003)], 'fino', 5, 9, .8))
c.v(tubo('br', [(0, yc+.10, .160, .006), (0, yc+.02, .196, .013), (0, yc-.10, .186, .010), (0, yc-.17, .150, .003)], 'luz', 6, 9, .8)); c.saia('aco', 'fino', 9, comp=.26, b=1.08, linhas=2, seed=5, vao=24, larg=1.2); c.trapos('pano', 9, .175, comp=.62, b=1.05, seed=3, rasgo=.4)
c.ombreira('aco', 'fino', 1.16, 4, alto=.012); W = lambda p: {'LeftUpperArm': .30, 'LeftShoulder': .70}
for k, (x, y, z, L) in enumerate([(.0,.170,.02,.15), (.065,.135,.02,.20), (.125,.075,.02,.16)]): c.espinho((u.x+x, u.y+y, u.z+z), (.35+.35*k, 1-.25*k, -.25), L, .026, 'osso', W, curva=.03)
c.braco_malha('aco', None, 1.05); c.cotoveleira('aco', 1.12); c.bracal('aco', 'fino', 1.12)
for k in range(3): c.espinho((c.LA.x+.06+.055*k, c.LA.y+.045, c.LA.z-.035), (-.55, .7, -.8), .10-.018*k, .016, 'osso', 'LeftLowerArm')
c.punho('aco', 1.12); c.coxote('aco', 'fino', 1.04); c.joelheira('aco', None, 1.1, .10); c.greva('aco', 'fino', 1.08); c.capa('pano', None, .06, .22, .46, 5, .22, fund=-.17, seed=7); c.manto('pele', 1.0, 120, .16, .034, larg=.27, seed=6)
# caveira de cervo sob elmo com galhada de rei da caçada
c.cranio('osso', 'luz', 1.06, 900, .05); f = c.fc; e = c.loft([(f.y-.045, .108, .116, 0, f.z-.030), (f.y+.02, .114, .124, 0, f.z-.026), (f.y+.075, .100, .112, 0, f.z-.024), (f.y+.115, .066, .076, 0, f.z-.024), (f.y+.138, .006, .008, 0, f.z-.024)], 'aco', 24, (62, 298), .012); c.poe(e, 'Head')
c.poe(c.loft([(f.y+.045, .114, .128, 0, f.z-.022), (f.y+.085, .098, .110, 0, f.z-.022), (f.y+.12, .058, .066, 0, f.z-.022), (f.y+.138, .006, .008, 0, f.z-.022)], 'aco', 14, (-64, 64), .012), 'Head'); c.poe(c.friso(0, 'fino', .011), 'Head'); c.poe(prisma('ns', [(-.014, .05), (.014, .05), (.009, -.03), (0, -.05), (-.009, -.03)], .014, 'fino', TM((0, f.y+.035, f.z+.108), x=8), .003), 'Head')
for sg in (-1, 1): c.poe(prisma('fc', [(-.030, .05), (.022, .06), (.026, -.07), (-.002, -.115), (-.026, -.05)], .012, 'aco', TM((sg*.092, f.y-.030, f.z+.040), y=sg*62), .004), 'Head')
P0 = (.070, f.y+.085, f.z-.02); G = [(0,0,0), (.10,.08,-.04), (.20,.17,-.08), (.27,.31,-.05), (.26,.46,.02)]; c.chifre(P0, G, 'osso', .028, aneis=.05, seg=16)
for (i, d) in [(1, (.04,.17,.10)), (2, (.15,.09,.06)), (2, (-.02,.17,-.02)), (3, (.13,.12,.02)), (3, (-.09,.14,.03))]: p = V(P0)+V(G[i]); c.par(tubo('gl', [(*p, .019), (*(p+V(d)*.55+V((0,.0,.015))), .014), (*(p+V(d)*1.15), .001)], 'osso', 6, 6), 'Head')
# gládio-alabarda negro com fio em brasa
c.haste('couro', -.50, .98, .021, tr='fino'); L = [(-.030,.86),(.050,.86),(.115,.93),(.075,1.0),(.100,1.16),(.095,1.36),(.045,1.56),(-.030,1.70),(-.020,1.50),(-.045,1.36),(-.100,1.30),(-.050,1.22),(-.045,1.06),(-.105,.98),(-.045,.94)]; c.lam(L, 'aco', .034, bis=.012); c.lam([(.070,1.03),(.092,1.16),(.088,1.35),(.042,1.54),(-.020,1.67),(.030,1.52),(.070,1.34),(.074,1.16)], 'luz', .018, bis=0); c.poe(poe(caveira('cv', 'osso', TM((0, .82, .0), e=.10), 220, False, False), c.MW), 'LeftHand')
C.fecha()

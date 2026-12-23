import sys, os; A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, "..", "combate")]
from pecas import *
C = c = Hum('campeao'); mat('pele', 0x8a5a44, 0x2c120e, 0xd89a78, .35, .4, 7, var=.18, mancha=(0x7a2a20, .55, 4)); mat('tinta', 0x9a1c14, 0x2a0406, 0xe06a50, .4, .5); mat('aco', 0x6e5038, 0x1a0c08, 0xf0c890, 1, .6, 8, 'martelado', met=.6); mat('fino', 0xc08a34, 0x3a1808, 0xffe6a0, 1, .4, 9, 'martelado', met=.7); mat('couro', 0x3a2014, 0x100604, 0x8a5a3a, .7, .6); mat('pele2', 0x5a3626, 0x160a06, 0xb08058, .3, .9, 9, 'pelo'); mat('osso', 0xd8c8a0, 0x4a3020, 0xffffff, .8, .4, 9, mancha=(0x8a5a30, .5, 5)); mat('pano', 0x8a1410, 0x240404, 0xe0604a, .3, .7, 8, 'pano'); mat('luz', 0xff5a18, brilho=1); mat('cabelo', 0x7a1c10, 0x200404, 0xd86040, .5, .9, 9, 'pelo')
c.corpo('pele', 1.20, 'TBPN', 6200); yc = c.UC.y; u = c.UA; h = c.HA; l = c.LA
# pintura de guerra em relevo e cicatrizes
for i in range(3): c.par(tubo('pt', [(l.x-.10+.03*i, u.y+.055*math.cos(a)*1.0+.004, u.z+.075*math.sin(a), .004) for a in [math.radians(-70+140*k/8) for k in range(9)]], 'tinta', 4), 'LeftUpperArm') if i > 5 else None
# arnês em X com medalhão de caveira de touro, ombreira de crânio, cinto de campeão
for sg in (-1, 1): c.v(tubo('ar', [(sg*.19, yc+.155, -.02, .020), (sg*.15, yc+.10, .115, .021), (sg*.05, yc-.02, .178, .021), (-sg*.06, yc-.12, .160, .020), (-sg*.155, yc-.22, .07, .019), (-sg*.14, yc-.20, -.09, .018), (0, yc-.02, -.165, .019), (sg*.15, yc+.12, -.12, .020), (sg*.19, yc+.155, -.02, .020)], 'couro', 6, 30, .45))
c.poe(torno('mdl', [(0,.030),(.045,.026),(.062,.014),(.068,.018),(.074,0),(.06,-.015)], 'fino', 18, (0, yc-.055, .180), eixo=(0,.0,1)), 'UpperChest'); c.poe(torno('mdc', [(0,.030),(.022,.026),(.030,.010)], 'luz', 12, (0, yc-.055, .190), eixo=(0,0,1)), 'UpperChest')
c.cinto('couro', None, b=1.24, h=.085); c.poe(prisma('cb', [(-.10,-.035),(-.06,-.062),(.06,-.062),(.10,-.035),(.10,.035),(.06,.062),(-.06,.062),(-.10,.035)], .030, 'fino', TM((0, c.HI.y+.075, .180)), .010), 'Hips'); c.poe(caveira('cv', 'osso', TM((0, c.HI.y+.030, .190), e=.095), 300, True, False), 'Hips')
c.saia('couro', 'fino', 11, comp=.30, b=1.20, linhas=2, seed=4, abre=.07); c.trapos('pano', 7, .182, comp=.50, b=1.18, seed=8, rasgo=.35, vao=40); c.poe(pano('tb', lambda q, v: ((q-.5)*(.19+.03*v), c.HI.y+.02-.56*v, .206+.07*v+.012*math.cos((q-.5)*10)), 6, 8, 'pano', .010, .22, 4), lambda p: c.wb(p, .3))
c.ombreira('aco', 'fino', 1.36, 3, alto=.02); W = lambda p: {'LeftUpperArm': .30, 'LeftShoulder': .70}
for k, (x, y, z, L) in enumerate([(-.01,.19,.03,.17), (.075,.165,.03,.24), (.15,.09,.03,.19), (.05,.16,-.09,.15), (.06,.14,.12,.14)]): c.espinho((u.x+x, u.y+y, u.z+z), (.30+.30*(k in (1,2))+.2*(k==2), 1-.3*(k == 2), {3:-.6,4:.6}.get(k,-.1)), L, .034, 'osso', W, 7, curva=.04)
# manoplas gigantes de cravos (as armas dele são os punhos)
c.bracal('aco', 'fino', 1.55, r=(.060, .062)); 
for k in range(4): c.espinho((l.x+.055+.05*k, l.y+.075, l.z+.0), (-.25, 1, -.2), .085, .020, 'osso', 'LeftLowerArm')
c.par(carne('mn', [((h.x+.0, h.y, h.z), .072, (h.x+.095, h.y-.008, h.z+.002), .088, (1, .92, 1.05)), ((h.x+.13, h.y-.03, h.z+.05), .036, (h.x+.13, h.y-.03, h.z-.05), .036), ((h.x+.03, h.y-.035, h.z+.075), .030, (h.x+.10, h.y-.07, h.z+.080), .027)], 'aco', .013, 2, 700), 'LeftHand')
for i in range(4): c.par(tubo('cr', [(h.x+.150, h.y-.018, h.z+.057-.038*i, .024), (h.x+.215, h.y-.022, h.z+.060-.040*i, .001)], 'fino', 6), 'LeftHand')
c.par(tubo('nb', [(h.x+.118, h.y+.030, h.z+.085, .010), (h.x+.128, h.y+.026, h.z, .012), (h.x+.118, h.y+.030, h.z-.085, .010)], 'fino', 6, 7), 'LeftHand')
c.joelheira('aco', 'fino', 1.3, .09); c.greva('aco', 'fino', 1.24, 'couro'); P = []
for k in range(26): a = 2*PI*k/26; P.append(((c.LL.x+.014+math.sin(a)*.086, c.LL.y-.045, c.LL.z+math.cos(a)*.090), (math.sin(a)*.5, -1, math.cos(a)*.5)))
c.par(pelos('pb', P, 'pele2', .10, .028, seed=5), 'LeftLowerLeg'); c.manto('pele2', 1.22, 150, .17, .036, larg=.25, seed=3, y=.02, frente=False); c.capa('pano', None, .20, .24, .44, 5, .25, fund=-.21, seed=5)
# rosto de deus da guerra: barba ruiva e elmo de chifres de touro
A_ = c.rosto('pele', 'luz', 1.16, sobr='cabelo', jaw=1.12); c.barba('cabelo', .22, .095, 1.16, seed=4, n=60); f = c.fc
c.poe(c.loft([(f.y+.018, .118, .132, 0, f.z-.020), (f.y+.07, .116, .130, 0, f.z-.020), (f.y+.115, .092, .104, 0, f.z-.022), (f.y+.150, .048, .054, 0, f.z-.024), (f.y+.163, .004, .005, 0, f.z-.024)], 'aco', 24, esp=.014), 'Head'); c.poe(c.friso(0, 'fino', .014), 'Head'); c.poe(c.loft([(f.y-.115, .104, .100, 0, f.z-.030), (f.y-.05, .116, .122, 0, f.z-.024), (f.y+.03, .119, .132, 0, f.z-.020)], 'aco', 20, (58, 302), .014), 'Head')
for lado in (0, -1): c.poe(c.frisoL(lado, 'fino', .010), 'Head')
c.poe(prisma('ns', [(-.018, .075), (.018, .075), (.014, 0), (.018, -.045), (0, -.065), (-.018, -.045), (-.014, 0)], .016, 'fino', TM((0, f.y+.025, f.z+.120), x=4), .004), 'Head'); c.poe(tubo('cr', [(0, f.y+.09, f.z+.108, .013), (0, f.y+.15, f.z+.045, .016), (0, f.y+.172, f.z-.03, .016), (0, f.y+.14, f.z-.10, .013), (0, f.y+.05, f.z-.150, .010)], 'fino', 6, 12), 'Head')
c.chifre((.108, f.y+.075, f.z-.02), [(0,0,0), (.10,.005,.0), (.19,.05,.03), (.23,.15,.08), (.21,.25,.13)], 'osso', .044, aneis=.05, seg=15); c.par(torno('bc', [(.046,-.02),(.054,-.01),(.054,.012),(.044,.022)], 'fino', 12, (.125, f.y+.076, f.z-.02), eixo=(1,.05,0)), 'Head')
C.fecha()

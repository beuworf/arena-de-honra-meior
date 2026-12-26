import sys, os; A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, "..", "combate")]
from heroi import *
esc.CEL[0] = .56
C = c = Hum('farao'); H = Heroi(c); mat('pele', 0xa86436, 0x542614, 0xd89a68, .3, .3, 7, var=.12); mat('cara', 0, 0x4a2012, None, img=H.img('Corpo', .9), tom=0xb06a3a, var=.06, rug=.10, pinta=1); mat('branco', 0xfff4d8, 0xb09070, None, rug=.05, var=0); mat('ouro', 0xd8931c, 0x5c260a, 0xfff2b0, .8, .12, 9, 'placa', met=1, var=.10); mat('lapis', 0x1e44b0, 0x0a1444, 0x90b8ff, .8, .12, 9, 'placa', met=.6, var=.10); mat('rubi', 0xb02a1a, 0x30060a, 0xff9a70, .9, .3); mat('linho', 0xe8dcc0, 0x7a6448, 0xffffff, .4, .8, 9, 'pano'); mat('sol', 0xffc040, brilho=1); mat('olho', 0xfff0a0, brilho=1); mat('kohl', 0x0a0c18, 0x020204); mat('escuro', 0x2a1a10, 0x0a0604, 0x8a6040)
c.corpo('pele', 1.03, 'TBPNp', 5600); yc = c.UC.y; u = c.UA; h = c.HD
# colar largo de faixas (ouro, lápis, rubi)
for i, m in enumerate(['ouro', 'lapis', 'ouro', 'rubi', 'ouro', 'lapis', 'ouro']):
    r0, r1 = .078+.021*i, .078+.021*(i+1)+.003; y = lambda r: c.NE.y+.012-1.05*(r-.078)-1.3*max(0, r-.16)**1.1
    c.v(c.loft([(y(r0), r0*1.10, r0*.98+.010, 0, -.034+.10*(r0-.078)), (y(r1), r1*1.10, r1*.98+.010, 0, -.034+.10*(r1-.078))], m, 36, esp=.013+.003*(i % 2)))
for k in range(26): a = 2*PI*k/26; r = .228; c.v(tubo('pg', [(math.sin(a)*r*1.10, y(r)+.004, math.cos(a)*(r*.98+.012)-.018, .010), (math.sin(a)*r*1.13, y(r)-.034, math.cos(a)*(r*1.0+.012)-.018, .013), (math.sin(a)*r*1.13, y(r)-.050, math.cos(a)*(r*1.0+.012)-.018, .002)], 'ouro' if k % 2 else 'lapis', 5))
# escaravelho alado no peito
c.poe(esfera('es', (0, yc-.055, .185), .034, 'lapis', (.85, 1.15, .6)), 'UpperChest'); c.poe(esfera('so', (0, yc-.004, .186), .022, 'sol', (1, 1, .6)), 'UpperChest')
for k in range(5): c.par(tubo('aa', [(.02, yc-.05-.006*k, .186, .008), (.075, yc-.040-.012*k, .168, .010), (.135-.010*k, yc+.005-.022*k, .135, .002)], 'ouro' if k % 2 == 0 else 'lapis', 5, 7), 'UpperChest')
# braceletes, cinto, saiote pregueado com avental de ouro, sandálias
c.bracal('ouro', 'lapis', 1.0); S = [(u.x+.105, .080, .080), (u.x+.155, .076, .078)]; c.vp(c.loft(S, 'ouro', 16, esp=.014, M=c.MB)); c.vp(c.friso(0, 'lapis', .008)); c.vp(c.friso(-1, 'lapis', .008)); c.cinto('ouro', 'lapis', b=1.02, h=.065)
c.v(c.loft([(c.HI.y+.05, .165, .142, 0, -.006), (c.HI.y-.04, .214, .182, 0, 0), (c.HI.y-.20, .238, .206, 0, .004), (c.HI.y-.33, .248, .222, 0, .006)], 'linho', 60, esp=.010, rel=lambda a, y: .010*math.sin(a*30)*sm(c.HI.y+.05, c.HI.y-.2, y) if y < c.HI.y else 0), lambda p: c.wb(p, .3)); c.v(c.friso(-1, 'ouro', .010), lambda p: c.wb(p, .3))
for i, m in enumerate(['ouro', 'lapis', 'ouro', 'rubi', 'ouro', 'lapis', 'ouro']): y0 = c.HI.y+.04-.058*i; w0, w1 = .050+.006*i, .056+.006*i; c.poe(prisma('av', [(-w0, 0), (w0, 0), (w1, -.056), (-w1, -.056)], .022, m, TM((0, y0, .166+.0165*i), x=-16), .004), lambda p: c.wb(p, .3))
c.par(tubo('sd', [(c.FO.x+.007+math.sin(a)*.052, c.FO.y+.06, c.FO.z+math.cos(a)*.055, .012) for a in [2*PI*k/12 for k in range(13)]], 'ouro', 5), 'LeftFoot'); c.par(prisma('sl', [(-.045, -.07), (.045, -.07), (.056, .10), (.02, .165), (-.03, .165), (-.05, .10)], .016, 'escuro', TM((c.FO.x+.010, .008, c.FO.z+.03), x=90)@Matrix.Diagonal((1, 1, 1, 1)), .003), c.wb); c.greva('ouro', 'lapis', .98) if False else c.par(c.loft([(c.LL.y-.06, .080, .084, c.LL.x+.014, -.036), (c.LL.y-.16, .078, .082, c.LL.x+.012, -.044), (c.FO.y+.17, .062, .064, c.FO.x+.010, -.050)], 'ouro', 16, (-100, 100), .012), 'LeftLowerLeg'); c.par(c.friso(0, 'lapis', .009), 'LeftLowerLeg'); c.par(c.friso(-1, 'lapis', .009), 'LeftLowerLeg')
# máscara de ouro do deus-sol, olhos acesos, barba postiça, nemes listrado
off = c.HD-H.junta_('Head'); c.fc = c.HD+V((0, .105, .012)); f = c.fc
def corr(p, n): return (0x0c1630, .85) if abs(abs(p.x)-.032) < .024 and abs(p.y-(f.y+.010)) < .014 and p.z > f.z+.03 else None   # sombra azul em volta dos olhos
cab = H.malha('Corpo', 'cara', lambda p, d: d in ('Head', 'Neck') and p.y > 1.52, True, lambda p, n, w: p+off, 1); pinta(cab, corr); H.alvo(cab); H.malha('Eyes', 'branco', move=lambda p, n, w: p+off, red=.5)
def A_(x, y, z=.004, r=.004): q, n = H.cola(V((x, f.y+y, f.z+.4)), V((x*.7, f.y+y, f.z))); q = q or V((x, f.y+y, f.z+.09)); return (*(q+(n or V((0, 0, 1)))*z), r)
for sg in (-1, 1):
    c.poe(esfera('iris', (sg*.0325, f.y+.0085, f.z+.069), .0096, 'olho', (1.3, .85, .6)), 'Head')
    c.poe(tubo('kh', [A_(sg*.014, .004, .001, .0028), A_(sg*.034, .018, .001, .0042), A_(sg*.054, .008, .001, .0040), A_(sg*.074, .000, .001, .0030), A_(sg*.086, -.001, .001, .0012)], 'kohl', 5, 14, .6), 'Head'); c.poe(tubo('kb', [A_(sg*.014, .003, .001, .0022), A_(sg*.032, -.004, .001, .0030), A_(sg*.050, .004, .001, .0030), A_(sg*.056, -.020, .001, .0026), A_(sg*.048, -.036, .001, .0012)], 'kohl', 5, 14, .6), 'Head')
    c.poe(tubo('sb', [A_(sg*.012, .027, .001, .0040), A_(sg*.036, .037, .001, .0052), A_(sg*.066, .028, .001, .0022)], 'kohl', 5, 10, .6), 'Head')
c.poe(tubo('br', [(0, f.y-.092, f.z+.074, .015), (0, f.y-.16, f.z+.085, .018), (0, f.y-.225, f.z+.105, .021), (0, f.y-.25, f.z+.120, .010)], 'lapis', 7, 12, aneis=.10), 'Head')
def wn(p): t = 1-sm(f.y-.18, f.y-.04, p.y); return {'Head': 1-.75*t, 'UpperChest': .75*t} if t > 0 else {'Head': 1}
for i in range(13):   # capuz: faixas de cima para baixo, aberto na frente
    q0, q1 = i/13, (i+1)/13+.006
    def sec(q): y = f.y+.135-.36*q; s_ = math.sin(min(1, q*2.3+.16)*PI/2); lg = 1+.62*max(0, q-.28)**.9; return (y, .108*s_*lg, .122*s_*(1+.10*q), 0, f.z-.022-.03*max(0, q-.35))
    ab = 0 if q0 < .20 else 52; S = [sec(q0), sec(q1)]; m = 'ouro' if i % 2 == 0 else 'lapis'; c.poe(c.loft(S, m, 24 if ab else 28, (ab, 360-ab) if ab else (-180, 180), .014), wn)
c.poe(tubo('fx', [(math.sin(a)*.112, f.y+.058-.012*abs(math.sin(a)), f.z-.018+math.cos(a)*.126, .013) for a in [math.radians(-88+176*k/16) for k in range(17)]], 'ouro', 6), 'Head')
for sg in (1,):
    for i in range(9): y = f.y-.135-.036*i; w = .036-.0008*i; c.par(prisma('lp', [(-w, .019), (w, .019), (w, -.019), (-w, -.019)], .024, 'lapis' if i % 2 else 'ouro', TM((.108, y, f.z+.045+.036*min(1, i/2.5)), x=-3, y=14), .004), lambda p: {'UpperChest': .8, 'Head': .2} if p.y < f.y-.2 else {'Head': .55, 'UpperChest': .45})
c.poe(tubo('ur', [(0, f.y+.055, f.z+.108, .014), (0, f.y+.10, f.z+.135, .013), (0, f.y+.145, f.z+.118, .018), (0, f.y+.185, f.z+.128, .020), (0, f.y+.21, f.z+.155, .010)], 'ouro', 7, 14, 1.0, aneis=.05), 'Head'); c.poe(prisma('cp', [(-.012, -.05), (.012, -.05), (.036, 0), (.022, .045), (-.022, .045), (-.036, 0)], .012, 'lapis', TM((0, f.y+.150, f.z+.112), x=-8), .004), 'Head')
for sg in (-1, 1): c.poe(esfera('ou', (sg*.011, f.y+.20, f.z+.150), .005, 'olho', sub=1), 'Head')
# disco solar com chifres
D = V((0, f.y+.30, f.z-.03)); c.poe(torno('ds', [(0,.020),(.06,.019),(.098,.013),(.104,0),(.098,-.013),(0,-.018)], 'sol', 28, D, eixo=(0,0,1)), 'Head'); c.poe(tubo('ar', [(D.x+math.sin(a)*.110, D.y+math.cos(a)*.110, D.z, .012) for a in [2*PI*k/28 for k in range(29)]], 'ouro', 6), 'Head')
c.chifre((0, D.y-.13, D.z), [(.02,0,0), (.10,.02,0), (.165,.12,0), (.150,.24,0), (.120,.30,.01)], 'ouro', .026, aneis=.0)
# asas de falcão nas costas
B0 = V((.075, yc+.10, -.150))
def pena(p, d, L, w, m, n, W): d = V(d).normalized(); z = V(n).normalized(); x = d.cross(z).normalized(); z = x.cross(d); M = Matrix((x, d, z)).transposed().to_4x4(); M.translation = p; c.par(prisma('pn', [(-w*.45, 0), (w*.45, 0), (w, L*.45), (w*.8, L*.85), (0, L), (-w*.8, L*.85), (-w, L*.45)], .008, m, M, .003), W)
def asa(t): return B0+V((.10*t+.40*t, .36*t-.20*t*t, -.12*t+.02*math.sin(t*3)))
c.par(tubo('os', [(*asa(k/8), .034-.022*k/8) for k in range(9)], 'ouro', 7), lambda p: {'UpperChest': 1})
for cam, (n, L, w, m1, m2, off) in enumerate([(13, .62, .036, 'lapis', 'ouro', -.012), (12, .40, .034, 'ouro', 'rubi', .004), (10, .22, .030, 'lapis', 'ouro', .020)]):
    for k in range(n):
        t = .06+.94*k/(n-1); a = math.radians(-82+108*t**1.5); pena(asa(t)+V((0, 0, off)), (math.cos(a), math.sin(a), -.18), L*(.72+.42*t), w, m1 if k % 2 else m2, (0, .1, 1), 'UpperChest')
# khopesh e cetro do sol
K = [(-.022,.10),(.022,.10),(.022,.34),(.06,.44),(.135,.55),(.165,.70),(.135,.86),(.055,.99),(.0,1.02),(.05,.92),(.085,.80),(.095,.68),(.065,.57),(-.005,.48),(-.022,.36)]
c.haste('escuro', -.20, .10, .020, tr='ouro'); c.lam(K, 'ouro', .030, bis=.010); c.lam([(x*.96+.012, y) for x, y in [(.10,.56),(.140,.70),(.115,.84),(.05,.96),(.07,.90),(.10,.80),(.112,.69),(.085,.575)]], 'sol', .012, bis=0)
R_ = dict(M=c.MWR, w='RightHand'); c.haste('ouro', -.42, .58, .016, tr='lapis', **R_); c.poe(poe(torno('dc', [(0,.016),(.07,.014),(.085,0),(.07,-.014),(0,-.016)], 'sol', 20, (0,.70,0), eixo=(0,0,1)), c.MWR), 'RightHand'); c.poe(poe(tubo('dr', [(math.sin(a)*.090, .70+math.cos(a)*.090, 0, .012) for a in [2*PI*k/20 for k in range(21)]], 'ouro', 5), c.MWR), 'RightHand')
for k in range(8): a = 2*PI*k/8; c.poe(poe(tubo('rr', [(math.sin(a)*.095, .70+math.cos(a)*.095, 0, .012), (math.sin(a)*.150, .70+math.cos(a)*.150, 0, .001)], 'ouro', 5), c.MWR), 'RightHand')
C.fecha(2048, zoom=lambda p, n, m: 2.4 if m in ('cara', 'branco', 'kohl') else 1.5 if p.z > .05 and p.y > c.HI.y and m != 'pele' else .7 if n.z < -.2 else 1)

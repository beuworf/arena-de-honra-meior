import sys, os; A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, '..', 'combate')]
from heroi import *
esc.CEL[0] = .56
C = Hum('brunilda', 'hum'); c = C; H = Heroi(c, 'herois_f')
mat('aco', 0x7c8ca4, 0x26304a, 0xf4faff, .8, .12, 8, 'placa', met=1, var=.10); mat('ouro', 0xd8961e, 0x5c260a, 0xfff2b0, .8, .12, 9, 'placa', met=1, var=.10); mat('mecha', 0xb8a68c, 0x4a382c, 0xf4ead8, tipo='mecha', var=.3); mat('mecha2', 0x74543a, 0x2a1a10, 0xb89470, tipo='mecha', var=.3); mat('fio', 0xc8762a, 0x6a2c0c, 0xffc868, tipo='mecha', var=.25); mat('guerra', 0x2a5ec0, 0x16347a, None, rug=.1, var=.2); mat('sobr', 0x9a4a1c, 0x5a240c); mat('ires', 0x8ae8ff, brilho=1); mat('couro', 0x6a3e22, 0x1e0e08, 0xc89058, .7, .6, 9); mat('couro2', 0x3e2616, 0x120806, 0x8a6040, .7, .6, 9)
mat('pele', 0xd8cdb8, 0x4a3a30, 0xffffff, .3, .9, 9, 'pelo', mancha=(0x8a7258, .7, 5)); mat('pele2', 0x7a5a3e, 0x1e120c, 0xc09a70, .3, .9, 9, 'pelo'); mat('pano', 0x8a1e22, 0x24060a, 0xd85a4a, .3, .7, 8, 'pano'); mat('osso', 0xe0d2b0, 0x4a3420, 0xffffff, .8, .3); mat('runa', 0x60d8ff, brilho=.95); mat('madeira', 0x5a3a20, 0x180c06, 0xa87848, .5, .8, 9, 'pano')
c.couraca('aco', 'ouro', .90, fem=1); yc = c.UC.y
def gola(c):   # gola de pele em camadas de mechas
    rd = random.Random(3); P = []
    for k, n_ in ((.52, 20), (.70, 26), (.88, 32), (1.02, 34)):
        for i in range(n_):
            a = 2*PI*(i+.5*(k > .6))/n_+rd.uniform(-.06, .06); f = math.cos(a); p = V((math.sin(a)*.235*k, c.UA.y+.092-.088*k**2-.045*max(0, f)*k, f*.135*k-.030+.02*max(0, f)*k)); P.append((p, (math.sin(a), -.75-.5*k, f*.85), (math.sin(a)*.6, 1, f*.6), .8+.35*k))
    c.poe(mechas('gola', P, 'mecha', .105, .036, .25, .22, 5, seed=3, sobe=.16), lambda p: {'UpperChest': .62, ('Left' if p.x > 0 else 'Right')+'Shoulder': .38} if abs(p.x) > .07 else {'UpperChest': 1})
def rosto_(c, h):   # pintura de guerra, sobrancelha e olhos acesos, colados no rosto do próprio corpo do jogo
    o = H.malha('Corpo', 'guerra', lambda p, d: d in ('Head', 'Neck'), True); H.alvo(o); c.P.pop(); bpy.data.objects.remove(o); f = c.HD+V((0, .105, .012)); ex = lambda p: V((p.x*.6, p.y, .0))
    ey = next(o2 for o2 in [H.malha('Eyes', 'guerra')]); E_ = [a_(v.co) for v in ey.data.vertices if v.co.x > 0]; c.P.pop(); bpy.data.objects.remove(ey); e0 = V((sum(q.x for q in E_), sum(q.y for q in E_), 0))/len(E_); e0.z = max(q.z for q in E_)
    for sg in (-1, 1):
        for k in range(2): H.risco([(sg*(e0.x-.010+.019*k), e0.y-.016-.003*k, .3), (sg*(e0.x-.004+.021*k), e0.y-.056+.010*k, .3)], .0125, 'guerra', ex, .0036, .006, .45)
        H.risco([(sg*(e0.x-.022), e0.y+.016, .3), (sg*e0.x, e0.y+.023, .3), (sg*(e0.x+.024), e0.y+.016, .3)], .0085, 'sobr', ex, .0034, .004, .5); c.poe(esfera('ir', (sg*e0.x, e0.y, e0.z-.0035), .0068, 'ires', (1.1, 1, .55)), 'Head')
    H.risco([(0, e0.y+.012, .3), (0, e0.y+.045, .3)], .012, 'guerra', ex, .0034, .005, .3); H.risco([(0, e0.y-.088, .3), (0, e0.y-.108, .3)], .010, 'guerra', ex, .0034, .005, .2)
# medalhão com runa e filigrana no peito
c.poe(poe(torno('md', [(0,.020),(.020,.020),(.024,.012),(.038,.014),(.043,0),(.03,-.01)], 'ouro', 14), TM((0, yc-.075, .150), x=84)), 'Chest'); c.poe(esfera('gm', (0, yc-.075, .162), .021, 'runa', (1,1,.6)), 'Chest')
for sg in (-1, 1): c.v(tubo('fl', [(sg*.02, yc-.085, .150, .007), (sg*.07, yc-.105, .140, .008), (sg*.115, yc-.07, .115, .007), (sg*.155, yc-.01, .085, .005), (sg*.165, yc+.05, .055, .002)], 'ouro', 5, 12))
c.cinto('couro2', 'ouro', b=.94); c.saia('couro', 'ouro', 11, comp=.27, b=.93, linhas=2, seed=2); 
c.poe(pano('tb', lambda u, v: ((u-.5)*(.15+.03*v), c.HI.y+.05-.46*v, .150+.05*v+.012*math.cos((u-.5)*9)), 5, 7, 'pano', .010, .10, 4), lambda p: c.wb(p, .2))
c.ombreira('aco', 'ouro', .80, 3); c.bracal('aco', 'ouro', .80); gola(c)
for i in range(3): c.par(tubo('lb', [(c.LA.x+.06+.06*i, c.LA.y+math.cos(a)*.056, c.LA.z+.004+math.sin(a)*.056, .008) for a in [2*PI*k/10 for k in range(11)]], 'couro2', 4), 'LeftLowerArm')
c.greva('aco', 'ouro', .86, 'couro2'); c.joelheira('aco', None, .82, .03); P = []
for k in range(26): a = 2*PI*k/26; P.append(((c.LL.x+.012+math.sin(a)*.064, c.LL.y-.055, c.LL.z+math.cos(a)*.066), (math.sin(a)*.5, -1, math.cos(a)*.5)))
c.par(mechas('pb', [(V(p), d, (d[0]*2, .3, d[2]*2)) for p, d in P for _ in (0, 1)], 'mecha2', .10, .030, .1, .25, 4, seed=5, sobe=.10), 'LeftLowerLeg'); c.capa('pano', None, .16, .20, .36, 5, .16, fund=-.12, seed=3)
# elmo alado de valquíria
h = c.HD+V((0, .152, -.010)); o = c.loft([(h.y-.015, .100, .118, 0, h.z), (h.y+.03, .103, .121, 0, h.z), (h.y+.075, .092, .108, 0, h.z-.002), (h.y+.115, .062, .073, 0, h.z-.004), (h.y+.14, .012, .014, 0, h.z-.005)], 'aco', 20, esp=.010); c.poe(o, 'Head'); B = c.bordas; rd_ = random.Random(9); mat('cabt', 0xc8762a, 0x5a2408, 0xffc868, .8, .8, 9, 'pelo'); c.poe(c.friso(0, 'ouro', .012), 'Head')
c.poe(tubo('cr', [(0, h.y+.0, h.z+.128, .013), (0, h.y+.06, h.z+.121, .012), (0, h.y+.118, h.z+.075, .012), (0, h.y+.148, h.z, .013), (0, h.y+.11, h.z-.085, .010), (0, h.y+.02, h.z-.13, .009)], 'ouro', 6, 14), 'Head'); rosto_(c, h); c.poe(esfera('gt', (0, h.y+.022, h.z+.137), .015, 'runa', (.8,1.2,.6)), 'Head')
for sg in (1,):   # asas de aço e ouro
    for k in range(6):
        L = .30-.038*k; an = 62-13*k; d = V((.34+.03*k, math.sin(math.radians(an)), -math.cos(math.radians(an))*.95)).normalized(); p = V((.104, h.y+.045-.012*k, h.z-.004-.010*k)); u = V((1,.1,.3)).normalized(); w = d.cross(u).normalized(); M = Matrix((( *(-w), ), (*d,), (*(d.cross(w)),))).transposed().to_4x4(); M.translation = p; f = .031-.002*k
        c.par(prisma('pn', [(-f*.5, 0), (f*.5, 0), (f, L*.45), (f*.75, L*.8), (0, L), (-f*.8, L*.72), (-f, L*.35)], .010, 'aco' if k % 2 else 'ouro', M, .003), 'Head')
    c.par(torno('bs', [(0,.026),(.022,.022),(.034,.010),(.036,0)], 'ouro', 12, (.100, h.y+.035, h.z), eixo=(1,.1,0)), 'Head')
# trança dos dois lados
wt = lambda p: {'Head': sm(h.y-.24, h.y-.08, p.y), 'UpperChest': 1-sm(h.y-.24, h.y-.08, p.y)}
for sg in (1, -1):
    for dx, r_, y1 in ((0, .021, -.46), (.020, .015, -.38)): c.poe(trancas([(sg*(.080+dx), h.y-.03, h.z+.01-dx), (sg*(.108+dx*.6), h.y-.13, h.z+.040-dx), (sg*(.112+dx*.6), h.y-.24, h.z+.100-dx), (sg*(.100+dx), h.y-.35, h.z+.140-dx*.6), (sg*(.092+dx), h.y+y1, h.z+.146-dx*.6)], r_, 'cabt', 6), wt)
P = []
for i in range(26): a = PI+rd_.uniform(-1.35, 1.35); P.append((V((math.sin(a)*.092, h.y-.025, h.z+math.cos(a)*.108)), (math.sin(a)*.25, -1, math.cos(a)*.35), (math.sin(a), .1, math.cos(a)), 1))
c.poe(mechas('cs', P, 'fio', .26, .034, .05, .10, 5, seed=4, sobe=.05), wt)
for sg in (1, -1): c.poe(torno('an', [(.021,-.018),(.027,-.01),(.027,.01),(.021,.018)], 'ouro', 10, (sg*.093, h.y-.365, h.z+.137)), 'UpperChest')
# machado rúnico gigante
c.haste('madeira', -.42, 1.30, .020, tr='ouro')
for sg in (1, -1): f = .92 if sg == 1 else .70; c.lam([(sg*x*f, 1.06+y*f) for x, y in ((.02,.07),(.12,.10),(.27,.25),(.335,.12),(.345,0),(.335,-.12),(.27,-.27),(.12,-.10),(.02,-.07))][::sg], 'aco', .034, bis=.012); c.lam([(sg*x*f, 1.06+y*f) for x, y in ((.03,.045),(.13,.06),(.17,0),(.13,-.06),(.03,-.045))][::sg], 'ouro', .050); c.lam([(sg*x*f, 1.06+y*f) for x, y in ((.20,.075),(.215,.075),(.215,.01),(.25,.05),(.262,.04),(.225,0),(.262,-.045),(.25,-.055),(.215,-.012),(.215,-.08),(.20,-.08))][::sg], 'runa', .046, bis=0)
c.poe(poe(torno('nc', [(.022,.96),(.040,.98),(.044,1.06),(.040,1.14),(.022,1.16)], 'ouro', 10), c.MW), 'LeftHand'); c.lamina([(1.28,.032,0),(1.36,.026,0),(1.50,.001,0)], 'aco'); c.poe(poe(tubo('fx', [(.0, .30+.02*k, 0, .025) for k in range(8)], 'couro2', 7, aneis=.1), c.MW), 'LeftHand')
C.fecha(2048, zoom=lambda p, n, m: 1.8 if m in ('guerra', 'sobr', 'ires') or p.y > c.HD.y+.05 and p.z > .0 else .5 if m in ('mecha', 'mecha2', 'fio') else .7 if n.z < -.3 else 1.2)

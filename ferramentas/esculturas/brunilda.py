import sys, os; A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, '..', 'combate')]
from pecas import *
C = Hum('brunilda', 'hum'); c = C
mat('aco', 0x8d99a8, 0x20242e, 0xf4f8ff, 1, .45, 8, 'martelado', met=.7); mat('ouro', 0xd09a30, 0x4a240a, 0xffeeb0, 1, .4, 9, 'martelado', met=.8); mat('couro', 0x6a3e22, 0x1e0e08, 0xc89058, .7, .6, 9); mat('couro2', 0x3e2616, 0x120806, 0x8a6040, .7, .6, 9)
mat('pele', 0xd8cdb8, 0x4a3a30, 0xffffff, .3, .9, 9, 'pelo', mancha=(0x8a7258, .7, 5)); mat('pele2', 0x7a5a3e, 0x1e120c, 0xc09a70, .3, .9, 9, 'pelo'); mat('pano', 0x8a1e22, 0x24060a, 0xd85a4a, .3, .7, 8, 'pano'); mat('osso', 0xe0d2b0, 0x4a3420, 0xffffff, .8, .3); mat('runa', 0x60d8ff, brilho=.95); mat('madeira', 0x5a3a20, 0x180c06, 0xa87848, .5, .8, 9, 'pano')
c.couraca('aco', 'ouro', .90, fem=1); yc = c.UC.y
# medalhão com runa e filigrana no peito
c.poe(poe(torno('md', [(0,.020),(.020,.020),(.024,.012),(.038,.014),(.043,0),(.03,-.01)], 'ouro', 14), TM((0, yc-.075, .150), x=84)), 'Chest'); c.poe(esfera('gm', (0, yc-.075, .162), .021, 'runa', (1,1,.6)), 'Chest')
for sg in (-1, 1): c.v(tubo('fl', [(sg*.02, yc-.085, .150, .007), (sg*.07, yc-.105, .140, .008), (sg*.115, yc-.07, .115, .007), (sg*.155, yc-.01, .085, .005), (sg*.165, yc+.05, .055, .002)], 'ouro', 5, 12))
c.cinto('couro2', 'ouro', b=.94); c.saia('couro', 'ouro', 11, comp=.27, b=.93, linhas=2, seed=2); 
c.poe(pano('tb', lambda u, v: ((u-.5)*(.15+.03*v), c.HI.y+.05-.46*v, .150+.05*v+.012*math.cos((u-.5)*9)), 5, 7, 'pano', .010, .10, 4), lambda p: c.wb(p, .2))
c.ombreira('aco', 'ouro', .80, 3); c.bracal('aco', 'ouro', .80); c.manto('pele', .86, 110, .15, .034, larg=.27)
for i in range(3): c.par(tubo('lb', [(c.LA.x+.06+.06*i, c.LA.y+math.cos(a)*.056, c.LA.z+.004+math.sin(a)*.056, .008) for a in [2*PI*k/10 for k in range(11)]], 'couro2', 4), 'LeftLowerArm')
c.greva('aco', 'ouro', .86, 'couro2'); c.joelheira('aco', None, .82, .03); P = []
for k in range(26): a = 2*PI*k/26; P.append(((c.LL.x+.012+math.sin(a)*.064, c.LL.y-.055, c.LL.z+math.cos(a)*.066), (math.sin(a)*.5, -1, math.cos(a)*.5)))
c.par(pelos('pb', P, 'pele2', .085, .024, seed=5), 'LeftLowerLeg'); c.capa('pano', None, .16, .20, .36, 5, .16, fund=-.12, seed=3)
# elmo alado de valquíria
h = c.HD+V((0, .125, -.006)); o = c.loft([(h.y-.015, .100, .118, 0, h.z), (h.y+.03, .103, .121, 0, h.z), (h.y+.075, .092, .108, 0, h.z-.002), (h.y+.115, .062, .073, 0, h.z-.004), (h.y+.14, .012, .014, 0, h.z-.005)], 'aco', 20, esp=.010); c.poe(o, 'Head'); B = c.bordas; c.poe(c.friso(0, 'ouro', .012), 'Head')
c.poe(tubo('cr', [(0, h.y+.0, h.z+.128, .013), (0, h.y+.06, h.z+.121, .012), (0, h.y+.118, h.z+.075, .012), (0, h.y+.148, h.z, .013), (0, h.y+.11, h.z-.085, .010), (0, h.y+.02, h.z-.13, .009)], 'ouro', 6, 14), 'Head'); c.poe(prisma('ns', [(-.013, .03), (.013, .03), (.018, -.02), (.0, -.052), (-.018, -.02)], .012, 'ouro', TM((0, h.y-.012, h.z+.124), x=6)), 'Head'); c.poe(esfera('gt', (0, h.y+.022, h.z+.137), .015, 'runa', (.8,1.2,.6)), 'Head')
for sg in (1,):   # asas de aço e ouro
    for k in range(6):
        L = .30-.038*k; an = 62-13*k; d = V((.34+.03*k, math.sin(math.radians(an)), -math.cos(math.radians(an))*.95)).normalized(); p = V((.104, h.y+.045-.012*k, h.z-.004-.010*k)); u = V((1,.1,.3)).normalized(); w = d.cross(u).normalized(); M = Matrix((( *(-w), ), (*d,), (*(d.cross(w)),))).transposed().to_4x4(); M.translation = p; f = .031-.002*k
        c.par(prisma('pn', [(-f*.5, 0), (f*.5, 0), (f, L*.45), (f*.75, L*.8), (0, L), (-f*.8, L*.72), (-f, L*.35)], .010, 'aco' if k % 2 else 'ouro', M, .003), 'Head')
    c.par(torno('bs', [(0,.026),(.022,.022),(.034,.010),(.036,0)], 'ouro', 12, (.100, h.y+.035, h.z), eixo=(1,.1,0)), 'Head')
# trança dos dois lados
for sg in (1, -1): c.poe(tubo('ch', [(sg*.085, h.y-.03, h.z+.02, .020), (sg*.105, h.y-.11, h.z+.045, .026), (sg*.105, h.y-.21, h.z+.10, .026), (sg*.095, h.y-.33, h.z+.135, .023), (sg*.090, h.y-.42, h.z+.14, .010)], mat('cabelo', 0xc8862e, 0x4a2008, 0xffd880, .8, .9, 9, 'pelo') and 'cabelo', 7, 20, aneis=.16), lambda p: {'Head': sm(h.y-.22, h.y-.06, p.y), 'UpperChest': 1-sm(h.y-.22, h.y-.06, p.y)})
for sg in (1, -1): c.poe(torno('an', [(.021,-.018),(.027,-.01),(.027,.01),(.021,.018)], 'ouro', 10, (sg*.093, h.y-.365, h.z+.137)), 'UpperChest')
# machado rúnico gigante
c.haste('madeira', -.42, 1.30, .020, tr='ouro')
for sg in (1, -1): f = .92 if sg == 1 else .70; c.lam([(sg*x*f, 1.06+y*f) for x, y in ((.02,.07),(.12,.10),(.27,.25),(.335,.12),(.345,0),(.335,-.12),(.27,-.27),(.12,-.10),(.02,-.07))][::sg], 'aco', .034, bis=.012); c.lam([(sg*x*f, 1.06+y*f) for x, y in ((.03,.045),(.13,.06),(.17,0),(.13,-.06),(.03,-.045))][::sg], 'ouro', .050); c.lam([(sg*x*f, 1.06+y*f) for x, y in ((.20,.075),(.215,.075),(.215,.01),(.25,.05),(.262,.04),(.225,0),(.262,-.045),(.25,-.055),(.215,-.012),(.215,-.08),(.20,-.08))][::sg], 'runa', .046, bis=0)
c.poe(poe(torno('nc', [(.022,.96),(.040,.98),(.044,1.06),(.040,1.14),(.022,1.16)], 'ouro', 10), c.MW), 'LeftHand'); c.lamina([(1.28,.032,0),(1.36,.026,0),(1.50,.001,0)], 'aco'); c.poe(poe(tubo('fx', [(.0, .30+.02*k, 0, .025) for k in range(8)], 'couro2', 7, aneis=.1), c.MW), 'LeftHand')
C.fecha()

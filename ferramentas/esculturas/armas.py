# Armas do jogador, por classe. Rodar: roda1.sh armas.py; SO=c0,c7 escolhe as classes. Cada classe = uma lista de (chave, eixo, função)
import sys, os; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
from armas_lib import *
S, C = math.sin, math.cos
def pontos(L): return [(x, y) for x, y in L]
def arco(cx, cy, r, a0, a1, n=9, ry=None): return [(cx+C(math.radians(a0+(a1-a0)*i/(n-1)))*r, cy+S(math.radians(a0+(a1-a0)*i/(n-1)))*(ry or r)) for i in range(n)]
# ---------------------------------------------------------------- Guardião: espadas (y -.37..1.42, mão em -.16)
def esp_base(a, eixo, m='aco', mf='fio', esp=.022, sul=.72, cb='couro', g='ouro', r=.026): a.espada(eixo, esp, m, mf, sul); a.cabo(-.29, -.02, r, cb, g)
def g_leao(a):   # espada do leão
    esp_base(a, [(.02, .062, 0), (.10, .066, 0), (.30, .060, 0), (.70, .056, 0), (1.10, .052, 0), (1.25, .042, 0), (1.42, .002, 0)], cb='couroa'); a.guarda(.24, .0, 'ouro', .026, .05, 1.1, bola=.034); a.pomo(-.335, .042, 'ouro', 'safira'); a.gema((0, .012, .040), .024, 'safira'); a.veio([(0, .10), (0, .55), (0, .95)], .018, 'ouro', .006)
def g_larga(a):   # espada larga
    esp_base(a, [(.02, .085, 0), (.08, .098, 0), (.40, .092, 0), (.85, .098, 0), (1.12, .088, 0), (1.40, .003, 0)], esp=.026, cb='courov', g='bronze', r=.028); a.guarda(.19, .0, 'bronze', .034, -.03, 1.0); a.pomo(-.34, .048, 'bronze'); a.runas([(0, .22+.11*i) for i in range(5)], .021, 'lazul', .026, 3)
    a.dois(lambda e: a.espinho((e*.19, -.03, 0), (e, -.35, 0), .07, .026, 'bronze'))
def g_kop(a):   # khopesh: fio do lado de fora da curva
    A_ = [(-.02, .02), (-.03, .28), (-.045, .46), (.01, .66), (.075, .86), (.085, 1.04), (.02, 1.22), (-.07, 1.34)]; Bb = [(.035, .02), (.028, .28), (.06, .44), (.17, .60), (.245, .82), (.24, 1.06), (.14, 1.28), (-.065, 1.35)]
    a.folha(A_, Bb, .042, 'bronze', 'fio', 18); a.veio([(.01, .10), (.005, .40), (.09, .66), (.155, .90), (.13, 1.08)], .024, 'ouro', .006); a.espinho((-.05, .46, 0), (-1, .25, 0), .08, .02, 'ouro'); a.cabo(-.29, -.01, .026, 'couroa', 'ouro'); a.guarda(.10, .0, 'ouro', .024, .02, 1.0); a.pomo(-.335, .042, 'ouro', 'rubi')
    for i in range(3): a.anel(.10+.06*i, .044-.004*i, 'ouro', .016)
def g_cruz(a):   # espada do cavaleiro
    esp_base(a, [(.02, .056, 0), (.12, .058, 0), (.60, .052, 0), (1.05, .044, 0), (1.30, .030, 0), (1.42, .001, 0)], 'prata', cb='couro', g='prata'); a.guarda(.22, .0, 'prata', .022, .0, 1.35); a.p(torno('po', [(.001, -.018), (.050, -.018), (.056, 0), (.050, .018), (.001, .018)], 'prata', 16, (0, -.34, 0), eixo=(0, 0, 1))); a.gema((0, -.34, .016), .022, 'rubi', aro='ouro')
    a.p(tubo('c', [(0, .12, .021, .006), (0, .30, .020, .006)], 'ouro', 5)); a.p(tubo('c', [(-.032, .235, .020, .006), (.032, .235, .020, .006)], 'ouro', 5))
def g_sol(a):   # lâmina do sol: raios na guarda, veio aceso
    esp_base(a, [(.05, .060, 0), (.14, .072, 0), (.34, .054, 0), (.60, .060, 0), (.95, .056, 0), (1.18, .062, 0), (1.42, .002, 0)], 'ouro', cb='courov', g='ouro'); a.veio([(0, .12), (0, .60), (0, 1.12)], .019, 'lsol', .009); a.gema((0, .0, .030), .046, 'llar', aro='ouro')
    a.p(torno('di', [(.001, -.030), (.075, -.026), (.082, 0), (.075, .026), (.001, .030)], 'ouro', 18, (0, 0, 0), eixo=(0, 0, 1)))
    for i in range(12): t = 2*PI*i/12; a.espinho((C(t)*.07, S(t)*.07, 0), (C(t), S(t), 0), .13 if i % 3 == 0 else .075, .017, 'ouro', 5)
    a.pomo(-.335, .042, 'ouro', 'ambar')
def g_gelo(a):   # presa de gelo
    a.p(tubo('n', [(0, .02, 0, .062), (0, .20, 0, .070), (0, .60, 0, .058), (0, 1.0, 0, .046), (0, 1.40, 0, .002)], 'gelo', 6, ach=.95, ref=(1, 0, 0))); rd = random.Random(4)
    for i in range(9): y = .14+.115*i; e = 1 if i % 2 else -1; a.cristal((e*.03, y, 0), (e*.75, 1, rd.uniform(-.2, .2)), .19-.010*i, .034-.0018*i, 'gelo')
    a.cabo(-.29, -.02, .026, 'couroa', 'prata'); a.guarda(.17, .0, 'prata', .028, .07, .6); a.dois(lambda e: a.cristal((e*.17, .06, 0), (e, .8, 0), .11, .028, 'gelo')); a.pomo(-.335, .034, 'prata'); a.cristal((0, -.35, 0), (0, -1, 0), .06, .026, 'gelo')
def g_magma(a):   # lâmina de magma
    a.folha([(-.075, .02), (-.088, .22), (-.070, .42), (-.092, .66), (-.070, .92), (-.045, 1.16), (.045, 1.42)], [(.075, .02), (.098, .20), (.074, .40), (.100, .66), (.082, .92), (.070, 1.18), (.048, 1.42)], .052, 'magma', 'magma', 18); rd = random.Random(2)
    for i in range(6): a.espinho((-.075, .18+.17*i, 0), (-1, .7, 0), .075, .024, 'negro', 5)
    a.cabo(-.29, -.02, .027, 'courop', 'negro'); a.guarda(.20, .0, 'negro', .034, .07, .5); a.dois(lambda e: a.espinho((e*.19, .06, 0), (e*.5, 1, 0), .12, .024, 'negro', curva=-.02*e)); a.gema((0, .012, .042), .028, 'llar', aro='negro'); a.pomo(-.335, .040, 'negro', 'llar')
# escudos: y -.47..+.33, x ±.31, z = frente
def disco(a, pol, m, esp=.05, aro=None, r=.020, dom=.05, y0=-.07):   # chapa abaulada com borda
    P = suave(pol+[pol[0]], len(pol)*3); cy = sum(p[1] for p in pol)/len(pol); bm = bmesh.new(); K = (1, .86, .6, .3); R = []
    for k in K: R.append([bm.verts.new(b_(V((x*k, cy+(y-cy)*k, dom*(1-k*k)+.0)))) for x, y in P[:-1]])
    n = len(P)-1; t = bm.verts.new(b_(V((0, cy, dom))))
    for A, B in zip(R, R[1:]):
        for i in range(n): bm.faces.new((A[i], A[(i+1) % n], B[(i+1) % n], B[i]))
    for i in range(n): bm.faces.new((R[-1][i], R[-1][(i+1) % n], t))
    o = obj('esc', bm, m); a.p(mods(o, ('SOLIDIFY', dict(thickness=esp*.5, offset=0))))
    if aro: a.p(tubo('aro', [(x, y, .002, r) for x, y in P+P[1:2]], aro, 6, tampa=False))
def alca(a): a.p(tubo('al', [(-.10, -.02, -.02, .014), (-.10, -.02, -.06, .014), (.10, -.02, -.06, .014), (.10, -.02, -.02, .014)], 'couro', 6, 9)); a.p(tubo('al', [(-.09, -.16, -.02, .016), (-.09, -.16, -.055, .016), (.09, -.16, -.055, .016), (.09, -.16, -.02, .016)], 'couro', 6, 9))
HEAT = [(-.28, .26), (-.14, .30), (0, .33), (.14, .30), (.28, .26), (.30, .05), (.26, -.18), (.14, -.36), (0, -.47), (-.14, -.36), (-.26, -.18), (-.30, .05)]
RED = lambda r, n=14: [(S(2*PI*i/n)*r, C(2*PI*i/n)*r-.05) for i in range(n)]
def rebites(a, P, m='ouro', r=.016, z=.012): [a.p(esfera('rb', (x, y, z), r, m, (1, 1, .7), 1)) for x, y in P]
def s_leao(a):   # escudo do guardião
    disco(a, HEAT, 'couroa', .05, 'prata', .026, .07); a.p(tubo('v', [(0, .30, .05, .018), (0, 0, .088, .022), (0, -.42, .035, .014)], 'prata', 6, 9)); a.p(tubo('h', [(-.27, .04, .035, .014), (0, .05, .088, .022), (.27, .04, .035, .014)], 'prata', 6, 9)); a.p(esfera('u', (0, .045, .085), .075, 'ouro', (1, 1, .6), 2)); a.gema((0, .045, .125), .032, 'safira', dois=False); rebites(a, [(-.25, .22), (.25, .22), (-.22, -.18), (.22, -.18), (0, -.40)], 'ouro', .018, .030); alca(a)
def s_red(a):   # redondo de guerreiro
    disco(a, RED(.31), 'bronze', .05, 'bronze', .024, .10); a.p(torno('u', [(.11, .06), (.085, .115), (.05, .145), (.001, .155)], 'ouro', 16, (0, -.05, 0), eixo=(0, 0, 1)))
    for i in range(10): t = 2*PI*i/10; a.p(tubo('ra', [(S(t)*.11, C(t)*.11-.05, .095, .016), (S(t)*.20, C(t)*.20-.05, .066, .012), (S(t)*.28, C(t)*.28-.05, .024, .003)], 'ouro', 5))
    alca(a)
def s_mad(a):   # tábuas nórdicas
    for i in range(5): x = -.248+.124*i; h = math.sqrt(max(0, .315**2-x*x)); a.p(prisma('t', [(x-.059, -.05-h+.02), (x+.059, -.05-h+.02), (x+.059, -.05+h-.02), (x-.059, -.05+h-.02)], .036, 'mad' if i % 2 else 'madc', None, .008))
    a.p(tubo('aro', [(S(2*PI*i/28)*.315, C(2*PI*i/28)*.315-.05, .0, .024) for i in range(29)], 'ferro', 6, tampa=False)); a.p(tubo('f', [(-.30, -.05, .024, .018), (.30, -.05, .024, .018)], 'ferro', 6)); a.p(torno('u', [(.12, .015), (.11, .035), (.080, .080), (.040, .105), (.001, .112)], 'ferro', 16, (0, -.05, 0), eixo=(0, 0, 1))); rebites(a, [(S(2*PI*i/8)*.27, C(2*PI*i/8)*.27-.05) for i in range(8)], 'ferro', .018, .024); alca(a)
def s_aco(a):   # aço com anéis
    disco(a, RED(.31, 16), 'aco', .05, 'prata', .022, .11); [a.p(tubo('an', [(S(2*PI*i/24)*r, C(2*PI*i/24)*r-.05, z, .011) for i in range(25)], 'prata', 5, tampa=False)) for r, z in ((.23, .062), (.14, .096))]; a.p(torno('u', [(.09, .09), (.075, .125), (.03, .15), (.001, .19)], 'prata', 14, (0, -.05, 0), eixo=(0, 0, 1))); a.runas([(S(2*PI*i/8)*.185, C(2*PI*i/8)*.185-.05) for i in range(8)], .082, 'lazul', .018, 5); alca(a)
def s_bra(a):   # brasão com coroa
    disco(a, HEAT, 'courov', .05, 'ouro', .024, .06); P = [(-.13, -.13), (.13, -.13), (.17, .11), (.075, .02), (0, .16), (-.075, .02), (-.17, .11)]; a.p(prisma('co', P, .030, 'ouro', TM((0, 0, .075)), .008)); [a.p(esfera('b', (x, y+.012, .080), .020, 'ouro', (1, 1, 1), 1)) for x, y in ((.17, .11), (0, .16), (-.17, .11))]; a.gema((0, -.075, .088), .024, 'rubi', dois=False); rebites(a, [(-.24, .21), (.24, .21), (0, -.38)], 'ouro', .018, .030); alca(a)
def s_esp(a):   # espinhos
    disco(a, RED(.30, 12), 'negro', .05, 'ferro', .028, .08); a.p(tubo('ce', [(0, -.05, .06, .075), (0, -.05, .13, .055), (0, -.05, .25, .002)], 'ferro', 8))
    for i in range(8): t = 2*PI*i/8; a.p(tubo('es', [(S(t)*.19, C(t)*.19-.05, .05, .030), (S(t)*.215, C(t)*.215-.05, .10, .018), (S(t)*.245, C(t)*.245-.05, .17, .001)], 'ferro', 6)); a.espinho((S(t+.39)*.31, C(t+.39)*.31-.05, 0), (S(t+.39), C(t+.39), 0), .07, .022, 'ferro', 5)
    alca(a)
def s_osso(a):   # ossos
    disco(a, HEAT, 'courop', .05, None, .02, .05); a.caveira((0, -.06, .045), .24, 'osso', olho='lverde', canino=.02)
    for i in range(4): y = -.12-.08*i; w = .23-.045*i; a.p(tubo('c', [(-w, y+.05, .010, .014), (-w*.5, y, .055, .018), (0, y+.01, .065, .020), (w*.5, y, .055, .018), (w, y+.05, .010, .014)], 'osso', 6, 9))
    P = suave(HEAT+[HEAT[0]], 40); a.p(tubo('aro', [(x, y, .002, .022+.007*(i % 3 == 0)) for i, (x, y) in enumerate(P+P[1:2])], 'osso', 6, tampa=False)); a.dois(lambda e: a.p(tubo('ch', [(e*.24, .26, .01, .030), (e*.31, .31, .03, .024), (e*.32, .40, .05, .002)], 'osso', 6, 7))); alca(a)
def s_torre(a):   # torre
    P = [(-.27, .33), (0, .37), (.27, .33), (.28, 0), (.27, -.42), (0, -.47), (-.27, -.42), (-.28, 0)]; disco(a, P, 'aco', .06, 'ouro', .026, .07); [a.p(tubo('f', [(-.27, y, .030, .016), (0, y, .080, .020), (.27, y, .030, .016)], 'ouro', 6, 9)) for y in (.20, -.28)]; a.p(torno('di', [(.13, .055), (.12, .085), (.09, .095), (.001, .10)], 'ouro', 18, (0, -.04, 0), eixo=(0, 0, 1)))
    for i in range(8): t = 2*PI*i/8; a.p(tubo('r', [(S(t)*.12, C(t)*.12-.04, .080, .018), (S(t)*.19, C(t)*.19-.04, .062, .002)], 'ouro', 5))
    a.gema((0, -.04, .108), .044, 'llar', dois=False); alca(a)
def s_drag(a):   # escamas de dragão
    disco(a, HEAT, 'esmer', .05, 'ouro', .024, .06)
    for j in range(7):
        for i in range(5-(j > 3)-(j > 5)*2): n = 5-(j > 3)-(j > 5)*2; x = (i-(n-1)/2)*.105; y = .20-.088*j; z = .068-.9*(x*x+(y+.05)**2*.35); a.p(prisma('e', [(-.052, .05), (.052, .05), (.048, -.02), (0, -.075), (-.048, -.02)], .016, 'jade', TM((x, y, z), x=-14), .005))
    a.p(tubo('ol', [(0, .05, .07, .05), (0, .02, .11, .03)], 'ouro', 10)); a.gema((0, .03, .125), .040, 'llar', (.55, 1, .6), dois=False); alca(a)
@classe('c0')
def _(): return [('w0a0', 'arma', g_leao), ('w0a1', 'arma', g_larga), ('w0a2', 'arma', g_kop), ('w0a3', 'arma', g_cruz), ('w0a4', 'arma', g_sol), ('w0a5', 'arma', g_gelo), ('w0a6', 'arma', g_magma)]
@classe('c0b')
def _(): return [('w0b%d' % i, 'escudo', f) for i, f in enumerate((s_leao, s_red, s_mad, s_aco, s_bra, s_esp, s_osso, s_torre, s_drag))]
# ---------------------------------------------------------------- Disciplinado: espadas de duas mãos (y -.36..2.40)
def lon(a, eixo, m='aco', mf='fio', esp=.026, sul=.72, cb='couro', g='ouro'): a.espada(eixo, esp, m, mf, sul); a.cabo(-.32, .10, .028, cb, g)
def l_longa(a): lon(a, [(.14, .070, 0), (.30, .074, 0), (1.0, .066, 0), (1.8, .056, 0), (2.15, .044, 0), (2.40, .002, 0)], cb='courov'); a.guarda(.27, .13, 'ouro', .028, .06, .9, bola=.032); a.pomo(-.345, .046, 'ouro', 'rubi'); a.gema((0, .14, .042), .026, 'rubi'); a.veio([(0, .26), (0, 1.0), (0, 1.6)], .021, 'courov', .008)
def l_mont(a):   # montante
    lon(a, [(.14, .060, 0), (.40, .060, 0), (.46, .125, 0), (.56, .098, 0), (1.2, .100, 0), (1.9, .090, 0), (2.15, .078, 0), (2.40, .002, 0)], esp=.030, cb='couro', g='ferro'); a.guarda(.33, .13, 'ferro', .034, .02, .8); a.dois(lambda e: a.p(tubo('an', [(e*(.12+C(t)*.045), .13+S(t)*.045, 0, .012) for t in (2*PI*i/12 for i in range(13))], 'ferro', 6, tampa=False))); a.pomo(-.345, .050, 'ferro'); a.runas([(0, .70+.16*i) for i in range(7)], .025, 'lazul', .032, 7)
def l_krieg(a):   # sabre de guerra, um fio
    a.folha([(-.045, .13), (-.055, .70), (-.075, 1.3), (-.060, 1.85), (.02, 2.25), (.085, 2.40)], [(.055, .13), (.060, .70), (.050, 1.3), (.075, 1.85), (.115, 2.22), (.090, 2.40)], .046, 'aco', 'fio', 20); a.veio([(-.02, .24), (-.03, 1.0), (-.03, 1.7)], .023, 'negro', .010); a.cabo(-.32, .10, .028, 'courop', 'bronze'); a.guarda(.19, .13, 'bronze', .026, .0, 1.1); a.espinho((.0, .13, .03), (0, .1, 1), .09, .022, 'bronze'); a.p(tubo('bi', [(0, -.32, 0, .032), (.03, -.37, 0, .036), (.075, -.38, 0, .022)], 'bronze', 7, 7))
def l_rei(a):   # espada real
    lon(a, [(.14, .085, 0), (.24, .105, 0), (.40, .078, 0), (1.2, .080, 0), (1.95, .074, 0), (2.10, .096, 0), (2.40, .002, 0)], 'prata', cb='couroa'); a.asa((.05, .15, 0), 'ouro', .28, 4, 1, 8, 46, .034, .018); a.asa((-.05, .15, 0), 'ouro', .28, 4, -1, 8, 46, .034, .018); a.guarda(.10, .12, 'ouro', .032); a.gema((0, .15, .046), .036, 'safira'); a.pomo(-.345, .046, 'ouro', 'safira'); a.veio([(0, .34), (0, 1.1), (0, 1.9)], .021, 'ouro', .008)
def l_onda(a):   # lâmina ondulada
    E = [(.14, .080, 0)]+[(.24+.105*i, .078-.0012*i, .020*S(i*1.45)) for i in range(20)]+[(2.40, .002, 0)]; lon(a, E, 'bronze', cb='courov'); a.guarda(.28, .13, 'ouro', .026, -.05, .6); a.dois(lambda e: a.espinho((e*.27, .08, 0), (e*.7, 1, 0), .12, .022, 'ouro')); a.dois(lambda e: a.espinho((e*.06, .30, 0), (e, .5, 0), .10, .024, 'ouro')); a.pomo(-.345, .044, 'ouro', 'ambar'); a.veio([(0, .28), (0, .9), (0, 1.5)], .021, 'llar', .008)
def l_osso(a):   # serra de ossos
    a.p(tubo('es', [(0, .12, 0, .055), (.02, .60, 0, .060), (-.02, 1.2, 0, .055), (.01, 1.8, 0, .042), (0, 2.40, 0, .002)], 'osso', 8, 16, ach=.62, ref=(1, 0, 0), aneis=.05))
    for i in range(10): a.dois(lambda e: a.espinho((e*.035, .34+.18*i, 0), (e, .75, 0), .17-.008*i, .036-.0015*i, 'osso'))
    a.caveira((0, .06, -.01), .20, 'osso', olho='lverm', canino=.03); a.cabo(-.32, .08, .028, 'courop', 'osso'); a.dois(lambda e: a.p(tubo('ch', [(e*.05, .16, 0, .032), (e*.18, .14, 0, .028), (e*.27, .20, 0, .018), (e*.30, .30, 0, .002)], 'osso', 7, 9))); a.pomo(-.345, .042, 'osso')
def l_lua(a):   # crescente
    lon(a, [(.14, .058, 0), (.60, .056, 0), (1.3, .060, 0), (2.0, .050, 0), (2.40, .002, 0)], 'abismo', 'fio', cb='courop', g='prata'); a.p(prisma('lu', arco(0, .20, .22, 200, 340, 11)+arco(0, .27, .20, 330, 210, 11), .040, 'prata', None, .008)); a.p(prisma('lt', [(0, 1.86), (.085, 1.98), (.10, 2.12), (.03, 2.02), (-.03, 2.02), (-.10, 2.12), (-.085, 1.98)], .034, 'prata', None, .008)); a.gema((0, .14, .040), .034, 'lroxo', aro='prata'); a.pomo(-.345, .042, 'prata', 'lroxo')
@classe('c1')
def _(): return [('w1a%d' % i, 'arma', f) for i, f in enumerate((l_longa, l_mont, l_krieg, l_rei, l_onda, l_osso, l_lua))]
# ---------------------------------------------------------------- Berserk: machados de uma mão (y -.29..0.70, mão em -.10, lâmina em x até .33)
def cab_ax(a, m='mad', cb='couro', tr='ferro', y1=.60, r=.024): a.haste(-.27, y1, r, m, [(-.27, tr, 1.45), (y1, tr, 1.3)]); a.cabo(-.20, .02, r*1.12, cb); a.anel(-.21, r*1.4, tr); a.anel(.03, r*1.4, tr)
def meia(a, e, y=.44, l=.26, alt=.21, m='aco', mf='fio', esp=.050, barba=0, bico=0, x0=.018):   # meia lâmina de machado para o lado e; barba = quanto desce
    A_ = [(e*x0, y-.060), (e*(x0+.004), y), (e*x0, y+.060)]; Bb = [(e*l*.78, y-alt-barba), (e*l*.95, y-alt*.55), (e*l, y), (e*l*.95, y+alt*.60), (e*l*.80, y+alt+bico)]; return a.folha(A_, Bb, esp, m, mf, 11)
def x_urso(a): cab_ax(a); a.bloco((0, .44, 0), (.075, .17, .075), 'ferro', .012); meia(a, 1, .44, .31, .20); meia(a, -1, .44, .31, .20); a.espinho((0, .60, 0), (0, 1, 0), .11, .024, 'ferro'); a.gema((0, .44, .038), .024, 'ambar', aro='ouro'); a.runas([(.15, .44), (-.15, .44)], .020, 'llar', .026, 2)
def x_barb(a): cab_ax(a, 'madn', 'courov'); a.bloco((-.01, .46, 0), (.085, .15, .080), 'ferro', .014); meia(a, 1, .46, .32, .15, barba=.17); a.espinho((-.04, .46, 0), (-1, -.05, 0), .17, .036, 'ferro', curva=-.02); a.pelos(.34, .026, 'pele', 18, .09, 2, .03); a.veio([(.10, .42), (.18, .36), (.22, .28)], .018, 'ouro', .006)
def x_dup(a): cab_ax(a, 'mad', 'courov', 'bronze'); a.bloco((0, .43, 0), (.080, .20, .080), 'bronze', .014); [meia(a, e, .43, .33, .24, 'bronze', 'fio', bico=.02) for e in (1, -1)]; a.caveira((0, .37, .030), .13, 'osso', olho='lverm'); a.espinho((0, .58, 0), (0, 1, 0), .13, .026, 'bronze')
def x_lua(a):
    cab_ax(a, 'madn', 'couroa', 'prata'); a.bloco((0, .44, 0), (.07, .14, .07), 'prata', .012); a.folha([(.02, .40), (.10, .30), (.17, .33), (.185, .44), (.17, .55), (.10, .58), (.02, .48)], [(.10, .17), (.22, .20), (.31, .30), (.335, .44), (.31, .58), (.22, .68), (.10, .71)], .040, 'prata', 'fio', 18); a.p(tubo('li', [(.02, .44, 0, .030), (.19, .44, 0, .022)], 'prata', 7)); a.espinho((-.03, .44, 0), (-1, .3, 0), .13, .028, 'prata', curva=.03); a.gema((0, .44, .036), .026, 'safira', aro='ouro')
def x_osso(a):
    a.haste(-.27, .60, .028, 'osso', [], torto=.006, seed=3); a.cabo(-.20, .02, .031, 'courop'); a.p(esfera('n', (0, -.28, 0), .042, 'osso', (1.2, .8, 1))); a.caveira((0, .36, .0), .19, 'osso', olho='lverm', canino=.03); rd = random.Random(1)
    for e in (1, -1): a.folha([(e*.05, .37), (e*.06, .45), (e*.05, .53)], [(e*.22, .20), (e*.29, .30), (e*.28, .40), (e*.33, .48), (e*.27, .56), (e*.24, .68)], .046, 'osso', 'osso', 12)
    a.dois(lambda e: a.p(tubo('ch', [(e*.05, .54, 0, .024), (e*.10, .62, 0, .018), (e*.09, .72, 0, .002)], 'osso', 6, 7))); a.penas((.03, .30, .02), ('penav', 'pele'), 3, .13, 3)
def x_magma(a): cab_ax(a, 'madn', 'courop', 'negro'); a.bloco((0, .44, 0), (.10, .20, .10), 'magma', .022); meia(a, 1, .44, .33, .22, 'magma', 'llar', .066); a.bloco((-.13, .44, 0), (.17, .13, .12), 'magma', .026); a.dois(lambda e: a.espinho((e*.02, .55, 0), (e*.4, 1, 0), .13, .028, 'negro'))
def x_nort(a):   # do norte: longo, runas azuis
    cab_ax(a, 'madc', 'couroa', 'ouro'); a.bloco((-.012, .47, 0), (.10, .13, .085), 'ouro', .016); meia(a, 1, .47, .33, .17, 'aco', 'fio', .054, barba=.08, bico=.03); a.runas([(.13, .47), (.21, .41), (.21, .54)], .020, 'lazul', .024, 9); a.bloco((-.09, .47, 0), (.08, .10, .070), 'ouro', .018); a.gema((-.012, .47, .046), .024, 'lazul', aro='prata'); a.fita((.02, .32, .03), 'panoa', .20, .035, 1, 2)
def x_serra(a):   # presas de fera
    cab_ax(a, 'madn', 'couro', 'bronze'); a.pelos(.36, .030, 'pele', 30, .11, 4, .04); a.bloco((0, .46, 0), (.075, .16, .075), 'negro', .014)
    for e in (1, -1):
        a.folha([(e*.02, .40), (e*.02, .52)], [(e*.20, .26), (e*.23, .46), (e*.20, .66)], .044, 'negro', 'negro', 9)
        for i in range(5): t = -1+.5*i; a.espinho((e*(.215-.02*t*t), .46+.17*t, 0), (e, t*.55, 0), .115, .030, 'osso', 6)
    a.espinho((0, .58, 0), (0, 1, 0), .13, .030, 'osso')
@classe('c2')
def _(): return [('w2a%d' % i, 'arma', f) for i, f in enumerate((x_urso, x_barb, x_dup, x_lua, x_osso, x_magma, x_nort, x_serra))]
# ---------------------------------------------------------------- Arqueiro: arcos (y = altura, x = para a frente, corda em x = -.12)
def arc(a, F, m='mad', r=(.026, .030, .012), corda=True, cb='couro', tr='ouro', ach=.7, n=21, px=-.12, luz=None):
    """F = pontos (x,y) da metade de cima, do punho à ponta; espelha para baixo"""
    P = suave([(x, -y) for x, y in F[:0:-1]]+list(F), n); L = []
    for x, y in P: t = abs(y)/F[-1][1]; q = r[0]+(r[1]-r[0])*min(1, t*3) if t < .33 else r[1]+(r[2]-r[1])*(t-.33)/.67; L.append((x, y, 0, q))
    a.p(tubo('ar', L, m, 8, ach=ach, ref=(1, 0, 0))); a.p(tubo('pu', [(F[0][0], -.075+.15*i/8, 0, r[0]*(1.22+.06*(i % 2))) for i in range(9)], cb, 9)); [a.p(torno('an', [(r[0]*1.2, y-.010), (r[0]*1.5, y-.006), (r[0]*1.5, y+.006), (r[0]*1.2, y+.010)], tr, 12, (F[0][0], 0, 0))) for y in (-.085, .085)]
    tx, ty = F[-1]
    if corda: a.p(tubo('co', [(tx, -ty+.012, 0, .0035), (min(px, tx+.02), 0, 0, .0045), (tx, ty-.012, 0, .0035)] if px < tx else [(tx, -ty+.012, 0, .0035), (tx, 0, 0, .0045), (tx, ty-.012, 0, .0035)], luz or 'corda', 4))
def b_mata(a): F = [(0, 0), (.075, .16), (.10, .34), (.0, .52), (-.12, .60), (-.10, .67)]; arc(a, F, 'mad'); [a.p(torno('an', [(.030, -.014), (.038, 0), (.030, .014)], 'ouro', 10, (.098, e*.30, 0), eixo=(.1, 1, 0))) for e in (1, -1)]; [a.p(prisma('f', [(0, 0), (.05, .05), (.045, .13), (0, .19), (-.03, .10)], .014, 'panov', TM((.105, e*.36, 0), z=-30 if e > 0 else 210), .004)) for e in (1, -1)]; a.gema((.030, 0, .0), .018, 'esmer', aro=None, dois=False)
def b_longo(a): arc(a, [(.02, 0), (.055, .22), (.035, .46), (-.06, .66), (-.13, .72)], 'madc', (.024, .027, .010), cb='courov', tr='prata'); a.dois(lambda e: a.p(tubo('p', [(-.10, e*.70, 0, .016), (-.15, e*.74, 0, .012), (-.17, e*.72, 0, .002)], 'osso', 6))); a.penas((.03, -.10, .02), ('penab', 'penav'), 3, .14, 2)
def b_chifre(a): arc(a, [(-.02, 0), (.10, .12), (.15, .30), (.04, .48), (-.13, .54), (-.17, .64)], 'osso', (.026, .036, .010), cb='courov', tr='bronze', ach=.85); [a.p(torno('an', [(.036, -.014), (.043, 0), (.036, .014)], 'bronze', 10, (x, e*y, 0), eixo=(.1, 1, 0))) for e in (1, -1) for x, y in ((.128, .19), (.125, .37))]; a.fita((.0, -.10, .02), 'pano', .22, .035, -1, 4)
def b_asa(a):   # asas de ouro
    arc(a, [(0, 0), (.05, .18), (.06, .36), (-.03, .54), (-.12, .62)], 'ouro', (.025, .026, .010), cb='panob', tr='ouro')
    for e in (1, -1):
        for i in range(6): y = .13+.075*i; c = .19-.016*i; a.p(prisma('pe', [(0, -.022), (c*.6, -.026), (c, .02), (c*.55, .030), (0, .022)], .012, 'penab' if i % 2 else 'ouro', TM((.045, e*y, 0), z=e*(30+7*i)), .003))
    a.gema((.035, 0, 0), .026, 'safira', dois=False)
def b_galho(a):   # galho vivo
    rd = random.Random(5); arc(a, [(0, 0), (.09, .14), (.06, .30), (.10, .44), (-.02, .58), (-.12, .66)], 'madn', (.030, .032, .012), cb='panov', tr='madn', ach=.9, luz='lverde')
    for e in (1, -1):
        for y, x, d in ((.18, .09, 1), (.32, .07, -.4), (.46, .09, 1), (.60, -.05, .8)): a.espinho((x, e*y, 0), (d, e*.8, rd.uniform(-.4, .4)), .12, .014, 'madn', 5); [a.p(prisma('fo', [(0, 0), (.024, .03), (.018, .07), (0, .095), (-.018, .07), (-.024, .03)], .006, 'panov', TM((x+d*.07+rd.uniform(-.02, .02), e*(y+.07), rd.uniform(-.03, .03)), y=rd.uniform(0, 180), z=rd.uniform(-60, 60) if e > 0 else 180+rd.uniform(-60, 60)), .002)) for _ in range(3)]
    a.gema((.035, 0, 0), .022, 'lverde', aro=None, dois=False)
def b_trov(a):   # tempestade
    arc(a, [(0, 0), (.13, .10), (.05, .22), (.14, .34), (.0, .52), (-.12, .64)], 'aco', (.024, .028, .008), cb='couroa', tr='prata', ach=.6, n=27, luz='lazul'); [a.espinho((x, e*y, 0), (1, e*.5, 0), .12, .022, 'prata') for e in (1, -1) for x, y in ((.13, .10), (.14, .34))]; [a.p(tubo('ra', [(.10, e*.14, z, .007), (.07, e*.22, z, .007), (.12, e*.32, z, .007), (.05, e*.44, z, .006)], 'lazul', 4)) for e in (1, -1) for z in (.022, -.022)]; a.gema((.038, 0, 0), .026, 'lazul', aro='prata', dois=False)
@classe('c3')
def _(): return [('w3a%d' % i, 'arco', f) for i, f in enumerate((b_mata, b_longo, b_chifre, b_asa, b_galho, b_trov))]
# ---------------------------------------------------------------- Selvagem: lanças (y -.57..2.26, mão em .30)
def cab_la(a, m='mad', cb='couro', tr='bronze', y1=1.72, r=.026, torto=0): a.haste(-.55, y1, r, m, [(-.50, tr, 1.4), (y1-.02, tr, 1.4)], torto=torto); a.cabo(.10, .50, r*1.12, cb); a.anel(.09, r*1.4, tr); a.anel(.51, r*1.4, tr); a.espinho((0, -.53, 0), (0, -1, 0), .06, r*1.0, tr)
def t_caca(a): cab_la(a); a.espada([(1.72, .030, 0), (1.80, .080, 0), (1.90, .092, 0), (2.05, .064, 0), (2.26, .001, 0)], .026); a.dois(lambda e: a.espinho((e*.02, 1.68, 0), (e, .5, 0), .13, .024, 'bronze')); a.penas((.02, 1.60, .02), ('penaa', 'penab'), 5, .20, 3); a.p(tubo('co', [(S(i*1.1)*.030, 1.52+.012*i, C(i*1.1)*.030, .009) for i in range(12)], 'courov', 5))
def t_alab(a): cab_la(a, 'madn', 'courov', 'ferro'); a.espinho((0, 1.74, 0), (0, 1, 0), .52, .034, 'aco'); a.bloco((0, 1.66, 0), (.09, .22, .09), 'ferro', .014); a.folha([(.03, 1.56), (.035, 1.66), (.03, 1.76)], [(.24, 1.40), (.31, 1.54), (.33, 1.68), (.30, 1.82), (.22, 1.96)], .046, 'aco', 'fio', 13); a.espinho((-.04, 1.68, 0), (-1, -.25, 0), .24, .036, 'aco', curva=.03); a.fita((-.02, 1.52, .03), 'pano', .26, .05, -1, 1)
def t_trid(a):
    cab_la(a, 'penaa', 'couroa', 'ouro'); a.p(tubo('ba', [(-.17, 1.86, 0, .024), (-.12, 1.76, 0, .030), (0, 1.73, 0, .036), (.12, 1.76, 0, .030), (.17, 1.86, 0, .024)], 'ouro', 8, 13)); a.espada([(1.76, .026, 0), (2.02, .030, 0), (2.07, .055, 0), (2.26, .001, 0)], .022, 'ouro'); a.dois(lambda e: a.espada([(1.84, .022, e*.17), (1.98, .024, e*.175), (2.02, .046, e*.17), (2.16, .001, e*.165)], .018, 'ouro')); a.gema((0, 1.74, .036), .030, 'lazul', aro='ouro')
def t_asa(a): cab_la(a, 'madc', 'panob', 'ouro'); a.espada([(1.74, .034, 0), (1.84, .060, 0), (1.98, .058, 0), (2.10, .050, 0), (2.26, .001, 0)], .024, 'prata'); a.asa((.02, 1.68, 0), 'ouro', .27, 4, 1, 12, 48, .032, .016); a.asa((-.02, 1.68, 0), 'ouro', .27, 4, -1, 12, 48, .032, .016); a.gema((0, 1.72, .034), .028, 'safira'); a.fita((.02, 1.58, .02), 'panob', .30, .05, 1, 6)
def t_glai(a): cab_la(a, 'madn', 'panov', 'bronze', 1.60); a.folha([(-.035, 1.58), (-.055, 1.80), (-.045, 2.0), (.03, 2.18), (.10, 2.27)], [(.035, 1.58), (.10, 1.76), (.145, 1.96), (.15, 2.14), (.105, 2.27)], .044, 'aco', 'fio', 15); a.espinho((-.05, 1.80, 0), (-1, .5, 0), .12, .024, 'aco'); a.runas([(.035, 1.80), (.05, 1.95)], .020, 'lverde', .026, 4); a.pelos(1.56, .030, 'pele', 26, .13, 2, .03)
def t_cris(a):
    cab_la(a, 'osso', 'courop', 'prata', 1.66, .027, .005); a.cristal((0, 1.70, 0), (0, 1, 0), .56, .055, 'gelo'); [a.cristal((S(2*PI*i/5)*.03, 1.70, C(2*PI*i/5)*.03), (S(2*PI*i/5)*.7, 1, C(2*PI*i/5)*.7), .20+.03*(i % 2), .030, 'gelo') for i in range(5)]; a.p(tubo('ga', [(S(i*.9)*.045, 1.50+.018*i, C(i*.9)*.045, .013) for i in range(14)], 'prata', 6)); a.penas((.02, 1.46, .02), 'penab', 3, .17, 5)
def t_dent(a):   # presa de fera
    cab_la(a, 'mad', 'courov', 'osso', 1.62, .027, .006); a.caveira((0, 1.60, -.01), .20, 'osso', olho='llar', canino=.04, mand=True); a.p(tubo('pr', [(0, 1.76, 0, .045), (.03, 1.94, 0, .036), (.03, 2.10, 0, .022), (0, 2.26, 0, .001)], 'osso', 8, 11)); a.dois(lambda e: a.p(tubo('ch', [(e*.05, 1.74, 0, .030), (e*.15, 1.77, 0, .026), (e*.20, 1.88, 0, .016), (e*.17, 2.0, 0, .001)], 'osso', 7, 9))); a.penas((.03, 1.58, .02), ('penav', 'pele'), 5, .22, 1); a.pelos(1.58, .030, 'pele', 20, .11, 3, .02)
@classe('c4')
def _(): return [('w4a%d' % i, {6: 'frente'}.get(i, 'arma'), f) for i, f in enumerate((t_caca, t_alab, t_trid, t_asa, t_glai, t_cris, t_dent))]
# ---------------------------------------------------------------- Assassino: adagas (y -.17..0.66, mão em -.07)
def cab_ad(a, cb='courop', tr='prata', y1=.01): a.cabo(-.14, y1, .020, cb, tr, .022)
def d_somb(a): cab_ad(a); a.espada([(.02, .032, 0), (.10, .046, 0), (.30, .038, 0), (.50, .028, 0), (.66, .001, 0)], .015); a.guarda(.10, .015, 'prata', .015, .045, .5); a.pomo(-.16, .024, 'prata', 'lroxo'); a.veio([(0, .08), (0, .40)], .012, 'lroxo', .004)
def d_folha(a): cab_ad(a, 'panov', 'bronze'); a.espada([(.02, .020, 0), (.10, .034, 0), (.26, .062, 0), (.42, .048, 0), (.66, .001, 0)], .016, 'aco'); a.guarda(.075, .012, 'bronze', .016, -.02, .8); a.pomo(-.16, .026, 'bronze', 'esmer'); a.veio([(0, .06), (0, .50)], .013, 'bronze', .004); [a.veio([(0, y), (e*.036, y+.05)], .010, 'bronze', .003) for y in (.16, .24, .32) for e in (1, -1)]
def d_sai(a): cab_ad(a, 'courov', 'negro'); a.p(tubo('sa', [(0, .0, 0, .020), (0, .30, 0, .015), (0, .66, 0, .001)], 'aco', 8)); a.p(tubo('br', [(-.115, .25, 0, .003), (-.105, .12, 0, .013), (-.055, .03, 0, .016), (0, .010, 0, .019), (.055, .03, 0, .016), (.105, .12, 0, .013), (.115, .25, 0, .003)], 'aco', 7, 17)); a.pomo(-.16, .026, 'negro'); a.fita((0, -.16, 0), 'pano', .16, .028, 1, 3)
def d_punh(a): cab_ad(a, 'couro', 'ouro'); a.folha([(-.030, .02), (-.034, .22), (-.030, .42), (.02, .66)], [(.034, .02), (.036, .22), (.042, .42), (.022, .66)], .028, 'aco', 'fio', 12); a.guarda(.085, .012, 'ouro', .017, .0, 1.2); a.pomo(-.16, .028, 'ouro', 'rubi'); [a.espinho((-.030, .10+.075*i, 0), (-1, .5, 0), .032, .012, 'aco', 5) for i in range(4)]
def d_serp(a):   # serpente
    cab_ad(a, 'esmer', 'ouro'); a.espada([(.02+.064*i, .040-.0022*i, .017*S(i*1.5)) for i in range(10)]+[(.66, .001, 0)], .015, 'jade', 'fio'); a.guarda(.085, .015, 'ouro', .016, .03, .8); a.p(tubo('se', [(S(i*.75)*.026, -.13+.012*i, C(i*.75)*.026, .008) for i in range(13)], 'ouro', 6)); a.p(esfera('ca', (0, .035, .022), .020, 'ouro', (1, 1.4, .8))); a.dois(lambda e: a.p(esfera('ol', (e*.010, .043, .036), .005, 'lverde', sub=1))); a.pomo(-.16, .024, 'ouro', 'lverde')
def d_garra(a):   # garra curva com argola
    cab_ad(a, 'courop', 'ferro'); a.folha([(-.028, .01), (-.045, .16), (-.030, .34), (.045, .50), (.17, .62)], [(.034, .01), (.030, .16), (.055, .30), (.11, .44), (.172, .622)], .028, 'negro', 'fio', 14); a.p(tubo('ar', [(C(t)*.034, -.185+S(t)*.034, 0, .010) for t in (2*PI*i/14 for i in range(15))], 'ferro', 6, tampa=False)); a.espinho((-.035, .12, 0), (-1, .4, 0), .05, .014, 'negro'); a.veio([(-.01, .06), (-.01, .24), (.05, .42)], .014, 'lverm', .0045)
def d_vene(a):   # veneno
    cab_ad(a, 'courop', 'osso'); a.espada([(.02, .030, 0), (.12, .052, 0), (.20, .034, 0), (.34, .044, 0), (.50, .030, 0), (.66, .001, 0)], .016, 'toxico', 'lverde', .4); a.caveira((0, -.01, .0), .085, 'osso', olho='lverde'); a.dois(lambda e: a.espinho((e*.03, .02, 0), (e, .55, 0), .095, .016, 'osso', curva=.01*e)); a.pomo(-.16, .024, 'osso')
@classe('c5')
def _(): return [('w5a%d' % i, 'arma', f) for i, f in enumerate((d_somb, d_folha, d_sai, d_punh, d_serp, d_garra, d_vene))]
# ---------------------------------------------------------------- Cajados (y 0..2.30, mão em .85; a chama do Mago e do Xamã fica em y = 2.0)
def cab_cj(a, m='mad', cb='couro', tr='ouro', y1=1.72, r=.030, torto=0, seed=1): a.haste(.03, y1, r, m, [(.05, tr, 1.35), (y1-.02, tr, 1.35)], torto=torto, seed=seed, seg=18); a.cabo(.66, 1.05, r*(1.3 if torto else 1.12), cb); a.anel(.65, r*1.4, tr); a.anel(1.06, r*1.4, tr); a.p(esfera('pe', (0, .03, 0), r*1.2, tr))
def garras(a, m, n=4, r=.17, y0=1.72, y1=2.24, e=.022, fecha=.5): [a.p(tubo('ga', [(S(t)*.02, y0-.02, C(t)*.02, e), (S(t)*r*.75, y0+(y1-y0)*.22, C(t)*r*.75, e*1.1), (S(t)*r, y0+(y1-y0)*.55, C(t)*r, e*.9), (S(t)*r*fecha, y1, C(t)*r*fecha, .002)], m, 7, 12)) for t in (2*PI*i/n+.4 for i in range(n))]
def m_arq(a): cab_cj(a, 'madn', 'panoa', 'ouro'); garras(a, 'ouro', 4, .17); a.p(torno('ba', [(.03, 1.66), (.075, 1.71), (.085, 1.76), (.05, 1.79), (.001, 1.78)], 'ouro', 14)); a.runas([(0, .20+.09*i) for i in range(4)], .031, 'lroxo', .018, 2); a.gema((0, 1.73, .070), .022, 'safira', dois=True)
def m_sol(a): cab_cj(a, 'madc', 'pano', 'ouro'); a.p(tubo('ar', [(S(2*PI*i/24)*.20, 2.0+C(2*PI*i/24)*.20, 0, .022) for i in range(25)], 'ouro', 7, tampa=False)); [a.espinho((S(t)*.20, 2.0+C(t)*.20, 0), (S(t), C(t), 0), .12 if i % 2 else .07, .024, 'ouro', 5) for i, t in enumerate(2*PI*i/12 for i in range(12))]; a.p(tubo('p', [(0, 1.70, 0, .032), (0, 1.81, 0, .026)], 'ouro', 8))
def m_lua(a): cab_cj(a, 'penab', 'panoa', 'prata'); a.folha(arco(.050, 2.045, .19, 222, 478, 17), arco(0, 2.0, .26, 215, 485, 17), .060, 'prata', 'fio', 21); a.p(tubo('p', [(0, 1.70, 0, .032), (0, 1.77, 0, .040)], 'prata', 8)); [a.p(tubo('ct', [(x, 1.80-.02*i, 0, .004), (x, 1.70-.03*i, 0, .004)], 'prata', 4)) or a.p(esfera('b', (x, 1.68-.03*i, 0), .016, 'lazul')) for i, x in enumerate((-.12, .12))]
def m_cris(a): cab_cj(a, 'aco', 'couroa', 'prata', 1.66); rd = random.Random(6); [a.cristal((S(t)*.05, 1.70, C(t)*.05), (S(t)*.85, 1, C(t)*.85), .34+.12*(i % 2), .042, 'gelo') for i, t in enumerate(2*PI*i/6 for i in range(6))]; a.p(torno('ba', [(.03, 1.60), (.08, 1.66), (.09, 1.71), (.04, 1.75), (.001, 1.75)], 'prata', 12)); a.runas([(0, .20+.09*i) for i in range(4)], .031, 'lazul', .018, 8)
def m_drag(a):   # dragão enroscado
    cab_cj(a, 'madn', 'courov', 'bronze'); a.p(tubo('dr', [(S(i*.55)*(.050+.0015*i), 1.12+.030*i, C(i*.55)*(.050+.0015*i), .012+.0011*min(i, 14)) for i in range(20)], 'magma', 8, aneis=.05)); a.p(tubo('pe', [(.05, 1.70, .03, .034), (.13, 1.80, 0, .040), (.17, 1.94, 0, .036), (.12, 2.10, 0, .044), (.02, 2.17, 0, .046), (-.09, 2.13, 0, .022)], 'magma', 9, 14, aneis=.04)); [a.p(tubo('ch', [(.06, 2.18, z, .018), (.14, 2.26, z*1.8, .012), (.20, 2.30, z*2.2, .001)], 'ouro', 6)) for z in (.025, -.025)]; [a.p(esfera('ol', (-.01, 2.185, z), .011, 'llar', sub=1)) for z in (.036, -.036)]
    [a.espinho((.17+.03*S(i), 1.82+.09*i, 0), (1, .3, 0), .06, .016, 'ouro', 5) for i in range(4)]; a.p(tubo('ma', [(.0, 2.12, 0, .026), (-.06, 2.075, 0, .012)], 'magma', 6))
def m_livre(a):   # galáxia: anéis
    cab_cj(a, 'abismo', 'courop', 'ouro'); [a.p(poe(tubo('an', [(S(2*PI*i/22)*r, C(2*PI*i/22)*r, 0, .012) for i in range(23)], 'ouro', 6, tampa=False), TM((0, 2.0, 0), y=yy, x=xx))) for r, yy, xx in ((.23, 0, 0), (.21, 90, 20), (.19, 40, 70))]; a.p(tubo('p', [(0, 1.70, 0, .034), (0, 1.78, 0, .026)], 'ouro', 8)); [a.p(esfera('pl', p, r, m)) for p, r, m in (((.23, 2.0, 0), .030, 'lazul'), ((-.13, 2.17, .02), .024, 'llar'), ((.0, 1.93, .20), .020, 'lverde'))]
@classe('c6')
def _(): return [('w6a%d' % i, {1: 'frente', 4: 'costas', 5: 'frente'}.get(i, 'arma'), f) for i, f in enumerate((m_arq, m_sol, m_lua, m_cris, m_drag, m_livre))]
# ---------------------------------------------------------------- Paladino: martelos (y 0..0.95, mão em .14)
def cab_ma(a, m='mad', cb='couro', tr='ouro', y1=.62, r=.028): a.haste(.0, y1, r, m, [(y1-.06, tr, 1.5)]); a.cabo(.03, .30, r*1.12, cb); a.anel(.025, r*1.5, tr); a.anel(.31, r*1.45, tr); a.pomo(-.015, r*1.35, tr)
def h_jura(a):   # juramento
    cab_ma(a, 'madc', 'couroa'); a.bloco((0, .72, 0), (.34, .20, .22), 'aco', .030); a.dois(lambda e: (a.bloco((e*.215, .72, 0), (.13, .27, .28), 'prata', .034), a.bloco((e*.15, .72, 0), (.022, .24, .255), 'ouro', .006), a.bloco((e*.285, .72, 0), (.020, .20, .21), 'ouro', .006))); a.gema((0, .72, .112), .050, 'lsol', (1, 1, .6)); a.p(tubo('to', [(0, .82, 0, .040), (0, .88, 0, .030), (0, .95, 0, .002)], 'ouro', 8)); a.runas([(e*.215, .72+.06*k) for e in (1, -1) for k in (-1, 1)], .142, 'llar', .024, 3)
def h_clava(a):   # maça de pregos
    cab_ma(a, 'madn', 'courov', 'ferro', .56); a.p(tubo('ca', [(0, .46, 0, .040), (0, .60, 0, .085), (0, .74, 0, .120), (0, .86, 0, .105), (0, .92, 0, .050)], 'mad', 10, 11)); [a.anel(y, r, 'ferro', .034) for y, r in ((.56, .080), (.80, .124))]
    [a.espinho((S(t)*.10, y, C(t)*.10), (S(t), .25, C(t)), .10, .024, 'ferro', 5) for k, y in enumerate((.66, .74, .87)) for t in (2*PI*i/7+k*.4 for i in range(7))]
def h_duplo(a):   # martelo duplo
    cab_ma(a, 'mad', 'couro', 'bronze', .70); a.p(poe(torno('ca', [(.001, -.31), (.115, -.31), (.135, -.29), (.135, -.20), (.095, -.17), (.075, -.05), (.075, .05), (.095, .17), (.135, .20), (.135, .29), (.115, .31), (.001, .31)], 'bronze', 14), TM((0, .73, 0), z=90))); [a.p(poe(torno('an', [(.130, -.014), (.145, 0), (.130, .014)], 'ouro', 14), TM((x, .73, 0), z=90))) for x in (-.245, .245, -.17, .17)]; a.gema((0, .73, .074), .030, 'rubi'); a.espinho((0, .80, 0), (0, 1, 0), .14, .036, 'ouro')
def h_sol(a):   # sol nascente
    cab_ma(a, 'penab', 'panob', 'ouro'); a.p(torno('di', [(.001, -.10), (.13, -.10), (.165, -.07), (.17, 0), (.165, .07), (.13, .10), (.001, .10)], 'ouro', 20, (0, .74, 0), eixo=(0, 0, 1))); a.gema((0, .74, .095), .085, 'lsol', (1, 1, .45)); [a.p(prisma('ra', [(-.034, 0), (.034, 0), (.012, c), (0, c+.03), (-.012, c)], .060, 'ouro', TM((S(t)*.150, .74+C(t)*.150, 0), z=-math.degrees(t)), .008)) for t, c in ((2*PI*i/12, .11 if i % 3 == 0 else .06) for i in range(12)) if abs(t-PI) > .3]; a.dois(lambda e: a.bloco((e*.25, .74, 0), (.10, .20, .18), 'prata', .026))
def h_mang(a):   # maça de abas
    cab_ma(a, 'aco', 'couroa', 'prata', .58); a.p(tubo('n', [(0, .52, 0, .035), (0, .60, 0, .060), (0, .84, 0, .060), (0, .92, 0, .034), (0, .98, 0, .002)], 'prata', 10)); [a.p(prisma('ab', [(.03, .54), (.12, .62), (.185, .72), (.14, .82), (.03, .90)], .030, 'aco', TM((0, 0, 0), y=360*i/7), .008)) for i in range(7)]; a.anel(.60, .066, 'ouro'); a.anel(.85, .064, 'ouro'); a.pomo(-.015, .040, 'ouro', 'safira')
def h_pedra(a):   # pedra das runas
    cab_ma(a, 'madn', 'couro', 'ferro'); a.p(carne('pe', [((-.21, .74, 0), .135, (.21, .74, 0), .135, (1, 1, .95)), ((-.20, .70, .04), .12, (.20, .79, -.03), .12)], 'pedra', .035, 1, 900, .012)); [a.p(poe(tubo('co', [(S(t)*.150, C(t)*.150, 0, .020) for t in (2*PI*i/14 for i in range(15))], 'ferro', 6, tampa=False), TM((x, .74, 0), y=90))) for x in (-.10, .10)]; a.runas([(-.22, .74), (0, .74), (.22, .74)], .145, 'lazul', .046, 6, .008); a.p(tubo('c', [(S(i*1.0)*.036, .48+.014*i, C(i*1.0)*.036, .011) for i in range(10)], 'couro', 5))
def h_leao(a):   # rosto de leão
    cab_ma(a, 'madc', 'courov', 'ouro'); a.bloco((-.13, .73, 0), (.30, .20, .20), 'bronze', .034); a.bloco((-.28, .73, 0), (.060, .25, .25), 'ouro', .022)
    a.p(carne('le', [((.10, .74, 0), .12, (.17, .73, 0), .10), ((.20, .69, 0), .070, (.26, .68, 0), .055), ((.17, .80, .065), .035, None, None), ((.17, .80, -.065), .035, None, None)], 'ouro', .018, 3, 900)); [a.p(tubo('ju', [(.10-.012*k, .74+C(t)*.10, S(t)*.10, .034), (.06-.02*k, .74+C(t)*.165, S(t)*.165, .022), (.02, .74+C(t)*.205, S(t)*.205, .002)], 'bronze', 6)) for k, t in ((i % 2, 2*PI*i/14) for i in range(14))]; [a.p(esfera('ol', (.235, .755, z), .014, 'lsol', sub=1)) for z in (.045, -.045)]; a.p(esfera('na', (.312, .690, 0), .018, 'negro', sub=1))
def h_trov(a):   # martelo quadrado de tempestade
    cab_ma(a, 'aco', 'couroa', 'prata', .66); a.bloco((0, .74, 0), (.56, .24, .24), 'negro', .045); a.dois(lambda e: a.bloco((e*.26, .74, 0), (.045, .27, .27), 'aco', .020)); [a.p(tubo('ra', [(-.20, .80, z, .010), (-.07, .71, z, .011), (-.02, .78, z, .011), (.09, .68, z, .011), (.20, .76, z, .008)], 'lazul', 5)) for z in (.123, -.123)]; a.p(tubo('al', [(0, -.03, 0, .010), (.05, -.08, .0, .010), (0, -.13, 0, .010), (-.05, -.08, 0, .010), (0, -.03, 0, .010)], 'courov', 5, 12))
@classe('c7')
def _(): return [('w7a%d' % i, 'arma', f) for i, f in enumerate((h_jura, h_clava, h_duplo, h_sol, h_mang, h_pedra, h_leao, h_trov))]
# ---------------------------------------------------------------- Monge: punhos (x = polegar, y = dedos, z = costas da mão; punho em 0, nós dos dedos em y .10)
def faixa(a, m='panob', y0=-.02, y1=.12, n=6): [a.p(tubo('fx', [(C(t)*.050, y0+(y1-y0)*i/(n-1)+.006*S(t*2), S(t)*.038+.002, .010) for t in (2*PI*k/14 for k in range(15))], m, 5, tampa=False)) for i in range(n)]
def dorso(a, m, tr=None, e=1): a.p(carne('do', [((-.030, .02, .030), .026, (-.030, .095, .034), .026), ((.030, .02, .030), .026, (.030, .095, .034), .026), ((0, .05, .036), .030, None, None)], m, .010, 2, 260)); tr and a.p(tubo('tr', [(-.052, .10, .030, .009), (0, .106, .052, .010), (.052, .10, .030, .009)], tr, 6, 7))
def p_faixa(a): faixa(a, 'panob', .0, .115, 5); a.p(tubo('no', [(0, .02, .044, .014), (.02, -.03, .05, .010), (.012, -.09, .045, .003)], 'panob', 5, 7))
def p_bronze(a): dorso(a, 'bronze', 'ouro'); [a.p(esfera('no', (x, .108, .030), .019, 'ouro')) for x in (-.040, -.014, .014, .040)]; a.gema((0, .055, .064), .016, 'rubi', dois=False); [a.p(tubo('ci', [(C(t)*.052, y, S(t)*.042, .008) for t in (2*PI*k/14 for k in range(15))], 'courov', 5, tampa=False)) for y in (.0, .035)]
def p_garra(a): dorso(a, 'negro', 'ferro'); [a.p(tubo('ga', [(x, .09, .040, .012), (x*1.15, .17, .055, .011), (x*1.25, .25, .040, .007), (x*1.3, .31, .005, .001)], 'aco', 6, 10, ach=.6)) for x in (-.036, 0, .036)]; [a.p(tubo('ci', [(C(t)*.052, y, S(t)*.042, .008) for t in (2*PI*k/14 for k in range(15))], 'courop', 5, tampa=False)) for y in (.0, .035)]
def p_conta(a): faixa(a, 'pano', .02, .11, 4); [a.p(esfera('ct', (C(t)*.060, -.012+.012*S(t), S(t)*.050, )[:3], .015, 'ouro' if k % 5 == 0 else 'mad', sub=1)) for k, t in enumerate(2*PI*k/15 for k in range(15))]; a.gema((0, .065, .044), .020, 'llar', dois=False)
def p_drag(a): dorso(a, 'jade', 'ouro'); [a.p(prisma('es', [(-.020, .02), (.020, .02), (.018, -.010), (0, -.032), (-.018, -.010)], .010, 'jade', TM((x, y, .058), x=-14, z=180), .003)) for y in (.03, .06, .09) for x in (-.030, 0, .030)]; [a.espinho((x, .105, .035), (x*2, 1, .2), .055, .014, 'ouro', 5) for x in (-.040, -.014, .014, .040)]; [a.p(esfera('ol', (x, .055, .068), .009, 'llar', sub=1)) for x in (-.018, .018)]
def p_trov(a): dorso(a, 'prata', 'ouro'); a.p(prisma('ra', [(-.012, -.03), (.022, .03), (.004, .03), (.016, .085), (-.024, .018), (-.004, .018)], .012, 'lazul', TM((0, .03, .064)), .002)); [a.p(esfera('no', (x, .108, .030), .018, 'lazul')) for x in (-.040, -.014, .014, .040)]; [a.p(tubo('ci', [(C(t)*.052, y, S(t)*.042, .009) for t in (2*PI*k/14 for k in range(15))], 'couroa', 5, tampa=False)) for y in (.0, .035)]
@classe('c8')
def _(): return [('w8a%d' % i, 'punho', f) for i, f in enumerate((p_faixa, p_bronze, p_garra, p_conta, p_drag, p_trov))]
# ---------------------------------------------------------------- Necromante
def n_ceif(a): cab_cj(a, 'madn', 'courop', 'osso', 1.80, .028, .008, 3); a.caveira((0, 1.80, -.01), .24, 'osso', olho='lverde', canino=.02, mand=True); a.dois(lambda e: a.p(tubo('ch', [(e*.07, 2.00, 0, .032), (e*.18, 2.04, 0, .028), (e*.23, 2.15, 0, .018), (e*.18, 2.29, 0, .002)], 'osso', 7, 11))); [a.p(tubo('co', [(e*.02, y, 0, .012), (e*.10, y+.03, .03, .012), (e*.12, y+.10, .03, .003)], 'osso', 5, 7)) for e in (1, -1) for y in (1.50, 1.62)]
def n_foice(a): cab_cj(a, 'madn', 'courop', 'ferro', 2.10, .028, .006, 4); a.folha([(-.03, 2.00), (.16, 2.12), (.36, 2.10), (.52, 1.98), (.62, 1.80)], [(-.03, 1.93), (.14, 2.00), (.32, 1.98), (.48, 1.89), (.622, 1.798)], .040, 'negro', 'fio', 17); a.bloco((0, 2.02, 0), (.09, .18, .09), 'ferro', .016); a.espinho((-.04, 2.03, 0), (-1, .3, 0), .13, .028, 'ferro'); a.caveira((0, 2.08, 0), .13, 'osso', olho='lverde'); a.runas([(.18, 2.06), (.30, 2.05), (.41, 1.99)], .018, 'lverde', .020, 3)
def n_cost(a): cab_cj(a, 'osso', 'courop', 'osso', 1.74, .028, .006, 5); [a.p(tubo('co', [(0, y, 0, .018), (e*.13*k, y+.05, .04, .018), (e*.17*k, y+.14, .03, .014), (e*.09*k, y+.22, .0, .002)], 'osso', 6, 10)) for e in (1, -1) for y, k in ((1.52, .8), (1.66, 1), (1.80, .95), (1.93, .75))]; a.p(tubo('es', [(0, 1.70, 0, .028), (0, 2.12, 0, .020)], 'osso', 7, 11, aneis=.16)); a.p(esfera('al', (0, 1.96, .03), .075, 'lverde', (1, 1.1, 1)))
def n_vela(a):   # candelabro de almas
    cab_cj(a, 'ferro', 'courop', 'ferro', 1.78, .026); [a.p(tubo('br', [(0, 1.74, 0, .020), (S(t)*.13, 1.76, C(t)*.13, .017), (S(t)*.18, 1.88, C(t)*.18, .015)], 'ferro', 6, 9)) for t in (2*PI*i/4+.4 for i in range(4))]
    for p, h in [((S(t)*.18, 1.88, C(t)*.18), .11+.03*(i % 2)) for i, t in enumerate(2*PI*i/4+.4 for i in range(4))]+[((0, 1.80, 0), .24)]: a.p(torno('pr', [(.040, -.012), (.046, 0), (.040, .012)], 'ferro', 9, p)); a.p(tubo('ve', [(p[0], p[1], p[2], .026), (p[0], p[1]+h, p[2], .022)], 'penab', 8)); a.p(tubo('fo', [(p[0], p[1]+h, p[2], .008), (p[0], p[1]+h+.035, p[2], .022), (p[0], p[1]+h+.095, p[2], .001)], 'lverde', 6, 7))
def n_corv(a):   # corvo
    cab_cj(a, 'madn', 'courov', 'prata', 1.85, .028, .010, 7); a.p(carne('cv', [((0, 1.90, -.02), .075, (0, 2.02, .03), .060), ((0, 2.12, .06), .052, None, None), ((0, 1.84, -.10), .035, (0, 1.78, -.20), .022, (1.6, 1, 1))], 'negro', .014, 3, 900)); a.p(tubo('bi', [(0, 2.12, .09, .024), (0, 2.11, .15, .014), (0, 2.08, .19, .001)], 'ferro', 6)); [a.p(esfera('ol', (e*.036, 2.135, .085), .011, 'lverm', sub=1)) for e in (1, -1)]; [a.p(prisma('as', [(0, .08), (.05, .05), (.10-.012*i, -.10-.03*i), (.05, -.05), (0, -.03)], .014, 'negro', TM((e*.065, 1.96-.02*i, -.02-.02*i), y=90-60*(e < 0)*0+(-20 if e > 0 else 20), x=-10*i), .003)) for e in (1, -1) for i in range(4)]
@classe('c9')
def _(): return [('w9a%d' % i, {0: 'frente', 2: 'frente', 4: 'frente'}.get(i, 'arma'), f) for i, f in enumerate((n_ceif, n_foice, n_cost, n_vela, n_corv))]
# ---------------------------------------------------------------- Corrompido: par de lâminas (y -.17..1.23, mão em -.03; x = fio)
def cab_co(a, cb='courop', tr='negro'): a.cabo(-.15, .13, .026, cb, tr, .026)
def c_abis(a): cab_co(a); a.folha([(-.045, .14), (-.040, .40), (.0, .66), (.09, .90), (.24, 1.12), (.40, 1.23)], [(.06, .12), (.085, .40), (.13, .62), (.21, .82), (.31, 1.0), (.402, 1.23)], .046, 'abismo', 'fio', 16); [a.espinho((-.040+.01*i*i*.6, .26+.17*i, 0), (-1, .8, 0), .12, .026, 'negro', 5, -.01) for i in range(4)]; a.guarda(.10, .14, 'negro', .026, .03, .5); a.gema((0, .15, .036), .024, 'lroxo', aro='negro'); a.espinho((.05, .13, 0), (1, -.6, 0), .13, .024, 'negro')
def c_gem(a): cab_co(a, 'courov', 'ferro'); [a.folha([(x-.02, .14), (x*2.2-.02, .50), (x*2.0, .86), (x*.6+.02, 1.23)], [(x+.03, .14), (x*2.2+.045, .50), (x*2.0+.055, .82), (x*.6+.022, 1.23)], .034, 'negro', 'lverm', 13) for x in (.045, -.045)]; a.guarda(.13, .14, 'ferro', .030, -.03, .5); a.gema((0, .15, .038), .028, 'lverm', aro='ferro')
def c_foic(a): cab_co(a, 'courop', 'bronze'); a.p(tubo('ha', [(0, .12, 0, .022), (-.02, .55, 0, .020), (0, .92, 0, .022)], 'negro', 8)); a.folha([(-.03, .98), (.12, 1.18), (.30, 1.17), (.44, 1.02), (.50, .84)], [(.0, .86), (.12, 1.02), (.26, 1.02), (.38, .93), (.502, .838)], .036, 'abismo', 'fio', 15); a.bloco((-.01, .92, 0), (.07, .14, .07), 'bronze', .012); a.espinho((-.03, .98, 0), (-.8, 1, 0), .17, .026, 'abismo'); a.anel(.45, .030, 'bronze')
def c_dent(a):   # mandíbula
    cab_co(a, 'courov', 'osso'); a.folha([(-.05, .14), (-.075, .50), (-.040, .85), (.09, 1.23)], [(.04, .14), (.045, .50), (.075, .85), (.092, 1.23)], .050, 'osso', 'osso', 13); [a.espinho((.040+.006*i, .22+.115*i, 0), (1, .55, 0), .12-.006*i, .026, 'osso', 6) for i in range(8)]; a.veio([(-.03, .24), (-.035, .60), (0, .95)], .024, 'lverm', .009); a.caveira((0, .06, .0), .15, 'osso', olho='lverm', canino=.03)
def c_tent(a):   # carne do abismo
    cab_co(a, 'courop', 'negro'); a.p(tubo('te', [(0, .12, 0, .050), (.05, .40, 0, .060), (-.03, .68, 0, .050), (.05, .95, 0, .034), (.16, 1.23, 0, .001)], 'abismo', 9, 18, ach=.6, ref=(1, 0, 0), aneis=.05)); [a.p(esfera('ol', (x, y, z*.032), r, 'lroxo', (1, 1, .6), 1)) for x, y, r in ((.045, .36, .024), (-.01, .62, .020), (.03, .88, .015)) for z in (1, -1)]; [a.p(tubo('tt', [(x-d*.055, y-.02, 0, .026), (x+d*.12, y+.06, 0, .016), (x+d*.15, y+.17, 0, .001)], 'abismo', 6, 8)) for x, y, d in ((.08, .34, 1), (-.02, .56, -1), (.05, .80, 1), (0, .22, -1))]
@classe('c10')
def _(): return [('w10a%d' % i, 'garra', f) for i, f in enumerate((c_abis, c_gem, c_foic, c_dent, c_tent))]
# ---------------------------------------------------------------- Xamã
def z_esp(a): cab_cj(a, 'mad', 'courov', 'osso', 1.76, .030, .010, 2); garras(a, 'mad', 3, .16, 1.72, 2.26, .024, .7); a.penas((.03, 1.62, .03), ('penaa', 'penab', 'penav'), 7, .26, 2); a.p(tubo('co', [(S(i*1.0)*.038, 1.48+.013*i, C(i*1.0)*.038, .010) for i in range(14)], 'courov', 5)); a.dois(lambda e: a.espinho((e*.03, 1.70, 0), (e, .3, 0), .10, .020, 'osso'))
def z_lobo(a):   # cabeça de lobo
    cab_cj(a, 'madn', 'couro', 'bronze', 1.66, .030, .008, 4); a.p(carne('lo', [((0, 1.80, -.02), .080, (0, 1.82, .03), .075), ((0, 1.785, .10), .042, (0, 1.77, .19), .028), ((0, 1.74, .08), .030, (0, 1.73, .15), .020)], 'pele', .015, 2, 900)); [a.p(tubo('or', [(e*.045, 1.86, -.02, .030), (e*.065, 1.95, -.025, .002)], 'pele', 6)) for e in (1, -1)]; [a.p(esfera('ol', (e*.040, 1.825, .088), .012, 'lazul', sub=1)) for e in (1, -1)]; a.p(esfera('na', (0, 1.785, .215), .016, 'negro', sub=1)); [a.espinho((e*.018, 1.765, .175), (0, -1, 0), .035, .008, 'osso', 4) for e in (1, -1)]; a.pelos(1.72, .060, 'pele', 34, .14, 5, .05); a.dois(lambda e: a.p(tubo('ga', [(e*.03, 1.86, -.06, .018), (e*.15, 1.98, -.05, .015), (e*.17, 2.14, -.02, .011), (e*.10, 2.27, 0, .001)], 'madn', 6, 10)))
def z_totem(a):   # totem de três caras
    cab_cj(a, 'madc', 'panoa', 'mad', 1.40, .034); M = ('mad', 'penav', 'penaa')
    for i in range(3): y = 1.46+.15*i; a.p(torno('to', [(.055, y-.070), (.078, y-.060), (.080, y+.055), (.055, y+.070)], M[i], 10)); [a.p(esfera('ol', (e*.032, y+.022, .076), .015, 'lverde' if i == 1 else 'llar', sub=1)) for e in (1, -1)]; a.p(prisma('na', [(-.014, -.02), (.014, -.02), (.006, .03), (-.006, .03)], .035, 'madc', TM((0, y, .085)), .004)); a.p(tubo('bo', [(-.035, y-.035, .072, .008), (0, y-.044, .082, .009), (.035, y-.035, .072, .008)], 'osso', 5))
    a.dois(lambda e: a.p(prisma('as', [(0, .03), (.10, .10), (.24, .10), (.18, .04), (.21, -.01), (.13, -.01), (.12, -.05), (0, -.04)], .026, 'penaa', TM((e*.07, 1.76, 0))@Matrix.Diagonal((e, 1, 1, 1)), .006))); garras(a, 'mad', 4, .10, 1.80, 2.12, .020, .9)
def z_raiz(a): cab_cj(a, 'madn', 'panov', 'madn', 1.70, .032, .016, 9); rd = random.Random(3); [a.p(tubo('ra', [(S(t)*.02, 1.60, C(t)*.02, .026), (S(t+.5)*.10, 1.74, C(t+.5)*.10, .023), (S(t+1.1)*.19, 1.94, C(t+1.1)*.19, .018), (S(t+1.9)*.13, 2.14, C(t+1.9)*.13, .012), (S(t+2.6)*.04, 2.28, C(t+2.6)*.04, .002)], 'madn', 7, 14)) for t in (2*PI*i/5 for i in range(5))]; [a.p(prisma('fo', [(0, 0), (.026, .035), (.020, .08), (0, .11), (-.020, .08), (-.026, .035)], .006, 'panov', TM((S(t+g)*r, y, C(t+g)*r), y=math.degrees(t), x=50, z=rd.uniform(-50, 50)), .002)) for t in (2*PI*i/5 for i in range(5)) for g, r, y in ((.8, .145, 1.84), (1.1, .188, 1.94), (1.55, .158, 2.05))]
def z_trov(a): cab_cj(a, 'osso', 'couroa', 'prata', 1.72, .028, .006, 8); a.dois(lambda e: a.p(tubo('ch', [(e*.02, 1.72, 0, .034), (e*.16, 1.76, 0, .036), (e*.25, 1.92, 0, .026), (e*.20, 2.10, 0, .018), (e*.26, 2.27, 0, .001)], 'osso', 8, 14, aneis=.05))); a.gema((0, 1.74, .036), .030, 'lazul', aro='prata'); a.penas((.03, 1.64, .03), ('penab', 'penaa'), 5, .22, 6); a.runas([(0, .20+.09*i) for i in range(4)], .030, 'lazul', .018, 4)
@classe('c11')
def _(): return [('w11a%d' % i, {1: 'frente', 2: 'frente', 4: 'frente'}.get(i, 'arma'), f) for i, f in enumerate((z_esp, z_lobo, z_totem, z_raiz, z_trov))]
# ---------------------------------------------------------------- Maquinista: ferramentas (y -.17..0.56, mão em 0)
def boca(a, y, m, r=.085, w=.050, gira=0, esp=.050):   # boca de chave aberta
    P = [(C(t)*r, S(t)*r) for t in (math.radians(120+300*i/14) for i in range(15))]+[(w*.55, r*.62), (w*.50, .0), (w*.2, -r*.22), (-w*.2, -r*.22), (-w*.50, .0), (-w*.55, r*.62)]; a.p(prisma('bo', P, esp, m, TM((0, y, 0), z=gira), .008))
def cab_wr(a, m='aco', cb='courov', tr='bronze', y1=.38, r=.022): a.p(tubo('ha', [(0, -.15, 0, r), (0, y1, 0, r*.95)], m, 8, 9, ach=1.3, ref=(1, 0, 0))); a.cabo(-.11, .10, r*1.35, cb, tr, .024)
def k_chave(a): cab_wr(a); boca(a, .46, 'aco', gira=-18); a.p(tubo('ol', [(C(t)*.036, -.185+S(t)*.036, 0, .013) for t in (2*PI*i/14 for i in range(15))], 'bronze', 6, tampa=False)); a.gema((0, .375, .026), .018, 'llar', aro='bronze'); a.anel(.33, .032, 'bronze')
def k_engr(a):   # engrenagem
    cab_wr(a, 'bronze', 'couro', 'ouro', .36); n = 12; a.p(prisma('en', [(C(t)*(q), S(t)*q) for t, q in ((2*PI*i/(n*4), .150 if i % 4 < 2 else .118) for i in range(n*4))], .055, 'ouro', TM((0, .46, 0)), .006)); a.p(torno('c', [(.001, -.042), (.075, -.042), (.082, 0), (.075, .042), (.001, .042)], 'bronze', 16, (0, .46, 0), eixo=(0, 0, 1))); a.gema((0, .46, .040), .034, 'lazul', aro='ouro'); a.pomo(-.165, .030, 'ouro')
def k_grif(a):   # grifo de cano
    cab_wr(a, 'ferro', 'courov', 'aco', .34, .024); a.chapa([(-.055, .30), (.030, .30), (.035, .42), (.115, .44), (.115, .485), (-.02, .50), (-.055, .44)], .060, 'pano', None, .010); a.chapa([(-.05, .46), (-.02, .56), (.03, .60), (.125, .585), (.12, .535), (.04, .53), (.015, .47)], .055, 'aco', None, .010); [a.espinho((.04+.022*i, .485, 0), (0, 1, 0), .018, .012, 'aco', 4) for i in range(4)]; a.p(torno('ro', [(.030, -.030), (.044, -.026), (.044, .026), (.030, .030)], 'bronze', 12, (-.02, .37, 0))); a.pomo(-.165, .028, 'aco')
def k_mart(a):   # martelo de vapor
    cab_wr(a, 'mad', 'couro', 'bronze', .45, .024); a.p(poe(torno('ca', [(.001, -.17), (.070, -.17), (.080, -.15), (.080, -.09), (.056, -.07), (.056, .06), (.074, .08), (.074, .13), (.045, .15), (.001, .15)], 'ferro', 14), TM((0, .46, 0), z=90))); [a.p(poe(torno('an', [(.060, -.012), (.070, 0), (.060, .012)], 'bronze', 12), TM((x, .46, 0), z=90))) for x in (-.045, .045)]; [a.p(tubo('tu', [(-.08, .50, z, .014), (-.10, .58, z, .014), (-.10, .62, z, .018)], 'bronze', 7, 8)) for z in (.028, -.028)]; a.p(esfera('va', (0, .46, .058), .026, 'llar', (1, 1, .6))); a.pomo(-.165, .030, 'bronze')
def k_teslа(a):   # bobina
    cab_wr(a, 'aco', 'couroa', 'bronze', .48); [a.p(torno('bo', [(.036, -.012), (.060-.006*i, -.008), (.060-.006*i, .008), (.036, .012)], 'bronze', 14, (0, .30+.036*i, 0))) for i in range(5)]; a.p(esfera('es', (0, .52, 0), .056, 'prata')); [a.p(tubo('ra', [(C(t)*.05, .54, S(t)*.05, .007), (C(t)*.09, .57, S(t)*.09, .006), (C(t)*.08, .61, S(t)*.08, .006), (C(t)*.13, .65, S(t)*.13, .001)], 'lazul', 4)) for t in (2*PI*i/4+.3 for i in range(4))]; a.pomo(-.165, .028, 'bronze', 'lazul')
@classe('c12')
def _(): return [('w12a%d' % i, 'arma', f) for i, f in enumerate((k_chave, k_engr, k_grif, k_mart, k_teslа))]
# ---------------------------------------------------------------- Armadilheiro: facões (y -.24..0.56, mão em -.12)
def cab_fa(a, cb='courov', tr='bronze'): a.cabo(-.21, -.02, .022, cb, tr, .024)
def f_caca(a): cab_fa(a); a.folha([(-.030, .0), (-.034, .20), (-.020, .38), (.05, .52), (.11, .56)], [(.032, .0), (.050, .18), (.085, .34), (.125, .48), (.112, .562)], .030, 'aco', 'fio', 13); a.guarda(.065, -.005, 'bronze', .018, .0, .9); a.p(tubo('bi', [(0, -.21, 0, .026), (.02, -.245, 0, .028), (.05, -.25, 0, .016)], 'bronze', 7, 7)); a.fita((.0, -.22, .01), 'panov', .15, .028, -1, 1)
def f_serra(a): cab_fa(a, 'couro', 'ferro'); a.folha([(-.040, .0), (-.045, .26), (-.035, .44), (.03, .56)], [(.034, .0), (.046, .22), (.060, .40), (.032, .562)], .032, 'ferro', 'fio', 12); [a.espinho((-.040, .05+.052*i, 0), (-1, .3, 0), .040, .016, 'ferro', 4) for i in range(8)]; a.guarda(.075, -.005, 'ferro', .020, .0, 1); a.pomo(-.225, .028, 'ferro')
def f_gancho(a): cab_fa(a, 'courop', 'aco'); a.folha([(-.030, .0), (-.034, .28), (-.030, .46), (-.13, .54), (-.17, .40)], [(.034, .0), (.040, .28), (.060, .50), (-.12, .60), (-.172, .398)], .030, 'aco', 'fio', 17); a.guarda(.07, -.005, 'aco', .018, .03, .7); a.pomo(-.225, .026, 'aco'); [a.p(tubo('el', [(C(t)*.016, -.265-.034*i+S(t)*.020, C(t)*.004*(i % 2), .006) for t in (2*PI*k/8 for k in range(9))], 'aco', 4, tampa=False)) for i in range(3)]
def f_presa(a): cab_fa(a, 'pele', 'osso'); a.p(tubo('pr', [(0, -.01, 0, .044), (-.01, .16, 0, .046), (.02, .36, 0, .032), (.12, .56, 0, .001)], 'osso', 8, 13, ach=1.25, ref=(1, 0, 0))); a.p(tubo('co', [(S(i*1.0)*.046, .015+.012*i, C(i*1.0)*.036, .008) for i in range(9)], 'courov', 5)); a.penas((.0, -.21, .01), ('penav', 'penab'), 3, .14, 4, .015); a.runas([(.0, .20), (.012, .29)], .036, 'llar', .018, 5)
def f_veneno(a): cab_fa(a, 'panov', 'negro'); a.folha([(-.032, .0), (-.050, .16), (-.020, .30), (-.045, .44), (.05, .56)], [(.034, .0), (.055, .14), (.080, .28), (.060, .42), (.052, .562)], .030, 'toxico', 'lverde', 15); a.guarda(.075, -.005, 'negro', .020, -.03, .5); a.p(esfera('fr', (0, -.235, 0), .032, 'lverde')); a.anel(-.21, .026, 'negro')
@classe('c13')
def _(): return [('w13a%d' % i, 'arma', f) for i, f in enumerate((f_caca, f_serra, f_gancho, f_presa, f_veneno))]
if __name__ == '__main__': faz()

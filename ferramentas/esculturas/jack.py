# Jack Geisel (forma humana, F6) no corpo padrão do jogo: mesma altura e mesma largura do modelo antigo (o esqueleto dele já era o do herói).
# Desenho: ferramentas/urso-trovao/referencias/folha_4_vistas.jpg. python3 jack.py -> modelos/chefe_jack.json
import sys, os; A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, '..', 'combate')]
from heroi import *
U = globals().get('FERA')   # fera.py reaproveita este arquivo (roupa, cristais, runas) e troca cabeça, pelagem e proporções
C = c = Hum('fera' if U else 'jack', 'homem'); H = Heroi(c); pel = H.img('Corpo', 1.55)
import esc; esc.CEL[0] = .42; ART = arte('jack')   # desenho original projetado no rosto, no peito e nos braços (heroi.projeta)
mat('pele', 0, 0x6c565a, None, img=pel, tom=0xc4aca2, var=.05, rug=.10, pinta=1, proj=ART); mat('pata', 0, 0x1a1b22, 0x84889a, .5, .8, 9, 'pelo', img=pel, tom=0x4e505a, var=.12, pinta=1, proj=ART); mat('pe', 0, 0x20222c, 0x8a92a6, .4, .8, 9, img=pel, tom=0x5c606c, var=.12, mancha=(0x2f5c9c, .45, 7), pinta=1)
mat('pelo', 0xe2e4ee, 0x767c9c, 0xffffff, tipo='mecha', var=.18); mat('cab', 0xe2e3ec, 0x747a98, 0xffffff, tipo='mecha', var=.22); mat('pelb', 0xc8cad8, 0x6c708c, None, .6, .9, 10, 'pelo'); mat('cab0', 0xb4b8ca, 0x5c6080, None, .6, 1, 12, 'pelo'); mat('escura', 0x4a4d5a, 0x1c1d26, 0x8890a6, tipo='mecha', var=.25); mat('capuz', 0x524b3a, 0x26221a, 0x7c745c, .5, .5, 8, 'pano', var=.2); mat('debrum', 0x3c362a, 0x1c1812, 0x6c6450, .8, .4, 9); mat('calca', 0x3e404c, 0x1c1d26, 0x646878, .4, .5, 9, 'pano', var=.12)
mat('tiras', 0x54545e, 0x26262e, 0x80808e, .6, .5, 9, 'pano'); mat('faixa', 0x5a5342, 0x2a261e, 0x86806a, .5, .6, 9, 'pano'); mat('pano1', 0x6c644e, 0x322e24, 0x989076, .4, .6, 8, 'pano'); mat('pano2', 0x5c5c68, 0x2a2a34, 0x8a8a9a, .4, .6, 8, 'pano'); mat('couro', 0x64484a, 0x2a1c1e, 0x9a7876, .7, .4, 9); mat('bronze', 0x74624a, 0x30281c, 0xb8a47e, 1, .3, 9, 'martelado', met=.3)
mat('cris', 0x1c50ae, 0x0c1c4c, 0x3c9ad8, .8, tipo='cristal'); mat('cris2', 0x2a86e0, 0x103484, 0x96dcff, .8, tipo='cristal'); mat('garra', 0x2c2c34, 0x101014, 0x8488a0, 1, .3); mat('pedra', 0x2c323c, 0x10131a, 0x64707e, .9, .4); mat('runa', 0x58c0ff, brilho=1); mat('tatu', 0x6c8088, 0x3c4a54, None); mat('preto', 0x35322e, 0x141210, 0x66605a, .6, .4); mat('branco', 0xe8eef4, 0x8a98b0, None, rug=.05, var=0, proj=ART)
u, l, h, hd, yc = c.UA, c.LA, c.HA, c.HD, c.UC.y
# corpo do herói: tronco, braços, rosto e mãos (os dedos meio fechados, em garra)
gar = H.dedos((14, 34, 30), (6, 16, 18), 7)
def torso(p, n, w):   # mais seco e fibroso, como o modelo antigo
    q = gar(p, n, w); k = sm(l.x+.05, h.x-.02, abs(p.x))*(p.y > 1.3); return q+n*(.006*k)
rd = random.Random(4); den = lambda p: .016*math.sin(p.y*90+p.z*70)+.012*math.sin(p.z*150)
def pm(p, d): x = abs(p.x)+den(p)*1.6; return ('pata' if x > (l.x-.02 if U else l.x+.115) and p.y > 1.2 else 'pelb' if U and (p.y > 1.2 and x > u.x+.075 or p.z < -.005+den(p)*.6) else 'pele')
corpo = H.malha('Corpo', pm, lambda p, d: 'Leg' not in d and 'Foot' not in d and 'Toe' not in d and p.y > c.HI.y+.02 and not (U and p.y > 1.565), True, torso, .55)
def cor(p, n):
    x = abs(p.x)
    if p.y > 1.2 and x > .2: return (0x2f64b8, .40*sm(h.x+.10, h.x+.18, x)) if x > (l.x if U else l.x+.115) else (0xeef0fa, .55*sm(l.x-.02, l.x+.10, x+den(p)))
RY = [(1.585, 250), (1.624, 225), (1.655, 205), (1.6995, 164), (1.712, 152), (1.765, 119), (1.80, 112)]; TY = [(1.0, 612), (1.10, 560), (1.22, 500), (1.31, 455), (1.40, 395), (1.47, 345)]; TX = [(1.0, 790), (1.15, 800), (1.30, 715), (1.40, 700)]
AX, AH = [(.212, (222, 365)), (.32, (205, 430)), (.463, (160, 535)), (.58, (112, 605)), (.706, (68, 705)), (.86, (50, 830))], [(.212, 60), (.30, 54), (.463, 42), (.58, 37), (.706, 25)]; BD = braco_arte(-1, AX, AH); BE = braco_arte(1, [(x, (796-a, b)) for x, (a, b) in AX], AH)
def pj(p, n):   # herói -> desenho
    x = abs(p.x)
    if p.y > 1.585 and x < .12: return 397+p.x*900, tabela(RY, p.y), sm(.15, .45, n.z)
    if x > .20: a, b = (BE if p.x > 0 else BD)(p); return a, b, 0 if U else sm(.02, .25, abs(n.z))*(1-sm(.72, .78, x))
    if p.y < 1.50: return 398+p.x*tabela(TX, p.y), tabela(TY, p.y), sm(.05, .35, n.z)
pinta(corpo, cor); projeta(corpo, ART, pj); H.alvo(corpo)
pes = H.malha('Corpo', 'pe', lambda p, d: ('Foot' in d or 'Toe' in d or 'ball' in d or 'LowerLeg' in d) and p.y < .19, True, lambda p, n, w: p+n*.004, .5)
# calça: as próprias pernas do corpo, folgadas
def folga(p, n, w): k = sm(.10, .55, p.y); return p+n*(.012+.012*k+.004*math.sin(p.y*60+p.x*40))
H.malha('Corpo', 'calca', lambda p, d: .115 < p.y < 1.0 and abs(p.x) < .25 and 'Hand' not in d, True, folga, .5)
def cabeca():
    global wr
    projeta(H.malha('Eyes', 'branco', red=.4), ART, lambda p, n: (397+p.x*900, tabela(RY, p.y), 1))
    for sg, m_ in ((1, 'runa'),): c.poe(esfera('iris', (sg*.0325, 1.6990, .0800), .0080, m_, (1.25, .70, .45)), 'Head')
    # tapa-olho no olho direito, com a tira em volta da cabeça
    eixo = lambda p: V((0, 1.71, 0)); H.alvo(corpo)
    o = prisma('tapa', [(-.020, .013), (.019, .015), (.022, 0), (.008, -.020), (-.008, -.021), (-.021, -.004)], .008, 'preto', None, .003, curva=lambda x, y, z: (-.034+x, 1.699+y, .094+z-abs(x+.004)*.45-max(0, -x)*.4)); c.poe(o, 'Head')
    def tira(a0, a1, y0, y1, n=22):
        P = []
        for i in range(n+1): a = math.radians(a0+(a1-a0)*i/n); y = y0+(y1-y0)*i/n; q, no = H.cola(V((math.sin(a)*.3, y, math.cos(a)*.3)), V((0, y, 0))); q and P.append((*(q+V((math.sin(a), 0, math.cos(a)))*.004), .0065))
        c.poe(tubo('tira', P, 'preto', 5, ach=.45), 'Head')
    tira(-15, 42, 1.712, 1.782, 12); tira(42, 110, 1.782, 1.800, 12); tira(-26, -110, 1.700, 1.70)
    # cabelo penteado para trás, rabo comprido amarrado, tranças do lado; barba cheia que termina em duas pontas amarradas
    f = c.fc = c.HD+V((0, .105, .012)); O, R_ = (0, 1.722, -.024), (.090, .102, .110); wr = lambda p: {'Head': sm(1.44, 1.64, p.y), 'UpperChest': 1-sm(1.44, 1.64, p.y)}
    c.poe(carne('cb0', [((0, 1.746, -.026), .080, (0, 1.715, -.044), .084, (1, .96, 1.1)), ((0, 1.65, -.062), .060, (0, 1.62, -.060), .050, (1.1, 1, .8))], 'cab0', .012, 3, 520), 'Head'); P = []
    for el, n_ in ((80, 7), (64, 13), (48, 17), (30, 19), (12, 19), (-6, 16), (-24, 13)):
        for i in range(n_):
            az = -180+360*(i+.5*(el % 36 == 12))/n_+rd.uniform(-4, 4)
            if abs(az) < (66 if el < 46 else 40 if el < 60 else 0): continue
            p, n = casca(O, R_, az, el); P.append((p, tang(n, (-p.x*2.5, -.10-.5*(el < 20), -1), .10), n, 1))
    for i in range(19): az = -66+7.3*i; p, n = casca(O, R_, az, 49-.0052*az*az+rd.uniform(-1, 3)); P.append((p-n*.001, tang(n, (-p.x*1.5, .30, -1), .20), n, 1.05))
    c.poe(mechas('mec', P, 'cab', .110, .020, .10, .10, 5, seed=8, sobe=.08), 'Head'); P = []
    for i in range(30): a = rd.uniform(-1.25, 1.25)+PI; v = rd.random(); n = V((math.sin(a), 0, math.cos(a))); P.append((V((math.sin(a)*.040, 1.745-.17*v, -.105-.055*sm(0, .5, v)+math.cos(a)*.018)), (math.sin(a)*.14, -1, -.10+.05*v), n))
    c.poe(mechas('rab', P, 'cab', .190, .026, .0, .07, 5, seed=18, sobe=.05), wr)
    c.poe(torno('elr', [(.026, -.013), (.037, -.007), (.037, .007), (.026, .013)], 'couro', 14, (0, 1.762, -.122), (1, .8), eixo=(0, .7, -.7)), 'Head')
    for sg in (1, -1):
        for dx, r_, y1 in ((0, .0150, 1.47), (.014, .0115, 1.53)): c.poe(trancas([(sg*(.080+dx*.6), 1.770, .020-dx*2), (sg*(.099+dx*.5), 1.70, -.004-dx*2), (sg*(.099+dx*.6), 1.62, .020-dx*1.5), (sg*(.090+dx), 1.55, .056-dx*1.5), (sg*(.084+dx), y1, .084-dx)], r_, 'cabt', 5), wr); c.poe(torno('at', [(.008, -.010), (.0145, -.007), (.0145, .007), (.008, .010)], 'bronze', 10, (sg*(.084+dx), y1+.004, .084-dx)), wr)
    c.poe(carne('bb0', [((0, f.y-.080, f.z+.054), .044, (0, f.y-.15, f.z+.066), .034, (1.3, 1, .8)), ((.060, f.y-.030, f.z+.018), .022, (.046, f.y-.088, f.z+.046), .030, 's')], 'cab0', .011, 2, 360), wr); P = []
    for el, comp, n_ in ((-68, 1.15, 9), (-52, 1.10, 13), (-37, .92, 15), (-23, .74, 16), (-10, .60, 14)):
        for i in range(n_):
            az = -76+152*(i+.5)/n_+rd.uniform(-3, 3)
            if el > -30 and abs(az) < 27: continue
            p, n = casca((0, f.y-.028, f.z+.012), (.077, .084, .082), az, el); P.append((p, (math.sin(math.radians(az))*.10-p.x*.8, -1, .14), (n+V((0, .2, .5))).normalized(), comp*(1.15-.4*abs(az)/80)))
    c.poe(mechas('bar', P, 'cab', .125, .021, .05, .06, 5, seed=6, sobe=.06), wr); P = []
    for sg in (1, -1):
        for k in range(5): P.append((V((sg*(.005+.008*k), f.y-.036-.002*k, f.z+.101-.004*k)), (sg*(1-.08*k), -.38-.22*k, .10-.05*k), (sg*.3, .4, 1), 1-.08*k))
    c.poe(mechas('big', P, 'cab', .078, .015, .22, .04, 5, seed=2, sobe=.10), 'Head'); P = []
    for sg in (1, -1):
        for k in range(3): x = .012+.014*k; q, n = H.cola(V((sg*x, f.y+.019+.003*k, .4)), V((sg*x*.6, f.y+.017, 0))); q = q if q else V((sg*x, f.y+.02, f.z+.09)); sg*x > -.012 and P.append((q+V((0, 0, .006-.001*k)), (sg, .40-.18*k, -.12-.14*k), (0, .35, 1), 1-.06*k))
    c.poe(mechas('sob', P, 'cab', .038, .0115, .1, .03, 4, seed=8, sobe=.10, var=.1), 'Head')
    for sg in (1, -1):
        x = sg*.030; c.poe(torno('am', [(.014, -.018), (.0205, -.013), (.0185, 0), (.0205, .013), (.014, .018)], 'couro', 12, (x, f.y-.245, f.z+.088)), wr); P = [(V((x+.006*k, f.y-.170, f.z+.086)), (-.03*k, -1, .02), (k*.5, .1, 1), .75) for k in (-2, -1, 0, 1, 2)]+[(V((x+.005*k, f.y-.252, f.z+.088)), (.10*k, -1, .03), (k*.5, .1, 1), .85) for k in (-2, -1, 0, 1, 2)]
        c.poe(mechas('pt', P, 'cab', .110, .017, .0, .03, 5, seed=7, sobe=.10), wr)
mat('cabt', 0xc8d0e6, 0x505a86, 0xffffff, .9, .7, 12, 'pelo', var=.15)
if not U: cabeca()
# cicatriz no peito e tatuagens em grega nos braços e nas costelas
cen = lambda p: V((p.x*.25, p.y, -.02)); H.alvo(corpo)
for sg in (1, -1): H.risco([(sg*.04, 1.44, -.4), (sg*.10, 1.40, -.4), (sg*.10, 1.33, -.4), (sg*.05, 1.33, -.4)], .012, 'tatu', cen)
# antebraço: pelo branco que escurece, cristais e garras
P = []; Q1 = []
if not U:   # pelo branco no cotovelo que escurece até o pulso, em fileiras
    for lin in range(6):
        for i in range(11): a = 2*PI*(i+.5*(lin % 2))/11+rd.uniform(-.12, .12); x = l.x+.010+.036*lin; r = .049-.115*max(0, x-l.x-.03); n = V((.1, math.sin(a), math.cos(a))); (P if lin < 4 else Q1).append((V((x, l.y+n.y*r, l.z+n.z*r)), (1.5, n.y*.30, n.z*.30), n, 1.1-.05*lin))
    c.par(mechas('pa', P, 'pelo', .070, .016, .06, .14, 4, seed=3, sobe=.10), 'LeftLowerArm'); c.par(mechas('pb', Q1, 'escura', .066, .014, .06, .14, 4, seed=5, sobe=.10), 'LeftLowerArm')
def cristal(p, d, comp, r, m, w): c.par(ponta_(p, d, comp, r, m, 4, .55), w)
for x, a, k, r in ((.10, 200, .20, .034), (.12, 160, .16, .028), (.145, 235, .14, .025), (.16, 185, .12, .021)): a = math.radians(a); d = V((-.75, math.sin(a)*.2+.55, math.cos(a)*.9)); cristal((l.x+x, l.y+.020, l.z+math.cos(a)*.034), d, k, r, 'cris2', 'LeftLowerArm')
for dn, k in (('Index', .050), ('Middle', .054), ('Ring', .050), ('Little', .042), ('Thumb', .044)):
    p, d = H.ponta('Left', dn); c.par(tubo('ga', [(*(p-d*.020), .0105), (*(p-d*.002), .0098), (*(p+d*k*.55+V((-.004, -.006, 0))), .006), (*(p+d*k+V((-.012, -.016, 0))), .0008)], 'garra', 6, 8), 'LeftHand')
# ombros: pele branca, manto de pelo nas costas, capuz caído e os cristais grandes
def wm(p): d = c.wcapa(p); return d
P = []
for lin, (r_, y0, n_, k) in enumerate(((1.16, -.055, 34, 1.15), (1.02, -.010, 32, 1.05), (.84, .035, 28, .95))):   # ombros e costas, em três fileiras (a de cima cobre a raiz da de baixo)
    for i in range(n_):
        az = 58+244*(i+.5)/n_+rd.uniform(-4, 4); a = math.radians(az); n = V((math.sin(a), .55, math.cos(a))).normalized(); P.append((V((math.sin(a)*.225*r_, u.y+.060+y0-.03*abs(math.sin(a)), math.cos(a)*.135*r_-.035)), (math.sin(a)*1.0, -.62, math.cos(a)*.75-.1), n, k))
c.poe(mechas('manto', P, 'pelo', .180, .036, .42, .16, 5, seed=9, sobe=.10), lambda p: {'UpperChest': .62, ('Left' if p.x > 0 else 'Right')+'Shoulder': .38} if abs(p.x) > .07 else {'UpperChest': 1}); P = []
for lin in range(6):
    v = lin/5; n_ = 13-lin
    for i in range(n_): a = -1+2*(i+.5)/n_+rd.uniform(-.06, .06); L_ = .200*(1-.50*v); P.append((V((a*L_, 1.470-.33*v, -.128-.050*(1-a*a)-.012*v)), (a*.18-a*v*.30, -1.5, -.26+.16*v), (a*.7, .25, -1), 1+.12*v))
c.poe(mechas('cos', P[::-1], 'pelo', .225, .044, .0, .10, 5, seed=14, sobe=.07), lambda p: {'UpperChest': sm(1.05, 1.35, p.y), 'Chest': .5*(1-sm(1.05, 1.35, p.y)), 'Spine': .5*(1-sm(1.0, 1.3, p.y))})
P1 = [(0, 1.590, -.125), (.070, 1.590, -.105), (.118, 1.572, -.035), (.118, 1.525, .050), (.098, 1.440, .118), (.078, 1.330, .158)]; W1 = [.115, .125, .125, .115, .085, .030]; WG = lambda p: {'UpperChest': .78, 'LeftShoulder': .22} if p.x > .05 else {'UpperChest': 1}
def lapela(k, e, dob, f0):   # pano do capuz caído: dobra grossa em volta do pescoço que desce em ponta no peito
    T = suave([(*p, w) for p, w in zip(P1, W1)], 25)
    def f(a, b):
        x, y, z, w = T[min(24, round(a*24))]; o = V((x, 0, z+.02)); o = o.normalized() if o.length > .01 else V((0, 0, -1)); t = b*b*.35+b*.65; q = V((x, y, z))-o*.020*k+o*(w*k*t)+V((0, .030*math.sin(PI*min(1, b*1.25))-w*.62*k*t+e, 0)); q += (o+V((0, .6, 0)))*(dob*math.sin(b*13+a*5+f0)*(.4+.6*math.sin(PI*b))); return q
    return f
c.par(pano('gola', lapela(1.0, 0, .006, 0), 24, 9, 'capuz', .014), WG); c.par(pano('gola2', lapela(.62, .018, .004, 2), 24, 6, 'capuz', .014), WG); g_ = lapela(1.0, 0, .006, 0); c.par(tubo('deb', [(*g_(i/24, 1), .0070) for i in range(25)], 'debrum', 5), WG); g_ = lapela(.62, .018, .004, 2); c.par(tubo('deb2', [(*g_(i/24, 1), .0050) for i in range(25)], 'debrum', 4), WG)
c.poe(carne('cpz', [((.05, 1.545, -.150), .062, (-.05, 1.545, -.150), .062, (1.2, .9, .8)), ((.03, 1.49, -.185), .060, (-.03, 1.49, -.185), .060, (1.2, 1, .7)), ((0, 1.44, -.195), .040, (0, 1.38, -.195), .012)], 'capuz', .012, 3, 700, .006), 'UpperChest')
def chifre(P, m, w, n=6):
    if U: P = [(.13+(x-.13)*.80, 1.50+(y-1.50)*.80-abs(z+.09)*.1, z-max(0, y-1.50)*.75-.02, r*.95) for x, y, z, r in P]
    c.par(lamina(P, m, 9 if len(P) > 4 else 6, .40, (0, 0, 1), .32), w)
ws = (lambda p: {'UpperChest': .9, 'LeftShoulder': .1}) if U else (lambda p: {'UpperChest': .55, 'LeftShoulder': .45})   # no urso (curvado) os cristais ficam presos nas costas e inclinados para trás
chifre([(.12, 1.52, -.085, .055), (.25, 1.505, -.100, .078), (.355, 1.590, -.105, .070), (.425, 1.745, -.100, .050), (.450, 1.955, -.085, .002)], 'cris', ws); chifre([(.14, 1.535, -.07, .018), (.195, 1.60, -.075, .027), (.205, 1.69, -.08, .001)], 'cris2', ws); chifre([(.15, 1.42, -.12, .024), (.27, 1.385, -.145, .050), (.39, 1.395, -.150, .032), (.50, 1.45, -.140, .001)], 'cris', ws); chifre([(.12, 1.46, -.14, .016), (.19, 1.50, -.20, .027), (.23, 1.56, -.245, .001)], 'cris2', ws)
# pingentes de pedra com runa nas pontas do capuz
for sg, R_ in ((1, [[(-.012, .022), (-.012, -.026)], [(-.012, .022), (.012, .008)], [(.012, .008), (.012, -.026)], [(-.012, -.002), (.012, -.012)]]), (-1, [[(-.008, .024), (-.008, -.026)], [(-.008, .010), (.014, -.004)], [(.014, -.004), (.010, -.026)]])):
    M = TM((sg*.088, 1.255, .170), x=8)@Matrix.Scale(1.3, 4); wp = {'UpperChest': .5, 'Chest': .5}; W_ = lambda p: wp
    for k in range(3): c.poe(poe(torno('elo', [(.0095, -.0035), (.0125, 0), (.0095, .0035)], 'garra', 8, eixo=((1, 0, 0) if k % 2 else (0, 0, 1))), TM((sg*.082, 1.342-.014*k, .160))), W_)
    c.poe(prisma('pin', [(-.018, .044), (.018, .044), (.030, .012), (.020, -.050), (0, -.062), (-.020, -.050), (-.030, .012)], .020, 'pedra', M, .004), W_)
    for a, b in R_: c.poe(poe(tubo('ru', [(a[0], a[1]-.004, .0115, .0030), (b[0], b[1]-.004, .0115, .0030)], 'runa', 4), M), W_)
# cintura: faixas, cinto torto com ponta solta, saiote cruzado e tiras com discos de bronze
y = c.HI.y; k = .93
for i, (yy, m_, r, hh, inc) in enumerate(((y+.132, 'pano1', .164, .060, .008), (y+.108, 'pano2', .170, .060, -.022), (y+.060, 'pano1', .176, .060, .014), (y+.020, 'pano2', .180, .060, -.012))):
    o = c.loft([(yy-hh/2, r*k, r*.80*k, 0, -.012), (yy-hh*.2, (r+.010)*k, (r*.80+.010)*k, 0, -.012), (yy+hh*.25, (r+.008)*k, (r*.80+.008)*k, 0, -.012), (yy+hh/2, r*k*.97, r*.78*k, 0, -.012)], m_, 26, esp=.010, rel=lambda a, y_, i=i: .004*math.sin(a*7+i*2+y_*50), M=Matrix.Rotation(inc*3, 4, 'Z') if False else None)
    for v in o.data.vertices: q = a_(v.co); v.co = b_(V((q.x, q.y+q.x*inc*6, q.z)))
    c.v(o, lambda p: c.wb(p, .2))
for inc, yy, r in ((-.16, y+.070, .187), (.10, y+.046, .190)):
    c.poe(tubo('cin', [(math.sin(a)*r*k, yy+math.sin(a)*r*inc*1.6, math.cos(a)*(r*.84)*k-.010, .019) for a in [2*PI*i/28 for i in range(29)]], 'couro', 6, None, 1, ref=(0, 1, 0)) if False else c.loft([(yy-.020, r*k, r*.84*k, 0, -.010), (yy-.016, (r+.007)*k, (r*.84+.007)*k, 0, -.010), (yy+.016, (r+.007)*k, (r*.84+.007)*k, 0, -.010), (yy+.020, r*k, r*.84*k, 0, -.010)], 'couro', 26, esp=.008), lambda p: c.wb(p, .2)); o = c.P[-1][0]
    for v in o.data.vertices: q = a_(v.co); v.co = b_(V((q.x, q.y+q.x*inc*1.3, q.z)))
M = TM((-.040, y+.056, .160), z=-8); c.poe(poe(tubo('fv', [(-.026, .024, 0, .006), (.026, .024, 0, .006), (.026, -.024, 0, .006), (-.026, -.024, 0, .006), (-.026, .024, 0, .006)], 'bronze', 5), M), 'Hips'); c.poe(poe(tubo('fp', [(-.024, 0, .004, .005), (.024, 0, .006, .004)], 'bronze', 5), M), 'Hips')
ws_ = lambda p: c.wb(p, .25)
c.poe(prisma('pta', [(-.016, 0), (.016, 0), (.016, -.13), (0, -.15), (-.016, -.13)], .010, 'couro', TM((-.085, y+.045, .162), z=-14, x=-4), .003), ws_); c.poe(poe(torno('arg', [(.013, -.005), (.019, 0), (.013, .005)], 'bronze', 12, eixo=(0, 0, 1)), TM((-.122, y-.105, .163))), ws_)
def sai(u_, v_):   # saiote cruzado, mais comprido de um lado
    a = -2.75+5.5*u_; co = .14+.20*sm(.25, .95, u_)-.05*sm(.0, .25, .25-u_); r = .186+(.018 if U else .055)*v_+(.010*math.sin(a*7)*v_ if U else 0); co += .10 if U else 0; return (math.sin(a)*r*.98+0, y+.030-co*v_, math.cos(a)*r*(.86+(.16*v_ if U else 0))-.010+.010*math.sin(a*6)*v_)
c.poe(pano('sai', sai, 34 if U else 22, 6, 'pano2', .010, .06, 3), (lambda p: c.wb(p, .10)) if U else ws_)
def fita(x, comp, z=.178, larg=.030, disco=0, aro=0, m_='tiras'):
    disco *= 1.45; aro *= 1.35
    e = .18+.9*x; ws_ = {'Hips': .64, 'LeftUpperLeg': e, 'RightUpperLeg': .36-e}; ws_ = (lambda d: lambda p: d)(ws_)   # cada tira balança inteira (não estica entre as pernas)
    z -= abs(x)*.42; c.poe(pano('ft', lambda a, b: (x+(a-.5)*larg, y+.02-comp*b, z+.028*b+.004*math.sin(b*9+x*30)), 2, 8, m_, .007), ws_); q = V((x, y+.02-comp, z+.030))
    if disco: c.poe(torno('dc', [(0, .006), (disco*.55, .007), (disco*.8, .004), (disco, .006), (disco, -.004), (0, -.005)], 'bronze', 14, q+V((0, -disco*.6, .006)), eixo=(0, .1, 1)), ws_)
    if aro: c.poe(torno('ar', [(aro*.55, -.006), (aro*.78, -.009), (aro, 0), (aro*.78, .009), (aro*.55, .006), (aro*.55, -.006)], 'bronze', 16, q+V((0, -aro*.7, .006)), eixo=(0, .1, 1)), ws_)
for x, L_, d, a, w_ in ((0, .43, 0, .032, .040), (-.052, .32, 0, .026, .032), (.054, .34, 0, .025, .032), (-.090, .26, .020, 0, .026), (.092, .24, .021, 0, .026), (-.030, .18, .022, 0, .022), (.036, .23, .024, 0, .022)): fita(x, L_, disco=d, aro=a, larg=w_)
# faixas cruzadas na perna (coladas na calça)
cal = next(o for o, _ in c.P if o.name.startswith('Corpo') and 'calca' in [m.name for m in o.data.materials]); H.alvo(cal)
def perna(pts, larg=.022, m_='faixa'):
    def ex(p): t = c.UL.lerp(c.LL, max(0, min(1, (c.UL.y-p.y)/(c.UL.y-c.LL.y)))) if p.y > c.LL.y else c.LL.lerp(c.FO, (c.LL.y-p.y)/(c.LL.y-c.FO.y)); return V((t.x+.012, p.y, t.z))
    P = []
    for a, yy in pts: a = math.radians(a); e = ex(V((0, yy, 0))); g = yy > .55; P.append(e+V((math.sin(a)*(.16 if g and math.sin(a) > 0 else .098), 0, math.cos(a)*(.17 if g else .11))))
    H.risco(P, larg, m_, ex, folga=.012, par=True, passo=.022)
perna([(95-9*i, .90-.016*i) for i in range(22)]); perna([(-60+8*i, .82-.014*i) for i in range(20)])
for k0, s0 in ((0, 1), (180, -1), (90, 1), (-60, -1)): perna([(k0+s0*17*i, .47-.0125*i) for i in range(27)], .020)
for yy in (.485, .455, .135, .160): perna([(18*i, yy+.006*math.sin(i)) for i in range(21)], .026)
P = [(V((c.FO.x+.010+math.sin(a)*.046, .150-.02*(i % 2), c.FO.z+math.cos(a)*.050)), (math.sin(a)*.42, -1.2, math.cos(a)*.42), (math.sin(a), .2, math.cos(a))) for i, a in enumerate([2*PI*i/20 for i in range(20)])]; c.par(mechas('pp', P, 'pelo', .078, .016, .1, .12, 4, seed=2, sobe=.08), 'LeftLowerLeg')
# pés de fera com garras
for i in range(4): x = c.TO.x-.034+.026*i; c.par(tubo('gp', [(x, .022, c.TO.z+.055-.007*abs(i-1), .014), (x, .026, c.TO.z+.080-.007*abs(i-1), .012), (x+.002, .016, c.TO.z+.110-.007*abs(i-1), .007), (x+.003, .003, c.TO.z+.130-.008*abs(i-1), .001)], 'garra', 6, 8), 'LeftToes')
c.par(torno('tn', [(0, .010), (.018, .009), (.024, .002), (.022, -.006)], 'faixa', 10, (c.FO.x+.02, .105, c.FO.z+.055), eixo=(.2, .7, .7)), 'LeftFoot')
# cauda curta (o modelo antigo já tinha)
c.poe(tubo('cau', [(0, y+.02, -.120, .026), (0, y-.05, -.190, .028), (.01, y-.15, -.270, .026), (.02, y-.25, -.365, .022), (.03, y-.32, -.470, .024), (.03, y-.35, -.560, .004)], 'calca', 7, 16), lambda p: {'Hips': 1}); c.poe(lamina([(.026, y-.30, -.435, .036), (.03, y-.335, -.515, .036), (.03, y-.37, -.63, .036)], 'cris', 5, .7), 'Hips')
# medidas do desenho: ombros e peito largos, braços grossos, cabeça menor (o urso tem as dele no fera.py)
U or molda(c, {'Hips': (0, .965, -.03), 'Spine': (0, 1.09, -.02), 'Chest': (0, 1.20, -.01), 'UpperChest': (0, 1.345, 0), 'Neck': (0, 1.565, -.02), 'Head': (0, 1.645, .005), 'LeftShoulder': (.04, 1.53, .02), 'LeftUpperArm': (.262, 1.49, -.055), 'LeftLowerArm': (.535, 1.49, -.06), 'LeftHand': (.80, 1.49, -.055), 'LeftUpperLeg': (.128, .985, -.036), 'LeftLowerLeg': (.128, .55, -.036), 'LeftFoot': (.128, .09, -.088), 'LeftToes': (.128, .016, .06)},
    {'*': (1.1, 1.05, 1.1), 'Hips': (1.05, 1.02, 1.05), 'Spine': (1.05, 1.1, 1.08), 'Chest': (1.12, 1.1, 1.12), 'UpperChest': (1.24, 1.06, 1.2), 'Neck': (1.2, 1.05, 1.2), 'Head': (.97, .97, .97), 'LeftShoulder': (1.25, 1.1, 1.2), 'LeftUpperArm': (1.09, 1.38, 1.38), 'LeftLowerArm': (1.09, 1.32, 1.32), 'LeftHand': (1.2, 1.22, 1.2), 'LeftUpperLeg': (1.1, 1.02, 1.1), 'LeftLowerLeg': (1.08, 1.0, 1.08), 'LeftFoot': (1.2, 1.1, 1.2), 'LeftToes': (1.2, 1.1, 1.2)})
ZR = lambda p, n, m: .45 if m in ('pelo', 'cab', 'cab0', 'cabt', 'escura', 'pelb', 'calca', 'garra', 'cris') else 2.3 if m in ('pele', 'branco') and abs(p.x) < .11 and p.y > 1.66 and p.z > .02 else .7 if n.z < -.1 and m != 'pele' else 1.25   # mais pintura no rosto e na pele
if __name__ == '__main__' and not U: C.fecha(2048, extra=dict(alt=1.86), zoom=ZR)

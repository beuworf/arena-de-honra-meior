# Demônio: titã alado de chifres de carneiro, patas de bode e rachaduras de lava. Esqueleto do demônio voador do jogo.
import sys, os; A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, '..', 'combate')]
from pecas import *
esc.CEL[0] = .56
F = .6
class Dem(Hum):
    def __init__(s):
        limpa(); esc.MT.clear(); N, par, L, W, g = esq('ani_demonio'); J = {}; ix = {x.get('name'): i for i, x in enumerate(N)}
        def add(b, pai): t = W(ix[b]).translation; J[b] = (pai, (t.x*F, t.y*F, t.z*F))
        for b, p in [('Root',None),('Body1','Root'),('Torso','Root'),('Neck','Torso'),('Head','Neck')]: add(b, p)
        for q in '.L', '.R': [add(b+q, p if p in ('Torso',) else p+q) for b, p in [('Shoulder','Torso'),('UpperArm','Shoulder'),('LowerArm','UpperArm'),('Pinky1','LowerArm'),('Pinky2','Pinky1'),('Pinky3','Pinky2'),('Wing1','Torso'),('Wing2','Wing1'),('Wing3','Wing2'),('Wing4','Wing3')]]
        Chefe.__init__(s, 'demonio', J); s.HD = V(J['Head'][1])+V((0, .0, .02))
    def par(s, o, w):
        tr = lambda b: b[:-2]+('.R' if b.endswith('.L') else '.L') if b[-2:] in ('.L', '.R') else b
        s.poe(o, w); e = esp(o); s.poe(e, tr(w) if isinstance(w, str) else [tr(b) for b in w] if isinstance(w, list) else (lambda p: {tr(k): x for k, x in w(V((-p.x, p.y, p.z))).items()}))
C = c = Dem(); P = lambda x, y, z: (x*F, y*F, z*F)
mat('carvao', 0x341816, 0x0e0506, 0xb06a50, .6, .5, 9, var=.2, glow=(0xff7a18, 3.4, .030)); mat('pele', 0x8a1a10, 0x30050a, 0xf07a50, .45, .35, 7, var=.18, pinta=1, glow=(0xff8420, 2.7, .026)); mat('cara', 0x921c12, 0x30050a, 0xf07a50, .5, .35, 9, var=.12, pinta=1); mat('boca', 0x2a0408, 0x0a0204, None); mat('chifre', 0x3a2c28, 0x100808, 0xd8bc98, .9, .5, 9); mat('asa', 0x4a0e12, 0x100204, 0xb04030, .3, .9, 6, 'pano', glow=(0xff5a10, 2.6, .03)); mat('pelo', 0x1c1214, 0x040203, 0x6a4438, .3, .9, 9, 'pelo'); mat('casco', 0x14100e, 0x030202, 0x8a6a50, .9, .4); mat('ouro', 0xb8802a, 0x3a1606, 0xffe8a8, .8, .15, 9, 'placa', met=1); mat('fogo', 0xff8a20, brilho=1); mat('fogo2', 0xffe070, brilho=1); mat('dente', 0xfff0d0, 0xa07a50, 0xffffff, .5, .1); mat('couro', 0x2a1610, 0x0a0404, 0x7a4a34, .7, .6); mat('osso', 0xd0c0a0, 0x40302a, 0xffffff, .8, .4)
q = lambda *L: [tuple(P(*x) if isinstance(x, tuple) and i in (0, 2) else (x*F if isinstance(x, float) else x) for i, x in enumerate(t)) for t in L]
co = carne('corpo', q(((0,1.62,-.10), .33, (0,1.72,-.06), .35, (1.35,1,.9)), ((.20,1.68,.12), .185, (.32,1.74,.05), .16, (1,.85,.75), 's'), ((0,1.40,-.06), .27, (0,1.0,-.02), .235, (1.12,1,.85)), ((.33,1.50,-.12), .17, (.20,1.2,-.10), .15, 's'), ((.10,1.95,-.12), .16, (.38,1.80,-.13), .16, 's'), ((0,1.85,-.10), .19, (0,2.15,.02), .165),
    ((.46,1.66,-.12), .235, (.60,1.52,-.12), .19, 's'), ((.58,1.52,-.12), .175, (1.12,1.08,-.07), .125, 's'), ((.72,1.45,-.05), .115, (1.0,1.2,-.02), .085, 's'), ((.72,1.36,-.18), .11, (1.02,1.14,-.13), .085, 's'), ((1.20,1.01,-.10), .125), ((-1.20,1.01,-.10), .125), ((1.215,1.0,.02), .145, (1.225,.965,.36), .10, 's'), ((1.225,.965,.36), .095, (1.23,.93,.56), .10, (1.15,.8,1), 's'), ((1.23,.92,.60), .12, None, None, (1.25,.75,1), 's'),
    ((.30,1.60,.06), .125, (.12,1.52,.16), .115, (1.1,.8,.8), 's'), ((.36,1.36,-.02), .075, (.30,1.12,.04), .06, 's'), ((.25,1.34,.10), .055, (.33,1.40,.02), .05, 's'), ((.24,1.23,.11), .05, (.31,1.28,.04), .045, 's'), ((.70,1.52,-.12), .10, (.90,1.34,-.09), .09, 's'),
    ((.10,.95,-.02), .21, (-.10,.95,-.02), .21), ((.20,.88,-.02), .20, (.30,.58,.14), .15, 's'), ((.30,.58,.14), .14, (.31,.34,-.10), .085, 's'), ((.31,.34,-.10), .08, (.31,.12,.03), .07, 's'))+q(*[((.075,1.42-.13*i,.185-.012*i), .068, None, None, (1,.85,.6), 's') for i in range(3)]), 'pele', .016, 3, 9000, .003)
def wc(p):
    l = '.L' if p.x > 0 else '.R'; x, y, z = abs(p.x)/F, p.y/F, p.z/F; d = {}
    a = sm(.36, .62, x)*(y > .85 or x > .85); 
    if a > 0:
        e = sm(1.02, 1.22, x)*sm(-.16, .0, z+max(0, x-1.15)*.4) if x < 1.35 else 1; m = sm(.50, .62, z); d['UpperArm'+l] = a*(1-e); d['LowerArm'+l] = a*e*(1-m); d['Pinky1'+l] = a*e*m
    n = sm(1.88, 2.0, y)*(1-a); hd = sm(2.08, 2.2, y)*(1-a); t = sm(.98, 1.35, y)*(1-a)*(1-n); d['Head'] = hd; d['Neck'] = max(0, n-hd); sh = .4*sm(.2, .45, x)*t*(y > 1.4); d['Shoulder'+l] = sh; d['Torso'] = t-sh; d['Body1'] = (1-a)*(1-sm(.98, 1.35, y)); return {k: v for k, v in d.items() if v > 0}
c.poe(co, wc)
# mãos de garras
for i in range(4): x = 1.23+(-.115+.077*i); c.par(tubo('dd', [(*P(x,.93,.62), .042*F), (*P(x+(i-1.5)*.03,.92,.78), .040*F), (*P(x+(i-1.5)*.045,.82,.90), .032*F), (*P(x+(i-1.5)*.05,.70,.93), .001)], 'carvao', 6, 9), ['Pinky1.L','Pinky2.L','Pinky3.L']); c.par(tubo('gr', [(*P(x+(i-1.5)*.045,.83,.895), .034*F), (*P(x+(i-1.5)*.05,.72,.96), .024*F), (*P(x+(i-1.5)*.05,.58,.94), .001)], 'chifre', 5, 7), 'Pinky3.L')
c.par(tubo('dp', [(*P(1.12,.92,.52), .045*F), (*P(1.02,.86,.66), .038*F), (*P(1.02,.76,.76), .001)], 'carvao', 6, 7), 'Pinky1.L')
def tisne(p, n):   # mãos e pernas de carvão, sulcos escuros no peito e na barriga
    x, y, z = abs(p.x)/F, p.y/F, p.z/F; k = max(sm(.74, 1.08, x+.03*math.sin(z*20)), 1-sm(.45, .85, y)) if x > .5 or y < .9 else 0
    if k > .02: return (0x2a1210, .95*k)
    if z > .05 and .95 < y < 1.75 and x < .34: return (0x3a080c, .75*max(math.exp(-(x/.016)**2), .8*math.exp(-((y-1.455+.12*x)/.016)**2)*(x > .02)))
pinta(co, tisne)
# cabeça de fera: testa pesada, focinho curto, boca aberta com fogo dentro e duas fileiras de dentes, chifres de carneiro, juba de fogo
c.HD = c.HD+V((0, .0, .015)); K = 1.72; f = c.fc = c.HD+V((0, .105, .012)); A_ = lambda x, y, z: (f.x+x*K, f.y+y*K, f.z+z*K)
L = [(A_(0,.050,-.02), .096*K, A_(0,.030,.01), .088*K, (.95,1,1.05)), (A_(.014,.040,.088), .024*K, A_(.074,.062,.048), .020*K, 's'), (A_(.066,-.012,.058), .027*K, A_(.080,.004,.01), .026*K, 's'), (A_(0,-.012,.060), .050*K, A_(0,-.036,.104), .036*K, (1.15,.85,1)), (A_(0,.020,.092), .020*K, A_(0,-.012,.128), .021*K), (A_(.019,-.020,.124), .0135*K, None, None, 's'),
     (A_(.030,-.052,.108), .017*K, A_(.056,-.050,.066), .018*K, 's'), (A_(.070,-.040,.0), .028*K, A_(.052,-.128,.044), .022*K, 's'), (A_(.040,-.140,.066), .023*K, A_(0,-.150,.098), .025*K, 's'), (A_(0,-.125,.030), .046*K, None, None, (1,.7,1)), (A_(.090,.030,-.015), .020*K, A_(.150,.085,-.055), .005*K, (.6,1.2,1), 's')]
o = carne('cara', L, 'cara', .0095, 2, 100000); cx = junta([esfera('x', A_(sg*.036,.012,.108), .021*K, 'cara', (1.25,.62,1.3)) for sg in (-1, 1)]+[esfera('x', A_(0,-.096,.092), .040*K, 'cara', (1.10,.66,1.35))]+[esfera('x', A_(sg*.012,-.026,.146), .0075*K, 'cara', (1,.8,1.4)) for sg in (-1, 1)]); ativo(o); q_ = o.modifiers.new('b', 'BOOLEAN'); q_.object = cx; q_.operation = 'DIFFERENCE'; q_.solver = 'EXACT'; bpy.ops.object.modifier_apply(modifier='b'); bpy.data.objects.remove(cx)
mods(o, ('SMOOTH', dict(factor=.3, iterations=1)), ('DECIMATE', dict(ratio=min(1, 4600/(len(o.data.polygons)*2))))); o.data.materials.clear(); o.data.materials.append(MT['cara']); [(setattr(z, 'material_index', 0), setattr(z, 'use_smooth', True)) for z in o.data.polygons]
def cor_(p, n):
    x, y, z = abs(p.x-f.x)/K, (p.y-f.y)/K, (p.z-f.z)/K; k = max(math.exp(-(((x-.036)/.030)**2+((y-.012)/.020)**2))*(z > .04), .9*math.exp(-((x/.050)**2+((y+.096)/.034)**2))*(z > .05), .85*sm(.045, .12, y+.012*math.sin(x*160)), .8*math.exp(-(x/.012)**2)*sm(-.02, .03, y)*(z > .05)); return (0x1e0608, .92*k) if k > .05 else None
pinta(o, cor_); c.poe(o, 'Head'); c.poe(esfera('bc', A_(0,-.096,.060), .036*K, 'boca', (1.1,.7,.8)), 'Head'); c.poe(esfera('bf', A_(0,-.108,.070), .024*K, 'fogo', (1.3,.45,.9)), 'Head'); c.poe(tubo('li', [(*A_(0,-.112,.070), .014*K), (*A_(0,-.112,.110), .012*K), (*A_(0,-.122,.140), .003*K)], 'fogo', 6, 7, .5), 'Head')
for sg in (-1, 1):
    c.poe(esfera('ol', A_(sg*.036,.010,.077), .0165*K, 'fogo2', (1.25,.62,.8)), 'Head'); c.poe(tubo('pa', [(*A_(sg*.008,.018,.112), .009*K), (*A_(sg*.036,.030,.106), .0105*K), (*A_(sg*.068,.048,.070), .006*K)], 'cara', 6, 9), 'Head')
    c.poe(tubo('so', [(*A_(sg*.050,.070,.072), .014*K), (*A_(sg*.060,.110,.082), .009*K), (*A_(sg*.054,.150,.070), .001)], 'chifre', 6, 8, aneis=.05), 'Head')
    for k in range(5): a = .22+.30*k; r1 = .046; g = k == 2; c.poe(tubo('dt', [(*A_(sg*math.sin(a)*r1,-.066,.076+math.cos(a)*.050), .0072*K), (*A_(sg*math.sin(a)*r1*1.02,-.066-(.040 if g else .021),.080+math.cos(a)*.052), .001)], 'dente', 5, 4), 'Head'); g = k == 1; c.poe(tubo('dt', [(*A_(sg*math.sin(a)*r1*.92,-.134,.060+math.cos(a)*.050), .0070*K), (*A_(sg*math.sin(a)*r1*.95,-.134+(.052 if g else .019),.066+math.cos(a)*.056), .001)], 'dente', 5, 4), 'Head')
    for k in range(3): c.poe(tubo('qx', [(*A_(sg*(.014+.026*k),-.158+.010*k,.090-.020*k), .010*K), (*A_(sg*(.018+.034*k),-.205+.020*k,.108-.024*k), .001)], 'chifre', 5, 6), 'Head')
R = [(0,0,0)]; pts = []
for k in range(17): t = k/16; a = -.5+t*5.4; r = .30*(1-.45*t); pts.append((.085+.30*t**1.2+.02, .10+.02+math.sin(a)*r*.62+.06, -.10-math.cos(a)*r*.62+.10))
b0 = V(pts[0]); c.chifre(tuple(f+V((.095, .075, .0))), [tuple((V(x)-b0)*1.05) for x in pts], 'chifre', .070, aneis=.09, n=9, seg=34)
rd = random.Random(5)
for k in range(24): t = k/23; an = rd.uniform(-1, 1); y = f.y+.19-.42*t; z = f.z-.05-.13*math.sin(min(1, t*1.6)*PI/2); L = rd.uniform(.16, .28); c.poe(tubo('jb', [(an*.09, y, z, .024), (an*.13, y+L*.4, z-L*.35, .034), (an*.12-.02, y+L*.65, z-L*.7, .020), (an*.15, y+L*1.05, z-L*1.0, .001)], 'fogo2' if k % 4 == 0 else 'fogo', 5, 8, .65), 'Head' if t < .55 else 'Neck')
c.poe(pelos('bb', [(V((math.sin(a)*.075, f.y-.270-.02*(k % 3), f.z+.060)), (math.sin(a)*.4, -1, .25)) for k, a in enumerate([-1.1+2.2*i/17 for i in range(18)])], 'pelo', .20, .026, seed=3), 'Head')
# espinhos nas costas e ombros, ombreiras de osso, coleira, medalhão, cinto com crânios e tanga
W = lambda p: {'Shoulder.L': .5, 'UpperArm.L': .5}
for k, (x, y, z, L) in enumerate([(.44,1.88,-.14,.30), (.58,1.78,-.16,.40), (.70,1.64,-.18,.28)]): c.par(tubo('eo', [(*P(x,y,z), .062*F), (*P(x+.10,y+L*.55,z-.06), .044*F), (*P(x+.10+.10*k*.5,y+L,z-.02), .001)], 'chifre', 7, 9, aneis=.06), W)
for k in range(6): y = 1.95-.17*k; c.poe(tubo('ec', [(*P(0,y,-.36+.02*k), .055*F), (*P(0,y+.10,-.58+.02*k), .034*F), (*P(0,y+.24,-.70+.02*k), .001)], 'chifre', 6, 8), 'Torso' if y > 1.3 else 'Body1')
c.poe(tubo('cl', [(*P(math.sin(a)*.27, 1.90-.10*max(0,math.cos(a))+.02, -.07+math.cos(a)*.25), .030*F*1.2) for a in [2*PI*k/22 for k in range(23)]], 'ouro', 7), 'Torso'); c.poe(torno('md', [(0,.026),(.045,.022),(.060,.010),(.070,.014),(.074,0)], 'ouro', 16, P(0,1.72,.345), eixo=(0,.15,1)), 'Torso'); c.poe(esfera('mj', P(0,1.72,.375), .032, 'fogo2', (1,1,.6)), 'Torso')
c.par(torno('br', [(.108*F*1.25,-.05),(.125*F*1.25,-.035),(.125*F*1.25,.035),(.100*F*1.25,.05)], 'ouro', 16, P(1.225,.975,.25), eixo=(0,-.1,1)), 'LowerArm.L'); c.par(torno('b2', [(.170*F*1.12,-.035),(.180*F*1.12,-.02),(.180*F*1.12,.02),(.170*F*1.12,.035)], 'ouro', 16, P(.76,1.38,-.11), eixo=(.78,-.62,.06)), 'UpperArm.L')
c.poe(torno('ci', [(.262*F*1.12,-.045),(.275*F*1.12,-.03),(.275*F*1.12,.03),(.262*F*1.12,.045)], 'couro', 22, P(0,1.0,-.03), (1.08,.92)), 'Body1')
for k in range(-2, 3): a = k*.55; c.poe(caveira('cv', 'osso', TM(P(math.sin(a)*.32, .90, -.03+math.cos(a)*.28), y=math.degrees(a), e=.105 if k else .15), 260, False, True), 'Body1')
c.poe(pano('tg', lambda u, v: P((u-.5)*(.36+.05*v), .97-.62*v, .26+.10*v+.02*math.cos(u*12)), 7, 8, 'couro', .010, .3, 4), 'Body1'); c.poe(pano('tt', lambda u, v: P((u-.5)*(.50+.1*v), .97-.72*v, -.30-.10*v+.02*math.cos(u*12)), 7, 8, 'couro', .010, .3, 7), 'Body1')
# pernas de bode: pelo e cascos fendidos
T = []
for k in range(80): v = rd.random(); a = rd.uniform(0, 2*PI); t = v; p0 = V((.22,.86,.0)).lerp(V((.30,.55,.13)), min(1, t*2)) if t < .5 else V((.30,.55,.13)).lerp(V((.31,.32,-.09)), (t-.5)*2); r = (.19-.10*t); T.append((V(P(p0.x+math.sin(a)*r, p0.y, p0.z+math.cos(a)*r)), (math.sin(a)*.6, -1.1, math.cos(a)*.6)))
c.par(pelos('pp', T, 'pelo', .10, .028, seed=9), 'Body1')
for s_ in (-1, 1): c.par(carne('cs', [(P(.31+s_*.045,.09,.05), .055*F, P(.31+s_*.055,.035,.15), .050*F, (.85,.8,1)), (P(.31+s_*.045,.03,.03), .05*F)], 'casco', .010, 1, 130), 'Body1')
# rabo com ponta de lança
c.poe(tubo('rb', [(*P(0,.95,-.24), .07*F), (*P(.05,.70,-.52), .062*F), (*P(.22,.45,-.80), .05*F), (*P(.48,.42,-1.0), .04*F), (*P(.70,.62,-1.08), .032*F), (*P(.74,.88,-1.05), .022*F)], 'pele', 8, 20), 'Body1'); c.poe(prisma('rp', [(-.02,0),(-.085,.02),(0,.17),(.085,.02),(.02,0)], .022, 'chifre', TM(P(.74,.86,-1.05), y=40), .006), 'Body1')
# asas de morcego
j = lambda b: V(J_[b][1]); J_ = c.J; W1, W2, W3, W4 = [j('Wing%d.L' % i) for i in (1, 2, 3, 4)]; TIP = V(P(2.55,2.55,-1.35)); LE = [W1, W2+V((0,.05,0)), W3+V((.02,.12,0)), W4+V((.03,.16,-.02)), TIP]; TR = [V(P(.26,1.05,-.30)), V(P(.80,.55,-.60)), V(P(1.45,.62,-.88)), V(P(2.05,1.10,-1.12)), TIP]
cl = lambda L, u: V(suave([tuple(x) for x in L], 41)[int(round(u*40))])
def mf(u, v): a, b = cl(LE, u), cl(TR, u); rec = .20*abs(math.sin(u*PI*4))**.8*(1 if u < .97 else 0); p = a.lerp(b, v*(1-rec*v)); return p+V((0, 0, -.10*math.sin(v*PI)*math.sin(min(1, u*1.1)*PI)))
WW = ['Wing1.L','Wing2.L','Wing3.L','Wing4.L']; c.par(pano('mb', mf, 24, 8, 'asa', .010), WW); c.par(tubo('ob', [(*x, r*F) for x, r in zip(LE, (.105,.085,.07,.05,.004))], 'carvao', 8, 22), WW)
for k, u in enumerate((.25, .5, .75)): a, b = cl(LE, u), cl(TR, u); c.par(tubo('dd', [(*a.lerp(b, t)+V((0,0,.012-.10*math.sin(t*PI)*math.sin(min(1, u*1.1)*PI))), (.045*(1-t)+.004)*F) if False else (*(a.lerp(b, t*(1.03))+V((0,0,.010-.10*math.sin(t*PI)*math.sin(min(1, u*1.1)*PI)))), (.050*(1-t)+.003)*F) for t in [i/8 for i in range(9)]], 'carvao', 6), WW)
for u, L in ((.5, .24), (.75, .20)): a = cl(LE, u); c.par(tubo('ga', [(*a, .05*F), (*(a+V((.03,L*.35,.05))), .035*F), (*(a+V((.0,L*.6,.12))), .001)], 'chifre', 6, 7), WW)
C.fecha(2048, zoom=lambda p, n, m: 1.9 if m in ('cara', 'dente') else .55 if m == 'asa' else .6 if m == 'pelo' else 1.2 if p.z > 0 else .8, extra=dict(esc=F, vira=1))

# Cavalos de guerra: n = corcel negro da caçada (fogo vermelho), p = corcel apodrecido (fogo verde). Esqueleto do cavalo do jogo (olha para +z no arquivo: 'vira').
import sys, os; A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, '..', 'combate')]
from pecas import *
F = .42
def faz(n):
    limpa(); esc.MT.clear(); N, par, L, W, g = esq('ani_cavalo'); J = {}; ix = {x.get('name'): i for i, x in enumerate(N)}
    def add(b, pai): t = W(ix[b]).translation; J[b] = (pai, (t.x*F, t.y*F, t.z*F))
    for b, p in [('Back',None),('Torso','Back'),('Torso2','Torso'),('Torso3','Torso2'),('Neck1','Torso3'),('Neck2','Neck1'),('Neck3','Neck2'),('Head','Neck3')]+[('Tail%d' % i, 'Tail%d' % (i-1) if i > 1 else 'Back') for i in range(1, 8)]: add(b, p)
    for s in '.L', '.R': [add(b+s, p and p+s) for b, p in [('FrontShoulder',None),('FrontUpperLeg','FrontShoulder'),('FrontLowerLeg','FrontUpperLeg'),('FF','FrontLowerLeg'),('BackShoulder',None),('BackLeg','BackShoulder'),('BackUpperLeg','BackLeg'),('BackLowerLeg','BackUpperLeg'),('FFB','BackLowerLeg')]]
    C = Chefe('corcel_n' if n else 'corcel_p', J); P = lambda x, y, z: (x*F, y*F, z*F); tr = lambda o, w: C.par2(o, w)
    if n: mat('couro', 0x26222a, 0x050408, 0x7a6e7c, .35, .5, 6, 'pelo', glow=(0xff4010, 5, .035)); mat('aco', 0x343644, 0x06060a, 0xb8c0d8, 1, .5, 8, 'martelado', met=.5); mat('fino', 0x6a2422, 0x18040a, 0xf09078, 1, .4, 9, met=.5); mat('fogo', 0xff5a18, brilho=1); mat('fogo2', 0xffc040, brilho=1); mat('luz', 0xff3010, brilho=1); mat('pano', 0x3a0c14, 0x0a0206, 0x8a3038, .3, .8, 8, 'pano')
    else: mat('couro', 0x6a7058, 0x161a10, 0xb0b898, .35, .7, 6, 'pelo', mancha=(0x5a2a20, .8, 4), glow=(0x50ff60, 4, .02)); mat('aco', 0x4a5a48, 0x0e140c, 0xb8c8a0, 1, .8, 8, 'martelado', met=.4, mancha=(0x7a4a22, .7, 6)); mat('fino', 0x7a5a30, 0x1e1008, 0xd8b878, 1, .6, 9, met=.4); mat('fogo', 0x50ff60, brilho=1); mat('fogo2', 0xc8ff80, brilho=1); mat('luz', 0x7aff6a, brilho=1); mat('pano', 0x3a4428, 0x0c1008, 0x90a060, .3, .9, 8, 'pano', mancha=(0x1c2410, .7, 5))
    mat('osso', 0xcabd9c, 0x3a2c20, 0xfff4dc, .9, .4, 9, mancha=(0x7a6040, .5, 5)); mat('casco', 0x1a1614, 0x040404, 0x8a7a68, .9, .4); mat('sela', 0x2c1a12, 0x0c0604, 0x7a5238, .7, .6)
    esp_ = lambda b: b[:-2]+('.R' if b.endswith('.L') else '.L') if b[-2:] in ('.L', '.R') else b
    def par_(o, w): C.poe(o, w); e = esp(o); C.poe(e, esp_(w) if isinstance(w, str) else [esp_(b) for b in w] if isinstance(w, list) else (lambda p: {esp_(k): x for k, x in w(V((-p.x, p.y, p.z))).items()}))
    q = lambda *c: [tuple(P(*x) if isinstance(x, tuple) and len(x) == 3 and i in (0, 2) else (x*F if isinstance(x, float) else x) for i, x in enumerate(t)) for t in c]
    co = carne('corpo', q(((0,2.42,-1.05), .56, (0,2.40,-.1), .53, (1,1.05,1)), ((0,2.40,-.1), .53, (0,2.38,1.0), .56, (1,1.1,1)), ((.24,2.62,-1.15), .42, (.20,2.5,-.5), .34, 's'), ((.22,2.35,1.15), .36, (.2,2.6,.8), .30, 's'), ((0,2.15,1.35), .33), ((0,2.62,1.2), .43, (0,3.15,1.72), .31), ((0,3.15,1.72), .31, (0,3.72,2.15), .235), ((0,3.72,2.15), .235, (0,4.0,2.42), .21),
        ((0,3.95,2.45), .22, (0,3.62,2.95), .145), ((0,3.62,2.95), .145, (0,3.38,3.22), .125), ((.10,3.86,2.42), .12, None, None, 's'), ((.20,4.12,2.40), .05, (.24,4.48,2.40), .02, 's'),
        ((.38,2.35,1.30), .27, (.42,1.75,1.38), .155, 's'), ((.42,1.75,1.38), .15, (.42,1.22,1.42), .115, 's'), ((.42,1.22,1.42), .115, (.42,.55,1.36), .078, 's'), ((.42,.55,1.36), .085, (.42,.30,1.44), .085, 's'),
        ((.36,2.5,-1.15), .40, (.42,1.95,-1.0), .25, 's'), ((.42,1.95,-1.0), .24, (.42,1.38,-1.72), .125, 's'), ((.42,1.38,-1.76), .125, (.42,.55,-1.80), .082, 's'), ((.42,.55,-1.80), .088, (.42,.30,-1.72), .088, 's')), 'couro', .019, 4, 5200, .004)
    def wc(p):
        l = '.L' if p.x > 0 else '.R'; bs = ['Torso', 'Torso2', 'Torso3', 'Neck1', 'Neck2', 'Neck3', 'Back']; d = {}; y, z = p.y/F, p.z/F; ax = abs(p.x)/F
        SG = dict(Back=((0,2.6,-1.5),(0,2.6,-.9)), Torso=((0,2.5,-.8),(0,2.5,-.1)), Torso2=((0,2.5,.0),(0,2.5,.8)), Torso3=((0,2.5,.95),(0,2.7,1.3)), Neck1=((0,2.85,1.45),(0,3.1,1.7)), Neck2=((0,3.2,1.75),(0,3.6,2.05)), Neck3=((0,3.7,2.1),(0,3.95,2.35)), Head=((0,4.0,2.5),(0,3.4,3.2)))
        if z < 2.25: SG.pop('Head')
        elif y > 3.2 and z > 2.5: return {'Head': 1}
        if y < 2.45 and ax > .12:
            if z > .6: SG.update({'FrontUpperLeg'+l: ((.42,2.15,1.36),(.42,1.35,1.40)), 'FrontLowerLeg'+l: ((.42,1.1,1.41),(.42,.55,1.37)), 'FF'+l: ((.42,.36,1.42),(.42,.1,1.45))})
            elif z < -.4: SG.update({'BackLeg'+l: ((.40,2.6,-1.2),(.42,2.25,-1.0)), 'BackUpperLeg'+l: ((.42,2.05,-1.0),(.42,1.45,-1.7)), 'BackLowerLeg'+l: ((.42,1.25,-1.8),(.42,.55,-1.8)), 'FFB'+l: ((.42,.36,-1.74),(.42,.1,-1.7))})
        for b, (a, e) in SG.items(): a, e = V(P(*a)), V(P(*e)); v = e-a; t = max(0, min(1, (p-a).dot(v)/v.length_squared)); r = (.22 if 'Torso' in b or b == 'Back' else .10 if 'Neck' in b else .03); d[b] = 1/(max(.012, (p-a-v*t).length-r)+.03)**3.2
        return d
    C.poe(co, wc); pv = lambda *a: V(P(*a))
    # crânio à mostra, olhos, dentes, testeira com chifre
    k = carne('cr', q(((0,4.03,2.62), .185, (0,3.80,2.90), .13, (1.02,.8,1)), ((0,3.78,2.93), .125, (0,3.50,3.24), .085, (1.1,.85,1)), ((.15,3.93,2.68), .055, (.09,3.72,2.95), .045, 's')), 'osso', .012, 2, 800); cx = junta([esfera('x', P(s*.17,3.90,2.74), .062*F, 'osso', (1,1,1.3)) for s in (-1, 1)]+[esfera('x', P(s*.055,3.52,3.33), .035*F, 'osso', (1,1.5,1)) for s in (-1, 1)]); ativo(k); b = k.modifiers.new('b', 'BOOLEAN'); b.object = cx; b.operation = 'DIFFERENCE'; b.solver = 'EXACT'; bpy.ops.object.modifier_apply(modifier='b'); bpy.data.objects.remove(cx); k.data.materials.clear(); k.data.materials.append(MT['osso']); [setattr(f, 'material_index', 0) for f in k.data.polygons]; C.poe(k, 'Head')
    for s in (-1, 1):
        C.poe(esfera('ol', P(s*.150,3.90,2.735), .040*F, 'luz'), 'Head')
        for i in range(5): z = 3.24-.075*i; C.poe(tubo('de', [(*P(s*(.055+.012*i), 3.41+.075*i, z), .018*F), (*P(s*(.055+.012*i), 3.35+.07*i, z-.02), .014*F)], 'osso', 4), 'Head')
        C.poe(tubo('rd', [(*P(s*.13,3.55,3.05), .018*F), (*P(s*.22,3.6,2.5), .020*F), (*P(s*.30,3.3,1.7), .020*F), (*P(s*.22,3.15,.85), .018*F)], 'sela', 5, 10), wc)
    C.poe(prisma('te', [(-.13,.20),(.13,.20),(.16,.02),(.07,-.30),(0,-.38),(-.07,-.30),(-.16,.02)], .05, 'aco', Matrix.Translation(P(0,4.02,2.80))@Matrix.Rotation(math.radians(-50), 4, 'X')@Matrix.Scale(F, 4), .02), 'Head'); C.poe(tubo('cf', [(*P(0,4.06,2.84), .07*F), (*P(0,4.38,3.08), .045*F), (*P(0,4.80,3.30), .002)], 'fino', 7, 12, aneis=.07), 'Head')
    # barda: placas no pescoço, peito, garupa, sela e manta
    for i in range(6): t = i/5; y, z = 2.98+.86*t, 1.42+.78*t; M = Matrix.Translation(P(0, y, z))@Matrix.Rotation(math.radians(40), 4, 'X'); r = (.42-.16*t)*F; o = C2 = None; S = [(-.10*F, r*.92, r*1.04), (.10*F, r*.98, r*1.10)]; o = loft_(S, 'aco', 14, (95, 265), .012, M); C.poe(o, wc); C.poe(tubo('fb', [(*(M@V((math.sin(a)*S[0][1], S[0][0], math.cos(a)*S[0][2]))), .010) for a in [math.radians(95+170*j/14) for j in range(15)]], 'fino', 4), wc)
    pe = loft_([(-.36*F, .52*F, .36*F), (0, .60*F, .44*F), (.30*F, .52*F, .40*F)], 'aco', 18, (-88, 88), .014, Matrix.Translation(P(0,2.35,1.22))@Matrix.Rotation(math.radians(-14), 4, 'X')); C.poe(pe, lambda p: {'Torso3': .5, 'Torso2': .5}); C.poe(caveira('cv', 'fino', Matrix.Translation(P(0,2.12,1.60))@Matrix.Rotation(math.radians(-8), 4, 'X')@Matrix.Scale(.42*F, 4), 420, True, True, .03), lambda p: {'Torso3': .5, 'Torso2': .5})
    for k in range(5): a = math.radians(-64+32*k); C.poe(tubo('ep', [(*P(math.sin(a)*.58, 2.62, 1.20+math.cos(a)*.42), .045*F), (*P(math.sin(a)*.82, 2.78, 1.24+math.cos(a)*.72), .002)], 'osso', 5), lambda p: {'Torso3': .5, 'Torso2': .5})
    C.poe(pano('mt', lambda u, v: P(math.sin(math.radians(-108+216*u))*(.64+.12*sm(.35,.8,v)+.02*math.sin(u*40)), 2.42+math.cos(math.radians(-108+216*u))*(.67+.06*sm(.4,.8,v)), .52-1.95*v), 18, 10, 'pano', .010, 0, 3), wc)
    for zz, r1, r2 in ((.52,.65,.68), (-1.43,.77,.74)): C.poe(tubo('bm', [(*P(math.sin(a)*r1, 2.42+math.cos(a)*r2, zz), .012) for a in [math.radians(-108+216*k/18) for k in range(19)]], 'fino', 4), wc)
    par_(loft_([(-.30*F, .40*F, .34*F), (.0, .44*F, .40*F), (.24*F, .36*F, .34*F)], 'aco', 12, (5, 175), .012, Matrix.Translation(P(.20,2.52,-1.12))@Matrix.Rotation(math.radians(-10), 4, 'X')), wc)
    C.poe(carne('sl', q(((0,3.02,-.32), .17, (0,2.98,.18), .17, (1.7,.6,1)), ((0,3.08,-.42), .10, (0,3.30,-.50), .08, (2.2,1,.7)), ((0,3.08,.30), .08, (0,3.28,.36), .055, (1.5,1,.8))), 'sela', .018, 2, 420), 'Torso2')
    # cascos, chamas dos cascos, crina e cauda de fogo
    for (x, z, b) in ((.42, 1.44, 'FF.L'), (.42, -1.72, 'FFB.L')):
        par_(torno('ca', [(.02,.0),(.150*F,.0),(.135*F,.12*F),(.10*F,.25*F),(.02,.27*F)], 'casco', 12, P(x, .02, z)), b)
        for k in range(7): a = 2*PI*k/7; par_(tubo('fc', [(*P(x+math.sin(a)*.10, .24, z+math.cos(a)*.10), .045*F), (*P(x+math.sin(a)*.19, .42+.05*(k % 2), z-.05+math.cos(a)*.19), .050*F), (*P(x+math.sin(a)*.16, .66+.12*(k % 3), z-.18+math.cos(a)*.14), .002)], 'fogo' if k % 3 else 'fogo2', 5, 6, .7), b)
    rd = random.Random(2)
    for k in range(26): t = k/25; y, z = 3.02+1.22*t, 1.22+1.10*t; L_ = rd.uniform(.55, .95); s = rd.uniform(-.16, .16); C.poe(tubo('cn', [(*P(s*.4, y+.10, z-.08), .07*F), (*P(s, y+.10+L_*.42, z-.18-L_*.35), .085*F), (*P(s*1.4-.05, y+.05+L_*.62, z-.22-L_*.75), .05*F), (*P(s*1.2, y+.12+L_*.95, z-.2-L_*1.15), .002)], 'fogo2' if k % 4 == 0 else 'fogo', 5, 8, .6), wc)
    TP = [J['Tail%d' % i][1] for i in range(1, 8)]
    for k in range(9): a = 2*PI*k/9; r = [.02, .06, .11, .14, .15, .13, .05]; C.poe(tubo('rb', [(p[0]+math.sin(a+i*.4)*r[i]*.9*F*1.4, p[1]+math.cos(a+i*.4)*r[i]*F*.6, p[2]+math.cos(a+i*.4)*r[i]*F-.02*i*(k % 2)*F, [.05,.075,.085,.085,.07,.05,.002][i]*F) for i, p in enumerate(TP)], 'fogo2' if k % 4 == 0 else 'fogo', 5, 14, .7), ['Tail%d' % i for i in range(1, 8)])
    C.fecha(extra=dict(esc=F, vira=1))
def loft_(S, m, n, arco, esp_, M):
    a0, a1 = [math.radians(x) for x in arco]; bm = bmesh.new(); R = [[bm.verts.new(b_(M@V((math.sin(a)*rx, y, math.cos(a)*rz)))) for a in [a0+(a1-a0)*i/n for i in range(n+1)]] for y, rx, rz in S]
    for A_, Z in zip(R, R[1:]):
        for i in range(n): bm.faces.new((A_[i], A_[i+1], Z[i+1], Z[i]))
    o = obj('lf', bm, m); return mods(o, ('SOLIDIFY', dict(thickness=esp_, offset=0)))
for a in (sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['n', 'p']): faz(a == 'n')

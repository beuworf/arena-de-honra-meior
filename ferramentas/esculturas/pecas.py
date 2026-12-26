# Peças para chefes humanos (e armaduras): corpo esculpido, couraça, ombreiras, elmos, capas e armas, encaixadas nas juntas do esqueleto.
from esc import *
import esc
from urso_med import esq
BASE = dict(orc='ini_orc_m', elfa='ini_elf_f', hum='herois_f', homem='herois_m')
def ossos(q):
    N, par, L, W, g = esq(BASE[q]); o = {}; PA = dict(Hips=None, Spine='Hips', Chest='Spine', UpperChest='Chest', Neck='UpperChest', Head='Neck')
    for s in ('Left', 'Right'): PA.update({s+'Shoulder':'UpperChest', s+'UpperArm':s+'Shoulder', s+'LowerArm':s+'UpperArm', s+'Hand':s+'LowerArm', s+'UpperLeg':'Hips', s+'LowerLeg':s+'UpperLeg', s+'Foot':s+'LowerLeg', s+'Toes':s+'Foot'})
    ix = {x.get('name'): i for i, x in enumerate(N)}
    for b, p in PA.items(): t = W(ix[b]).translation; o[b] = (p, (-t.x, t.y, -t.z))
    return o
def sm(a, b, x): t = max(0, min(1, (x-a)/(b-a))); return t*t*(3-2*t)
class Hum(Chefe):
    def __init__(s, nome, base='orc'):
        limpa(); esc.MT.clear(); super().__init__(nome, ossos(base)); j = lambda b: V(s.J[b][1]); s.j = j; s.UA, s.LA, s.HA, s.UL, s.LL, s.FO, s.TO = [j('Left'+b) for b in ('UpperArm','LowerArm','Hand','UpperLeg','LowerLeg','Foot','Toes')]; s.HI, s.SP, s.CH, s.UC, s.NE, s.HD = [j(b) for b in ('Hips','Spine','Chest','UpperChest','Neck','Head')]
        s.MB = Matrix(((0, 1, 0, 0), (-1, 0, 0, s.UA.y), (0, 0, 1, s.UA.z), (0, 0, 0, 1)))   # braço: y local = x do autor; x local = para baixo
        h = s.HA; s.MW = Matrix(((1, 0, 0, h.x+.093), (0, 0, -1, h.y-.022), (0, 1, 0, h.z), (0, 0, 0, 1)))   # arma na mão esquerda do modelo: y local = lâmina
        s.MWR = ESP@s.MW@ESP
    def wb(s, p, saia=0):
        """peso do corpo inteiro na pose em T"""
        lado = 'Left' if p.x >= 0 else 'Right'; ax = abs(p.x); d = {}; T = [('Hips', -9), ('Spine', s.SP.y+.01), ('Chest', s.CH.y+.02), ('UpperChest', s.UC.y), ('Neck', s.NE.y+.005), ('Head', s.HD.y+.035)]
        def add(k, w):
            if w > 0: d[k] = d.get(k, 0)+w
        br = sm(s.UA.x-.075, s.UA.x+.055, ax)*sm(s.UA.y-.27, s.UA.y-.12, p.y)
        if p.y > s.UA.y+.02 and ax < s.UA.x: br *= .6
        om = (1-br)*sm(.05, s.UA.x-.03, ax)*sm(s.UA.y-.12, s.UA.y-.02, p.y)*(1-sm(s.NE.y+.03, s.NE.y+.08, p.y))*.55; pe = (1-sm(s.HI.y-.13, s.HI.y+.05, p.y)) if br < .5 else 0; tr = 1-br-om
        if br: 
            c1 = sm(s.LA.x-.05, s.LA.x+.05, ax); c2 = sm(s.HA.x-.035, s.HA.x+.03, ax); add(lado+'UpperArm', br*(1-c1)); add(lado+'LowerArm', br*c1*(1-c2)); add(lado+'Hand', br*c1*c2)
        add(lado+'Shoulder', om)
        if pe and tr > 0:
            k = sm(s.LL.y+.06, s.LL.y-.05, p.y) if False else 1-sm(s.LL.y-.055, s.LL.y+.055, p.y); f = 1-sm(s.FO.y+.0, s.FO.y+.07, p.y); to = sm(s.TO.z-.04, s.TO.z+.02, p.z)*f; e = .5+.5*sm(-.05, .05, p.x)*2-.5; e = sm(-.055, .055, p.x)
            if saia: k *= saia; f = 0
            for L, w in (('Left', e), ('Right', 1-e)): add(L+'UpperLeg', tr*pe*w*(1-k)); add(L+'LowerLeg', tr*pe*w*k*(1-f)); add(L+'Foot', tr*pe*w*k*f*(1-to)); add(L+'Toes', tr*pe*w*k*f*to)
        t = tr*(1-pe)
        for i, (b, y) in enumerate(T):
            a = 1 if i == 0 else sm(y-.05, y+.05, p.y); z = sm(T[i+1][1]-.05, T[i+1][1]+.05, p.y) if i+1 < len(T) else 0; add(b, t*a*(1-z))
        return d
    def v(s, o, w=None): return s.poe(o, w or s.wb)
    def vp(s, o, w=None): return s.par(o, w or s.wb)
    # ---- corpo
    def corpo(s, m, b=1, partes='TBPN', tris=5200, vox=.0145, fem=0, rug=0, mao=True, magro=0):
        u, l, h, ul, ll, fo, to = s.UA, s.LA, s.HA, s.UL, s.LL, s.FO, s.TO; k = b; q = 1-.35*magro; L = []; y0 = s.HI.y; yc = s.UC.y; dz = -.012
        if 'T' in partes:
            L += [((.055, y0+.0, dz), .115*k*q, (-.055, y0+.0, dz), .115*k*q, (1.05, .9, .85)), ((0, y0+.05, dz), .118*k*q, (0, s.CH.y, dz), .125*k*q, (1.1, 1, .82)), ((.085, yc-.03, dz), .135*k*q, (-.085, yc-.03, dz), .135*k*q, (1, 1.05, .86)), ((.10, yc+.05, dz-.01), .115*k*q, (-.10, yc+.05, dz-.01), .115*k*q, (1, 1, .9)),
                  ((.12, yc-.02, dz-.05), .085*k*q, (.09, s.CH.y-.02, dz-.02), .07*k*q, 's'), ((.05, s.NE.y+.01, -.045), .062*k, (.15, s.UA.y+.035, -.05), .062*k*q, 's')]
            L += [((.085, yc+.03, .068), .072*k, (.15, yc+.065, .035), .055*k, (1, .85, .7), 's')] if not fem else [((.078, yc-.012, .078), .07*k, None, None, (1, 1, .95), 's')]
            if not fem and not magro: L += [((.035, s.CH.y+.06-.062*i, .084-.004*i), .034*k, None, None, (1, .85, .7), 's') for i in range(4)]+[((.10, s.CH.y-.0-.05*i, .045), .035*k, None, None, 's') for i in range(3)]
        if 'N' in partes: L += [((0, s.NE.y-.02, -.045), .068*k*(1-.25*fem), (0, s.HD.y+.05, -.02), .060*k**.5*(1-.2*fem))]
        if 'B' in partes:
            a = 1-.3*fem-.25*magro; L += [((u.x+.015, u.y+.008, u.z), .088*k*a, (u.x+.09, u.y-.002, u.z), .068*k*a, 's'), ((u.x+.06, u.y, u.z), .062*k*a, (l.x-.04, l.y, l.z), .050*k*a, 's'), ((u.x+.12, u.y+.006, u.z+.026), .046*k*a, (l.x-.07, l.y, l.z+.012), .032*k*a, 's'), ((u.x+.11, u.y-.004, u.z-.03), .046*k*a, (l.x-.06, l.y, l.z-.012), .033*k*a, 's'),
                  ((l.x-.03, l.y, l.z), .050*k*a, (l.x+.075, l.y, l.z+.006), .058*k*a, 's'), ((l.x+.075, l.y, l.z+.006), .057*k*a, (h.x-.01, h.y, h.z), .036*k*a, (1, .95, 1.05), 's')]
        if 'M' in partes or ('B' in partes and mao): s.punho(m, b*(1-.2*fem))
        if 'P' in partes:
            ox = .022; a = 1-.25*magro; L += [((ul.x+ox*.8, ul.y-.07, ul.z), .108*k*a, (ul.x+ox, ll.y+.13, ll.z+.02), .072*k*a, 's'), ((ul.x+ox+.03, ul.y-.12, ul.z+.03), .07*k*a, (ul.x+ox+.012, ll.y+.12, ll.z+.045), .046*k*a, 's'), ((ul.x+ox, ll.y+.12, ll.z+.02), .068*k*a, (ll.x+ox*.6, ll.y-.02, ll.z+.018), .058*k*a, 's'), ((ll.x+ox*.6, ll.y-.02, ll.z+.01), .056*k*a, (ll.x+ox*.6, ll.y-.12, ll.z-.012), .064*k*a, 's'), ((ll.x+ox*.6, ll.y-.12, ll.z-.012), .063*k*a, (fo.x+ox*.3, fo.y+.05, fo.z+.005), .040*k*a, 's'),
                  ]+([((fo.x+ox*.3, fo.y-.01, fo.z-.01), .048*k, (to.x+ox*.5, to.y+.028, to.z+.05), .042*k, (1.05, .72, 1), 's')] if 'p' in partes else [])
        if L: return s.v(carne('corpo', L, m, vox, 4, tris, rug))
    def punho(s, m, b=1):
        h = s.HA; c = [((h.x+.0, h.y, h.z), .038*b, (h.x+.075, h.y+.006, h.z+.004), .046*b, (1, .8, 1.05))]
        for i in range(4): z = h.z+.040*b-.027*b*i; c += [((h.x+.095, h.y+.008, z), .0175*b, (h.x+.128, h.y-.014, z), .0175*b), ((h.x+.128, h.y-.014, z), .017*b, (h.x+.108, h.y-.05, z), .016*b)]
        c += [((h.x+.04, h.y-.01, h.z+.045*b), .020*b, (h.x+.085, h.y-.045, h.z+.052*b), .017*b)]; o = carne('punho', c, m, .0085, 1, 420); return s.par(o, 'LeftHand')
    # ---- formas de armadura
    def loft(s, secs, m, n=20, arco=(-180, 180), esp=.012, M=None, rel=None, fecha=None, bis=0):
        """secs = [(y, rx, rz, cx, cz)] em volta de y; ângulo 0 = frente; rel(a,y) = soma ao raio"""
        a0, a1 = [math.radians(x) for x in arco]; ch = arco[1]-arco[0] >= 359.9; k = n if ch else n+1; bm = bmesh.new(); R = []; B = []
        for q in secs:
            y, rx, rz = q[:3]; cx = q[3] if len(q) > 3 else 0; cz = q[4] if len(q) > 4 else 0; L = []; P = []
            for i in range(k):
                a = a0+(a1-a0)*i/n; e = rel(a, y) if rel else 0; p = V((cx+math.sin(a)*(rx+e), y, cz+math.cos(a)*(rz+e))); p = M@p if M else p; P.append(p); L.append(bm.verts.new(b_(p)))
            R.append(L); B.append(P)
        for A, Z in zip(R, R[1:]):
            for i in range(n): bm.faces.new((A[i], A[(i+1) % k], Z[(i+1) % k], Z[i]))
        o = obj('loft', bm, m); s.bordas = B; s.fch = ch
        if esp: mods(o, ('SOLIDIFY', dict(thickness=esp, offset=0)))
        return o
    def friso(s, i, m, r=.009, n=5):
        P = s.bordas[i]; P = P+[P[0]] if s.fch else P; return tubo('fr', [(*p, r) for p in P], m, n)
    def frisoL(s, lado, m, r=.009, n=5): return tubo('fr', [(*L[lado], r) for L in s.bordas], m, n)
    def couraca(s, m, tr, b=1, fem=0, abd=True, y1=None):
        yc = s.UC.y; k = b; S = [(s.SP.y-.01, .150*k, .128*k, 0, -.005), (s.CH.y-.03, .146*k, .130*k, 0, -.005), (s.CH.y+.05, .172*k, .146*k, 0, -.006), (yc-.03, .196*k, .158*k, 0, -.008), (yc+.03, .206*k, .160*k, 0, -.010), (yc+.09, .196*k, .148*k, 0, -.018), (yc+.145, .158*k, .125*k, 0, -.03), (yc+.185, .105*k, .098*k, 0, -.04)]
        def rel(a, y):
            f = max(0, math.cos(a)); e = 0; q = abs(math.sin(a)); w = math.exp(-((q-.42)/.26)**2)*(f > 0)
            if fem: e += .050*w*math.exp(-((y-yc+.012)/.058)**2)
            else: e += .026*w*sm(yc-.075, yc-.03, y)*(1-sm(yc+.06, yc+.12, y)); e -= .010*math.exp(-(q/.07)**2)*sm(yc-.12, yc-.05, y)*(f > 0)
            if abd and not fem and y < yc-.06: e += .008*math.sin((y-s.SP.y)*2*PI/.062)*math.exp(-((q-.24)/.2)**2)*(f > 0)
            return e
        n = 9; S2 = [tuple(x) for x in suave(S, 22)]; o = s.v(s.loft(S2, m, 30, esp=.014, rel=rel)); s.v(s.friso(0, tr, .012)); s.v(s.friso(-1, tr, .012)); return o
    def saia(s, m, tr, n=9, y0=None, comp=.30, b=1, r=.165, abre=.05, linhas=1, ponta=.03, seed=0, esp=.012, vao=None, larg=1.12):
        """tiras/placas penduradas na cintura"""
        y0 = y0 if y0 is not None else s.HI.y+.05; rd = random.Random(seed)
        for li in range(linhas):
            for i in range(n):
                a = 2*PI*(i+.5*li)/n
                if vao and abs(math.degrees(math.atan2(math.sin(a), math.cos(a)))) < vao: continue
                R = (r+.012*li)*b; w = math.pi*R/n*larg; c = comp*(1-.38*li)*rd.uniform(.94, 1.06); M = Matrix.Rotation(a, 4, 'Y'); pol = [(-w, 0), (w, 0), (w*1.06, -c+ponta), (0, -c), (-w*1.06, -c+ponta)]; cv = lambda x, y, z, R=R, c=c: (x, y0+y, math.sqrt(max(1e-6, (R*1.0)**2-min(x*x, R*R*.8)))*.92+z+abre*(-y/c)**1.3); f = lambda p: s.wb(p, .25)
                s.poe(prisma('tira', pol, esp, m, M, .004, curva=cv), f)
                if tr: s.poe(prisma('bar', [(-w*1.03, -c+ponta+.022), (0, -c+.022), (w*1.03, -c+ponta+.022), (w*1.06, -c+ponta), (0, -c-.002), (-w*1.06, -c+ponta)], esp*1.7, tr, M, .003, curva=cv), f)
    def cinto(s, m, fiv=None, y=None, b=1, r=.160, h=.055, tipo='placa'):
        y = y or s.HI.y+.075; S = [(y-h/2, r*b, r*.86*b, 0, -.008), (y-h*.4, (r+.009)*b, (r*.86+.009)*b, 0, -.008), (y+h*.4, (r+.009)*b, (r*.86+.009)*b, 0, -.008), (y+h/2, r*b, r*.86*b, 0, -.008)]; s.v(s.loft(S, m, 24, esp=.010))
        if fiv: s.poe(poe(torno('fiv', [(.0, .022), (.030, .020), (.046, .010), (.054, .012), (.058, 0), (.05, -.01)], fiv, 14), TM((0, y, (r*.86+.012)*b), x=90)), 'Hips')
    def ombreira(s, m, tr, b=1, cam=3, esp=None, r=.125, alto=0, w=None, liso=False, pux=0):
        """ombreira em camadas; devolve o centro"""
        c = V((s.UA.x+.035+pux, s.UA.y+.03+alto, s.UA.z+.002)); w = w or {'LeftUpperArm': .30, 'LeftShoulder': .70}; W = lambda p: w
        for i in range(cam):
            R = r*b*(1-.10*i); q = TM(c+V((.030*i*b, -.028*i*b, 0)), z=-38-15*i); S = [(math.sin(t)*R*1.02, math.cos(t)*R*1.18) for t in (1.62, 1.42, 1.15, .85, .5, .2, .02)] if i == 0 else [(R*1.06, -.03*b), (R*1.05, .01*b), (R*.98, .045*b)]
            o = s.loft([(y, x, x*1.08) for x, y in S], m, 18, (-180, 180) if i == 0 else (-5, 185), .012, q); s.par(o, W); f = s.friso(0, tr, .010*b) if tr else None
            if f: s.par(f, W)
        return c
    def espinho(s, p, d, c, r, m, w, n=6, curva=0): p, d = V(p), V(d).normalized(); s.par(tubo('esp', [(*p, r), (*(p+d*c*.5+V((0, curva*.4, 0))), r*.66), (*(p+d*c+V((0, curva, 0))), .001)], m, n, 6), w)
    def bracal(s, m, tr, b=1, x0=None, x1=None, r=(.062, .050), n=14, nerv=True):
        x0 = x0 or s.LA.x+.025; x1 = x1 or s.HA.x-.012; S = [(x0+(x1-x0)*t, (r[0]+(r[1]-r[0])*t+.010*math.sin(t*PI))*b, (r[0]+(r[1]-r[0])*t+.012*math.sin(t*PI))*b, 0, (s.LA.z-s.UA.z)+(s.HA.z-s.LA.z)*t) for t in (0, .12, .3, .5, .7, .88, 1)]; s.par(s.loft(S, m, n, esp=.010, M=s.MB), 'LeftLowerArm')
        if tr: s.par(s.friso(0, tr, .009*b), 'LeftLowerArm'); s.par(s.friso(-1, tr, .009*b), 'LeftLowerArm')
    def cotoveleira(s, m, b=1, r=.062): s.par(esfera('cot', (s.LA.x, s.LA.y, s.LA.z-.022), r*b, m, (.95, 1, .75)), ['LeftUpperArm', 'LeftLowerArm'])
    def braco_malha(s, m, tr, b=1):
        S = [(s.UA.x+.06, .080*b, .080*b), (s.UA.x+.12, .078*b, .080*b), (s.LA.x-.07, .064*b, .066*b), (s.LA.x-.035, .066*b, .068*b)]; s.vp(s.loft(S, m, 14, esp=.01, M=s.MB)); tr and s.vp(s.friso(-1, tr, .008))
    def coxote(s, m, tr, b=1):
        x = s.UL.x+.024; S = [(s.UL.y-.13, .112*b, .112*b, x, .002), (s.UL.y-.2, .106*b, .110*b, x, .006), (s.LL.y+.14, .084*b, .090*b, x, s.LL.z+.02), (s.LL.y+.075, .080*b, .084*b, x, s.LL.z+.02)]; s.vp(s.loft(S, m, 16, esp=.011)); tr and s.vp(s.friso(-1, tr, .009)); tr and s.vp(s.friso(0, tr, .009))
    def joelheira(s, m, tr, b=1, bico=.05):
        x = s.LL.x+.016; p = V((x, s.LL.y+.01, s.LL.z+.062*b)); s.par(carne('jo', [((p.x, p.y, p.z), .056*b, None, None, (1, 1.15, .6)), ((p.x, p.y+.02, p.z+.02), .03*b, (p.x, p.y+.06+bico, p.z+.035), .008)], m, .010, 2, 220), {'LeftLowerLeg': .5, 'LeftUpperLeg': .5}.__getitem__ if False else (lambda q: {'LeftLowerLeg': .5, 'LeftUpperLeg': .5}))
    def greva(s, m, tr, b=1, bota=None):
        x = s.LL.x+.014; f = s.FO; S = [(s.LL.y-.03, .070*b, .072*b, x, s.LL.z+.008), (s.LL.y-.09, .076*b, .080*b, x, s.LL.z-.004), (s.LL.y-.17, .073*b, .078*b, x, s.LL.z-.010), (f.y+.14, .054*b, .058*b, f.x+.008, f.z+.008), (f.y+.055, .052*b, .056*b, f.x+.006, f.z+.006)]; rel = lambda a, y: .010*math.exp(-(math.sin(a)/.18)**2)*(math.cos(a) > 0); s.par(s.loft([tuple(q) for q in suave(S, 9)], m, 16, esp=.011, rel=rel), 'LeftLowerLeg')
        if tr: s.par(s.friso(0, tr, .010*b), 'LeftLowerLeg'); s.par(s.friso(-1, tr, .009*b), 'LeftLowerLeg')
        s.sapato(bota or m, tr, b)
    def sapato(s, m, tr=None, b=1, ponta=.0):
        f, t = s.FO, s.TO; x = f.x+.007; o = carne('sap', [((x, f.y-.005, f.z-.005), .052*b, (x+.004, f.y-.012, f.z+.07), .050*b, (1, .85, 1)), ((x+.004, f.y-.018, f.z+.08), .048*b, (x+.008, t.y+.024, t.z+.062+ponta), .034*b, (1.12, .72, 1)), ((x, f.y+.04, f.z), .046*b, (x, f.y, f.z), .05*b)], m, .0115, 2, 420); s.par(o, s.wb)
        if tr:
            for i in range(3): z = f.z+.065+.03*i; s.par(tubo('tx', [(x-.052*b, .018, z, .007), (x-.035*b, .058-.008*i, z, .008), (x+.006, .074-.012*i, z, .009), (x+.045*b, .058-.008*i, z, .008), (x+.062*b, .018, z, .007)], tr, 4), 'LeftFoot')
    def capa(s, m, tr=None, y1=.10, larg=.24, abre=.34, dob=5, rasgo=0, fund=-.155, b=1, seed=1, nu=20, nv=12, gola=True, amp=.028):
        y0 = s.UA.y+.055
        def f(u, v):
            a = (u-.5)*2; w = larg+(abre-larg)*v**.8; y = y0-.02*abs(a)**2-(y0-y1)*v; z = fund*b*sm(-.02, .16, v)-.055-.10*v**1.5+.05*abs(a)**3*(1-v*.4); z += math.cos(a*PI*dob)*amp*(.25+.75*v); return (a*w, y, z)
        W = lambda p: s.wcapa(p); s.poe(pano('capa', f, nu, nv, m, .010, rasgo, seed), W)
        if tr: s.poe(tubo('bc', [(*f(i/nu, 0), .013) for i in range(nu+1)], tr, 5), W)
        if tr and not rasgo: s.poe(tubo('bb', [(*f(i/nu, 1), .009) for i in range(nu+1)], tr, 4), W)
        return f
    def wcapa(s, p):
        v = max(0, min(1, (s.UA.y+.05-p.y)/(s.UA.y-.1))); e = sm(-.16, .16, p.x); a, h, l = (1-v)**1.4, 0, 0; h = sm(.25, .55, v)*(1-.55*sm(.6, 1, v)); l = sm(.55, 1, v)*.62; d = {'UpperChest': a, 'Chest': .35*math.exp(-((v-.3)/.15)**2), 'Hips': h, 'LeftUpperLeg': l*e*.75, 'RightUpperLeg': l*(1-e)*.75, 'LeftLowerLeg': l*e*.25, 'RightLowerLeg': l*(1-e)*.25}; return {k: x for k, x in d.items() if x > 0}
    def manto(s, m, b=1, n=90, comp=.13, r=.030, seed=3, larg=.24, y=0, frente=True, corte=.75):
        """gola de pele em volta dos ombros"""
        rd = random.Random(seed); P = []
        for i in range(n):
            a = rd.uniform(0, 2*PI); f = math.cos(a); k = rd.uniform(.45, 1)
            if not frente and f > corte: continue
            p = V((math.sin(a)*larg*b*k, s.UA.y+.095*b-.10*b*k**2+y-(.05*b*max(0, f)*k), f*.150*b*k-.035)); P.append((p, (math.sin(a)*1.0, -.55, f*.8)))
        s.poe(pelos('manto', P, m, comp*b, r*b, seed=seed), lambda p: {'UpperChest': .62, ('Left' if p.x > 0 else 'Right')+'Shoulder': .38} if abs(p.x) > .07 else 'UpperChest' and {'UpperChest': 1})
    # ---- cabeças
    def rosto(s, m, olho=None, b=1, barba=None, sobr=None, tris=1500, bravo=1, orelha=1, nariz=1, cz=0, jaw=1):
        """rosto esculpido; centro na altura dos olhos"""
        c = s.HD+V((0, .105, .012+cz)); s.fc = c; k = b; A = lambda x, y, z: (c.x+x*k, c.y+y*k, c.z+z*k)
        L = [(A(0,.045,-.02), .098*k, A(0,.03,.0), .092*k, (.92,1.02,1.05)), (A(0,-.035,.028), .068*k, A(0,-.012,.03), .074*k, (.92,1,.95)), (A(.03,-.085,.045), .030*k*jaw, A(.052,-.055,.0), .030*k*jaw, 's'), (A(0,-.092,.065), .026*k*jaw, None, None, (1.3,.85,.9)), (A(.045,.022,.072), .017*k, A(.012,.016,.090), .013*k, 's'), (A(.050,-.022,.058), .024*k, None, None, 's'),
             (A(0,.010,.088), .011*k*nariz, A(0,-.026,.110), .0145*k*nariz), (A(.012,-.030,.097), .010*k*nariz, None, None, 's'), (A(.012,-.056,.083), .011*k, A(0,-.054,.088), .011*k, (1,.6,1), 's'), (A(.010,-.070,.080), .011*k, None, None, (1.2,.6,1), 's'), (A(0,.075,.055), .045*k, None, None, (1.3,.8,.8))]
        if orelha: L += [(A(.088,.0,-.012), .018*k, A(.098,.022*orelha,-.024), .012*k, (.5,1.3,1), 's')]
        o = carne('rosto', L, m, .0085*k, 2, 100000); cx = junta([esfera('x', A(sg*.032,-.002,.095), .0165*k, m, (1.25,.75,1.2)) for sg in (-1, 1)]); ativo(o); q = o.modifiers.new('b', 'BOOLEAN'); q.object = cx; q.operation = 'DIFFERENCE'; q.solver = 'EXACT'; bpy.ops.object.modifier_apply(modifier='b'); bpy.data.objects.remove(cx); mods(o, ('SMOOTH', dict(factor=.35, iterations=1)), ('DECIMATE', dict(ratio=min(1, tris/(len(o.data.polygons)*2)))))
        o.data.materials.clear(); o.data.materials.append(MT[m]); [setattr(f, 'material_index', 0) for f in o.data.polygons]; [setattr(f, 'use_smooth', True) for f in o.data.polygons]; s.poe(o, 'Head')
        if olho:
            for sg in (-1, 1): s.poe(esfera('olho', A(sg*.032,-.002,.074), .0145*k, olho), 'Head')
        if sobr:
            for sg in (-1, 1): s.poe(tubo('so', [(*A(sg*.008,.016,.100), .008*k), (*A(sg*.035,.028,.092), .010*k), (*A(sg*.066,.030,.062), .004*k)], sobr, 5), 'Head')
        return A
    def barba(s, m, comp=.22, larg=.085, b=1, tranca=False, seed=2, n=46, big=True):
        c = s.fc; rd = random.Random(seed); P = []
        L = [((c.x, c.y-.085*b, c.z+.055), .050*b, (c.x, c.y-.085*b-comp*.55, c.z+.075), .045*b, (larg/.06, 1, .8)), ((c.x, c.y-.085*b-comp*.5, c.z+.075), .042*b, (c.x, c.y-.085*b-comp, c.z+.07), .010), ((c.x+.055*b, c.y-.035*b, c.z+.03), .026*b, (c.x+.045*b, c.y-.10*b, c.z+.055), .035*b, 's')]
        def w(p): t = sm(c.y-.10*b, c.y-.10*b-.12, p.y) if False else 1-sm(c.y-.26*b, c.y-.12*b, p.y); return {'Head': 1-.45*t, 'UpperChest': .45*t} if t > 0 else {'Head': 1}
        s.poe(carne('barba', L, m, .012, 2, 700, .008), w)
        for i in range(n): a = rd.uniform(-1.3, 1.3); v = rd.random(); P.append((V((c.x+math.sin(a)*(.075*(1-v)+.02)*b*larg/.085, c.y-.06*b-v*comp*.8, c.z+.055+math.cos(a)*.040*b)), (math.sin(a)*.45, -1.5, .35)))
        s.poe(pelos('bb', P, m, .085*b, .017*b, seed=seed, jit=.25), w)
        if big:
            for sg in (-1, 1): s.poe(tubo('bg', [(c.x+sg*.006, c.y-.040*b, c.z+.100*b, .012*b), (c.x+sg*.035*b, c.y-.050*b, c.z+.092*b, .015*b), (c.x+sg*.062*b, c.y-.085*b, c.z+.072*b, .010*b), (c.x+sg*.070*b, c.y-.15*b, c.z+.075*b, .002)], m, 6, 9), 'Head')
    def chifre(s, p, pts, m, r=.035, w='Head', aneis=.06, n=8, seg=12):
        P = [V(p)+V(q) for q in pts]; N = len(P)-1; s.par(tubo('ch', [(*q, max(.002, r*(1-(i/N)**1.4))) for i, q in enumerate(P)], m, n, seg, aneis=aneis), w)
    # ---- armas (y local = ponta; x local = fio)
    def haste(s, m, y0, y1, r=.016, M=None, tr=None, w='LeftHand'):
        M = M or s.MW; s.poe(poe(tubo('ha', [(0, y0+(y1-y0)*t, 0, r*(1+.06*(i % 2))) for i, t in enumerate([k/7 for k in range(8)])], m, 8), M), w)
        if tr:
            for y in (y0, y1): s.poe(poe(torno('an', [(r*.9, y-.02), (r*1.55, y-.012), (r*1.55, y+.012), (r*.9, y+.02)], tr, 10), M), w)
    def lam(s, pol, m, esp=.03, M=None, fio=None, w='LeftHand', bis=.008):
        """lâmina: polígono (x,y) mais grosso no meio"""
        M = M or s.MW; o = prisma('lam', pol, esp, m, None, bis); s.poe(poe(o, M), w); return o
    def lamina(s, eixo, m, M=None, w='LeftHand', esp=.02):
        """espada: [(y, meia largura, desvio x)] com vinco central"""
        M = M or s.MW; bm = bmesh.new(); R = []
        for y, h, dx in eixo: R.append([bm.verts.new(b_(V(p))) for p in ((dx-h, y, 0), (dx, y, esp*min(1, h/.02)), (dx+h, y, 0), (dx, y, -esp*min(1, h/.02)))])
        for a, b in zip(R, R[1:]):
            for i in range(4): bm.faces.new((a[i], a[(i+1) % 4], b[(i+1) % 4], b[i]))
        bm.faces.new(R[0]); bm.faces.new(R[-1]); o = obj('lamina', bm, m, False); s.poe(poe(o, M), w)
    # ---- esqueleto
    def esqueleto(s, m, b=1, cost=True, pes=True, tris=1):
        u, l, h, ul, ll, fo, to = s.UA, s.LA, s.HA, s.UL, s.LL, s.FO, s.TO; ys = s.SP.y
        for i in range(11): y = s.HI.y+.06+.058*i; s.v(carne('vt', [((0, y, -.05), .024*b, None, None, (1.25, .8, 1)), ((0, y-.004, -.07), .013*b, (0, y-.016, -.105), .006*b)], m, .010, 1, 70))
        s.poe(carne('bacia', [((.03, s.HI.y+.02, -.03), .045*b, (.105, s.HI.y+.055, -.01), .045*b, (1, 1, .7), 's'), ((.09, s.HI.y+.0, .015), .032*b, (.02, s.HI.y-.055, .04), .024*b, 's'), ((0, s.HI.y+.02, -.05), .045*b)], m, .012, 2, 420), 'Hips')
        if cost:
            for i in range(6):
                y = s.UC.y+.10-.052*i; w = (.115+.022*min(i, 3)-.012*max(0, i-3))*b; s.vp(tubo('co', [(.018, y+.012, -.062, .012*b), (w*.75, y+.018, -.075, .012*b), (w, y-.004, -.01, .012*b), (w*.72, y-.030, .066, .011*b), (.022, y-.042+.008*i*.4, .088, .010*b)][:5 if i < 5 else 4], m, 5, 10, .75))
            s.v(prisma('est', [(-.022, .08), (.022, .08), (.018, -.06), (0, -.13), (-.018, -.06)], .018, m, TM((0, s.UC.y, .090), x=6), .005)); s.vp(tubo('cl', [(.015, s.NE.y-.035, .055, .013*b), (.09, s.NE.y-.02, .035, .012*b), (u.x+.01, u.y+.045, u.z+.02, .015*b)], m, 6, 7)); s.vp(prisma('esc', [(-.05, .06), (.045, .055), (.01, -.09), (-.01, -.09)], .014, m, TM((.105, s.UC.y+.05, -.105), y=12), .005))
        o = lambda L, w, t=170: s.par(carne('os', L, m, .010, 1, t), w); k = b
        o([((u.x+.005, u.y, u.z), .034*k, (u.x+.05, u.y, u.z), .020*k), ((u.x+.05, u.y, u.z), .019*k, (l.x-.03, l.y, l.z), .017*k), ((l.x-.02, l.y, l.z), .027*k, None, None, (.9, .9, 1.2))], 'LeftUpperArm'); o([((l.x+.02, l.y+.010, l.z), .021*k, (h.x-.03, h.y+.010, h.z), .014*k), ((l.x+.02, l.y-.014, l.z), .017*k, (h.x-.03, h.y-.012, h.z), .013*k), ((h.x-.015, h.y, h.z), .023*k)], 'LeftLowerArm')
        s.punho(m, b*.86); o([((ul.x+.01, ul.y-.015, ul.z), .038*k), ((ul.x+.03, ul.y-.035, ul.z), .026*k, (ll.x+.012, ll.y+.05, ll.z), .021*k), ((ll.x+.012, ll.y+.035, ll.z+.004), .038*k, None, None, (1.2, .8, 1))], 'LeftUpperLeg'); o([((ll.x+.012, ll.y+.0, ll.z+.036), .024*k), ((ll.x+.010, ll.y-.03, ll.z+.004), .032*k, (fo.x+.004, fo.y+.05, fo.z), .018*k), ((ll.x+.034, ll.y-.05, ll.z-.02), .010*k, (fo.x+.022, fo.y+.04, fo.z-.005), .011*k)], 'LeftLowerLeg')
        if pes:
            o([((fo.x, fo.y-.005, fo.z-.02), .034*k, (fo.x+.004, fo.y-.02, fo.z+.06), .024*k, (1, .8, 1))], 'LeftFoot', 90)
            for i in range(4): x = to.x-.024+.018*i; s.par(tubo('dd', [(fo.x+.004-.012+.008*i, fo.y-.02, fo.z+.06, .011*k), (x, .026, to.z+.01, .010*k), (x+.004*i, .008, to.z+.075-.008*i, .004)], m, 5, 5), s.wb)
    def cranio(s, m, olho=None, b=1, tris=900, canino=0, mand=True):
        M = TM((0, s.HD.y-.012, s.HD.z-.002), x=4, e=.232*b); s.poe(caveira('cr', m, M, tris, mand, True, canino), 'Head'); s.fc = s.HD+V((0, .105*b, .012)); s.MC = M
        if olho:
            for sg in (-1, 1): s.poe(esfera('ol', M@V((sg*.122, .475, .33)), .013*b, olho), 'Head')
    def trapos(s, m, n=16, r=.17, y0=None, comp=.6, b=1, seed=1, larg=1.5, abre=.10, rasgo=.35, saia=.55, vao=0, cam=1):
        """saia de farrapos: tiras de pano sobrepostas"""
        y0 = y0 or s.HI.y+.06; rd = random.Random(seed)
        for li in range(cam):
            for i in range(n):
                a0 = 2*PI*(i+.5*li)/n; g = math.degrees(math.atan2(math.sin(a0), math.cos(a0)))
                if vao and abs(g) < vao: continue
                w = PI/n*larg; c = comp*rd.uniform(.72, 1.05)*(1-.25*li); R = (r+.014*li+.006*(i % 2))*b; f0 = rd.uniform(0, 6)
                def f(u, v, a0=a0, w=w, c=c, R=R, f0=f0): a = a0+(u-.5)*2*w*(1-.35*v); q = R+abre*v**1.2+.016*math.sin(v*7+f0+u*3)*v; return (math.sin(a)*q, y0-c*v, math.cos(a)*q*.90)
                s.poe(pano('tr', f, 3, 7, m, .008, rasgo, seed*50+i+li*20), lambda p: s.wb(p, saia))
    def lingua(s, p, h, r, m, w, seed=0, n=6):
        """língua de fogo esculpida"""
        rd = random.Random(seed); p = V(p); k = rd.uniform(-1, 1); q = rd.uniform(-1, 1); s.poe(tubo('fg', [(*p, r*.7), (*(p+V((k*r*.5, h*.25, q*r*.3))), r), (*(p+V((-k*r*.9, h*.6, -q*r*.4))), r*.55), (*(p+V((k*r*.6, h, q*r*.3))), .001)], m, n, 7, .7), w)

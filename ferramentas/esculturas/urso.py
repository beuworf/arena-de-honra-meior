# Animações próprias do Jack homem-urso (escultura chefe_fera.json, corpo padrão com as medidas do urso). Rodar depois do fera.py: python3 urso.py
# Eixos do autor: x = esquerda do boneco, y = cima, z = frente. Tronco = giro somado ao repouso curvado do modelo; braços e pernas por alvos (IK).
import sys, os, json, math, struct, base64; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'animacoes', 'combate'))
import anima; from anima import V, Q, rot, base, ik, curva, B22, FPS, REPO
J_ = json.load(open(os.path.join(REPO, 'modelos', 'chefe_fera.json')))['J']; fx = lambda q: Q((q.w, -q.x, q.y, -q.z)); fv = lambda v: V((-v.x, v.y, -v.z))
T, RL, RG, P, X0 = {}, {}, {}, {}, {}; CV = dict(Hips=0, Spine=10, Chest=20, UpperChest=30, Neck=16, Head=4, LeftShoulder=16, RightShoulder=16)   # repouso curvado (graus para a frente)
for n, p_, x, y, z in J_: X0[n] = fv(V((x, y, z))); P[n] = J_[p_][0] if p_ >= 0 else None; T[n] = X0[n]-X0[P[n]] if P[n] else X0[n]; RG[n] = rot(0, CV.get(n, 0), 0); RL[n] = Q()
AP, PX = .82, X0['LeftFoot'].y; X0H = X0['Hips']+V((0, -.07, -.06)); PT = T['LeftToes'].z   # pés um pouco mais juntos que no urso antigo; quadril mais baixo (joelho dobrado)
PAD = dict(q=(0,0,0), qr=(0,0,0), t=(0,0,0), c=(0,0,0), y=0, gir=0, g=(0,0), m=(.72,.78,.50), md=(-.15,-.93,.35), mp=(-.55,-.15,-.8), o=(-.72,.78,.50), od=(.15,-.93,.35), op=(.55,-.15,-.8),
    pe=(.62,0,-.20), pd=(-.62,0,-.20), pea=(12,0), pda=(-12,0), cot=(0,0))
LAG = dict(q=-.012, qr=-.02, t=-.004, c=.02, md=.018, od=.018, mp=.012, op=.012)
def orto(F, pn):
    F = F.normalized(); pn = (pn-F*pn.dot(F)); pn = pn.normalized() if pn.length > 1e-3 else V((0,-1,0)); return F, pn, F.cross(pn)
def pose(c):
    G, X = {}, {}; hr = rot(*c['qr']); Y = V((0, c['y'], 0)); G['Hips'] = hr@RG['Hips']; X['Hips'] = X0H+V(c['q'])+Y
    ps = 'Hips'; tr = c['t']; ac = 0
    for b, k in (('Spine',.3),('Chest',.35),('UpperChest',.35)):
        ac += k; G[b] = hr@rot(tr[0]*ac, tr[1]*ac, tr[2]*ac)@RG[b]; X[b] = X[ps]+G[ps]@T[b]; ps = b
    pt = G['UpperChest']; tq = hr@rot(*tr); olha = rot(*c['c'])
    G['Neck'] = tq.slerp(olha, .55)@RG['Neck']; X['Neck'] = X[ps]+pt@T['Neck']; X['Head'] = X['Neck']+G['Neck']@T['Head']; G['Head'] = tq.slerp(olha, .92)@RG['Head']
    for s, a, d, p_, gi in (('Left','m','md','mp',0),('Right','o','od','op',1)):
        sg = 1 if s == 'Left' else -1; L1, L2 = T[s+'LowerArm'].length, T[s+'Hand'].length; al = V(c[a])+Y; j0 = X['UpperChest']+pt@T[s+'Shoulder']
        r = tq.inverted()@(al-j0); up = max(-.2, min(.6, (r.y+.35)*.42)); fw = max(-.35, min(.5, (r.z-.35)*.45+(-sg*r.x+.5)*.25)); gs = c['g'][gi]
        G[s+'Shoulder'] = tq@Q(V((0,1,0)), -sg*fw*.6)@Q(V((0,0,1)), sg*(up+gs*.3))@RG[s+'Shoulder']; X[s+'Shoulder'] = j0; sh = j0+G[s+'Shoulder']@T[s+'UpperArm']; X[s+'UpperArm'] = sh
        polo = tq@V((sg*(.75+c['cot'][gi]), -.25, -.75)); el, pu = ik(sh, al, L1, L2, polo); X[s+'LowerArm'], X[s+'Hand'] = el, pu; u = (el-sh).normalized(); A = (pu-el).normalized()
        F = V(c[d]).normalized(); ang = A.angle(F); lim = 1.15
        if ang > lim: F = Q(F.cross(A).normalized(), ang-lim)@F
        mao = base(*orto(F, V(c[p_])))@base(*orto(V((sg,0,0)), V((0,-1,0)))).inverted()
        def mont(dv, e, dr, e0): e = (e-dv*e.dot(dv)).normalized(); f = (e0-dr*e0.dot(dr)).normalized(); return base(dv, e, dv.cross(e))@base(dr, f, dr.cross(f)).inverted()
        b0 = V((0,-sg,0)); bend = u.cross(A); bend = bend.normalized() if bend.length > 1e-2 else tq@V((0,1,0)); G[s+'UpperArm'] = mont(u, bend, T[s+'LowerArm'].normalized(), b0)
        r1 = T[s+'Hand'].normalized(); fa = mont(A, bend, r1, b0); tw = fa.inverted()@mao; ta = 2*math.atan2(V((tw.x,tw.y,tw.z)).dot(r1), tw.w); ta = (ta+math.pi)%(2*math.pi)-math.pi
        G[s+'LowerArm'] = fa@Q(r1, max(-1.4, min(1.4, ta*.6))); G[s+'Hand'] = mao
    for s, k, ka in (('Left','pe','pea'),('Right','pd','pda')):
        sg = 1 if s == 'Left' else -1; L1, L2 = T[s+'LowerLeg'].length, T[s+'Foot'].length; hp = X['Hips']+G['Hips']@T[s+'UpperLeg']; y, pp = c[ka]; fr = rot(y, pp)
        al = V((c[k][0]*AP, c[k][1]+PX, c[k][2]-.05))+Y
        if pp > 0 and c[k][1] < .15: al = V((c[k][0]*AP, c[k][1]+X0[s+'Toes'].y, c[k][2]-.05+PT))+Y-fr@T[s+'Toes']
        kn, an = ik(hp, al, L1, L2, rot(y*.6)@V((sg*.45, .1, 1))); X[s+'UpperLeg'], X[s+'LowerLeg'], X[s+'Foot'] = hp, kn, an; u = (kn-hp).normalized(); A = (an-kn).normalized(); f1 = fr@V((1,0,0)); la = u.cross(A)
        la = f1 if la.length < .05 else la.normalized()*(1 if la.dot(f1) > 0 else -1)
        def mp(dv, e, dr): e = (e-dv*e.dot(dv)).normalized(); r = V((1,0,0)); r = (r-dr*r.dot(dr)).normalized(); return base(dv, e, dv.cross(e))@base(dr, r, dr.cross(r)).inverted()
        G[s+'UpperLeg'] = mp(u, la, T[s+'LowerLeg'].normalized()); G[s+'LowerLeg'] = mp(A, la, T[s+'Foot'].normalized()); G[s+'Foot'] = fr; G[s+'Toes'] = fr@rot(0, -min(40, max(0, pp))) if c[k][1] < .15 else fr@rot(0, 12)
    if c['gir']:
        R0 = rot(c['gir']); G = {b: R0@g for b, g in G.items()}; X = {b: R0@x for b, x in X.items()}
    return G, X
def amostra(f, dur, ti, t0=0):
    n = int(round(dur*FPS))+1; q, h, ant, S = [], [], {}, []
    for i in range(n):
        c = {**PAD, **f(min(i/FPS, dur))}; G, X = pose(c); S.append((G, X))
        for b in B22:
            pa = P[b]; r = fx((G[pa].inverted()@G[b]) if pa in G else G[b]); r.normalize()
            if b in ant and ant[b].dot(r) < 0: r.negate()
            ant[b] = r; q += [max(-32767, min(32767, round(a*32767))) for a in (r.x, r.y, r.z, r.w)]
        d = fv(X['Hips']-X0['Hips']); h += [d.x, d.y, d.z]
    return dict(d=round(dur, 4), n=n, b=B22, q=base64.b64encode(struct.pack('<%dh'%len(q), *q)).decode(), h=base64.b64encode(struct.pack('<%df'%len(h), *h)).decode(), i=[t0, ti])
def chaves(ks):
    cur = dict(PAD); K = {c: [] for c in PAD}
    for k in ks:
        cur = {**cur, **k[1]}
        for c in PAD: v = cur[c]; K[c].append((k[0], tuple(v) if isinstance(v, tuple) else (v,), len(k) > 2))
    fim = ks[-1][0]
    def f(t):
        o = {}
        for c in PAD: v = curva(K[c], t-LAG.get(c, 0) if 0 < t < fim-1e-4 else t); o[c] = v if len(v) > 1 else v[0]
        return o
    return f
def j(*a, **k):
    o = {}
    for d in (*a, k): o.update(d)
    return o
def esp(d):   # espelha uma pose
    tr = dict(m='o', o='m', md='od', od='md', mp='op', op='mp', pe='pd', pd='pe', pea='pda', pda='pea'); o = {}
    for k, v in d.items():
        if k in ('m','o','md','od','mp','op','pe','pd','q'): v = (-v[0], v[1], v[2])
        elif k in ('pea','pda'): v = (-v[0], v[1])
        elif k in ('qr','t','c'): v = (-v[0], v[1], -v[2])
        elif k in ('g','cot'): v = (v[1], v[0])
        elif k == 'gir': v = -v
        o[tr.get(k, k)] = v
    return o
C = {}; S, Co, PI = math.sin, math.cos, math.pi
def g(n, ks, ti, t0=0): C[n] = amostra(chaves(ks), ks[-1][0], ti, t0)
def lp(n, f, dur): C[n] = amostra(lambda t: f(2*PI*t/dur), dur, dur*.5)
# ---------- bases
def idle(a):
    r = S(a); r2 = S(a-.7); l = S(a*1)   # respira fundo e troca o peso
    return dict(q=(.035*Co(a), -.03-.02*r, 0), qr=(2*Co(a), 0, 1.5*Co(a)), t=(-3*Co(a), -4-3.5*r, -2*Co(a)), c=(5*Co(a+.5), 3-2*r2, 3*Co(a)), g=(.25+.25*r, .25+.25*r), m=(.74, .80+.03*r, .50+.03*r2), o=(-.76, .80+.03*r2, .47+.03*r))
lp('idle', idle, 3.4)
def anda(a, passo=.34, sob=.17):
    def pe(f):   # f=0..1: 0-.58 no chão indo para trás, resto no ar
        f %= 1
        if f < .6: u = f/.6; return passo*(1-2*u), 0, 0 if u < .75 else (u-.75)*110
        u = (f-.6)/.4; e = u*u*(3-2*u); return -passo+2*passo*e, sob*S(PI*u), 26*(1-u)-14*u
    f = a/(2*PI); zl, yl, al = pe(f); zr, yr, ar = pe(f+.5); w = Co(a)
    return dict(q=(.07*Co(a-1.9), -.05+.035*Co(2*a-.6), .04), qr=(9*w, 3, 5*Co(a-1.9)), t=(-15*w, 4+2*Co(2*a), -5*Co(a-1.9)), c=(3*w, 4, -2*Co(a-1.9)), g=(.2,.2), pe=(.52, yl, -.16+zl), pd=(-.52, yr, -.16+zr), pea=(8, al), pda=(-8, ar),
        m=(.74-.04*w, .82+.05*abs(w), .52-.36*w), o=(-.74-.04*w, .82+.05*abs(w), .52+.36*w), md=(-.15, -.9, .35-.35*w), od=(.15, -.9, .35+.35*w))
lp('walk', anda, 1.15); lp('walkBack', lambda a: {**anda(-a, .24, .12), 't': (8*Co(a), -6, 0)}, 1.2)
def galope(a, k=1.0, zf=.30, zt=-.85, som=.36):   # de quatro: traseiras empurram, corpo estica, patas da frente caem e puxam
    def leg(f, zf, zt, al, som=.42):
        f %= 1
        if f < som: u = f/som; return zf+(zt-zf)*u, 0, u
        u = (f-som)/(1-som); e = u*u*(3-2*u); return zt+(zf-zt)*e, al*S(PI*u)**.8, -u
    f = a/(2*PI); H = lambda d: leg(f+d, zf, zt, .34*k, som); M = lambda d: leg(f+d, zf+1.12, zt+1.17, .40*k, som)
    zl, yl, ul = H(.02); zr, yr, ur = H(-.06); ml, wl, vl = M(.52); mr, wr, vr = M(.44); s, c = S(a-.3), Co(a-.3)
    pata = lambda v: (-.95, .3) if v < 0 else (-.25-.6*v, .95-.9*v)
    return dict(q=(0, -.20+.10*k*S(a+2.2), .02), qr=(0, 16+15*k*c, 0), t=(0, 6-19*k*c, 0), c=(0, 4-6*k*c, 0), pe=(.44, yl, -.20+zl), pd=(-.44, yr, -.20+zr), pea=(4, 45*ul if ul > 0 else 40), pda=(-4, 45*ur if ur > 0 else 40),
        m=(.40, .16+wl, ml), o=(-.40, .16+wr, mr), md=(0, *pata(vl)), od=(0, *pata(vr)), mp=(0, -.6, -.8), op=(0, -.6, -.8), g=(.3,.3))
trote = lambda a: galope(a, .62, .34, -.64, .5)   # passada longa no ritmo da velocidade dele no jogo (4,6 m/s): as patas não escorregam
lp('sprint', trote, .98); lp('jog', trote, .98)
def lado(a, d):
    w = Co(a); u = S(a); f = lambda q: max(0, S(a+q))
    return dict(q=(.10*d*u, -.08+.03*Co(2*a), 0), qr=(0, 3, 5*d*u), t=(0, 2, -5*d*u), c=(0, 2, 0), pe=(.60+.17*d*w, .15*f(PI/2*(1 if d > 0 else 3)), -.18), pd=(-.60+.17*d*Co(a+PI), .15*f(PI/2*(3 if d > 0 else 1)), -.18), g=(.3,.3), m=(.82, .86+.04*u, .55), o=(-.82, .86-.04*u, .55))
lp('strafeL', lambda a: lado(a, 1), .95); lp('strafeR', lambda a: lado(a, -1), .95)
def cansa(a):
    r = S(a); return dict(q=(.0, -.30-.02*r, -.02), qr=(6, 10, 3), t=(6, 16-5*r, 4), c=(4, 26-6*S(a-.6), 5), m=(.52, .17, .92), md=(0, -.5, .86), mp=(0, -.86, -.5), o=(-.70, .52+.03*r, .62), od=(.2, -.95, .2), g=(.3+.4*r, .1+.4*r), pe=(.66, 0, -.10), pd=(-.66, 0, -.34), pda=(-16, 18))
lp('crouchIdle', cansa, 1.5)
# ---------- golpes (o segundo número = instante do impacto)
CHAO = dict(m=(.74,.80,.50), o=(-.74,.80,.50), md=(-.15,-.93,.35), od=(.15,-.93,.35), mp=(-.55,-.15,-.8), op=(.55,-.15,-.8)); FIM = j(CHAO, q=(0,-.03,0), qr=(0,0,0), t=(0,-4,0), c=(0,3,0), g=(.25,.25), pe=(.62,0,-.20), pd=(-.62,0,-.20), pea=(12,0), pda=(-12,0), y=0, gir=0)
# patada larga com a direita: gira o corpo inteiro atrás da pata
PAT = [(0, j(FIM)), (.20, j(q=(-.08,-.10,-.10), qr=(-20,-2,-4), t=(-26,-8,-6), c=(6,2,0), o=(-1.32,1.45,-.32), od=(-.75,.55,-.35), op=(.3,-.1,.95), m=(.62,.95,.80), md=(-.5,-.3,.8), g=(.2,.8), pe=(.60,0,.12), pea=(6,0), pd=(-.66,0,-.42), pda=(-38,0))),
    (.42, dict(q=(-.12,-.14,-.14), qr=(-26,-3,-5), t=(-32,-10,-8), o=(-1.36,1.62,-.42))), (.54, dict(q=(.02,-.14,.10), qr=(0,6,0), t=(2,8,0), o=(-.72,1.30,1.22), od=(.15,-.05,1), op=(.98,-.1,-.1), m=(.80,.90,.25), pda=(-30,20))),
    (.62, dict(q=(.10,-.17,.16), qr=(20,9,4), t=(26,14,6), c=(-4,4,0), o=(.42,.98,1.30), od=(.85,-.25,.45), op=(.45,-.1,-.9), m=(.98,.80,-.12), md=(.3,-.9,-.3), pda=(-18,34))), (.76, dict(qr=(27,9,5), t=(36,15,8), o=(.92,.74,.72), od=(.8,-.6,-.1))), (.92, dict(qr=(25,8,4), t=(32,13,7))), (1.45, FIM)]
g('uPatD', PAT, .60); g('uPatE', [(t, esp(d)) for t, d in PAT], .60)
# garras: rasga de cima para baixo na diagonal, passo à frente
GAR = [(0, j(FIM)), (.16, j(q=(-.04,-.02,-.10), qr=(-12,-6,-3), t=(-16,-16,-10), c=(4,8,0), o=(-.92,2.32,.10), od=(-.1,.9,-.45), op=(0,.45,.9), m=(.80,.98,.62), md=(-.2,-.4,.9), g=(.1,1), pe=(.58,0,.05), pd=(-.62,0,-.38), pda=(-26,8))), (.30, dict(q=(-.05,0,-.13), t=(-20,-20,-12), o=(-.90,2.42,-.05))),
    (.39, dict(q=(.02,-.14,.14), qr=(6,10,2), t=(6,10,2), o=(-.42,1.62,1.32), od=(.1,-.1,1), op=(.1,-.95,-.1), pda=(-22,24))), (.46, dict(q=(.06,-.24,.20), qr=(14,16,4), t=(20,22,8), c=(-2,-4,0), o=(.12,.72,1.22), od=(.35,-.9,.2), op=(.3,-.2,-.9), m=(.92,.86,.0), md=(.2,-.9,-.3))), (.60, dict(q=(.06,-.26,.20), qr=(16,17,4), t=(24,24,9), o=(.34,.46,.82), od=(.3,-.9,-.3))), (1.12, FIM)]
g('uGarD', GAR, .42); g('uGarE', [(t, esp(d)) for t, d in GAR], .42)
# tesoura: as duas garras abertas fecham na frente
g('uGarX', [(0, FIM), (.20, dict(q=(0,.02,-.12), qr=(0,-10,0), t=(0,-22,0), c=(0,10,0), m=(1.42,1.98,-.05), md=(.75,.6,.1), mp=(-.2,.1,.95), o=(-1.42,1.98,-.05), od=(-.75,.6,.1), op=(.2,.1,.95), g=(.8,.8), pe=(.60,0,.08), pd=(-.64,0,-.38), pda=(-24,10))), (.34, dict(t=(0,-26,0), m=(1.44,2.06,-.15), o=(-1.44,2.06,-.15))),
    (.46, dict(q=(0,-.20,.20), qr=(0,14,0), t=(0,18,0), c=(0,-4,0), m=(.22,1.22,1.42), md=(-.5,-.4,.8), mp=(-.8,-.3,-.5), o=(-.22,1.12,1.42), od=(.5,-.4,.8), op=(.8,-.3,-.5), pda=(-20,26))), (.54, dict(q=(0,-.27,.20), t=(0,25,0), m=(-.36,.80,1.12), md=(-.9,-.4,-.1), mp=(-.1,-.1,-1), o=(.36,.66,1.08), od=(.9,-.4,-.1), op=(.1,-.1,-1))), (.72, dict(t=(0,26,0))), (1.30, FIM)], .48)
# esmagar: empina, sobe as duas patas e cai com o peso todo no chão
ALTO = dict(m=(.62,2.72,-.02), md=(-.1,.8,-.6), mp=(0,.6,.8), o=(-.62,2.72,-.02), od=(.1,.8,-.6), op=(0,.6,.8))
BATE = dict(m=(.46,.17,1.10), md=(-.1,-.35,.93), mp=(0,-.93,-.35), o=(-.46,.17,1.10), od=(.1,-.35,.93), op=(0,-.93,-.35))
g('uEsmaga', [(0, FIM), (.22, dict(q=(0,-.24,-.04), qr=(0,8,0), t=(0,14,0), c=(0,2,0), m=(.70,.50,.62), o=(-.70,.50,.62), g=(0,0))), (.62, j(ALTO, q=(0,.10,-.06), qr=(0,-22,0), t=(0,-34,0), c=(0,-2,0), g=(1,1), pe=(.60,0,-.14), pd=(-.60,0,-.14), pea=(12,12), pda=(-12,12))), (.86, dict(q=(0,.12,-.08), qr=(0,-24,0), t=(0,-38,0), c=(0,0,0), m=(.60,2.78,-.14), o=(-.60,2.78,-.14))),
    (.94, dict(q=(0,-.10,.10), qr=(0,2,0), t=(0,-4,0), m=(.52,1.75,1.20), md=(0,.1,1), mp=(0,-1,.1), o=(-.52,1.75,1.20), od=(0,.1,1), op=(0,-1,.1), pea=(12,4), pda=(-12,4))), (1.0, j(BATE, q=(0,-.32,.16), qr=(0,24,0), t=(0,20,0), c=(0,-6,0), g=(0,0), pea=(12,16), pda=(-12,16))), (1.10, dict(q=(0,-.36,.16), t=(0,24,0))), (1.45, dict(q=(0,-.33,.15), t=(0,21,0), c=(0,2,0))), (2.05, FIM)], 1.0)
# rugido: enche o peito, abre os braços e treme a cabeça
RG_ = [(0, FIM), (.22, dict(q=(0,-.20,-.02), qr=(0,8,0), t=(0,18,0), c=(0,22,0), m=(.52,.70,.72), o=(-.52,.70,.72), g=(0,0))), (.55, dict(q=(0,.05,.02), qr=(0,-12,0), t=(0,-26,0), c=(0,-26,0), m=(1.36,1.46,.18), md=(.6,.2,.75), mp=(-.3,.1,.95), o=(-1.36,1.46,.18), od=(-.6,.2,.75), op=(.3,.1,.95), g=(.9,.9), pe=(.72,0,-.10), pd=(-.72,0,-.24)))]
for i in range(8): RG_.append((.62+i*.085, dict(c=(7*(-1)**i, -24+2*(i%2), 5*(-1)**i), t=(2*(-1)**i, -27-(i%2)*2, 0), m=(1.38+.03*(i%2), 1.48+.04*(i%2), .20), o=(-1.38-.03*(i%2), 1.48+.04*(i%2), .20))))
g('uRugido', RG_+[(1.75, FIM)], .60)
# salto: agacha, voa encolhido e cai esmagando com as quatro patas
VOO = dict(pe=(.50,.42,-.10), pd=(-.50,.36,-.22), pea=(8,30), pda=(-8,38))
g('uSalto', [(0, FIM), (.30, dict(q=(0,-.40,-.10), qr=(0,14,0), t=(0,16,0), c=(0,-8,0), m=(.72,.42,-.05), md=(0,-.7,-.7), mp=(0,.7,-.7), o=(-.72,.42,-.05), od=(0,-.7,-.7), op=(0,.7,-.7), g=(0,0))), (.66, dict(q=(0,-.44,-.08), t=(0,19,0), pea=(12,8), pda=(-12,8))),
    (.80, j(VOO, y=.75, q=(0,.06,.10), qr=(0,-6,0), t=(0,-18,0), c=(0,6,0), m=(.72,2.45,.40), md=(0,.9,.3), mp=(0,-.3,.9), o=(-.72,2.45,.40), od=(0,.9,.3), op=(0,-.3,.9), g=(1,1), pe=(.52,.10,-.45), pd=(-.52,.05,-.55))), (.98, j(VOO, ALTO, y=1.25, q=(0,0,0), qr=(0,-14,0), t=(0,-30,0), c=(0,12,0))), (1.13, dict(y=.62, qr=(0,-4,0), t=(0,-12,0), m=(.56,2.30,.85), md=(0,.5,.85), mp=(0,-.85,.5), o=(-.56,2.30,.85), od=(0,.5,.85), op=(0,-.85,.5), pe=(.56,.20,.0), pd=(-.56,.20,-.05), pea=(10,5), pda=(-10,5))),
    (1.25, j(BATE, y=0, q=(0,-.36,.14), qr=(0,24,0), t=(0,22,0), c=(0,-8,0), g=(0,0), pe=(.62,0,-.12), pd=(-.62,0,-.12), pea=(14,10), pda=(-14,10))), (1.36, dict(q=(0,-.42,.14), t=(0,27,0))), (1.75, dict(q=(0,-.36,.12), t=(0,22,0), c=(0,2,0))), (2.35, FIM)], 1.25)
# investida: raspa o chão com a pata, abaixa a cabeça e dispara de quatro
QUA = dict(m=(.44,.17,1.02), md=(0,-.4,.92), mp=(0,-.92,-.4), o=(-.44,.17,1.02), od=(0,-.4,.92), op=(0,-.92,-.4))
ks = [(0, FIM), (.20, j(QUA, q=(0,-.26,.0), qr=(0,22,0), t=(0,16,0), c=(0,10,0), g=(0,0))), (.32, dict(o=(-.46,.42,1.18), od=(0,-.6,.8))), (.44, dict(o=(-.46,.16,.62), od=(0,-.8,.5))), (.54, dict(o=(-.46,.40,1.18), od=(0,-.6,.8))), (.66, dict(o=(-.46,.16,.72), q=(0,-.36,-.14), qr=(0,20,0), t=(0,20,0), c=(0,-4,0))), (.80, dict(q=(0,-.38,-.18), o=(-.44,.17,.92)))]
for k in range(12):   # corrida: duas passadas de galope dentro do bote
    a = 2*PI*(k/12*2)+PI*1.1; ks.append((.82+k*.035, {**PAD, **galope(a), 'y': .06}))
ks += [(1.28, j(QUA, q=(0,-.30,.02), qr=(0,18,0), t=(0,16,0), c=(0,0,0), y=0, pe=(.58,0,-.02), pd=(-.58,0,.02), pea=(10,-6), pda=(-10,-6))), (1.40, dict(q=(0,-.34,-.04), t=(0,20,0))), (1.95, FIM)]
g('uInveste', ks, .80)
# apanhou / morte / transformação
g('hit', [(0, FIM), (.07, dict(q=(.04,-.05,-.12), qr=(8,-5,3), t=(14,-12,6), c=(-14,-4,-8), m=(.90,.98,.40), o=(-.88,.90,.30))), (.18, dict(q=(.03,-.08,-.10), t=(10,-8,4), c=(-9,2,-5))), (.42, FIM)], .1)
g('death', [(0, FIM), (.25, dict(q=(0,.02,-.12), qr=(0,-14,4), t=(8,-24,6), c=(10,-24,6), m=(1.10,1.55,.40), md=(.5,.6,.6), o=(-1.12,1.40,.25), od=(-.5,.6,.6), g=(.8,.8))), (.80, dict(q=(.02,.0,-.14), t=(6,-20,8), c=(-6,-18,-8), m=(1.0,1.30,.55), o=(-1.0,1.25,.45))), (1.15, dict(q=(.04,-.52,-.02), qr=(4,8,6), t=(4,10,6), c=(6,24,6), m=(.60,.42,.72), md=(0,-.8,.6), o=(-.62,.40,.70), od=(0,-.8,.6), g=(0,0), pea=(14,30), pda=(-14,30))), (1.40, dict(q=(.04,-.56,.02), t=(4,16,6))),
    (1.85, j(q=(.05,-.74,.30), qr=(0,52,8), t=(6,10,8), c=(16,56,12), m=(.86,.14,1.15), md=(.2,-.1,.95), mp=(0,-1,0), o=(-.70,.12,1.42), od=(-.1,-.1,1), op=(0,-1,0), pe=(.60,0,-.62), pd=(-.62,0,-.70), pea=(20,70), pda=(-20,70))), (2.0, dict(q=(.05,-.79,.32), qr=(0,56,8), c=(18,60,14))), (2.4, dict(q=(.05,-.78,.32)))], .5)
g('uSurge', [(0, dict(q=(0,-.62,.05), qr=(0,24,0), t=(0,30,0), c=(0,40,0), m=(.40,.17,.70), md=(0,-.4,.92), mp=(0,-.92,-.4), o=(-.40,.17,.70), od=(0,-.4,.92), op=(0,-.92,-.4), pea=(12,30), pda=(-12,30))), (.5, dict(q=(0,-.55,.03), t=(0,24,0), c=(0,30,0))), (1.0, FIM)], .5)
if __name__ == '__main__':
    f = os.path.join(REPO, 'modelos', 'jack_urso.json'); json.dump(dict(fps=FPS, c=C), open(f, 'w', newline=''), separators=(',', ':')); print('URSO', len(C), os.path.getsize(f))

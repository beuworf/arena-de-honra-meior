# Animador de golpes do Fall With Honor (roda no Python do Blender). Poses por alvos (mãos, pés, quadril, tronco, direção da arma),
# curvas suaves entre as poses e solução dos braços e pernas (IK de dois ossos), nos 22 ossos do corpo dos heróis.
# Eixos do autor: x = lado da mão da arma (esquerda do boneco), y = cima, z = frente. No arquivo do herói: (-x, y, -z).
import json, math, base64, struct, os
from mathutils import Vector as V, Quaternion as Q, Matrix
AQUI = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.join(AQUI, '..', '..', '..')
FPS = 30
B22 = ['Hips','Spine','Chest','UpperChest','Neck','Head','RightShoulder','RightUpperArm','RightLowerArm','RightHand','LeftShoulder','LeftUpperArm','LeftLowerArm','LeftHand','RightUpperLeg','RightLowerLeg','RightFoot','RightToes','LeftUpperLeg','LeftLowerLeg','LeftFoot','LeftToes']
def esqueleto(n='herois_m'):
    b = base64.b64decode(json.load(open(os.path.join(REPO,'modelos',n+'.json')))['b']); l = struct.unpack('<I', b[12:16])[0]; g = json.loads(b[20:20+l]); N = g['nodes']
    par = {c: i for i, x in enumerate(N) for c in x.get('children', [])}; T, P = {}, {}
    for i, x in enumerate(N):
        if i in par and N[par[i]]['name'] != 'Armature' or x['name'] == 'Root': T[x['name']] = V([-x.get('translation',[0,0,0])[0], x.get('translation',[0,0,0])[1], -x.get('translation',[0,0,0])[2]]); P[x['name']] = N[par[i]]['name'] if i in par else None
    return T, P
T, P = esqueleto()
def rot(y=0, p=0, r=0):   # graus: y = gira para o lado da arma, p = inclina para a frente, r = levanta o lado da arma
    return Q(V((0,1,0)), math.radians(y)) @ Q(V((1,0,0)), math.radians(p)) @ Q(V((0,0,1)), math.radians(r))
def base(a, b, c):   # quaternion que leva os eixos (x,y,z) em (a,b,c)
    m = Matrix((a, b, c)); m.transpose(); return m.to_quaternion()
def entre(a, b): return a.rotation_difference(b)
H0 = T['Hips'].y; OMB = {s: T[s+'UpperArm'] for s in ('Left','Right')}
# eixos da mão em descanso: F = dedos, T = polegar
def eixos(s):
    sg = 1 if s == 'Left' else -1; F = T[s+'MiddleProximal'].normalized(); t = T[s+'IndexProximal']-T[s+'LittleProximal']; t = (t-F*t.dot(F)).normalized(); return F, t
EIX = {s: eixos(s) for s in ('Left','Right')}
INC = dict(sword=.26, long=.26, axe=.2, spear=.1, dagger=.26, staff=.06, hammer=.2, knife=.15, wrench=.26, claw=.3, none=.2, bow=0)
# valores de partida de cada canal
PADRAO = dict(q=(0,0,0), qr=(0,0,0), t=(0,0,0), c=(0,0,0),      # quadril: posição e giro; t = giro do tronco sobre o quadril; c = cabeça (sobre olhar em frente)
    m=(.25,.05,.35), d=(0,.6,.8), o=(-.25,.05,.35), e=(0,1,0),    # mão da arma e a outra (em relação ao peito, sem o giro dele: ver 'solta'); d/e = direção da arma/da outra mão
    pe=(.16,0,.12), pd=(-.16,0,-.12), pea=(0,0), pda=(0,0),        # pés: posição e (giro, ponta para baixo)
    cot=(0,0), g=0, gir=0)                                               # cotovelos: abre (+) ou fecha; g = ombros encolhidos
LAG = dict(q=-.012, qr=-.022, t=-.006, c=-.02, m=.0, d=.010, o=.012, e=.014, pe=0, pd=0, pea=0, pda=0, cot=0, g=0, gir=-.012)   # o quadril puxa, a arma chega por último
def curva(ks, t):
    """Hermite com tangente limitada (sem passar do ponto entre poses iguais); ks = [(t, tupla, tenso)]"""
    if t <= ks[0][0]: return ks[0][1]
    if t >= ks[-1][0]: return ks[-1][1]
    i = next(i for i in range(len(ks)-1) if ks[i+1][0] >= t); t0, a, _ = ks[i]; t1, b, _ = ks[i+1]; h = t1-t0; u = (t-t0)/h; out = []
    for k in range(len(a)):
        def tang(j):
            if j == 0 or j == len(ks)-1: return 0
            d0 = (ks[j][1][k]-ks[j-1][1][k])/(ks[j][0]-ks[j-1][0]); d1 = (ks[j+1][1][k]-ks[j][1][k])/(ks[j+1][0]-ks[j][0])
            if d0*d1 <= 0: return 0
            w0 = ks[j+1][0]-ks[j][0]; w1 = ks[j][0]-ks[j-1][0]; return (w0+w1)*1.0/((w0)/d0+(w1)/d1) if ks[j][2] else (w1*d1+w0*d0)/(w0+w1)*.9
        m0, m1 = tang(i)*h, tang(i+1)*h; u2, u3 = u*u, u*u*u
        out.append((2*u3-3*u2+1)*a[k]+(u3-2*u2+u)*m0+(-2*u3+3*u2)*b[k]+(u3-u2)*m1)
    return tuple(out)
def ik(raiz, alvo, l1, l2, polo):
    d = alvo-raiz; n = d.length or 1e-6; mx = (l1+l2)*.996; mn = abs(l1-l2)+.06
    if n > mx: d *= mx/n; n = mx
    if n < mn: d *= mn/n; n = mn
    x = d/n; p = polo-x*polo.dot(x)
    if p.length < 1e-4: p = V((0,0,1))-x*x.z
    p.normalize(); a = (l1*l1+n*n-l2*l2)/(2*n); h = math.sqrt(max(0, l1*l1-a*a)); return raiz+x*a+p*h, raiz+d
def pose(c, arma='sword', duas=0, solta=0, thr=0, arma2=None, mem=None, inv=0, chute=0, junto=0):
    """canais -> rotações globais dos 22 ossos e posição do quadril (eixos do autor)"""
    G, X = {}, {}
    hr = rot(*c['qr']); G['Hips'] = hr; X['Hips'] = V((T['Hips'].x+c['q'][0], H0+c['q'][1], T['Hips'].z+c['q'][2]))
    tr = c['t']; ps = 'Hips'
    for b, k in (('Spine',.3),('Chest',.35),('UpperChest',.35)):
        G[b] = G[ps] @ rot(tr[0]*k, tr[1]*k, tr[2]*k); X[b] = X[ps]+G[ps] @ T[b]; ps = b
    pt = G['UpperChest']; X['Neck'] = X['UpperChest']+pt @ T['Neck']
    olha = rot(*c['c']); G['Neck'] = pt.slerp(olha, .45); X['Head'] = X['Neck']+G['Neck'] @ T['Head']; G['Head'] = pt.slerp(olha, .88)
    centro = X['UpperChest']+pt @ V((0, .10, 0)); R = Q() if solta else pt   # as mãos seguem o tronco
    alvo = {'Left': centro+R @ V(c['m']), 'Right': centro+R @ V(c['o'])}; dirs = {'Left': (R @ V(c['d'])).normalized(), 'Right': (R @ V(c['e'])).normalized()}
    mao = {}
    if duas: alvo['Right'] = alvo['Left']-dirs['Left']*duas; dirs['Right'] = dirs['Left']
    for it in range(2):
        for s in ('Left','Right'):
            sg = 1 if s == 'Left' else -1; F0, T0 = EIX[s]; L1, L2 = T[s+'LowerArm'].length, T[s+'Hand'].length
            j0 = X['UpperChest']+pt @ T[s+'Shoulder']; reach = pt.inverted() @ (alvo[s]-j0)
            # clavícula acompanha braço alto ou cruzado
            up = max(-.25, min(.55, (reach.y-.05)*.75)); fw = max(-.3, min(.55, (reach.z-.12)*.7+(-sg*reach.x)*.55))
            G[s+'Shoulder'] = pt @ Q(V((0,1,0)), -sg*fw*.7) @ Q(V((0,0,1)), sg*(up+c['g']*.3)); X[s+'Shoulder'] = j0; sh = j0+G[s+'Shoulder'] @ T[s+'UpperArm']
            ab = c['cot'][0 if s == 'Left' else 1]; polo = pt @ V((sg*(.55+ab), -.85, -.35))
            if mem is not None and it == 0: mem['a'+s] = mem.get('p'+s)
            if mem is not None and mem.get('a'+s): polo = polo+pt @ mem['a'+s]*.6   # cotovelo não pula de lado de um quadro para o outro
            al = alvo[s]; d = dirs[s]; a = INC[(arma if s == 'Left' else arma2 or arma)] if not (duas and s == 'Right') else .15
            if thr and s == 'Left': a = 1.32
            # duas voltas: a palma muda o ponto do pulso
            if s in mao: pul = al-mao[s] @ (F0*.10)
            else: pul = al
            el, pul = ik(sh, pul, L1, L2, polo); A = (pul-el).normalized()
            if mem is not None: ex = (pul-sh).normalized(); cp = (el-sh)-ex*(el-sh).dot(ex); mem['p'+s] = pt.inverted() @ (cp.normalized() if cp.length > 1e-3 else cp)
            Pp = A-d*A.dot(d)
            if Pp.length < .12: Pp = Pp+(pt @ V((-sg*.2,0,.3)))*.3; Pp = Pp-d*Pp.dot(d)
            if mem is not None and duas and s == 'Right':   # a palma de trás também não vira de repente quando a arma passa alinhada com o braço
                if it == 0: mem['b'+s] = mem.get('m'+s)
                if mem.get('b'+s): Pp = Pp+pt @ mem['b'+s]*.45; Pp = Pp-d*Pp.dot(d)
                if Pp.length > 1e-3: mem['m'+s] = pt.inverted() @ Pp.normalized()
            Pp.normalize(); F = d*math.sin(a)+Pp*math.cos(a); Th = d*math.cos(a)-Pp*math.sin(a); Th = -Th if inv and s == 'Left' else Th   # inv: pegada invertida (faca), a lâmina sai do lado do mindinho
            # pulso: no máximo ~62 graus entre antebraço e mão
            ang = A.angle(F); lim = 1.08
            if ang > lim: q = Q(F.cross(A).normalized(), ang-lim); F = q @ F; Th = q @ Th
            n0 = F0.cross(T0); n1 = F.cross(Th); mao[s] = base(F, Th, n1) @ base(F0, T0, n0).inverted()
            X[s+'UpperArm'], X[s+'LowerArm'], X[s+'Hand'] = sh, el, pul
            # giro do braço: o eixo do cotovelo fica no plano; o antebraço divide a torção com a mão
            u = (el-sh).normalized(); r0 = T[s+'LowerArm'].normalized(); bend = u.cross(A); bend = bend.normalized() if bend.length > 1e-3 else pt @ V((0,1,0)); b0 = V((0,-sg*1.0,0))
            def mont(dv, eixo, dr, e0):   # leva dr->dv e e0->eixo
                e = (eixo-dv*eixo.dot(dv)).normalized(); f = (e0-dr*e0.dot(dr)).normalized(); return base(dv, e, dv.cross(e)) @ base(dr, f, dr.cross(f)).inverted()
            G[s+"UpperArm"] = mont(u, bend, r0, b0); r1 = T[s+'Hand'].normalized(); fa = mont(A, bend, r1, b0)
            tw = fa.inverted() @ mao[s]; ta = 2*math.atan2(V((tw.x,tw.y,tw.z)).dot(r1), tw.w); ta = (ta+math.pi)%(2*math.pi)-math.pi
            if mem is not None:   # torção contínua: a volta certa é escolhida para o clipe inteiro (clipe())
                if it == 1: mem.setdefault('t'+s, []).append(ta)
                if 'v'+s in mem: ta = mem['v'+s][mem['i']]
            G[s+'LowerArm'] = fa @ Q(r1, max(-2, min(2, ta*.55)))
            G[s+'Hand'] = mao[s]
    for s, k, ka in (('Left','pe','pea'),('Right','pd','pda')):
        sg = 1 if s == 'Left' else -1; L1, L2 = T[s+'LowerLeg'].length, T[s+'Foot'].length; hp = X['Hips']+hr @ T[s+'UpperLeg']; y, pt_ = c[ka]; fr = rot(y+sg*8, pt_)
        tor = -(T[s+'Toes'].y)+.012; al = V((c[k][0], c[k][1]+tor, c[k][2]-.05)); 
        if pt_ > 0 and c[k][1] < .2: al = V((c[k][0], c[k][1]+.012, c[k][2]+.10))-fr @ T[s+'Toes']   # calcanhar levanta com a ponta plantada
        hk = hr if junto else hr.slerp(rot(y), .6)   # junto=1 (mortal): o joelho acompanha o quadril mesmo de cabeça para baixo
        kn, an = ik(hp, al, L1, L2, hk @ V((sg*.18, .15, 1)))
        X[s+'UpperLeg'], X[s+'LowerLeg'], X[s+'Foot'] = hp, kn, an; u = (kn-hp).normalized(); A = (an-kn).normalized(); lado = u.cross(A); fx = hk @ V((1,0,0)); lado = fx if lado.length < .05 else (lado.normalized()*(1 if chute or lado.dot(fx) > 0 else -1))   # chute=1: o joelho dobra sempre para o mesmo lado, mesmo com a perna alta e aberta
        def mp(dv, eixo, dr): e = (eixo-dv*eixo.dot(dv)).normalized(); r = V((1,0,0)); r = (r-dr*r.dot(dr)).normalized(); return base(dv, e, dv.cross(e)) @ base(dr, r, dr.cross(r)).inverted()
        G[s+'UpperLeg'] = mp(u, lado, T[s+'LowerLeg'].normalized()); G[s+'LowerLeg'] = mp(A, lado, T[s+'Foot'].normalized()); G[s+'Foot'] = fr; G[s+'Toes'] = fr @ rot(0, -min(38, max(0, pt_))) if c[k][1] < .2 else fr @ rot(0, 8)
    if c['gir']:   # giro do corpo inteiro
        R0 = rot(c['gir']); G = {b: R0 @ g for b, g in G.items()}; X = {b: R0 @ x for b, x in X.items()}
    return G, X
PAI = {b: P[b] for b in B22}
def clipe(ks, dur, ti, t0=0, **o):
    """ks = [(tempo, {canais que mudam}, tenso?)]; canais não ditos vêm da pose anterior"""
    cur = dict(PADRAO); cur.update(o.pop('ini', {})); K = {c: [] for c in PADRAO}
    for k in ks:
        t, d = k[0], dict(k[1]); pc = {**cur, **d}
        for w, c in (('dm','d'),('em','e')):   # dm/em = direção da arma em relação ao CHÃO (cajado em pé, pancada rente ao piso); d/e são em relação ao tronco
            if w in d: d[c] = tuple((rot(*pc['qr']) @ rot(*pc['t'])).inverted() @ V(d.pop(w)))
        cur = {**cur, **d}
        for c in PADRAO: v = cur[c]; K[c].append((t, tuple(v) if isinstance(v, (tuple, list)) else (v,), len(k) > 2))
    n = int(round(dur*FPS))+1; q, h, ant, amostra = [], [], {}, []
    def canais(i):
        t = min(i/FPS, dur); c = {}
        for k in PADRAO: v = curva(K[k], t-LAG[k] if 0 < i < n-1 and not o.get('junto') else t); c[k] = v if len(v) > 1 else v[0]
        return c
    mem = {}; pose(canais(0), mem=mem, **o); pose(canais(0), mem=mem, **o); par = {k: mem[k] for k in mem if k[0] in 'pm'}; mem = dict(par)
    for i in range(n): pose(canais(i), mem=mem, **o)
    volta = {}; dpi = 2*math.pi
    for s in ('Left', 'Right'):   # desenrola a torção do antebraço e fica com a volta mais perto do natural
        a = mem['t'+s]; u = [a[0]]
        for x in a[1:]: u.append(x+dpi*round((u[-1]-x)/dpi))
        k = round(sum(u)/len(u)/dpi); volta['v'+s] = [x-dpi*k for x in u]
    mem = {**par, **volta}
    for i in range(n):
        mem['i'] = i; G, X = pose(canais(i), mem=mem, **o); amostra.append((G, X))
        for b in B22:
            r = (G[PAI[b]].inverted() @ G[b]) if PAI[b] in G else G[b]; r = Q((r.w, -r.x, r.y, -r.z)); r.normalize()
            if b in ant and ant[b].dot(r) < 0: r.negate()
            ant[b] = r; q += [max(-32767, min(32767, round(a*32767))) for a in (r.x, r.y, r.z, r.w)]
        d = X['Hips']-T['Hips']; h += [-d.x, d.y, -d.z]
    return dict(d=round(dur, 4), n=n, o=1, b=B22, q=base64.b64encode(struct.pack('<%dh'%len(q), *q)).decode(), h=base64.b64encode(struct.pack('<%df'%len(h), *h)).decode(), i=[t0, ti]), amostra

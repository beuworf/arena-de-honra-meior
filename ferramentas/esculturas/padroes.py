# Desenhos dos bordados (branco = linha do bordado): barras que se repetem de lado (b_*.png) e emblemas de capa e tabardo (e_*.png). Uso: python3 padroes.py
import os, math
from PIL import Image, ImageDraw
AQUI = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'padroes'); PI = math.pi; K = 4
class D:
    def __init__(s, w, h): s.w, s.h = w, h; s.i = Image.new('L', (w*K, h*K), 0); s.d = ImageDraw.Draw(s.i)
    def xy(s, P): return [(x*K*s.w, (1-y)*K*s.h) for x, y in P]
    def pol(s, P, c=255, rep=True):   # rep: repete nas pontas, para emendar de lado
        for dx in ((-1, 0, 1) if rep else (0,)): s.d.polygon(s.xy([(x+dx, y) for x, y in P]), fill=c)
    def lin(s, P, g, c=255, rep=True):
        for dx in ((-1, 0, 1) if rep else (0,)):
            q = s.xy([(x+dx, y) for x, y in P]); s.d.line(q, fill=c, width=int(g*K*s.h), joint='curve'); r = g*K*s.h/2
            for x, y in q: s.d.ellipse((x-r, y-r, x+r, y+r), fill=c)
    def bola(s, x, y, r, c=255, rep=True):
        for dx in ((-1, 0, 1) if rep else (0,)): a, b = s.xy([(x+dx, y)])[0]; q = r*K*s.h; s.d.ellipse((a-q, b-q, a+q, b+q), fill=c)
    def anel(s, x, y, r, g, rep=False): s.bola(x, y, r+g/2, 255, rep); s.bola(x, y, r-g/2, 0, rep)
    def fim(s, n): s.i.resize((s.w, s.h), Image.LANCZOS).save(os.path.join(AQUI, n+'.png'), optimize=True)
def barra(n, w=1):   # faixa com dois filetes nas beiradas
    d = D(int(192*w), 192); d.pol([(0, .0), (1, .0), (1, .09), (0, .09)]); d.pol([(0, .91), (1, .91), (1, 1), (0, 1)]); return d
arco = lambda cx, cy, r, a, b, q=1, n=18: [(cx+math.cos(a+(b-a)*i/n)*r/q, cy+math.sin(a+(b-a)*i/n)*r) for i in range(n+1)]
estr = lambda cx, cy, r, n=5, k=.42, g=0, q=1: [(cx+math.sin(PI*i/n+g)*(r if i % 2 == 0 else r*k)/q, cy+math.cos(PI*i/n+g)*(r if i % 2 == 0 else r*k)) for i in range(2*n)]
def barras():
    d = barra('grega'); d.lin([(0, .25), (.80, .25), (.80, .74), (.25, .74), (.25, .48), (.55, .48)], .085); d.lin([(.80, .25), (1, .25)], .085); d.fim('b_grega')
    d = barra('losango'); d.pol([(.5, .84), (.84, .5), (.5, .16), (.16, .5)]); d.pol([(.5, .68), (.68, .5), (.5, .32), (.32, .5)], 0); d.bola(.5, .5, .07); d.bola(0, .5, .075); d.bola(0, .76, .04); d.bola(0, .24, .04); d.fim('b_losango')
    d = barra('folha', 1.5); q = 1.5; d.lin([(i/24, .5+.15*math.sin(i/24*2*PI)) for i in range(25)], .05)
    for x, y, g in ((.12, .68, .9), (.38, .62, 2.3), (.62, .32, -.9), (.88, .38, -2.3), (.25, .30, -1.5), (.75, .70, 1.5)):
        u = (math.cos(g), math.sin(g)); v = (-u[1], u[0]); L = .17; d.pol([(x+(u[0]*a+v[0]*b)/q, y+u[1]*a+v[1]*b) for a, b in ((-L*.8, 0), (-L*.2, L*.42), (L, 0), (-L*.2, -L*.42))])
    d.fim('b_folha')
    d = barra('dente'); d.pol([(0, .16), (.5, .58), (1, .16)]); d.pol([(.24, .16), (.5, .38), (.76, .16)], 0); d.lin([(0, .46), (.5, .84), (1, .46)], .06); d.bola(0, .74, .06); d.fim('b_dente')
    d = barra('estrela', 2); d.pol(estr(.25, .5, .33, 5, .42, 0, 2)); d.bola(.75, .5, .29, 255); d.bola(.79, .55, .24, 0); [d.bola(x, y, r) for x, y, r in ((.5, .68, .04), (.5, .32, .055), (0, .30, .04), (0, .68, .055), (.06, .5, .03), (.44, .5, .03))]; d.fim('b_estrela')
    d = barra('cruz'); d.pol([(.44, .18), (.56, .18), (.56, .82), (.44, .82)]); d.pol([(.20, .44), (.80, .44), (.80, .56), (.20, .56)]); [d.pol([(.5+x*.30-y*.0, .5+y*.30), (.5+x*.20+y*.10, .5+y*.20+x*.10), (.5+x*.20-y*.10, .5+y*.20-x*.10)][:3]) for x, y in ((1, 0), (-1, 0), (0, 1), (0, -1))]; [d.pol([(0, .5+e*.28), (.10, .5+e*.16), (0, .5+e*.04), (-.10, .5+e*.16)]) for e in (1, -1)]; d.fim('b_cruz')
    d = barra('nuvem', 1.6); q = 1.6; [d.lin(arco(x, .40, r, 0, PI, q), .055) for x in (.25, .75) for r in (.34, .22, .10)]; [d.lin(arco(x, .22, r, 0, PI, q), .05) for x in (0, .5) for r in (.20, .09)]; d.fim('b_nuvem')
    d = barra('runa', 3); R = ([(-.5, -1), (-.5, 1), (.5, .3), (-.5, -.2)], [(-.6, 1), (0, 0), (.6, 1), None, (0, 0), (0, -1)], [(0, -1), (0, 1), None, (-.6, .5), (.6, -.1)], [(-.5, -1), (-.5, 1), (.5, 1), None, (-.5, .1), (.4, -.4), (.4, -1)], [(0, -1), (0, 1), (.6, .4), None, (0, .2), (-.6, -.4)], [(-.5, 1), (.5, 0), (-.5, -1), None, (.5, 1), (.5, -1)])
    for i, g in enumerate(R):
        t = []
        for p in g+[None]:
            if p is None: len(t) > 1 and d.lin(t, .065); t = []
            else: t.append(((i+.5)/6+p[0]*.045, .5+p[1]*.27))
    d.fim('b_runa')
    d = barra('espinho', 1.4); q = 1.4; d.lin([(i/20, .42+.10*math.sin(i/20*4*PI)) for i in range(21)], .07); [d.pol([(x-.07, .5+e*.02), (x+.02*e, .5+e*.36), (x+.07, .5+e*.02)]) for x, e in ((.12, 1), (.37, -1), (.62, 1), (.87, -1))]; d.fim('b_espinho')
    d = D(192, 192); [d.pol([(x+.03, y-.035), (x+.19, y-.035), (x+.19, y+.035), (x+.03, y+.035)]) for x in (0, .25, .5, .75) for y in (.15, .85)]; d.fim('b_ponto')   # pesponto nas duas beiradas da tira
def emblemas():
    def novo(): return D(384, 384)
    N = dict(rep=False)
    d = novo(); d.pol([(.5, .02), (.90, .30), (.90, .97), (.10, .97), (.10, .30)], **N); d.pol([(.5, .075), (.855, .32), (.855, .925), (.145, .925), (.145, .32)], 0, **N)   # torre no escudo
    d.pol([(.28, .17+.12), (.72, .29), (.66, .62), (.72, .70), (.72, .84), (.62, .84), (.62, .77), (.555, .77), (.555, .84), (.445, .84), (.445, .77), (.38, .77), (.38, .84), (.28, .84), (.28, .70), (.34, .62)], **N); d.pol([(.44, .29), (.56, .29), (.56, .44), (.5, .51), (.44, .44)], 0, **N); [d.pol([(x-.018, .56), (x+.018, .56), (x+.018, .66), (x-.018, .66)], 0, **N) for x in (.42, .58)]; d.fim('e_torre')
    d = novo()   # duas lâminas cruzadas numa coroa de losangos
    for e in (1, -1): r = lambda x, y, e=e: (.5+e*(x*.7071+y*.7071), .46+(y*.7071-x*.7071)); d.pol([r(-.028, -.30), r(.028, -.30), r(.034, .40), r(0, .52), r(-.034, .40)], **N); d.pol([r(-.13, -.33), r(.13, -.33), r(.13, -.28), r(-.13, -.28)], **N); d.pol([r(-.022, -.46), r(.022, -.46), r(.022, -.33), r(-.022, -.33)], **N); d.bola(*r(0, -.48), .04, **N); d.pol([r(-.006, -.24), r(.006, -.24), r(.006, .36), r(-.006, .36)], 0, **N)
    d.pol([(.5, .99), (.57, .88), (.5, .77), (.43, .88)], **N); d.pol([(.5, .30), (.56, .20), (.5, .10), (.44, .20)], **N); d.fim('e_espadas')
    d = novo(); [d.pol([(.5+math.sin(a-.11)*.25, .5+math.cos(a-.11)*.25), (.5+math.sin(a)*(.48 if i % 2 == 0 else .36), .5+math.cos(a)*(.48 if i % 2 == 0 else .36)), (.5+math.sin(a+.11)*.25, .5+math.cos(a+.11)*.25)], **N) for i, a in enumerate([2*PI*k/16 for k in range(16)])]; d.anel(.5, .5, .205, .035); d.pol([(.47, .33), (.53, .33), (.53, .67), (.47, .67)], **N); d.pol([(.33, .47), (.67, .47), (.67, .53), (.33, .53)], **N); d.fim('e_sol')
    d = novo(); d.bola(.5, .36, .17, **N); d.pol([(.34, .40), (.66, .40), (.62, .20), (.5, .26), (.38, .20)], **N); [d.bola(x, y, r, **N) for x, y, r in ((.24, .55, .085), (.41, .68, .095), (.59, .68, .095), (.76, .55, .085))]; [d.pol([(x-.045, y), (x+ex, y+.20), (x+.045, y)], **N) for x, y, ex in ((.22, .62, -.03), (.40, .76, -.01), (.60, .76, .01), (.78, .62, .03))]; d.fim('e_pata')
    d = novo(); d.lin([(.5+math.cos(a)*(.03+.036*a), .5+math.sin(a)*(.03+.036*a)) for a in [i*.15 for i in range(70)]], .045, **N); [d.pol([(.5+math.sin(a-.07)*.43, .5+math.cos(a-.07)*.43), (.5+math.sin(a)*.495, .5+math.cos(a)*.495), (.5+math.sin(a+.07)*.43, .5+math.cos(a+.07)*.43)], **N) for a in [2*PI*k/20 for k in range(20)]]; d.fim('e_espiral')
    d = novo(); d.bola(.5, .60, .27, **N); d.pol([(.33, .45), (.67, .45), (.63, .22), (.37, .22)], **N); [d.bola(x, .56, .085, 0, **N) for x in (.39, .61)]; d.pol([(.5, .48), (.545, .39), (.455, .39)], 0, **N); [d.pol([(x-.008, .20), (x+.008, .20), (x+.008, .31), (x-.008, .31)], 0, **N) for x in (.44, .5, .56)]; [d.lin(arco(.5, .52, .45, a, b), .028, **N) for a, b in ((-.9, 1.1), (PI-1.1, PI+.9))]; [d.bola(.5+math.cos(a)*.45, .52+math.sin(a)*.45, .03, **N) for a in (-.9, 1.1, PI-1.1, PI+.9)]; d.fim('e_caveira')
    d = novo(); d.pol(arco(.5, .28, .46, PI*.16, PI*.84)+arco(.5, .72, .46, -PI*.84, -PI*.16), **N); d.pol(arco(.5, .30, .38, PI*.16, PI*.84)+arco(.5, .70, .38, -PI*.84, -PI*.16), 0, **N); d.bola(.5, .5, .145, **N); d.pol([(.5, .63), (.535, .5), (.5, .37), (.465, .5)], 0, **N); [d.pol([(.5+x-.035, .5+e*(.27-abs(x)*.25)), (.5+x*1.35, .5+e*(.47-abs(x)*.35)), (.5+x+.035, .5+e*(.27-abs(x)*.25))], **N) for e in (1, -1) for x in (-.24, -.12, 0, .12, .24)]; d.fim('e_olho')
    d = novo(); d.pol(estr(.5, .5, .48, 8, .36), **N); d.pol(estr(.5, .5, .30, 8, .5, PI/8), 0, **N); d.pol(estr(.5, .5, .24, 4, .34), **N); d.fim('e_estrela')
    d = novo()   # flor de lótus
    for a, L in ((-1.25, .36), (1.25, .36), (-.80, .44), (.80, .44), (-.38, .50), (.38, .50), (0, .54)):
        r = lambda x, y, a=a: (.5+x*math.cos(a)+y*math.sin(a), .28+y*math.cos(a)-x*math.sin(a)); p = [r(0, 0), r(-.075, L*.45), r(-.05, L*.8), r(0, L), r(.05, L*.8), r(.075, L*.45)]; d.pol([(.5+(x-.5)*1.0, y) for x, y in p], 0, **N); d.lin(p+[p[0]], .026, **N)
    d.lin(arco(.5, .34, .20, PI*1.1, PI*1.9), .03, **N); d.fim('e_lotus')
    d = novo(); d.pol([(.5, .97), (.70, .72), (.74, .50), (.66, .30), (.5, .16), (.34, .30), (.26, .50), (.30, .72)], **N); d.lin([(.5, .88), (.5, .02)], .028, 0, **N); [d.lin([(.5, y), (.5+e*.15, y+.13)], .022, 0, **N) for y in (.26, .40, .54, .68) for e in (1, -1)]; d.lin([(.5, .16), (.5, .02)], .035, **N); d.fim('e_folha')
if __name__ == '__main__': os.makedirs(AQUI, exist_ok=True); barras(); emblemas()

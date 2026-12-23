import sys, os; A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, "..", "combate")]
from pecas import *
C = c = Hum('peste'); mat('osso', 0xb8b890, 0x2e3422, 0xf4f4d0, .9, .5, 9, mancha=(0x5a7a3a, .7, 5)); mat('aco', 0x4a5a48, 0x0e140c, 0xb8c8a0, 1, .8, 8, 'martelado', met=.4, mancha=(0x7a4a22, .7, 6)); mat('fino', 0x7a5a30, 0x1e1008, 0xd8b878, 1, .6, 9, 'martelado', met=.4, mancha=(0x3a7a5a, .6, 6)); mat('pano', 0x3a4428, 0x0c1008, 0x90a060, .3, .9, 8, 'pano', mancha=(0x1c2410, .7, 5)); mat('luz', 0x7aff6a, brilho=1); mat('couro', 0x2a2418, 0x0a0806, 0x786848, .7, .7); mat('preto', 0x060a06, 0x020302, None)
c.esqueleto('osso', 1.05); yc = c.UC.y; u = c.UA; h = c.HA; l = c.LA; c.v(c.loft([(c.SP.y, .06, .05, 0, -.03), (yc, .10, .06, 0, -.03), (yc+.12, .10, .055, 0, -.03)], 'preto', 12, esp=0)); c.poe(esfera('nu', (0, yc-.05, .0), .05, 'luz'), 'Chest')
c.v(c.loft([(yc-.02, .180, .146, 0, -.012), (yc+.05, .186, .146, 0, -.016), (yc+.12, .162, .122, 0, -.03), (yc+.175, .112, .096, 0, -.036)], 'aco', 28, esp=.014, rel=lambda a, y: .012*max(0, math.cos(a))+.006*math.sin(a*7+y*40))); c.v(c.friso(0, 'fino', .012)); c.ombreira('aco', 'fino', 1.10, 3, alto=.01); W = lambda p: {'LeftUpperArm': .30, 'LeftShoulder': .70}
for k, (x, y, z, L) in enumerate([(.0,.165,.0,.12), (.07,.135,.0,.16)]): c.espinho((u.x+x, u.y+y, u.z+z), (.35+.35*k, 1, -.3), L, .024, 'osso', W, curva=.03)
c.bracal('aco', 'fino', 1.02); c.cinto('couro', 'fino', b=1.0); c.trapos('pano', 14, .160, comp=.62, seed=4, rasgo=.5, abre=.10, saia=.5); c.greva('aco', 'fino', 1.0); c.joelheira('aco', None, 1.0, .05); c.capa('pano', None, .10, .21, .46, 5, .35, fund=-.15, seed=9)
c.cranio('osso', 'luz', 1.10, 900, .03); f = c.fc   # capuz rasgado + coroa de espinhos
def cf(q, v): a = math.radians(50+260*q); t = v; r = [.150, .175][0]*(1-.0*t); y = f.y+.165-.30*t; k = math.sin(min(1, t*1.9+.12)*PI/2); return (math.sin(a)*.132*k*(1+.55*max(0, t-.6)), y, f.z-.030+math.cos(a)*.150*k*(1+.35*max(0, t-.6)))
c.poe(pano('cz', cf, 22, 9, 'pano', .012, .10, 6), lambda p: {'Head': sm(f.y-.17, f.y-.06, p.y)+.001, 'UpperChest': 1.001-sm(f.y-.17, f.y-.06, p.y)})
for j_ in range(3): c.poe(tubo('ce', [(math.sin(a)*(.120+.008*math.sin(a*5+j_*2)), f.y+.060+.012*j_+.012*math.sin(a*4+j_*2.1), f.z-.024+math.cos(a)*(.134+.008*math.cos(a*5+j_)), .010) for a in [2*PI*k/24 for k in range(25)]], 'fino', 5), 'Head')
for k in range(12): a = 2*PI*k/12+.2; p = V((math.sin(a)*.126, f.y+.075, f.z-.024+math.cos(a)*.140)); c.poe(tubo('sp', [(*p, .011), (*(p+V((math.sin(a)*.05, .075+.05*(k % 3 == 0), math.cos(a)*.05))), .001)], 'fino', 4), 'Head')
# lança pestilenta
c.haste('couro', -.62, 1.15, .018, tr='fino'); c.lam([(0,1.62),(.055,1.40),(.040,1.28),(.115,1.20),(.045,1.20),(.028,1.13),(-.028,1.13),(-.045,1.20),(-.115,1.20),(-.040,1.28),(-.055,1.40)][::-1], 'aco', .030, bis=.010); c.lamina([(1.18,.010,0),(1.36,.018,0),(1.54,.001,0)], 'luz', esp=.022)
for k in range(3): c.poe(poe(pano('fl', lambda q, v, k=k: ((q-.5)*.07+.02*math.sin(v*6+k), 1.10-.03*k, -.02-.30*v-.02*k), 2, 6, 'pano', .006, .5, 30+k), c.MW), 'LeftHand')
C.fecha()

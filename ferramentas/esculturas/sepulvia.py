import sys, os; A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, "..", "combate")]
from heroi import *
esc.CEL[0] = .58
C = c = Hum('sepulvia', 'elfa'); mat('pele', 0x9cbcae, 0x2e5450, 0xeafff4, .3, .3, 8, var=.12, pinta=1, mancha=(0x4c7a72, .55, 9)); mat('corp', 0x16302e, 0x040c0e, 0x5aa890, .8, .2, 9, 'placa', met=.8, var=.1); mat('fio', 0xc4d8cc, 0x34584e, 0xffffff, tipo='mecha', var=.3); mat('osso', 0xe4dcbc, 0x5a5c44, 0xffffff, .9, .35, 9, mancha=(0x6a7a58, .5, 5)); mat('veu', 0x1c3834, 0x040e0e, 0x6ac0a0, .4, .8, 8, 'pano'); mat('veu2', 0x3a6a5c, 0x0a201e, 0xa8f0d0, .4, .8, 8, 'pano'); mat('ouro', 0x9a8a48, 0x2a2410, 0xf0f0b0, .8, .15, 9, 'placa', met=1); mat('luz', 0x60ffb0, brilho=1); mat('preto', 0x060a0a, 0x010202, None, rug=.2)
co = c.corpo('pele', .76, 'TBN', 4200, vox=.012, fem=1, mao=False); yc = c.UC.y; u = c.UA; h = c.HA
def tom_(p, n):   # braços escurecem até a garra; sulcos do pescoço, clavícula e esterno
    x = abs(p.x)
    if x > u.x+.05: return (0x12302e, .88*sm(u.x+.06, h.x-.02, x+.012*math.sin(p.x*70)))
    if p.y > yc+.02 and p.z > 0: return (0x3a625a, .7*max(math.exp(-(p.x/.007)**2)*sm(yc+.02, yc+.06, p.y), math.exp(-((x-.030-.25*(c.NE.y+.06-p.y))/.006)**2)*(p.y > c.NE.y-.03)))
pinta(co, tom_)
# espartilho escuro por baixo das costelas (separa o osso da pele), clavículas saltadas
S = [(c.HI.y+.085, .112, .094, 0, -.014), (c.SP.y+.03, .104, .088, 0, -.014), (c.CH.y+.03, .110, .098, 0, -.012), (yc-.035, .120, .106, 0, -.010), (yc+.012, .124, .112, 0, -.010)]; c.v(c.loft([tuple(q) for q in suave(S, 10)], 'corp', 34, esp=.008, rel=lambda a, y: .030*math.exp(-((abs(math.sin(a))-.5)/.26)**2)*(math.cos(a) > 0)*math.exp(-((y-yc+.004)/.05)**2))); c.v(c.friso(-1, 'ouro', .006, 5)); c.v(c.friso(0, 'ouro', .006, 5))
for k in range(5): c.v(tubo('la', [(-.018, yc-.05-.036*k, .100-.004*k, .0032), (.018, yc-.068-.036*k, .100-.004*k, .0032)], 'ouro', 4)); c.v(tubo('la', [(.018, yc-.05-.036*k, .102-.004*k, .0032), (-.018, yc-.068-.036*k, .102-.004*k, .0032)], 'ouro', 4))
c.vp(tubo('cl', [(.014, c.NE.y-.040, .052, .008), (.060, c.NE.y-.030, .050, .0095), (.105, c.NE.y-.022, .022, .008), (.135, c.NE.y-.018, -.01, .004)], 'pele', 6, 10))
# corpete de costelas e coluna aparente
for i in range(6): c.vp(tubo('co', [(.012, yc+.012-.040*i-.010, .124-.005*i, .009), (.064, yc+.030-.042*i, .122-.007*i, .011), (.112-.006*i, yc+.006-.042*i, .070, .010), (.108-.008*i, yc+.0-.040*i, -.03, .008), (.03, yc+.02-.040*i, -.125, .008)], 'osso', 5, 12, .8))
c.v(prisma('es', [(-.016,.06),(.016,.06),(.012,-.16),(0,-.22),(-.012,-.16)], .020, 'osso', TM((0, yc-.02, .118), x=3), .005)); c.poe(esfera('co', (0, yc+.035, .130), .020, 'luz', (1,1.2,.6)), 'UpperChest')
# ombros: mãos de osso; gola de espinhos aberta
for i in range(4): c.par(tubo('mo', [(u.x-.03+.028*i, u.y+.10-.012*i, u.z-.07, .012), (u.x+.0+.030*i, u.y+.105-.018*i, u.z, .012), (u.x+.008+.030*i, u.y+.075-.018*i, u.z+.065, .010), (u.x+.004+.028*i, u.y+.02-.018*i, u.z+.090, .002)], 'osso', 5, 9), lambda p: {'LeftShoulder': .7, 'LeftUpperArm': .3})
for k in range(9): a = math.radians(105+150*k/8); p = V((math.sin(a)*.10, c.NE.y-.03, math.cos(a)*.085-.05)); d = V((math.sin(a)*.65, 1.0, math.cos(a)*.75)); L = .24-.020*abs(k-4); c.poe(tubo('go', [(*p, .014), (*(p+d*L*.5), .011), (*(p+d*L+V((0, .02, .03))), .001)], 'osso', 5, 7), 'UpperChest')
# mãos compridas de garras
def mao():
    o = [carne('pm', [((h.x-.01, h.y, h.z), .022, (h.x+.06, h.y, h.z), .030, (1, .6, 1.1))], 'pele', .009, 1, 140)]
    for i in range(4): z = h.z+.036-.024*i; o.append(tubo('dd', [(h.x+.07, h.y, z, .0105), (h.x+.125, h.y+.012, z*1.1, .009), (h.x+.175, h.y-.012, z*1.2, .007), (h.x+.225, h.y-.050, z*1.25, .001)], 'pele' if i % 2 else 'pele', 5, 9))
    o.append(tubo('dp', [(h.x+.02, h.y-.005, h.z+.03, .011), (h.x+.06, h.y-.02, h.z+.075, .009), (h.x+.11, h.y-.045, h.z+.095, .001)], 'pele', 5, 7)); return junta(o)
c.par(mao(), 'LeftHand'); c.par(c.loft([(h.x-.11, .036, .036, 0, h.z-u.z), (h.x-.035, .030, .030, 0, h.z-u.z)], 'ouro', 12, esp=.010, M=c.MB), 'LeftLowerArm')
# mangas longas em farrapos penduradas do antebraço
for k in range(3): c.par(pano('mg', lambda u_, v, k=k: (c.LA.x+.02+(.06*k)+.075*u_, c.LA.y-.03-(.34+.09*k)*v, c.LA.z+.02*math.sin(u_*5+k)+.03*math.sin(v*5+k)*v), 3, 7, 'veu2' if k % 2 else 'veu', .007, .45, 11+k), 'LeftLowerArm')
# vestido longo em camadas até o chão
S = [(c.HI.y+.12, .118, .100, 0, -.018), (c.HI.y+.02, .150, .128, 0, -.018), (c.HI.y-.2, .185, .170, 0, -.012), (c.HI.y-.5, .235, .225, 0, -.01), (.16, .285, .285, 0, -.02)]; SW = lambda p: c.wb(p, .5); c.v(c.loft([tuple(q) for q in suave(S, 12)], 'veu', 40, esp=.008, rel=lambda a, y: .014*math.sin(a*9)*sm(c.HI.y, .3, y)), SW)
c.trapos('veu2', 15, .150, c.HI.y+.05, .84, seed=5, abre=.17, rasgo=.45, saia=.5, vao=20); c.trapos('veu', 13, .170, c.HI.y+.03, .55, seed=9, abre=.10, rasgo=.5, saia=.4, vao=30)
c.cinto('ouro', None, y=c.HI.y+.075, b=.90, r=.150, h=.045); c.poe(caveira('cv', 'osso', TM((0, c.HI.y+.035, .115), e=.085), 260, False, True), 'Hips')
# rosto de máscara mortuária, véu e coroa de ossos com auréola
A_ = c.rosto('osso', 'luz', .98, orelha=0, nariz=.75)
for sg in (-1, 1): c.poe(tubo('lg', [(*A_(sg*.032, -.018, .090), .004), (*A_(sg*.036, -.050, .084), .0045), (*A_(sg*.033, -.085, .072), .001)], 'luz', 5, 7), 'Head'); c.poe(esfera('sm', A_(sg*.033, .001, .080), .021, 'preto', (1.15,.95,.42)), 'Head'); c.poe(esfera('ol', A_(sg*.033, .000, .089), .0085, 'luz', sub=1), 'Head')
f = c.fc
def wv(p): t = 1-sm(f.y-.30, f.y-.06, p.y); return {'Head': 1-t, **({k: x*t for k, x in ({'UpperChest': 1} if p.y > c.UC.y-.12 else c.wcapa(p)).items()} if t > 0 else {})}
def vf(u_, v): a = math.radians(66+228*u_); q = min(1, v/.20); r = math.sin(q*PI/2)*(.112+.0*v)+.13*max(0, v-.2)+.012*math.sin(a*9)*max(0, v-.15); y = f.y+.145-.19*(1-math.cos(q*PI/2))-1.42*max(0, v-.2)**1.05; return (math.sin(a)*r*(1+.45*sm(.25, .6, v)), y, f.z-.02+math.cos(a)*r*1.12-.05*sm(.2, .5, v)-.10*max(0, v-.4))
P = []
for sg in (-1, 1):   # cabelo branco escorrido dos dois lados do rosto
    for k in range(13): a = math.radians(52+5.5*k); P.append((V((sg*math.sin(a)*.100, f.y+.062-.004*k, f.z-.012+math.cos(a)*.112)), (sg*.10, -1, .16-.02*k), (sg*math.sin(a), .1, math.cos(a)), 1.15-.02*k))
c.poe(mechas('cab', P, 'fio', .44, .024, .02, .07, 6, seed=6, sobe=.05), lambda p: {'Head': sm(f.y-.26, f.y-.05, p.y), 'UpperChest': 1-sm(f.y-.26, f.y-.05, p.y)})
c.poe(pano('veu', vf, 26, 26, 'veu', .008, .22, 21), wv)
for k in range(9): a = math.radians(-96+24*k); L = [.10,.15,.11,.20,.27,.20,.11,.15,.10][k]; p = V((math.sin(a)*.112, f.y+.065, f.z-.015+math.cos(a)*.118)); c.poe(tubo('cr', [(*p, .014), (*(p+V((math.sin(a)*.018, L*.5, math.cos(a)*.015))), .012), (*(p+V((math.sin(a)*.045, L, math.cos(a)*.03))), .001)], 'osso', 5, 8), 'Head')
c.poe(tubo('cb', [(math.sin(a)*.118, f.y+.062, f.z-.015+math.cos(a)*.126, .012) for a in [2*PI*k/22 for k in range(23)]], 'ouro', 6), 'Head'); c.poe(esfera('jo', (0, f.y+.075, f.z+.116), .016, 'luz', (.8,1.3,.7)), 'Head')
H0 = V((0, f.y+.10, f.z-.115)); c.poe(tubo('au', [(H0.x+math.sin(a)*.215, H0.y+math.cos(a)*.215, H0.z, .0075) for a in [2*PI*k/36 for k in range(37)]], 'luz', 5), 'Head')
for k in range(16): a = 2*PI*k/16; c.poe(tubo('ra', [(H0.x+math.sin(a)*.215, H0.y+math.cos(a)*.215, H0.z, .008), (H0.x+math.sin(a)*(.30 if k % 2 == 0 else .262), H0.y+math.cos(a)*(.30 if k % 2 == 0 else .262), H0.z, .001)], 'osso', 4), 'Head')
C.fecha(2048, zoom=lambda p, n, m: 2.0 if p.y > c.HD.y and p.z > .02 and m != 'fio' else .5 if m in ('veu', 'veu2', 'fio') else 1.3)

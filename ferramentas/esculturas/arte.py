# Prepara os desenhos originais para serem projetados nos modelos (heroi.projeta): python3 arte.py <jack.jpg> <nicolau.jpg> -> arte/*.jpg
# Jack: só a pele fica; o que tapa a pele (capuz, barba, pingentes, fundo) é preenchido com a cor dos vizinhos.
# Nicolau: versão "andarilho do gelo" (fogo vira gelo, ouro vira aço, juba cor de carvão) e fundo preenchido.
import sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFilter
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'arte'); sm = lambda a, b, x: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1))
def enche(I, ruim, passos=400):
    """preenche onde ruim=True com a média dos vizinhos bons (em pirâmide: rápido e liso)"""
    I = I.astype(np.float32); P = [(I, (~ruim).astype(np.float32))]
    while min(P[-1][0].shape[:2]) > 4:
        a, w = P[-1]; h, l = a.shape[0]//2*2, a.shape[1]//2*2; a, w = a[:h, :l]*w[:h, :l, None], w[:h, :l]; s = lambda x: x[::2, ::2]+x[1::2, ::2]+x[::2, 1::2]+x[1::2, 1::2]; W = s(w); P.append((s(a)/np.maximum(W, 1e-6)[..., None], np.minimum(1, W)))
    R = P[-1][0]
    for a, w in P[-2::-1]:
        u = np.asarray([np.asarray(Image.fromarray(R[..., k]).resize((a.shape[1], a.shape[0]), Image.BILINEAR)) for k in range(3)]).transpose(1, 2, 0); R = a*w[..., None]+u*(1-w[..., None])
    return R
def fundo(I, lim=238, cresce=7):
    """fundo branco ligado à borda, engolindo o contorno preto"""
    m = Image.fromarray(np.where(I.min(2) > lim, 255, 0).astype(np.uint8)); L, H = m.size; m2 = Image.new('L', (L+2, H+2), 255); m2.paste(m, (1, 1)); ImageDraw.floodfill(m2, (0, 0), 128); return np.asarray(m2.filter(ImageFilter.MedianFilter(3)).point(lambda v: 255 if v == 128 else 0).filter(ImageFilter.MaxFilter(cresce)))[1:-1, 1:-1] > 0
def poli(I, L):
    m = Image.new('L', (I.shape[1], I.shape[0])); d = ImageDraw.Draw(m)
    for p in L: d.polygon(p, fill=255); d.polygon([(2*L0[0]-x, y) for x, y in p], fill=255) if L0 else 0
    return np.asarray(m) > 0
salva = lambda R, n: Image.fromarray(np.clip(R, 0, 255).astype(np.uint8)).save(os.path.join(A, n), quality=93)
J = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32); L0 = (398, 0)
r = fundo(J)
corpo = r | poli(J, [[(398, 240), (330, 240), (200, 230), (100, 300), (110, 345), (172, 368), (196, 340), (238, 312), (300, 350), (322, 372), (290, 386), (294, 430), (312, 485), (338, 485), (352, 430), (352, 392), (336, 372), (352, 330), (372, 392), (398, 340)], [(40, 60), (240, 240), (190, 280), (60, 200)], [(80, 370), (172, 366), (180, 410), (80, 410)], [(240, 470), (272, 470), (285, 560), (240, 560)], [(52, 470), (112, 470), (118, 520), (112, 625), (60, 600)], [(200, 575), (398, 612), (398, 1530), (200, 1530)]])
R = enche(J, corpo); R[:246] = enche(J, fundo(J, 238, 3))[:246]; salva(R, 'jack.jpg')
N = np.asarray(Image.open(sys.argv[2]).convert('RGB')).astype(np.float32); f = fundo(N, 236, 5); R, G, B = [N[..., i]/255 for i in range(3)]; v = N.max(2)/255; s = (v-N.min(2)/255)/np.maximum(v, .01); L = (.3*R+.59*G+.11*B); yy, xx = np.mgrid[:N.shape[0], :N.shape[1]]
L0 = None; rosa = (R-G)/np.maximum(R, .01)*(B > G*.98)   # juba rosada
def rampa(t, C): t = np.clip(t, 0, 1)*(len(C)-1); i = np.minimum(t.astype(int), len(C)-2); C = np.array(C, np.float32); k = (t-i)[..., None]; return C[i]*(1-k)+C[i+1]*k
O = N.copy(); mx = lambda k, C: O*(1-k[..., None])+C*k[..., None]
ouro = sm(.36, .5, s)*(poli(N, [[(414, 462), (440, 440), (492, 484), (500, 426), (552, 426), (564, 484), (614, 440), (634, 462), (612, 500), (612, 530), (528, 616), (466, 548), (436, 520), (440, 497)]]) | (np.minimum(np.hypot(np.abs(xx-520.5)-134.5, yy-502), np.hypot(np.abs(xx-520.5)-136, yy-573)) < 23) | ((np.abs(np.abs(xx-520.5)-136) < 9) & (yy > 500) & (yy < 575))); O = mx(ouro, rampa(L*1.25, [(18, 24, 38), (78, 92, 118), (158, 174, 198), (222, 232, 244)]))   # ouro -> aço
juba = sm(.26, .42, rosa)*((yy < 440) | ((xx < 118) & (yy > 600) & (yy < 960)) | ((yy < 460) & ((xx < 330) | (xx > 700)))); O = mx(juba, rampa(L*1.35, [(10, 11, 16), (48, 52, 64), (104, 112, 130), (190, 200, 216)]))
pele = (1-sm(.16, .30, s))*sm(.42, .6, v); O = O*(1+pele[..., None]*np.array([.02, .05, -.03]))   # pele menos roxa
braco = poli(N, [[(742, 470), (830, 540), (930, 620), (1024, 760), (1024, 1100), (866, 1050), (866, 880), (790, 790), (742, 700)]]); fogo = np.where(braco, sm(.22, .62, (R-np.minimum(G, B))/np.maximum(R, .01)), sm(.72, .85, s)*sm(.55, .75, v)*(yy < 420)); q = np.clip(G/np.maximum(R, .01), 0, 1)*.85+.22*sm(.7, 1, v); O = mx(fogo, rampa(q, [(16, 52, 150), (28, 110, 226), (70, 186, 255), (190, 240, 255), (255, 255, 255)]))   # fogo -> gelo
calca = sm(.12, .2, s)*((B > G) & (v < .45) & (yy > 860) & (yy < 1130)); O = O*(1+calca[..., None]*np.array([-.35, .02, .22])); O = np.where(v[..., None] < .42, O*np.array([.96, 1, 1.05]), O)
L0 = None; k = (yy > 612) & (yy < 1500) & (xx > 645) & (xx < 518+np.where(yy < 860, 215, 480)) & ~((xx > 850) & (yy < 1100)); O = np.where(k[..., None] & (yy > 870)[..., None], O[yy, np.clip(1036-xx, 0, 1023)], O); f = np.where(k & (yy > 870), f[yy, np.clip(1036-xx, 0, 1023)], f)   # perna esquerda = espelho da direita (sem o clarão do braço)
chf = poli(N, [[(30, 220), (160, 230), (160, 420), (215, 440), (205, 520), (170, 600), (30, 520)], [(1000, 220), (872, 230), (872, 420), (817, 440), (827, 520), (862, 600), (1000, 520)], [(995, 340), (1024, 340), (1024, 560), (995, 560)]])   # os chifres saem
met = sm(.34, .22, s) if 0 else (1-sm(.22, .34, s))*(yy > 1060)*(yy < 1370); O = mx(met, rampa(L*1.5, [(24, 30, 44), (84, 98, 122), (150, 166, 190), (216, 226, 240)]))   # caneleiras de aço
salva(enche(O, f | chf | ((N.min(2) > 225) & (yy > 640) & ((xx > 700) | (yy > 1000)))), 'nicolau.jpg')

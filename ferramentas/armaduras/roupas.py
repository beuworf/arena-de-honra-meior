"""Junta as peças de placa das roupas das classes (§ "Roupas das classes" do index.html) em modelos/roupas.json.
Lê modelos/arm_<conjunto>.json (Modular Warrior) e a paleta de arm_base.json; tira o forro preto (o herói usa a roupa por baixo) e os dedos das
manoplas, e troca a textura pelo tipo de cada triângulo (u = 0 metal, 1 borda, 2 couro/tecido, 3 joia/brilho), que o jogo pinta com as cores da classe.
Uso (na raiz do projeto): python ferramentas/armaduras/roupas.py"""
import base64, json, struct, zlib
import numpy as np

PECAS = {'I004': 'Shoulder Chestplate Gauntlets Belt Legguards Boots', 'G005': 'Shoulder Chestplate Gauntlets Belt Legguards Boots',
         'DS002': 'Shoulder Chestplate Gauntlets Belt Legguards Boots', 'B001': 'Shoulder Chestplate Gauntlets Legguards Boots', 'G002': 'Shoulder'}
TIPO = {'b1b1b1': 0, 'bf6060': 0, 'bf8f60': 0, 'bfaf60': 0, 'bfa78f': 1, 'bf9f60': 1, '909090': 1, '805020': 1,
        '9f5d3c': 2, '805540': 2, '600000': 2, '9f7828': 2, '9f7e3c': 2, 'bf8f8f': 3, 'fff4bf': 3, 'bfffff': 3, '000000': 2}


def png(d):
    r = base64.b64decode(d.split(',')[1]); i = 8; z = b''
    while i < len(r):
        n, t = struct.unpack('>I4s', r[i:i + 8]); c = r[i + 8:i + 8 + n]; i += 12 + n
        if t == b'IHDR': w, h = struct.unpack('>II', c[:8])
        if t == b'IDAT': z += c
    raw = zlib.decompress(z); st = w * 4; out = np.zeros((h, st), np.uint8); prev = [0] * st   # RGBA de 8 bits
    for y in range(h):
        f = raw[y * (st + 1)]; l = list(raw[y * (st + 1) + 1:(y + 1) * (st + 1)])
        for x in range(st):
            a = l[x - 4] if x >= 4 else 0; u = prev[x]; q = prev[x - 4] if x >= 4 else 0; p = a + u - q
            pa, pb, pc = abs(p - a), abs(p - u), abs(p - q)
            l[x] = (l[x] + [0, a, u, (a + u) // 2, a if pa <= pb and pa <= pc else u if pb <= pc else q][f]) & 255
        out[y] = l; prev = l
    return out.reshape(h, w, 4)[..., :3]


T = png(json.load(open('modelos/arm_base.json'))['tex']); H, L = T.shape[:2]
D = lambda t, s: np.frombuffer(base64.b64decode(s), t)
E = lambda t, a: base64.b64encode(np.ascontiguousarray(a, t).tobytes()).decode()
sai, tot = {}, 0
for conj, nomes in PECAS.items():
    for p in json.load(open(f'modelos/arm_{conj}.json'))['p']:
        if p['s'] not in nomes.split(): continue
        P, N, U = D('<i2', p['p']).reshape(-1, 3), D('i1', p['n']).reshape(-1, 3), D('<u2', p['u']).reshape(-1, 2) / 65535
        I, W, X = D('u1', p['i']).reshape(-1, 4), D('u1', p['w']).reshape(-1, 4), D('<u4' if p.get('x32') else '<u2', p['x']).reshape(-1, 3)
        cor = ['%02x%02x%02x' % tuple(c) for c in T[np.minimum((U[:, 1] * H).astype(int), H - 1), np.minimum((U[:, 0] * L).astype(int), L - 1)]]
        dedo = np.array(['f_' in b or 'thumb' in b for b in p['b']])[I[np.arange(len(I)), W.argmax(1)]]
        X = np.array([t for t in X if cor[t[0]] != '2b2b2b' and not dedo[t].any()])
        us, inv = np.unique(X, return_inverse=True); tipo = np.array([TIPO[cor[i]] for i in us]); tot += len(us)
        k = conj + ('F' if p['s'] == 'Boots' else p['s'][0])   # S ombreiras, C peitoral, G manoplas, B cinto, L perneiras, F botas
        sai[k] = {'s': k, 'b': p['b'], 'p': E('<i2', P[us]), 'n': E('i1', N[us]), 'u': E('<u2', np.stack([tipo * 16384, tipo * 0], 1)),
                                 'i': E('u1', I[us]), 'w': E('u1', W[us]), 'x': E('<u2', inv.reshape(-1))}
        print(conj, p['s'], len(P), '->', len(us))
json.dump({'m': sai}, open('modelos/roupas.json', 'w'), separators=(',', ':'))
print(tot, 'vértices;', list(sai))

#!/usr/bin/env python3
# Acessórios das classes (chapéus, elmos e capas) tirados dos personagens do pacote
# "KayKit Character Pack: Adventurers" (Kay Lousberg, CC0; repositório
# KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0 no GitHub) e gravados em
# modelos/acessorios.json no mesmo formato compacto de modelos/equip.json:
#   [posição Int16 ×10000, normal Int8 ×127, cor Uint8 (amostrada da textura pela UV), índices Uint16], em base64.
# A malha fica nas unidades do KayKit, com a rotação e a posição do nó já aplicadas (origem = osso da cabeça ou do peito); o jogo ajusta escala e posição ao prender no osso.
# Os que começam com 's' (inimigos comuns) vêm do "KayKit Character Pack: Skeletons" (Kay Lousberg, CC0; repositório KayKit-Character-Pack-Skeletons-1.0).
# Uso: python3 acessorios.py <pasta Characters/gltf do Adventurers> <idem do Skeletons> <saída.json>
import base64, json, struct, sys
from PIL import Image
import math

SRC, SRC2, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
# nome no jogo: (arquivo, nó, textura)
ITENS = {
    'aMageHat': ('Mage.glb', 'Mage_Hat'),
    'aMageCape': ('Mage.glb', 'Mage_Cape'),
    'aKnightHelm': ('Knight.glb', 'Knight_Helmet'),
    'aKnightCape': ('Knight.glb', 'Knight_Cape'),
    'aBarbHat': ('Barbarian.glb', 'Barbarian_Hat'),
    'aBarbCape': ('Barbarian.glb', 'Barbarian_Cape'),
    'aRogueCape': ('Rogue.glb', 'Rogue_Cape'),
    'sMageHat': ('Skeleton_Mage.glb', 'Skeleton_Mage_Hat'),
    'sHood': ('Skeleton_Rogue.glb', 'Skeleton_Rogue_Hood'),
    'sCape': ('Skeleton_Rogue.glb', 'Skeleton_Rogue_Cape'),
    'sHelm': ('Skeleton_Warrior.glb', 'Skeleton_Warrior_Helmet'),
}
CT = {5120: 'b', 5121: 'B', 5122: 'h', 5123: 'H', 5125: 'I', 5126: 'f'}
NC = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}


def glb(path):
    b = open(path, 'rb').read()
    l0 = struct.unpack('<I', b[12:16])[0]
    j = json.loads(b[20:20 + l0])
    o = 20 + l0
    l1 = struct.unpack('<I', b[o:o + 4])[0]
    return j, b[o + 8:o + 8 + l1]


def acc(j, bin_, i):
    a = j['accessors'][i]
    bv = j['bufferViews'][a['bufferView']]
    n, k, t = a['count'], NC[a['type']], CT[a['componentType']]
    sz = struct.calcsize(t)
    st = bv.get('byteStride', sz * k)
    base = bv.get('byteOffset', 0) + a.get('byteOffset', 0)
    out = []
    for q in range(n):
        out.append(struct.unpack_from('<' + t * k, bin_, base + q * st))
    return out


def texture(j, bin_):
    im = j['images'][0]
    if 'bufferView' in im:
        bv = j['bufferViews'][im['bufferView']]
        import io
        data = bin_[bv.get('byteOffset', 0):bv.get('byteOffset', 0) + bv['byteLength']]
        return Image.open(io.BytesIO(data)).convert('RGB')
    return Image.open(SRC + '/' + im['uri']).convert('RGB')


def qrot(q, v):
    x, y, z, w = q
    vx, vy, vz = v
    # v' = q v q*
    ix = w * vx + y * vz - z * vy
    iy = w * vy + z * vx - x * vz
    iz = w * vz + x * vy - y * vx
    iw = -x * vx - y * vy - z * vz
    return (ix * w + iw * -x + iy * -z - iz * -y,
            iy * w + iw * -y + iz * -x - ix * -z,
            iz * w + iw * -z + ix * -y - iy * -x)


res, info = {}, {}
for key, (fn, node) in ITENS.items():
    j, bin_ = glb((SRC2 if fn.startswith('Skeleton') else SRC) + '/' + fn)
    tex = texture(j, bin_)
    W, H = tex.size
    nd = next(n for n in j['nodes'] if n['name'] == node)
    q = nd.get('rotation', [0, 0, 0, 1])
    tr = nd.get('translation', [0, 0, 0])
    P, N, C, I = [], [], [], []
    for pm in j['meshes'][nd['mesh']]['primitives']:
        at = pm['attributes']
        pos = acc(j, bin_, at['POSITION'])
        nor = acc(j, bin_, at['NORMAL'])
        uv = acc(j, bin_, at['TEXCOORD_0'])
        idx = [i[0] for i in acc(j, bin_, pm['indices'])]
        o = len(P)
        for p_, n_, u in zip(pos, nor, uv):
            r_ = qrot(q, p_)
            P.append((r_[0] + tr[0], r_[1] + tr[1], r_[2] + tr[2]))
            N.append(qrot(q, n_))
            px = min(W - 1, max(0, int((u[0] % 1) * W)))
            py = min(H - 1, max(0, int((u[1] % 1) * H)))
            C.append(tex.getpixel((px, py)))
        I += [o + i for i in idx]
    mn = [min(p[k] for p in P) for k in range(3)]
    mx = [max(p[k] for p in P) for k in range(3)]
    assert max(abs(v) for p in P for v in p) < 3.2
    pb = struct.pack('<%dh' % (len(P) * 3), *[int(round(v * 1e4)) for p in P for v in p])
    nb = struct.pack('<%db' % (len(N) * 3), *[max(-127, min(127, int(round(v * 127)))) for n in N for v in n])
    cb = bytes([c for col in C for c in col])
    ib = struct.pack('<%dH' % len(I), *I)
    e = lambda x: base64.b64encode(x).decode()
    res[key] = [e(pb), e(nb), e(cb), e(ib)]
    info[key] = {'v': len(P), 't': len(I) // 3, 'min': [round(v, 3) for v in mn], 'max': [round(v, 3) for v in mx]}
json.dump({'v': 1, 'm': res}, open(OUT, 'w'), separators=(',', ':'))
for k, v in info.items():
    print(k, v)

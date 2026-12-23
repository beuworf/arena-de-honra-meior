"""Compacta os modelos para o pacote do itch (usado por itch/montar-zip.py).
Formato FHZ1: 'FHZ1' | u32 tamanho do cabeçalho | cabeçalho JSON | fluxos. O leitor é a função fhUnz do index.html,
que devolve o .glb (ou o JSON) com a mesma estrutura do original: nenhum código que usa os modelos precisa saber disso.
- Números decimais (posição, normal, UV, peso, animação) viram inteiros: posição e escala com 1/16383 do tamanho da peça,
  normal com 1/127, UV com 1/4096, rotação com 1/16383. Índices, ossos, cores e os JSON são guardados sem perda.
- Cada fluxo guarda a diferença para o valor anterior, separado em planos de bytes: o zip e o gzip do itch comprimem bem melhor.
Conferir: node ferramentas/comprimir/conferir.js
"""
import base64, json, re, struct, zlib
import numpy as np
CT = {5120: ('i1', 1), 5121: ('u1', 1), 5122: ('i2', 2), 5123: ('u2', 2), 5125: ('u4', 4), 5126: ('f4', 4)}
NC = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT2': 4, 'MAT3': 9, 'MAT4': 16}
def dl(b): return len(zlib.compress(b, 9))
def zig(d): d = d.astype(np.int32).astype(np.int64); return np.where(d >= 0, 2 * d, -2 * d - 1).astype(np.uint32)
def planos(z, sz):  # n x c de inteiros sem sinal -> planos de bytes (componente por componente)
    by = z.T.reshape(-1).astype('<u4').view(np.uint8).reshape(-1, 4).T
    n = max([k + 1 for k in range(4) if by[k].any()] or [1]); return n, by[:n].tobytes()
def fluxo(a, sz):
    """a: inteiros n x c. Devolve [modo, colunas, planos], bytes: modo 1 = diferença, 2 = direto, 3 = índice novo (maior até aqui)"""
    n = a.size; best = None
    for c in sorted({a.shape[1], 1, 3} if a.shape[1] == 1 else {a.shape[1]}):
        if n % c: continue
        x = a.reshape(-1, c).astype(np.int64)
        P, b = planos(zig(np.diff(x, axis=0, prepend=np.zeros((1, c), np.int64))), sz); L = [([1, c, P], b)]
        if x.min() >= 0: P, b = planos(x, sz); L.append(([2, c, P], b))
        if a.shape[1] == 1 and x.min() >= 0 and sz > 1:
            v = x.reshape(-1); hi = np.concatenate([[0], np.maximum.accumulate(v)[:-1] + 1])
            if (hi - v).min() >= 0: P, b = planos((hi - v).reshape(-1, c), sz); L.append(([3, c, P], b))
        for h, b in L:
            q = dl(b)
            if best is None or q < best[0]: best = (q, h, b)
    return best
def glb(g):
    assert g[:4] == b'glTF'; n = struct.unpack('<I', g[12:16])[0]; h = json.loads(g[20:20 + n])
    tot = struct.unpack('<I', g[8:12])[0]; B = g[28 + n:tot] if tot > 20 + n else b''
    papel = {}
    for m in h.get('meshes', []):
        for p in m['primitives']:
            for k, v in p['attributes'].items(): papel[v] = k.split('_')[0]
            for q in p.get('targets', []):
                for k, v in q.items(): papel[v] = 'M_' + k
    for a in h.get('animations', []):
        for c in a['channels']: s = a['samplers'][c['sampler']]; papel[s['input']] = 'T'; papel[s['output']] = 'A_' + c['target']['path']
    usado = np.zeros(len(B), bool); feitos = set(); S = []; W = []
    for i, a in enumerate(h.get('accessors', [])):
        if 'bufferView' not in a or 'sparse' in a: continue
        v = h['bufferViews'][a['bufferView']]; c = NC[a['type']]; d, sz = CT[a['componentType']]; N = a['count']
        st = v.get('byteStride', c * sz); o = v.get('byteOffset', 0) + a.get('byteOffset', 0); ch = (o, N, st, c, d)
        if ch in feitos or N < 2: continue
        ix = (o + np.arange(N)[:, None] * st + np.arange(c * sz)[None]).reshape(-1)
        if usado[ix].any(): continue   # região repartida com outro acessor: fica como está
        x = np.frombuffer(B, np.uint8)[ix].view('<' + d).reshape(N, c); cru = dl(x.tobytes()); r = papel.get(i, ''); q = None
        if d == 'f4' and np.isfinite(x).all():
            y = x.astype(np.float64); mn = [0] * c; s = 0
            if r in ('POSITION', 'A_translation', 'A_scale') or r == 'M_POSITION':
                mn = y.min(0).tolist(); s = max(np.ptp(y, axis=0).max(), 1e-9) / 16383
            elif r in ('NORMAL', 'TANGENT'): s = 1 / 127
            elif r == 'TEXCOORD': s = 1 / 4096
            elif r == 'WEIGHTS': s = 1 / 255
            elif r == 'A_rotation': s = 1 / 16383
            elif r == 'T': s = 1 / 10000
            if s:
                q = np.round((y - np.array(mn)) / s).astype(np.int64)
                if r == 'WEIGHTS': q[np.arange(N), q.argmax(1)] += np.where(y.sum(1) > .5, 255 - q.sum(1), 0)
                if r == 'T' and (np.diff(q[:, 0]) <= 0).any() or np.abs(q).max() > 2**30: q = None
            if q is not None:
                k, e, b = fluxo(q, 4)
                if k < cru: W.append(b); S.append([o, N, st, c, a['componentType']] + e + [len(b), s, mn])
                else: q = None
        elif d != 'f4':
            k, e, b = fluxo(x.astype(np.int64), sz)
            if k < cru: q = 1; W.append(b); S.append([o, N, st, c, a['componentType']] + e + [len(b)])
        if q is not None: usado[ix] = True; feitos.add(ch)
    # o que sobrou (imagens, acessores guardados inteiros) vai como está
    i = 0; L = np.flatnonzero(np.diff(np.concatenate([[0], (~usado).view(np.int8), [0]])))
    for ini, fim in L.reshape(-1, 2).tolist():
        t = B[ini:fim]
        if not any(t): continue
        W.append(t); S.append([ini, fim - ini])
    return monta({'g': h, 'n': len(B), 's': S}, W)
def monta(cab, W):
    c = json.dumps(cab, ensure_ascii=False, separators=(',', ':')).encode(); c += b' ' * (-len(c) % 4)
    return b'FHZ1' + struct.pack('<I', len(c)) + c + b''.join(W)
def js(txt):
    """JSON com textos em base64: os textos longos saem como bytes filtrados (sem perda)"""
    S = []; W = []
    def anda(o):
        if isinstance(o, dict): return {k: anda(v) for k, v in o.items()}
        if isinstance(o, list): return [anda(v) for v in o]
        if isinstance(o, str) and len(o) >= 200 and len(o) % 4 == 0 and re.fullmatch(r'[A-Za-z0-9+/]+={0,2}', o):
            b = base64.b64decode(o)
            if base64.b64encode(b).decode() != o: return o
            if b[:4] == b'glTF': w = glb(b); W.append(w); S.append([len(w)])
            else:
                m = (dl(b), None, b)
                for d, sz in (('u1', 1), ('<u2', 2), ('<u4', 4)):
                    if len(b) % sz: continue
                    x = np.frombuffer(b, d).astype(np.int64)
                    for c in (1, 2, 3, 4, 9):
                        if x.size % c: continue
                        if sz == 4: P, y = planos(zig(np.diff(x.reshape(-1, c), axis=0, prepend=np.zeros((1, c), np.int64)).astype(np.uint32)), sz)
                        else:
                            df = np.diff(x.reshape(-1, c), axis=0, prepend=np.zeros((1, c), np.int64)); M = 1 << 8 * sz; df = (df + M // 2) % M - M // 2; P, y = planos(zig(df), sz)
                        k = dl(y)
                        if k < m[0]: m = (k, [1, c, P, sz], y)
                W.append(m[2]); S.append([len(m[2]), len(b)] + (m[1] or []))
            return '\u0001%d' % (len(S) - 1)
        return o
    j = anda(json.loads(txt)); return monta({'j': j, 's': S}, W)
def arquivo(txt):
    j = json.loads(txt)
    return glb(base64.b64decode(j['b'])) if isinstance(j, dict) and list(j) == ['b'] else js(txt)

# Devolve as faces do corpo que foram cortadas dos heróis (herois_m/f): lê o corpo completo do Quaternius (CC0) e grava só o índice que falta. Saída: modelos/corpo_inteiro.json
# uso: python corpo_inteiro.py <pasta do pacote extraído>
import json, base64, struct, sys, os, glob, numpy as np
REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'Arena-de-honra-'); T = {5126: '<f4', 5123: '<u2', 5121: 'u1', 5125: '<u4'}; N = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4)
def ler(j, b, i): a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; n = N[a['type']]; d = np.dtype(T[a['componentType']]); st = v.get('byteStride') or d.itemsize*n; o = v.get('byteOffset', 0)+a.get('byteOffset', 0); return np.stack([np.frombuffer(b, d, n, o+k*st) for k in range(a['count'])]) if st != d.itemsize*n else np.frombuffer(b, d, a['count']*n, o).reshape(-1, n)
OUT = {}
for s, nome in (('m', 'Male'), ('f', 'Female')):
    g = base64.b64decode(json.load(open(os.path.join(REPO, 'modelos', 'herois_%s.json' % s)))['b']); n = struct.unpack('<I', g[12:16])[0]; J = json.loads(g[20:20+n]); B = g[28+n:]
    p = next(m for m in J['meshes'] if m['name'].lower() == 'superhero_'+nome.lower())['primitives'][0]; P, U, I = ler(J, B, p['attributes']['POSITION']), ler(J, B, p['attributes']['TEXCOORD_0']), ler(J, B, p['indices']).reshape(-1, 3)
    f = glob.glob(os.path.join(glob.escape(sys.argv[1]), '**', 'Superhero_%s_FullBody.gltf' % nome), recursive=True)[0]; j = json.load(open(f)); b = open(f[:-5]+'.bin', 'rb').read()
    for m in j['meshes']:
        for q in m['primitives']:
            P2 = ler(j, b, q['attributes']['POSITION']); I2 = ler(j, b, q['indices']).reshape(-1, 3).astype(int); print(s, m['name'], len(P2), 'faces', len(I2), 'y', P2[:, 1].min().round(3), P2[:, 1].max().round(3))
            if len(P2) < 5000: continue
            U2 = ler(j, b, q['attributes']['TEXCOORD_0']); print('  jogo', len(P), 'faces', len(I))
            if len(P) == len(P2): print('  diferença máx', np.abs(P-P2).max(), np.abs(U-U2).max()); mp = np.arange(len(P2))
            else: mp = np.array([np.argmin(((P-x)**2).sum(1)+((U-y)**2).sum(1)) for x, y in zip(P2, U2)]); print('  distância máx', np.abs(P[mp]-P2).max())
            ja = {tuple(sorted(t)) for t in I.tolist()}; F = mp[I2]; F = np.array([t for t in F.tolist() if tuple(sorted(t)) not in ja]); print('  faltavam', len(F), 'faces'); OUT[s] = dict(n=len(P), x=base64.b64encode(F.astype('<u2').tobytes()).decode())
f = os.path.join(REPO, 'modelos', 'corpo_inteiro.json'); json.dump(OUT, open(f, 'w', newline=''), separators=(',', ':')); print(os.path.getsize(f)//1024, 'KB')
if 'v' in sys.argv[2:]:
    for s, nome in (('m', 'Male'), ('f', 'Female')):
        g = base64.b64decode(json.load(open(os.path.join(REPO, 'modelos', 'herois_%s.json' % s)))['b']); n = struct.unpack('<I', g[12:16])[0]; J = json.loads(g[20:20+n]); B = g[28+n:]; p = next(m for m in J['meshes'] if m['name'].lower() == 'superhero_'+nome.lower())['primitives'][0]['attributes']
        f = glob.glob(os.path.join(glob.escape(sys.argv[1]), '**', 'Superhero_%s_FullBody.gltf' % nome), recursive=True)[0]; j = json.load(open(f)); b = open(f[:-5]+'.bin', 'rb').read(); q = max((q['attributes'] for m in j['meshes'] for q in m['primitives']), key=lambda a: j['accessors'][a['POSITION']]['count'])
        A, C = ler(J, B, p['POSITION']), ler(j, b, q['POSITION']); print(s, 'zerados', int((np.abs(A).sum(1) < 1e-6).sum()), 'jogo', A.min(0), A.max(0), 'pacote', C.min(0), C.max(0)); D = np.abs(A-C).max(1); print(' iguais', int((D < 1e-4).sum()), 'n diferentes', int((D >= 1e-4).sum())); W = ler(J, B, p['WEIGHTS_0']); print(' pesos soma', W.sum(1).min(), W.sum(1).max(), {k: J['accessors'][v]['componentType'] for k, v in p.items()}); print(' amostras', A[::1500].round(3).tolist(), C[::1500].round(3).tolist())

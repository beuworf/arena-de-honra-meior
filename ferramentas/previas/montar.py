# Junta os quadros gravados pelo gravar.js (um .bin por classe: para cada quadro, tamanho em uint32 + bytes WebP) em previas/wN.webp animado.
# Só biblioteca padrão. Uso: python montar.py pasta_dos_bin pasta_previas
import struct, sys, pathlib
W, H, TOTAL = 288, 162, 3500   # tamanho e duração (ms) das prévias

def pedaco(nome, d):
    return nome + struct.pack('<I', len(d)) + d + (b'\0' if len(d) & 1 else b'')

def vp8(b):   # pedaço de imagem ('VP8 ') de um WebP simples ou estendido
    p = 12
    while p < len(b):
        n = struct.unpack('<I', b[p+4:p+8])[0]
        if b[p:p+4] == b'VP8 ': return b[p+8:p+8+n]
        p += 8 + n + (n & 1)
    raise ValueError('quadro sem VP8')

u24 = lambda v: struct.pack('<I', v)[:3]
for f in sorted(pathlib.Path(sys.argv[1]).glob('w*.bin')):
    b = f.read_bytes(); q = []; p = 0
    while p < len(b):
        n = struct.unpack('<I', b[p:p+4])[0]; q.append(vp8(b[p+4:p+4+n])); p += 4 + n
    corpo = pedaco(b'VP8X', bytes([2, 0, 0, 0]) + u24(W-1) + u24(H-1)) + pedaco(b'ANIM', b'\xff\xff\xff\xff' + struct.pack('<H', 0))
    for i, d in enumerate(q):
        ms = TOTAL*(i+1)//len(q) - TOTAL*i//len(q)
        corpo += pedaco(b'ANMF', u24(0) + u24(0) + u24(W-1) + u24(H-1) + u24(ms) + b'\x02' + pedaco(b'VP8 ', d))
    out = pathlib.Path(sys.argv[2]) / (f.stem + '.webp')
    out.write_bytes(b'RIFF' + struct.pack('<I', len(corpo)+4) + b'WEBP' + corpo)
    print(out.name, len(q), 'quadros', round(out.stat().st_size/1024), 'KB')

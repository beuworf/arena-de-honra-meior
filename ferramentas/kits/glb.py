# lê um .glb simples (posição, cor por vértice, índices) como arrays do numpy; usado por pack.py
import json,struct,numpy as np
CT={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32}
NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
def read(f):
    b=open(f,'rb').read();L=struct.unpack('<I',b[12:16])[0];g=json.loads(b[20:20+L]);bo=20+L+8;bin_=b[bo:]
    def acc(i):
        a=g['accessors'][i];bv=g['bufferViews'][a['bufferView']];n=NC[a['type']];dt=CT[a['componentType']]
        off=bv.get('byteOffset',0)+a.get('byteOffset',0);st=bv.get('byteStride',0);isz=np.dtype(dt).itemsize*n
        if st and st!=isz:
            raw=np.frombuffer(bin_,np.uint8,count=st*a['count'],offset=off).reshape(a['count'],st)[:,:isz].copy();arr=raw.view(dt).reshape(a['count'],n)
        else: arr=np.frombuffer(bin_,dt,count=a['count']*n,offset=off).reshape(a['count'],n)
        if a.get('normalized'): arr=arr.astype(np.float32)/np.iinfo(dt).max
        return arr.astype(np.float32) if dt!=np.uint32 and n>1 else arr
    out=[]
    for nd in g['nodes']:
        if 'mesh' not in nd: continue
        for p in g['meshes'][nd['mesh']]['primitives']:
            P=acc(p['attributes']['POSITION']);C=acc(p['attributes']['COLOR_0'])[:,:3] if 'COLOR_0' in p['attributes'] else np.ones_like(P)
            I=acc(p['indices']).reshape(-1).astype(np.uint32) if 'indices' in p else np.arange(len(P),dtype=np.uint32)
            assert not nd.get('translation') and not nd.get('rotation') and not nd.get('scale')
            out.append((P,C,I))
    P=np.concatenate([o[0] for o in out]);C=np.concatenate([o[1] for o in out]);I=[];k=0
    for o in out: I.append(o[2]+k);k+=len(o[0])
    return P,C,np.concatenate(I)

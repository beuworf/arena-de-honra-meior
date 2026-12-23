# Kits de cenário do Fall With Honor: junta os .glb de modelos/novos/<tema>/ num .glb só por tema (um nó por peça; partes que brilham viram "<peça>_luz"),
# cores em sRGB, sem normais (o jogo calcula), e grava modelos/kit_<tema>.json = {"b": base64}. Uso: python3 -I ferramentas/kits/pack.py e depois node ferramentas/kits/leve.js <node_modules> (deixa as peças pesadas mais leves)
import sys,json,struct,base64,glob,os,numpy as np;sys.dont_write_bytecode=True;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import glb
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));N=R+'/modelos/novos/';O=R+'/modelos/'
KITS={'montanhas':('montanhas',None),'vila':('vila',None),'lago':('lago',None),'portal':('portal',None),'cemiterio':('cemiterio',None),
      'obeliscos':('farao',['obelisco','obelisco_inferno','obelisco_quebrado']),'itens':('itens',['chave','coracao','reliquia_anfora','reliquia_escaravelho','reliquia_idolo'])}
GLOW={'lampiao','lampiao_verde','velas','ferraria'}
def srgb(c):return np.where(c<=.0031308,c*12.92,1.055*np.power(np.clip(c,0,1),1/2.4)-.055)
def part(P,C,I):
    u,inv=np.unique(I,return_inverse=True);return P[u],C[u],inv.astype(np.uint32)
for kit,(d,only) in KITS.items():
    fs=sorted(glob.glob(N+d+'/*.glb'));fs=[f for f in fs if only is None or os.path.basename(f)[:-4] in only]
    items=[]
    for f in fs:
        n=os.path.basename(f)[:-4];P,C,I=glb.read(f);t=I.reshape(-1,3)
        if n in GLOW or n=='portal_runas':
            tc=C[t[:,0]];mx=tc.max(1);mn=tc.min(1);g=(mx>.55)&(mx-mn>.3) if n!='portal_runas' else np.ones(len(t),bool)
            if (~g).sum():items.append((n,)+part(P,C,t[~g].reshape(-1)))
            items.append((n+'_luz',)+part(P,C,t[g].reshape(-1)))
        else: items.append((n,P,C,I))
    bins=b'';bvs=[];accs=[];meshes=[];nodes=[]
    def addbv(data,target):
        global bins
        while len(bins)%4:bins+=b'\0'
        bvs.append({'buffer':0,'byteOffset':len(bins),'byteLength':len(data),'target':target});bins+=data;return len(bvs)-1
    for n,P,C,I in items:
        P=P.astype(np.float32);col=np.concatenate([(srgb(C)*255).round(),np.full((len(C),1),255)],1).astype(np.uint8)
        big=len(P)>65535;Ii=I.astype(np.uint32 if big else np.uint16)
        a0=len(accs);accs.append({'bufferView':addbv(P.tobytes(),34962),'componentType':5126,'count':len(P),'type':'VEC3','min':P.min(0).tolist(),'max':P.max(0).tolist()})
        accs.append({'bufferView':addbv(col.tobytes(),34962),'componentType':5121,'normalized':True,'count':len(P),'type':'VEC4'})
        accs.append({'bufferView':addbv(Ii.tobytes(),34963),'componentType':5125 if big else 5123,'count':len(Ii),'type':'SCALAR'})
        meshes.append({'name':n,'primitives':[{'attributes':{'POSITION':a0,'COLOR_0':a0+1},'indices':a0+2,'material':0}]});nodes.append({'name':n,'mesh':len(meshes)-1})
    while len(bins)%4:bins+=b'\0'
    js={'asset':{'version':'2.0','generator':'Fall With Honor kit (pack.py)'},'scene':0,'scenes':[{'nodes':list(range(len(nodes)))}],'nodes':nodes,'meshes':meshes,'materials':[{'name':'Cor','pbrMetallicRoughness':{'metallicFactor':0,'roughnessFactor':1}}],
        'accessors':accs,'bufferViews':bvs,'buffers':[{'byteLength':len(bins)}]}
    j=json.dumps(js,separators=(',',':')).encode();
    while len(j)%4:j+=b' '
    g=b'glTF'+struct.pack('<II',2,12+8+len(j)+8+len(bins))+struct.pack('<I',len(j))+b'JSON'+j+struct.pack('<I',len(bins))+b'BIN\0'+bins
    open(O+'kit_'+kit+'.json','w').write(json.dumps({'b':base64.b64encode(g).decode()}))
    print(kit,len(items),'peças',sum(len(i[3])//3 for i in items),'tri',round(len(g)/1024),'KB glb')

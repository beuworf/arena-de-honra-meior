# Empacota os modelos novos do combate (Demônio, baú/Mímico, toucado do Faraó, peças das raças) em modelos/*.json ({"b": base64 glb}).
# Uso (na pasta do projeto): python3 -I ferramentas/kits/pack_combate.py  — lê modelos/novos/<tema>/*.glb
import json,struct,base64,os
import os.path as _p
R=_p.join(_p.dirname(_p.dirname(_p.dirname(_p.abspath(__file__)))),'modelos')+'/'
N=R+'novos/'
def rd(fn):
  b=open(fn,'rb').read();l=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+l]);o=20+l;bl=struct.unpack('<I',b[o:o+4])[0];return j,bytearray(b[o+8:o+8+bl])
def wr(j,bb):
  while len(bb)%4:bb.append(0)
  j['buffers']=[{'byteLength':len(bb)}]
  js=json.dumps(j,separators=(',',':')).encode()
  while len(js)%4:js+=b' '
  out=struct.pack('<III',0x46546C67,2,12+8+len(js)+8+len(bb))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(bb),0x004E4942)+bytes(bb)
  return out
def save(name,glb):
  open(R+name+'.json','w').write(json.dumps({'b':base64.b64encode(glb).decode()}))
  print(name,len(glb),'bytes glb')
# cor por vértice: o glTF guarda linear e o jogo desenha sem conversão (saída linear), então grava em sRGB como os outros kits
def srgb(j,bb):
  done=set()
  for m in j['meshes']:
    for p in m['primitives']:
      i=p['attributes'].get('COLOR_0')
      if i is None or i in done:continue
      done.add(i);a=j['accessors'][i];bv=j['bufferViews'][a['bufferView']];c={'VEC3':3,'VEC4':4}[a['type']];ct=a['componentType'];f={5126:'f',5123:'H',5121:'B'}[ct];sz=struct.calcsize(f);st=bv.get('byteStride',sz*c);off=bv.get('byteOffset',0)+a.get('byteOffset',0);mx={5126:1,5123:65535,5121:255}[ct]
      for k in range(a['count']):
        o=off+k*st;v=list(struct.unpack_from('<%d%s'%(c,f),bb,o))
        for q in range(3):
          x=v[q]/mx;x=x*12.92 if x<=.0031308 else 1.055*x**(1/2.4)-.055
          v[q]=x if ct==5126 else max(0,min(mx,round(x*mx)))
        struct.pack_into('<%d%s'%(c,f),bb,o,*v)
# junta vários glb num só: cada arquivo vira um nó-raiz com o nome dado; clipes ganham o prefixo "nome:"
def merge(items):
  J={'asset':{'version':'2.0','generator':'pack.py (Fall With Honor)'},'scene':0,'scenes':[{'nodes':[]}],'nodes':[],'meshes':[],'materials':[],'accessors':[],'bufferViews':[],'skins':[],'animations':[]}
  BB=bytearray()
  for nm,fn in items:
    j,bb=rd(fn);srgb(j,bb)
    while len(BB)%4:BB.append(0)
    base=len(BB);BB+=bb
    nv,na,nm_,nn,ns,nmesh=len(J['bufferViews']),len(J['accessors']),len(J['materials']),len(J['nodes']),len(J['skins']),len(J['meshes'])
    assert not j.get('images') and not j.get('textures'),'texturas não previstas'
    for v in j['bufferViews']:
      v=dict(v);v['buffer']=0;v['byteOffset']=v.get('byteOffset',0)+base;J['bufferViews'].append(v)
    for a in j['accessors']:
      a=dict(a);a['bufferView']+=nv;J['accessors'].append(a)
    for m in j.get('materials',[]):J['materials'].append(m)
    for m in j['meshes']:
      m=json.loads(json.dumps(m))
      for p in m['primitives']:
        p['attributes']={k:v+na for k,v in p['attributes'].items()}
        if 'indices' in p:p['indices']+=na
        if 'material' in p:p['material']+=nm_
      J['meshes'].append(m)
    for x in j['nodes']:
      x=dict(x)
      if 'mesh' in x:x['mesh']+=nmesh
      if 'skin' in x:x['skin']+=ns
      if 'children' in x:x['children']=[c+nn for c in x['children']]
      J['nodes'].append(x)
    for s in j.get('skins',[]):
      s=dict(s);s['joints']=[c+nn for c in s['joints']]
      if 'inverseBindMatrices' in s:s['inverseBindMatrices']+=na
      if 'skeleton' in s:s['skeleton']+=nn
      J['skins'].append(s)
    for a in j.get('animations',[]):
      a=json.loads(json.dumps(a));a['name']=nm+':'+a['name']
      for c in a['channels']:c['target']['node']+=nn
      for s in a['samplers']:s['input']+=na;s['output']+=na
      J['animations'].append(a)
    roots=[r+nn for r in j['scenes'][j.get('scene',0)]['nodes']]
    J['nodes'].append({'name':'K_'+nm,'children':roots});J['scenes'][0]['nodes'].append(len(J['nodes'])-1)
  for k in ('skins','animations'):
    if not J[k]:del J[k]
  return wr(J,BB)
# Demônio: só o esqueleto (nomes e pose de descanso) e os clipes novos; canais parados viram 1 chave
def demon():
  j,bb=rd(N+'demonio/demonio_clipes.glb')
  def acc(i):
    a=j['accessors'][i];bv=j['bufferViews'][a['bufferView']];c={'SCALAR':1,'VEC3':3,'VEC4':4}[a['type']];off=bv.get('byteOffset',0)+a.get('byteOffset',0);st=bv.get('byteStride',4*c)
    assert a['componentType']==5126
    return [struct.unpack_from('<%df'%c,bb,off+k*st) for k in range(a['count'])],a['type']
  keep=[i for i,x in enumerate(j['nodes']) if 'mesh' not in x]
  remap={o:i for i,o in enumerate(keep)}
  nodes=[]
  for o in keep:
    x={k:v for k,v in j['nodes'][o].items() if k in('name','translation','rotation','scale','children')}
    if 'children' in x:x['children']=[remap[c] for c in x['children'] if c in remap]
    if not x.get('children'):x.pop('children',None)
    nodes.append(x)
  roots=[remap[r] for r in j['scenes'][0]['nodes'] if r in remap]
  J={'asset':{'version':'2.0','generator':'pack.py (Fall With Honor)'},'scene':0,'scenes':[{'nodes':roots}],'nodes':nodes,'accessors':[],'bufferViews':[],'animations':[]}
  BB=bytearray()
  def put(vals,typ,mm=False):
    while len(BB)%4:BB.append(0)
    off=len(BB)
    for v in vals:BB.extend(struct.pack('<%df'%len(v),*v))
    J['bufferViews'].append({'buffer':0,'byteOffset':off,'byteLength':len(BB)-off})
    a={'bufferView':len(J['bufferViews'])-1,'componentType':5126,'count':len(vals),'type':typ}
    if mm:a['min']=[min(v[0] for v in vals)];a['max']=[max(v[0] for v in vals)]
    J['accessors'].append(a);return len(J['accessors'])-1
  def bv(data):
    while len(BB)%4:BB.append(0)
    off=len(BB);BB.extend(data);J['bufferViews'].append({'buffer':0,'byteOffset':off,'byteLength':len(data)});return len(J['bufferViews'])-1
  def ac(view,typ,cnt,ct=5126,norm=False,mm=None):
    a={'bufferView':view,'componentType':ct,'count':cnt,'type':typ}
    if norm:a['normalized']=True
    if mm:a['min'],a['max']=mm
    J['accessors'].append(a);return len(J['accessors'])-1
  D={'translation':[0,0,0],'rotation':[0,0,0,1],'scale':[1,1,1]}
  for an in j['animations']:
    if an['name']=='Flying_Idle':continue
    A={'name':an['name'],'channels':[],'samplers':[]}
    TT=max((acc(s['input'])[0] for s in an['samplers']),key=len);TT=[x[0] for x in TT]
    ti=ac(bv(b''.join(struct.pack('<f',x) for x in TT)),'SCALAR',len(TT),mm=([TT[0]],[TT[-1]]))
    for ch in an['channels']:
      if ch['target']['node'] not in remap:continue
      s=an['samplers'][ch['sampler']];T,_=acc(s['input']);T=[x[0] for x in T];V,typ=acc(s['output']);pth=ch['target']['path']
      rest=j['nodes'][ch['target']['node']].get(pth,D[pth])
      if all(max(abs(p-q) for p,q in zip(V[0],v))<1e-5 for v in V) and max(abs(p-q) for p,q in zip(V[0],rest))<1e-4:continue   # parado na pose de descanso: o mixer completa com ela
      if T!=TT:   # reamostra no tempo comum do clipe
        V2=[]
        for x in TT:
          k=max(0,min(len(T)-2,next((i for i in range(len(T)-1) if T[i+1]>=x),len(T)-2)));u=0 if T[k+1]==T[k] else max(0,min(1,(x-T[k])/(T[k+1]-T[k])))
          V2.append(tuple(V[k][c]+(V[k+1][c]-V[k][c])*u for c in range(len(V[k]))))
        V=V2
      if pth=='rotation':
        out=bytearray()
        for q in V:
          n=sum(c*c for c in q)**.5 or 1;out+=struct.pack('<4h',*[max(-32767,min(32767,round(c/n*32767))) for c in q])
        oi=ac(bv(bytes(out)),'VEC4',len(V),5122,True)
      else:oi=ac(bv(b''.join(struct.pack('<%df'%len(v),*v) for v in V)),typ,len(V))
      A['samplers'].append({'input':ti,'output':oi,'interpolation':'LINEAR'})
      A['channels'].append({'sampler':len(A['samplers'])-1,'target':{'node':remap[ch['target']['node']],'path':pth}})
    J['animations'].append(A)
  return wr(J,BB)
save('dm_clipes',demon())
save('kit_bau',merge([('bau',N+'itens/bau.glb'),('mimico',N+'itens/mimico.glb')]))
save('kit_farao',merge([('toucado',N+'farao/toucado.glb'),('gola',N+'farao/gola.glb')]))
RC=['elfo_orelhas','anao_barba','gnomo_gorro','gnomo_orelhas_nariz','goblin_orelhas_nariz','minotauro_chifres_focinho','orc_presas_orelhas','troll_presas_orelhas','urso_orelhas']
save('kit_racas',merge([(n,N+'racas/'+n+'.glb') for n in RC]))

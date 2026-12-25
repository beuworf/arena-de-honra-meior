# Oficina das peças feitas no Blender (usada por missoes.py e poderes.py): a classe Peca junta primitivas e grava() salva o kit em modelos/<arquivo>.json.
import bpy,bmesh,math,random,json,struct,base64,os,sys,numpy as np
from mathutils import Matrix,Vector,Euler
from mathutils.bvhtree import BVHTree
from math import pi,sin,cos
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KIT={};random.seed(7)
hexc=lambda h:((h>>16&255)/255,(h>>8&255)/255,(h&255)/255)
class Peca:
    """junta primitivas numa peça só: vértices, faces, cor por face e se a face é lisa"""
    def __init__(s,n,ao=1):s.n=n;s.V=[];s.F=[];s.M=[Matrix()];s.ao=ao;KIT[n]=s
    def em(s,x=0,y=0,z=0,rx=0,ry=0,rz=0,k=1):s.M.append(s.M[-1]@Matrix.Translation((x,y,z))@Euler((rx,ry,rz),'XYZ').to_matrix().to_4x4()@Matrix.Scale(k,4));return s
    def fim(s):s.M.pop();return s
    def bm(s,b,c,x,y,z,rx,ry,rz,sc,liso,jt):
        T=s.M[-1]@Matrix.Translation((x,y,z))@Euler((rx,ry,rz),'XYZ').to_matrix().to_4x4()@Matrix.Diagonal((*sc,1));bmesh.ops.transform(b,matrix=T,verts=b.verts)
        if T.determinant()<0:bmesh.ops.reverse_faces(b,faces=b.faces)
        bmesh.ops.triangulate(b,faces=[f for f in b.faces if len(f.verts)>4]);k=len(s.V);b.verts.index_update();s.V+=[v.co.copy() for v in b.verts];C=hexc(c)
        for f in b.faces:
            j=1+random.uniform(-jt,jt);s.F.append(([k+v.index for v in f.verts],tuple(min(1,q*j) for q in C),liso))
        b.free()
    def cubo(s,w,h,d,x,y,z,c,rx=0,ry=0,rz=0,bv=.03,topo=1,jt=.04,liso=0,rug=0):
        b=bmesh.new();bmesh.ops.create_cube(b,size=1)
        for v in b.verts:
            v.co.x*=w*(topo if v.co.y>0 else 1);v.co.z*=d*(topo if v.co.y>0 else 1);v.co.y*=h
        if bv:bmesh.ops.bevel(b,geom=b.edges[:],offset=min(bv,.45*min(w,h,d)),segments=1,affect='EDGES',profile=.5)
        if rug:
            for v in b.verts:v.co+=Vector([random.uniform(-rug,rug) for _ in range(3)])
        s.bm(b,c,x,y,z,rx,ry,rz,(1,1,1),liso,jt);return s
    def cil(s,r1,r2,h,x,y,z,c,n=10,rx=0,ry=0,rz=0,sc=(1,1,1),liso=1,jt=.03,bv=0):
        b=bmesh.new();bmesh.ops.create_cone(b,cap_ends=True,segments=n,radius1=max(r1,.001),radius2=max(r2,.001),depth=h);bmesh.ops.rotate(b,verts=b.verts,matrix=Matrix.Rotation(-pi/2,3,'X'))
        if bv:bmesh.ops.bevel(b,geom=[e for e in b.edges if abs(e.verts[0].co.y-e.verts[1].co.y)<1e-5],offset=bv,segments=1,affect='EDGES',profile=.5)
        s.bm(b,c,x,y,z,rx,ry,rz,sc,liso,jt);return s
    def bola(s,r,x,y,z,c,sc=(1,1,1),u=12,v=8,rx=0,ry=0,rz=0,liso=1,jt=.03):
        b=bmesh.new();bmesh.ops.create_uvsphere(b,u_segments=u,v_segments=v,radius=r);bmesh.ops.rotate(b,verts=b.verts,matrix=Matrix.Rotation(-pi/2,3,'X'));s.bm(b,c,x,y,z,rx,ry,rz,sc,liso,jt);return s
    def pedra(s,r,x,y,z,c,sc=(1,1,1),d=1,rug=.16,ry=0,rx=0,jt=.06):
        b=bmesh.new();bmesh.ops.create_icosphere(b,subdivisions=d,radius=r)
        for v in b.verts:v.co*=1+random.uniform(-rug,rug)
        s.bm(b,c,x,y,z,rx,ry,0,sc,0,jt);return s
    def aro(s,r,t,x,y,z,c,n=16,m=6,rx=0,ry=0,rz=0,sc=(1,1,1),a0=0,a1=2*pi,liso=1,jt=.03):
        """anel (ou arco) deitado no plano xz"""
        b=bmesh.new();L=[];cheio=a1-a0>=2*pi-.001
        for i in range(n if cheio else n+1):
            a=a0+(a1-a0)*i/n;L.append([b.verts.new(((r+t*cos(q/m*2*pi))*cos(a),t*sin(q/m*2*pi),(r+t*cos(q/m*2*pi))*sin(a))) for q in range(m)])
        for i in range(n):
            A,B=L[i],L[(i+1)%len(L)]
            for q in range(m):b.faces.new((A[q],A[(q+1)%m],B[(q+1)%m],B[q]))
        if not cheio:b.faces.new(L[0][::-1]);b.faces.new(L[-1])
        bmesh.ops.recalc_face_normals(b,faces=b.faces);s.bm(b,c,x,y,z,rx,ry,rz,sc,liso,jt);return s
    def tubo(s,P,r,c,m=6,liso=1,jt=.03):
        """tubo por uma lista de pontos; r = número ou lista"""
        b=bmesh.new();P=[Vector(q) for q in P];L=[];rs=r if isinstance(r,(list,tuple)) else [r]*len(P);u=None
        for i,q in enumerate(P):
            d=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized();u=(d.orthogonal() if u is None else (u-d*u.dot(d))).normalized();w=d.cross(u)
            L.append([b.verts.new(q+(u*cos(k/m*2*pi)+w*sin(k/m*2*pi))*max(rs[i],.002)) for k in range(m)])
        for i in range(len(P)-1):
            for k in range(m):b.faces.new((L[i][k],L[i][(k+1)%m],L[i+1][(k+1)%m],L[i+1][k]))
        b.faces.new(L[0][::-1]);b.faces.new(L[-1]);bmesh.ops.recalc_face_normals(b,faces=b.faces);s.bm(b,c,0,0,0,0,0,0,(1,1,1),liso,jt);return s
    def perfil(s,P,d,x,y,z,c,rx=0,ry=0,rz=0,bv=.04,jt=.03,liso=0):
        """contorno P (x,y) no plano xy, com espessura d em z"""
        b=bmesh.new();f=b.faces.new([b.verts.new((a,q,-d/2)) for a,q in P]);e=bmesh.ops.extrude_face_region(b,geom=[f]);bmesh.ops.translate(b,verts=[v for v in e['geom'] if isinstance(v,bmesh.types.BMVert)],vec=(0,0,d));bmesh.ops.recalc_face_normals(b,faces=b.faces)
        if bv:bmesh.ops.bevel(b,geom=[e for e in b.edges if abs(e.verts[0].co.z-e.verts[1].co.z)<1e-5],offset=bv,segments=1,affect='EDGES',profile=.5)
        bmesh.ops.triangulate(b,faces=[f for f in b.faces if len(f.verts)>4]);s.bm(b,c,x,y,z,rx,ry,rz,(1,1,1),liso,jt);return s
    def corrente(s,P,k=.09,c=0x4a4a52):
        """elos ao longo da linha P"""
        P=[Vector(q) for q in P];L=[(P[i+1]-P[i]).length for i in range(len(P)-1)];T=sum(L);n=max(2,round(T/(k*2.1)))
        for i in range(n):
            u=(i+.5)/n*T;j=0
            while j<len(L)-1 and u>L[j]:u-=L[j];j+=1
            q=P[j].lerp(P[j+1],u/L[j]);d=(P[j+1]-P[j]).normalized();e=d.to_track_quat('X','Y').to_matrix().to_4x4()@Matrix.Rotation(pi/2*(i%2),4,'X')
            s.M.append(s.M[-1]@Matrix.Translation(q)@e);s.aro(k,k*.3,0,0,0,c,8,4,sc=(1.35,1,.85));s.M.pop()
        return s
    def pronta(s):
        """solta vértices por face (faces lisas dividem normais), pinta com sombra de contato e devolve posições, cores e índices"""
        bvh=BVHTree.FromPolygons(s.V,[f[0] for f in s.F]) if s.ao else None;mp={};P=[];C=[];I=[];cache={};rnd=random.Random(3);D=[]
        for i in range(26):
            z=(i+.5)/26;a=i*2.39996;q=math.sqrt(1-z*z);D.append(Vector((q*cos(a),q*sin(a),z)))
        def ao(v,n):
            k=(round(v.x,3),round(v.y,3),round(v.z,3),round(n.x,1),round(n.y,1),round(n.z,1))
            if k in cache:return cache[k]
            M=n.to_track_quat('Z','Y').to_matrix();h=0
            for d in D:
                r=M@d;q=bvh.ray_cast(v+n*.012,r,.9)
                if q[0] is not None:h+=1-q[3]/.9*.7
                elif r.y<-.01 and v.y+n.y*.012>=0 and (v.y/-r.y)<.9:h+=.5*(1-(v.y/-r.y)/.9)
            cache[k]=1-.62*min(1,h/26*1.35);return cache[k]
        for f,c,liso in s.F:
            Q=[s.V[i] for i in f];n=(Q[1]-Q[0]).cross(Q[2]-Q[0])
            if n.length<1e-9:
                if len(Q)>3:n=(Q[2]-Q[0]).cross(Q[3]-Q[0])
                if n.length<1e-9:continue
            n.normalize();ix=[]
            for i in f:
                v=s.V[i];key=(i,tuple(round(q,2) for q in c)) if liso else None;j=mp.get(key) if key else None
                if j is None:
                    k=ao(v,n) if s.ao else 1;j=len(P);P.append((v.x,v.y,v.z));C.append(tuple(q*k for q in c))
                    if key:mp[key]=j
                ix.append(j)
            for k in range(1,len(ix)-1):I+=[ix[0],ix[k],ix[k+1]]
        return np.array(P,np.float32),np.array(C,np.float32),np.array(I,np.uint32)
def cranio(s,c=0xf2ead2,e=0xb8a888,olho=0x201018,k=1):
    """caveira: crânio, testa, maçãs do rosto, órbitas fundas com brilho, nariz, dentes e queixo; rosto em +z"""
    s.em(k=k).bola(.32,0,.15,-.08,c,(.98,.86,1.12),11,8,liso=0,jt=.05).cubo(.5,.13,.16,0,.13,.2,c,bv=.05).cubo(.3,.34,.2,0,-.08,.17,c,bv=.05,topo=1.25)
    for a in(-1,1):
        s.cubo(.2,.12,.18,a*.2,-.08,.17,c,ry=a*.5,bv=.04).bola(.105,a*.135,.02,.255,0x140c10,(1.05,1,.5),8,6,liso=0).bola(.045,a*.135,.02,.31,olho,(1,1,.6),8,6)
        s.cubo(.2,.055,.08,a*.14,.115,.29,e,rz=a*.32,bv=.02).cubo(.07,.26,.14,a*.19,-.24,.04,e,rz=a*-.12,bv=.03)
    s.cubo(.075,.1,.05,0,-.085,.27,0x140c10,bv=.012,topo=.25).cubo(.3,.11,.2,0,-.375,.13,e,bv=.045,topo=1.1)
    for i in range(5):s.cubo(.044,.07,.05,-.1+i*.05,-.235,.25,0xf6eccc,bv=.01).cubo(.04,.055,.05,-.1+i*.05,-.31,.225,0xe6d8b0,bv=.01)
    return s.fim()
def grava(arq,gerador):
    """grava no formato dos outros kits (posição, cor em bytes, índices)"""
    bins=b'';bvs=[];accs=[];meshes=[];nodes=[];tot=0
    def bv(d,t):
        nonlocal bins
        while len(bins)%4:bins+=b'\0'
        bvs.append({'buffer':0,'byteOffset':len(bins),'byteLength':len(d),'target':t});bins+=d;return len(bvs)-1
    for n,p in KIT.items():
        P,C,I=p.pronta();tot+=len(I)//3;col=np.concatenate([(np.clip(C,0,1)*255).round(),np.full((len(C),1),255)],1).astype(np.uint8);a0=len(accs);assert len(P)<65536
        accs+=[{'bufferView':bv(P.tobytes(),34962),'componentType':5126,'count':len(P),'type':'VEC3','min':P.min(0).tolist(),'max':P.max(0).tolist()},{'bufferView':bv(col.tobytes(),34962),'componentType':5121,'normalized':True,'count':len(P),'type':'VEC4'},{'bufferView':bv(I.astype(np.uint16).tobytes(),34963),'componentType':5123,'count':len(I),'type':'SCALAR'}]
        meshes.append({'name':n,'primitives':[{'attributes':{'POSITION':a0,'COLOR_0':a0+1},'indices':a0+2,'material':0}]});nodes.append({'name':n,'mesh':len(meshes)-1});print(n,len(I)//3,'tri',P.min(0).round(2),P.max(0).round(2))
    while len(bins)%4:bins+=b'\0'
    J={'asset':{'version':'2.0','generator':'Fall With Honor kit ('+gerador+')'},'scene':0,'scenes':[{'nodes':list(range(len(nodes)))}],'nodes':nodes,'meshes':meshes,'materials':[{'name':'Cor','pbrMetallicRoughness':{'metallicFactor':0,'roughnessFactor':1}}],'accessors':accs,'bufferViews':bvs,'buffers':[{'byteLength':len(bins)}]}
    j=json.dumps(J,separators=(',',':')).encode();j+=b' '*(-len(j)%4)
    g=b'glTF'+struct.pack('<II',2,12+8+len(j)+8+len(bins))+struct.pack('<I',len(j))+b'JSON'+j+struct.pack('<I',len(bins))+b'BIN\0'+bins
    open(R+'/modelos/'+arq,'w').write(json.dumps({'b':base64.b64encode(g).decode()}));print('total',tot,'tri',len(g)//1024,'KB')

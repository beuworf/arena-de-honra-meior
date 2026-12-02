# Converte modelos OBJ/MTL do "Ultimate Nature Pack" (Quaternius, CC0) para modelos/natureza2.json.
# Uso: python3 converter.py <pasta OBJ> <saida.json>
# Cada modelo vira: [posições Int16 ×1000 (triângulos soltos, 9 valores por triângulo), material de cada triângulo (Uint8), paleta de cores (hex sRGB)]
# O jogo calcula as normais (sombreamento facetado, como no pacote) e pinta cada triângulo com a cor do material.
import sys,os,json,base64,struct
SEL=['Cactus_1','Cactus_2','Cactus_3','Cactus_5','CactusFlowers_2','CactusFlowers_3','PalmTree_1','PalmTree_2','PalmTree_3',
 'CommonTree_Autumn_1','CommonTree_Autumn_2','CommonTree_Autumn_3','BirchTree_Autumn_1','BushBerries_1','BushBerries_2','WoodLog','TreeStump',
 'CommonTree_Dead_1','CommonTree_Dead_2','CommonTree_Dead_3','CommonTree_Dead_4','Corn_1','Corn_2','Wheat','Lilypad','Willow_1','Willow_2','Plant_1','Plant_2',
 'PineTree_Snow_1','PineTree_Snow_2','PineTree_Snow_3','PineTree_Snow_4','Rock_Snow_1','Rock_Snow_2','Rock_Snow_3','Rock_1','Rock_2','Rock_3','Bush_Snow_1','TreeStump_Snow','WoodLog_Snow',
 'CommonTree_Dead_Snow_1','CommonTree_Dead_Snow_2','Willow_Dead_1','Willow_Dead_2','Willow_Dead_3','Rock_Moss_1','Rock_Moss_2','Rock_Moss_3','TreeStump_Moss','WoodLog_Moss']
def srgb(c):return 12.92*c if c<=.0031308 else 1.055*c**(1/2.4)-.055
def mtl(p):
    M={};cur=None
    for l in open(p):
        s=l.split()
        if not s:continue
        if s[0]=='newmtl':cur=s[1]
        elif s[0]=='Kd':r,g,b=(min(255,round(srgb(float(x))*255)) for x in s[1:4]);M[cur]=(r<<16)|(g<<8)|b
    return M
def conv(d,n):
    M=mtl(os.path.join(d,n+'.mtl'));V=[];T=[];mi=[];pal=[];cur=0
    for l in open(os.path.join(d,n+'.obj')):
        s=l.split()
        if not s:continue
        if s[0]=='v':V.append(tuple(float(x) for x in s[1:4]))
        elif s[0]=='usemtl':
            c=M.get(s[1],0x888888)
            if c not in pal:pal.append(c)
            cur=pal.index(c)
        elif s[0]=='f':
            ix=[int(x.split('/')[0])-1 for x in s[1:]]
            for k in range(1,len(ix)-1):T.append((ix[0],ix[k],ix[k+1]));mi.append(cur)
    P=[]
    for t in T:
        for i in t:P.extend(max(-32767,min(32767,round(c*1000))) for c in V[i])
    return [base64.b64encode(struct.pack('<%dh'%len(P),*P)).decode(),base64.b64encode(bytes(mi)).decode(),pal]
d,out=sys.argv[1],sys.argv[2]
J={'m':{n:conv(d,n) for n in SEL}}
open(out,'w').write(json.dumps(J,separators=(',',':')))
print(len(SEL),'modelos',os.path.getsize(out)//1024,'KB')

# Converte as peças do "Modular Temple" (OBJ/MTL) para modelos/templo.json.
# Uso: python3 converter.py <pasta com os OBJ e o MTL> <saida.json>
# Cada peça: [posições Int16 ×1000 (triângulos soltos), material de cada triângulo (Uint8), nomes dos materiais, caixa [minx,miny,minz,maxx,maxy,maxz]]
# e a paleta {material: cor hex sRGB}. O jogo pinta cada triângulo pela paleta da fase (arenito na entrada do castelo, pedra escura no castelo).
import sys,os,json,base64,struct
SEL=['Wall_Ruined_Full_1','Wall_Ruined_Full_2','Wall_Ruined_Half_1','Wall_Ruined_Half_2','Wall_Ruined_Full_Cracked_1','Wall_Ruined_Corner_Outer_1',
 'Pillar_Large_Base','Pillar_Large_Middle','Pillar_Large_Top','Pillar_Large_Arch_Top','Pillar_Large_Beam',
 'Tower_Bottom','Tower_Wall_Tall_Windows','Tower_Parapet_Braced_Crowned','Wall_Straight_Doorway_Large','Wall_Straight_Window_Tall',
 'Prop_Flag_Sun','Prop_Flag_Moon','Prop_Flag_Stars','Prop_Flag_Eclipse','Prop_Flag_Stand_Top','Prop_Flag_Stand_Extension',
 'Prop_Rubble_1','Prop_Rubble_2','Prop_Vase','Prop_Vase_1','Prop_Vase_2','Prop_Vase_3','Prop_Rug_Middle','Prop_Rug_Side','Prop_Rug_Sun','Prop_Rug_Moon',
 'Floor_Ruined_Straight_1','Floor_Ruined_Corner_Inner_1','Stairs_Steps_Straight']
def srgb(c):return 12.92*c if c<=.0031308 else 1.055*c**(1/2.4)-.055
def mtl(p):
    M={};cur=None
    for l in open(p):
        s=l.split()
        if not s:continue
        if s[0]=='newmtl':cur=s[1]
        elif s[0]=='Kd':r,g,b=(min(255,round(float(x)*255)) for x in s[1:4]);M[cur]=(r<<16)|(g<<8)|b
    return M
d,out=sys.argv[1],sys.argv[2];M=mtl(os.path.join(d,'Materials_Modular_Temple.mtl'));J={'pal':M,'m':{}}
for n in SEL:
    V=[];T=[];mi=[];names=[];cur=0
    for l in open(os.path.join(d,n+'.obj')):
        s=l.split()
        if not s:continue
        if s[0]=='v':V.append(tuple(float(x) for x in s[1:4]))
        elif s[0]=='usemtl':
            if s[1] not in names:names.append(s[1])
            cur=names.index(s[1])
        elif s[0]=='f':
            ix=[int(x.split('/')[0])-1 for x in s[1:]]
            for k in range(1,len(ix)-1):T.append((ix[0],ix[k],ix[k+1]));mi.append(cur)
    P=[]
    for t in T:
        for i in t:P.extend(round(c*1000) for c in V[i])
    xs=[v[0] for v in V];ys=[v[1] for v in V];zs=[v[2] for v in V]
    J['m'][n]=[base64.b64encode(struct.pack('<%dh'%len(P),*P)).decode(),base64.b64encode(bytes(mi)).decode(),names,[round(min(xs),3),round(min(ys),3),round(min(zs),3),round(max(xs),3),round(max(ys),3),round(max(zs),3)]]
open(out,'w').write(json.dumps(J,separators=(',',':')))
print(len(SEL),'peças',os.path.getsize(out)//1024,'KB')

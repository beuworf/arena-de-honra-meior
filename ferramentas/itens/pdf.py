# Gera docs/itens-grandes.pdf a partir de docs/itens.json (saída de itens.py) e do sprite de ícones do index.html.
# uso: python3 ferramentas/itens/pdf.py   (na raiz do projeto; precisa de reportlab e Pillow)
import json,base64,io,re
from PIL import Image
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate,Paragraph,Table,TableStyle,Spacer,Image as RLImage,KeepTogether,PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
d=json.load(open('docs/itens.json'));html=open('index.html').read()
spr=Image.open(io.BytesIO(base64.b64decode(re.search(r'\.ic\{--s:32px;[^}]*?url\(data:image/png;base64,([A-Za-z0-9+/=]+)\)',html).group(1)))).convert('RGBA');S=spr.height
ITS={k:v for k,v,_ in re.findall(r"(\w+):\['([^']+)',(-?[\d.]+),'[^']*'\]",html[html.find('const ITS='):html.find('const IKS=')])}
UN={k:u for k,u in re.findall(r"(\w+):\['[^']+',-?[\d.]+,'([^']*)'\]",html[html.find('const ITS='):html.find('const IKS=')])}
MUL={k:float(m) for k,m in re.findall(r"(\w+):\['[^']+',(-?[\d.]+),",html[html.find('const ITS='):html.find('const IKS=')])}
def tx(k,v):
    x=round(v*MUL[k]*100)/100;s=('%g'%x).replace('.',',');return ('+' if x>0 else '')+s+UN[k]+' '+ITS[k]
NM={r[0]:r[1] for r in d['basicos']+d['iniciais']+d['grandes']}
def icon(k,sz=14):
    im=spr.crop((k*S,0,(k+1)*S,S)).resize((S*4,S*4),Image.NEAREST);bg=Image.new('RGBA',im.size,(38,32,28,255));bg.alpha_composite(im);b=io.BytesIO();bg.convert('RGB').save(b,'PNG');b.seek(0);return RLImage(b,sz*mm,sz*mm)
ESC=colors.HexColor('#2a2420');CIN=colors.HexColor('#6a625a')
st=lambda **k:ParagraphStyle('x',fontName=k.pop('f','Helvetica'),**k)
T=st(f='Helvetica-Bold',fontSize=20,leading=24,textColor=ESC,spaceAfter=2);H2=st(f='Helvetica-Bold',fontSize=14,leading=18,textColor=colors.HexColor('#8a5a12'),spaceBefore=8,spaceAfter=6);Sub=st(fontSize=9.5,leading=13,textColor=CIN,spaceAfter=10)
N=st(f='Helvetica-Bold',fontSize=11.5,leading=14,textColor=ESC);Hab=st(fontSize=9,leading=12,textColor=ESC);At=st(fontSize=9,leading=12,textColor=colors.HexColor('#1f5a2a'));Mi=st(fontSize=7.8,leading=10,textColor=CIN)
def row(ic,txt):
    t=Table([[icon(ic),txt]],colWidths=[18*mm,None]);t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),6),('LINEBELOW',(0,0),(-1,-1),.4,colors.HexColor('#d8cfc2'))]))
    return KeepTogether([t,Spacer(1,4)])
rec=lambda q:' ou '.join(NM[o] for o in q.split('|'))
doc=SimpleDocTemplate('docs/itens-grandes.pdf',pagesize=A4,leftMargin=16*mm,rightMargin=16*mm,topMargin=14*mm,bottomMargin=14*mm,title='Arena de Honra — Itens',author='Arena de Honra')
F=[Paragraph('Arena de Honra — Itens',T),Paragraph('Qualquer classe pode comprar qualquer item: o arquétipo só indica para quem o item foi pensado. Todas as classes têm todos os atributos; os que não são da classe valem pouco (25%), então o item funciona, mas rende menos. Valores como aparecem na loja; com o aprimoramento os atributos dobram.',Sub),
   Paragraph('Itens iniciais (escolha 1 antes da partida)',H2),Paragraph('O item inicial cresce a cada nível do personagem e é parte da receita de alguns itens grandes, que herdam esse crescimento.',Sub)]
for r in d['iniciais']:
    usa=[b[1] for b in d['grandes'] if any(r[0] in q.split('|') for q in b[4])]
    F.append(row(r[2],[Paragraph(r[1],N),Spacer(1,2),Paragraph('<b>Status:</b> '+' · '.join(tx(k,v) for k,v in r[3].items()),At),Spacer(1,2),
        Paragraph('<b>Cresce por nível:</b> '+' · '.join(tx(k,v) for k,v in r[4].items())+(' (até '+' · '.join(tx(k,v) for k,v in r[5].items())+')' if r[5] else ''),Hab),Spacer(1,2),Paragraph('Vira: '+', '.join(usa),Mi)]))
F+=[PageBreak(),Paragraph('Os 67 itens grandes',H2),Paragraph('Cada um é montado com 2 componentes (básicos ou o item inicial) mais pontos. Agrupados por arquétipo e estilo.',Sub)]
g0=None
for i,b in enumerate(d['grandes'],1):
    if b[5]!=g0:g0=b[5];F.append(Paragraph(g0,st(f='Helvetica-Bold',fontSize=11,leading=14,textColor=CIN,spaceBefore=6,spaceAfter=4)))
    F.append(row(b[2],[Paragraph('%d. %s'%(i,b[1]),N),Spacer(1,2),Paragraph('<b>Habilidade:</b> <font color="#8a5a12"><b>%s</b></font> — %s'%(b[7],b[8]),Hab),Spacer(1,2),
        Paragraph('<b>Status:</b> '+' · '.join(tx(k,v) for k,v in b[3].items()),At),Spacer(1,2),Paragraph('Receita: '+' + '.join(rec(q) for q in b[4])+' &nbsp;|&nbsp; Arquétipo: '+b[5],Mi)]))
F+=[PageBreak(),Paragraph('Os 28 itens lendários',H2),Paragraph('Dois pensados para cada classe, mas qualquer classe pode montar qualquer um. Só cabe 1 lendário por build. O efeito acontece sozinho e aparece na tela, também para os outros jogadores.',Sub)]
CL=['Guardião','Disciplinado','Berserk','Arqueiro','Selvagem','Assassino','Mago','Paladino','Monge','Necromante','Corrompido','Xamã','Maquinista','Armadilheiro']
for i,b in enumerate(d['lendarios']):
    F.append(row(104+i,[Paragraph('%d. %s'%(i+1,b[1]),N),Spacer(1,2),Paragraph('<b>Efeito:</b> <font color="#8a5a12"><b>%s</b></font> — %s'%(b[5],b[6]),Hab),Spacer(1,2),
        Paragraph('<b>Status:</b> '+' · '.join(tx(k,v) for k,v in b[3].items()),At),Spacer(1,2),Paragraph('Receita: '+' + '.join(rec(q) for q in b[4])+' &nbsp;|&nbsp; Pensado para: '+CL[b[2]],Mi)]))
def foot(c,doc):
    c.saveState();c.setFont('Helvetica',8);c.setFillColor(CIN);c.drawRightString(A4[0]-16*mm,8*mm,'página %d'%doc.page);c.restoreState()
doc.build(F,onFirstPage=foot,onLaterPages=foot);print('ok')

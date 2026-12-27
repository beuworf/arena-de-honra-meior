# monta os vídeos: python3 montar.py <pt|en> [vídeo...]   (só corta, escreve e sonoriza as cenas de bruto/)
import sys,json,os,subprocess as sp,random,html
from roteiro import V,FIM
D=os.path.dirname(os.path.abspath(__file__));RP=os.path.abspath(D+'/../..');SN=RP+'/sons/';lg=sys.argv[1];li=0 if lg=='pt' else 1;alvo=sys.argv[2:] or list(V)
os.makedirs(f'{D}/txt/{lg}',exist_ok=True);os.makedirs(f'{D}/pronto/{lg}',exist_ok=True)
# --- textos em PNG transparente (Cinzel, a letra do logo)
CSS='''@font-face{font-family:Cz;src:url(file://%s/fontes/Cinzel-Black.ttf)}@font-face{font-family:Al;src:url(file://%s/fontes/AlegreyaSans-ExtraBold.ttf)}*{margin:0}body{width:1080px;height:1920px;position:relative;font-family:Cz;text-align:center;color:#fff3dc;background:transparent}
.t{position:absolute;left:70px;right:70px;top:300px;line-height:1.12;white-space:pre-line;-webkit-text-stroke:14px #15100c;paint-order:stroke fill;text-shadow:0 8px 22px rgba(0,0,0,.55)}
.p{position:absolute;left:60px;right:60px;top:205px;font-size:66px;color:#ffcf6b;-webkit-text-stroke:12px #15100c;paint-order:stroke fill}
.f{position:absolute;inset:0;background:rgba(14,9,8,.62)}.f img{position:absolute;left:140px;top:560px;width:800px}.f b{position:absolute;left:60px;right:60px;top:985px;font-size:74px;line-height:1.1;font-weight:400}.f i{position:absolute;left:0;right:0;top:1190px;font:400 52px Al;color:#ffe3ae}.f u{position:absolute;left:0;right:0;top:1262px;font:400 50px Al;color:#fff;text-decoration:none}'''%(D,D)
jobs=[]
def fs(t,mx=104):return min(mx,int(1560/max(len(x) for x in t.split('\n'))))
for v in alvo:
    c=V[v];ult=None
    for i,k in enumerate(c['cor']):
        t=k[3+li]
        if t is None:continue
        if t=='':t=ult
        ult=t;top=''
        if c.get('topo'):top='<div class="p">%s</div>'%html.escape(c['topo'][li])
        jobs.append((f'{D}/txt/{lg}/{v}_{i}.png',top+'<div class="t" style="font-size:%dpx">%s</div>'%(fs(t,112 if c.get('topo') else 104),html.escape(t))))
    f=c['fim'][li];jobs.append((f'{D}/txt/{lg}/{v}_fim.png','<div class="f"><img src="file://'+RP+'/itch/promo/logo.png"><b style="font-size:%dpx">%s</b><i>%s</i><u>beuworf.itch.io</u></div>'%(fs(f,84),html.escape(f),['Jogue de graça no navegador','Play free in your browser'][li])))
json.dump([[a,'<style>'+CSS+'</style>'+b] for a,b in jobs],open(f'{D}/txt/{lg}_{alvo[0]}.json','w'))
open(f'{D}/txt/r.js','w').write("const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});for(const [a,h] of JSON.parse(fs.readFileSync(process.argv[2]))){fs.writeFileSync(process.argv[2]+'.html','<meta charset=utf8>'+h);await p.goto('file://'+process.argv[2]+'.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:a,omitBackground:true})}await b.close()})()")
sp.run(['node',f'{D}/txt/r.js',f'{D}/txt/{lg}_{alvo[0]}.json'],check=True,env={**os.environ,'NODE_PATH':sp.getoutput('npm root -g')})
# --- sons CC0 (sem os do pacote que exige crédito)
SX={'hit':['hit_1','hit_2','hit_3'],'heavy':['heavy_1','heavy_2'],'crit':['crit_1','crit_2'],'swing':['swing_1','swing_2','swing_3'],'parry':['parry_1'],'shot':['shot_1','shot_2'],'spell':['spell_1','spell_2'],'boom':['boom_1','boom_2'],'zap':['zap_1','zap_2'],'dash':['dash_1','dash_2'],'jump':['jump_1'],'heal':['heal_1'],'boss':['boss_1','boss_2'],'papelao':['heavy_2'],'papelaoF':['boom_2'],'pedra':['heavy_1'],'pedraF':['boom_1'],'lenha':['heavy_2'],'bdie':['boom_1']}
VO={'swing':.35,'hit':.7,'shot':.4,'jump':.4,'papelaoF':1.3,'pedraF':1.3,'boss':.8}
def run(v):
    c=V[v];inp=[];fl=[];n=0;T=0;ev=[];random.seed(7)
    for i,k in enumerate(c['cor']):
        cena,t0,du=k[0],k[1],k[2];inp+=['-ss',str(t0),'-t',str(du+.1),'-i',f'{D}/bruto/{cena}.mp4'];a=n;n+=1;z=1.05 if i%2 else 1.0
        fl.append(f"[{a}:v]setpts=PTS-STARTPTS,fps=30,trim=0:{du},scale={int(1080*z)//2*2}:{int(1920*z)//2*2}:flags=lanczos,crop=1080:1920,setsar=1[b{i}]");o=f'b{i}'
        if k[3+li] is not None:
            inp+=['-loop','1','-t',str(du),'-i',f'{D}/txt/{lg}/{v}_{i}.png'];rep=k[3+li]=='';ap='' if rep or c.get('topo') else ',fade=t=in:st=0:d=0.14:alpha=1'
            fl.append(f"[{n}:v]fps=30,format=rgba{ap}[t{i}];[{o}][t{i}]overlay=0:0:shortest=1[c{i}]");n+=1;o=f'c{i}'
        fl.append(f'[{o}]trim=0:{du},setpts=PTS-STARTPTS[s{i}]')
        last={}
        for f,s,vg in json.load(open(f'{D}/bruto/{cena}.json')):
            q=f/30-t0
            if 0<=q<du-.05 and s in SX and q-last.get(s,-1)>.1:last[s]=q;ev.append((T+q,random.choice(SX[s]),VO.get(s,.6)))
        T+=du
    m=len(c['cor']);cena,t0,du=c['cor'][-1][:3];ini=max(.1,t0+du-.1)
    inp+=['-ss',str(max(0,t0)),'-t','1.2','-i',f'{D}/bruto/{cena}.mp4','-loop','1','-t',str(FIM),'-i',f'{D}/txt/{lg}/{v}_fim.png']
    fl.append(f"[{n}:v]setpts=PTS-STARTPTS,fps=30,gblur=sigma=16,scale=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration=4,trim=0:{FIM}[fb];[{n+1}:v]fps=30,format=rgba,fade=t=in:st=0:d=0.2:alpha=1[ft];[fb][ft]overlay=0:0:shortest=1,trim=0:{FIM},setpts=PTS-STARTPTS[s{m}]");n+=2
    TT=T+FIM;fl.append(''.join(f'[s{i}]' for i in range(m+1))+f'concat=n={m+1}:v=1:a=0,format=yuv420p[v]')
    inp+=['-ss',str(c['t0']),'-t',str(TT),'-i',SN+c['mus']+'.mp3'];fl.append(f"[{n}:a]aresample=44100,aformat=channel_layouts=stereo,volume=.62,afade=t=in:d=0.08,afade=t=out:st={TT-1.0:.2f}:d=1.0[mu]");n+=1
    ev=ev[:110];arqs=sorted({e[1] for e in ev});ix={}
    for a in arqs:inp+=['-i',SN+a+'.mp3'];ix[a]=n;n+=1
    cn={a:sum(e[1]==a for e in ev) for a in arqs}
    for a in arqs:fl.append(f"[{ix[a]}:a]aresample=44100,aformat=channel_layouts=stereo,asplit={cn[a]}"+''.join(f'[{a}_{j}]' for j in range(cn[a])))
    us={a:0 for a in arqs};L=[]
    for j,(q,a,vo) in enumerate(ev):fl.append(f'[{a}_{us[a]}]volume={vo},adelay={int(q*1000)}:all=1[e{j}]');us[a]+=1;L.append(f'[e{j}]')
    fl.append('[mu]'+''.join(L)+f'amix=inputs={len(L)+1}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.2:LRA=9,aresample=44100[a]')
    out=f'{D}/pronto/{lg}/{v}.mp4';open(f'{D}/txt/{lg}_{v}.fc','w').write(';\n'.join(fl))
    sp.run(['ffmpeg','-loglevel','error','-y',*inp,'-filter_complex_script',f'{D}/txt/{lg}_{v}.fc','-map','[v]','-map','[a]','-map_chapters','-1','-map_metadata','-1','-t',f'{TT:.2f}','-c:v','libx264','-preset','fast','-crf','22','-maxrate','8M','-bufsize','12M','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','160k','-movflags','+faststart',out],stderr=open(f'{D}/txt/erro.txt','w')).returncode and sys.exit(open(f'{D}/txt/erro.txt').read()[:900])
    print(lg,v,f'{TT:.1f}s',f'{os.path.getsize(out)/1e6:.1f} MB',len(ev),'sons',flush=True)
for v in alvo:run(v)

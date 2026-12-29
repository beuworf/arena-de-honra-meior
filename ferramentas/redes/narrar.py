# narração dos vídeos: python narrar.py <pt|en> <voz> [vídeo...]   (voz 'dono' = falas do clonar.py na pasta FALAS; outra = Kokoro, voz de código aberto, KOKORO=pasta com model.onnx e voices.bin)
import sys,os,hashlib,subprocess as sp,numpy as np,soundfile as sf
from roteiro import V,FIM,FALA
D=os.path.dirname(os.path.abspath(__file__));lg,vz=sys.argv[1:3];li=0 if lg=='pt' else 1;alvo=sys.argv[3:] or list(V)
dono=vz=='dono'
if not dono:from kokoro_onnx import Kokoro;K=os.environ['KOKORO'];k=Kokoro(K+'/model.onnx',K+'/voices.bin')
os.makedirs(f'{D}/txt/{lg}',exist_ok=True)
def clone(t,vel):   # tira o silêncio das pontas e acelera sem mudar o tom
    r=sp.run(['ffmpeg','-v','error','-i',f"{os.environ['FALAS']}/{lg}_{hashlib.md5(t.encode()).hexdigest()[:10]}.wav",'-af',f'highpass=f=80,atempo={vel:.3f}','-ar','48000','-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).copy(),48000
def diz(t,vel):
    a,sr=clone(t,vel) if dono else k.create(t,voice=vz,speed=vel,lang='pt-br' if li==0 else 'en-us')
    e=np.sqrt(np.convolve(a**2,np.ones(sr//50)/(sr//50),'same'));i=np.flatnonzero(e>max(.008,e.max()*.05));return a[max(0,i[0]-sr//80):i[-1]+sr//20],sr
# tratamento de estúdio para gravação de celular: tira chiado, dá corpo (140 Hz) e brilho (4 kHz para cima; o celular só grava até 8 kHz e o excitador recria o resto), limpa o som de caixa (420 Hz), suaviza o "s", iguala o volume
EST='highpass=f=75,afftdn=nr=10:nf=-52:tn=1,equalizer=f=140:t=q:w=.9:g=5,equalizer=f=420:t=q:w=1:g=-3,equalizer=f=4200:t=q:w=.9:g=4.5,highshelf=f=6500:g=3,aexciter=freq=5500:ceil=15000:amount=2.2:drive=6:blend=0,deesser=i=.4:m=.6:f=.5,acompressor=threshold=.07:ratio=3:attack=8:release=120:knee=4:makeup=2.6,alimiter=limit=.8:level=0'
def estudio(a,sr):
    r=sp.run(['ffmpeg','-v','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af',EST,'-ar',str(sr),'-f','f32le','-'],input=a.astype(np.float32).tobytes(),capture_output=True,check=True).stdout
    x=np.frombuffer(r,np.float32)[:len(a)];x=np.pad(x,(0,len(a)-len(x)));n=int(.28*sr);g=np.random.default_rng(3);ir=g.standard_normal(n)*np.exp(-np.arange(n)/(.055*sr));ir[:int(.009*sr)]=0;ir=np.convolve(ir,np.ones(9)/9,'same');ir/=np.sqrt(np.sum(ir**2))   # sala pequena e seca
    m=len(x)+n;w=np.fft.irfft(np.fft.rfft(x,m)*np.fft.rfft(ir,m),m)[:len(x)];return (x+.075*w).astype(np.float32)
def folga(v,j,ini,tot):   # quanto a fala pode entrar no corte seguinte sem empurrar a próxima para fora do dela (só na voz do dono)
    L=FALA[v]
    if not dono or j+1>=len(L):return 0
    a,sr=diz(L[j+1][1+li],1);return min(.9,max(.1,(ini[L[j+2][0]] if j+2<len(L) else tot-.2)-ini[L[j+1][0]]-len(a)/sr))
for v in alvo:
    c=V[v];ini=np.cumsum([0]+[x[2] for x in c['cor']]);tot=ini[-1]+FIM;L=FALA[v];SR=48000 if dono else 24000;out=np.zeros(int(tot*SR)+1,np.float32);fim=0
    for j,f in enumerate(L):
        q=max(ini[f[0]]+.06,fim+.05);lim=(ini[L[j+1][0]] if j+1<len(L) else tot-.2)-q
        b=1. if dono else 1.08;a,sr=diz(f[1+li],b);d=len(a)/sr
        if d>lim+folga(v,j,ini,tot):a,sr=diz(f[1+li],min(1.4,b*d/max(.3,lim)));d=len(a)/sr   # fala maior que o corte: acelera um pouco
        a=a/max(.05,np.sqrt(np.mean(a**2)))*.11;s=int(q*SR);a=a[:len(out)-s];out[s:s+len(a)]+=a;fim=q+d
        if d>lim+.9:print('  passou',v,round(d-lim,2),'s:',f[1+li])
    if dono:out=estudio(out,SR)
    sf.write(f'{D}/txt/{lg}/{v}_voz.wav',np.clip(out,-1,1),SR);print(lg,vz,v,round(tot,1),'s; última fala termina em',round(fim,1))

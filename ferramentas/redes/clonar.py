# falas com a voz clonada do dono: python clonar.py <pt|en> <referencia.wav> <pasta de saída> [tentativas] [texto...]
# (Chatterbox, MIT; CHATTER=pasta com ve, s3gen_v3, t3_pt_br, t3_mtl23ls_v3 (.safetensors), tokenizador e Cangjie5; OUVIDO=pasta do sherpa-onnx-whisper-small). A gravação do dono NUNCA vai para o repositório.
import sys,os,re,time,glob,difflib,hashlib,numpy as np,librosa,sherpa_onnx,torch,warnings;warnings.filterwarnings('ignore')
from pathlib import Path
from safetensors.torch import load_file
import soundfile as sf
from chatterbox.mtl_tts import T3,T3Config,S3Gen,VoiceEncoder,MTLTokenizer,ChatterboxMultilingualTTS
from roteiro import V,FALA
from limpa import limpa
torch.set_num_threads(int(os.environ.get('TH','4')));d=Path(os.environ['CHATTER']);lg,ref,out=sys.argv[1:4];nt=int((sys.argv[4:5] or ['4'])[0]);li=0 if lg=='pt' else 1
nome=lambda t:hashlib.md5(t.encode()).hexdigest()[:10]
tx=sys.argv[5:] or list(dict.fromkeys(f[1+li] for v in V for f in FALA[v]));tx=[t for t in tx if len(sys.argv)>5 or not os.path.exists(f'{out}/{lg}_{nome(t)}.wav')]
os.makedirs(out,exist_ok=True)
ve=VoiceEncoder();ve.load_state_dict(load_file(d/'ve.safetensors'));t3=T3(T3Config.multilingual());t3.load_state_dict(load_file(d/('t3_pt_br.safetensors' if li==0 else 't3_mtl23ls_v3.safetensors')))
g=S3Gen();g.load_state_dict(load_file(d/'s3gen_v3.safetensors'),strict=False)   # só faltam duas tabelas que ele mesmo calcula
m=ChatterboxMultilingualTTS(t3.eval(),g.eval(),ve.eval(),MTLTokenizer(str(d/'grapheme_mtl_merged_expanded_v1.json')),'cpu');m.prepare_conditionals(ref,exaggeration=.5)
# juiz: um transcritor ouve cada tentativa; fica a que ele entende palavra por palavra e no tamanho certo
W=os.environ['OUVIDO']+'/small-';ou=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language=lg,num_threads=4)
NU={'14':'catorze' if li==0 else 'fourteen','8':'oito' if li==0 else 'eight'}
lim=lambda x:' '.join(NU.get(w,w) for w in re.sub(r"[^\w ]",' ',x.lower().replace("'",'').replace('dá pra','dá para').replace('bersérk','berserk')).split())
def nota(a,t):
    b=librosa.resample(a,orig_sr=m.sr,target_sr=16000);z=ou.create_stream();z.accept_waveform(16000,np.concatenate([np.zeros(4000,np.float32),b,np.zeros(8000,np.float32)]).astype(np.float32));ou.decode_stream(z)
    e=np.sqrt(np.convolve(b**2,np.ones(320)/320,'same'));i=np.flatnonzero(e>e.max()*.06);du=(i[-1]-i[0])/16000;ideal=.35+len(t)*.062
    return difflib.SequenceMatcher(None,lim(t),lim(z.result.text)).ratio()-.25*max(0,du/ideal-1.25)-.25*max(0,.6-du/ideal),z.result.text,du
def semsobra(a,t):   # a voz copiada às vezes solta um "um" depois da frase: se o trecho antes de uma pausa já diz a frase inteira, o resto sai
    h=m.sr//50;e=np.array([np.sqrt(np.mean(a[i:i+h]**2)) for i in range(0,len(a)-h+1,h)]);v=np.flatnonzero(e>e.max()*.032)
    for i in np.flatnonzero(np.diff(v)>12):
        c=a[:(v[i]+4)*h].copy()
        if difflib.SequenceMatcher(None,lim(t),lim(nota(c,t)[1])).ratio()>.97:k=int(.04*m.sr);c[-k:]*=np.linspace(1,0,k);return c
    return a
for t in tx:
    q=time.time();me=(-9,)
    for se in range(nt):
        torch.manual_seed(11+se);a=m.generate(t.rstrip(',')+('.' if t[-1]==',' else ''),lg,exaggeration=.5,cfg_weight=.5 if li==0 else .3,temperature=.7).squeeze().numpy().astype(np.float32);a=semsobra(limpa(a,m.sr),t);n,o,du=nota(a,t)
        if n>me[0]:me=(n,o,du,a)
        if n>.97:break
    sf.write(f'{out}/{lg}_{nome(t)}.wav',me[3],m.sr);print(lg,nome(t),f'{me[0]:.2f} {me[2]:.1f}s x{se+1} {time.time()-q:.0f}s |',t,'|',me[1],flush=True)

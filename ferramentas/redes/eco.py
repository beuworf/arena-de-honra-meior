# tira o eco de gravação feita em cômodo pequeno (banheiro): python eco.py entrada.wav saida.wav [duração do eco=.55] [força=0] [piso=1]
# força 0 = só o WPE (fica mais natural e mais claro); 1.6 com piso .06 = seco de verdade, mas come sílabas. Precisa de nara_wpe. Estéreo ajuda: não junte os canais antes.
import sys,numpy as np,soundfile as sf
from nara_wpe.wpe import wpe
from nara_wpe.utils import stft,istft
a,sr=sf.read(sys.argv[1]);y=np.atleast_2d(a.T if a.ndim>1 else a)
Y=stft(y,size=2048,shift=512).transpose(2,0,1);Z=wpe(Y,taps=28 if y.shape[0]==1 else 14,delay=3,iterations=5,statistics_mode='full').transpose(1,2,0)
z=istft(Z,size=2048,shift=512)[:, :y.shape[1]].mean(0)
# abafa a cauda que sobrou: estima o eco tardio como uma versão atrasada e decaída do próprio espectro
E=stft(z[None],size=1024,shift=256)[0];P=abs(E)**2;L=np.zeros_like(P);rt=float(sys.argv[3]) if len(sys.argv)>3 else .55;d=np.exp(-6.9*2*256/sr/rt)
D=8
for t in range(D,len(P)):L[t]=d*L[t-1]+(1-d)*P[t-D]
F=float(sys.argv[4]) if len(sys.argv)>4 else 0;PI=float(sys.argv[5]) if len(sys.argv)>5 else 1;G=np.maximum(1-F*L/(P+1e-12),PI)**.5
from numpy.lib.stride_tricks import sliding_window_view as w
G=np.pad(G,((1,1),(2,2)),'edge');G=w(w(G,3,0).mean(-1),5,1).mean(-1)
o=istft((E*G)[None],size=1024,shift=256)[0][:len(z)];sf.write(sys.argv[2],o/abs(o).max()*.7,sr)

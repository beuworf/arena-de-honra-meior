# corta a sobra que a voz copiada às vezes deixa no fim: um som curto (até 0,3 s) depois de 0,3 s ou mais de silêncio. Uso: python limpa.py fala.wav …
import sys,numpy as np,soundfile as sf
def limpa(a,sr):
    n=int(.02*sr);e=np.array([np.sqrt(np.mean(a[i:i+n]**2)) for i in range(0,len(a)-n+1,n)]);v=np.flatnonzero(e>e.max()*.03)
    while len(v)>1:
        g=np.flatnonzero(np.diff(v)>15)
        if not len(g) or v[-1]-v[g[-1]+1]>15:break
        v=v[:g[-1]+1]
    f=min(len(a),(v[-1]+5)*n);a=a[:f].copy();k=min(len(a),int(.03*sr));a[-k:]*=np.linspace(1,0,k);return a
if __name__=='__main__':
    for p in sys.argv[1:]:
        a,sr=sf.read(p);b=limpa(a,sr)
        if len(a)-len(b)>.35*sr:print(p[-18:],f'{len(a)/sr:.2f} -> {len(b)/sr:.2f}')
        sf.write(p,b,sr)

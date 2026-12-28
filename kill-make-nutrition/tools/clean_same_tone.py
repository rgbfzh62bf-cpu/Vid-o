# Enlève le souffle/grésillement SANS changer la voix : rush nettoyé (tools/hiss_gate.py) + courbe de volume recopiée du mix déjà validé.
# python3 tools/clean_same_tone.py  : raw/dn2/voix.wav (brut), raw/dn2/net/voix.wav (net), raw/final.wav (mix validé) -> raw/final_net.wav
import json,subprocess as sp,numpy as np
from scipy.signal import butter,sosfilt
from scipy.ndimage import gaussian_filter1d
SR=48000
def L(p): return np.frombuffer(sp.run(['ffmpeg','-v','error','-i',p,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)[:,0].astype(float)*(2**.5 if p.startswith('raw/dn2') else 1)
br,nt,mix=L('raw/dn2/voix.wav'),L('raw/dn2/net/voix.wav'),L('raw/final.wav');P=json.load(open('plan.json'))
def cat(a,f=0):
    o=[]
    for p in P:
        i=round(p['src_in']*SR);x=np.pad(a,(0,SR))[i:i+round((p['end']-p['start'])*SR)].copy()
        if f:w=np.linspace(0,1,f);x[:f]*=w;x[-f:]*=w[::-1]
        o.append(x)
    return np.concatenate(o)
sos=butter(2,70,'high',fs=SR,output='sos');x=sosfilt(sos,cat(br));y=sosfilt(sos,cat(nt,240));n=min(len(x),len(mix));x,y,mix=x[:n],y[:n],mix[:n]
N=2**22;c=np.fft.irfft(np.fft.rfft(mix,N)*np.conj(np.fft.rfft(x,N)));k=int(c.argmax());k=k if k<N/2 else k-N;print('retard mix',k,'ech')
mix=np.roll(mix,-k)
h=240;m=n//h;X,M=x[:m*h].reshape(-1,h),mix[:m*h].reshape(-1,h)
# rapport d'énergie (pas de corrélation : un décalage d'une fraction d'échantillon effacerait les « s »), lissé ~40 ms
from scipy.ndimage import median_filter
num=gaussian_filter1d((M*M).sum(1),4);den=gaussian_filter1d((X*X).sum(1),4);g=gaussian_filter1d(median_filter(np.sqrt(num/(den+1e-12)),9),3)
G=np.interp(np.arange(n),np.arange(m)*h+h/2,g);print('gain dB p1/p50/p99',(20*np.log10(np.percentile(g,[1,50,99]))).round(1))
z=np.roll(y*G,k);print('pic',abs(z).max())
from scipy.ndimage import minimum_filter1d,uniform_filter1d
r=uniform_filter1d(minimum_filter1d(np.minimum(1,.86/np.maximum(abs(z),1e-9)),481),481);z=z*r;print('limiteur doux : max dB',round(20*np.log10(r.min()),1),'part du temps',round((r<.99).mean(),3))
sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-c:a','pcm_s24le','raw/final_net.wav'],input=np.repeat(z.astype(np.float32),2).tobytes(),check=True)
# contrôle : timbre des instants de voix, bande par bande, net contre validé
d=10*np.log10((M**2).mean(1)+1e-12);nf=2048;ix=[i for i in range(0,n-nf,512) if d[min(m-1,(i+nf//2)//h)]>np.percentile(d,55)]
z=np.roll(z,-k);S=lambda a:(abs(np.fft.rfft(np.array([a[i:i+nf]*np.hanning(nf) for i in ix])))**2).mean(0);A,B=S(mix),S(z);fr=np.fft.rfftfreq(nf,1/SR)
T=[(np.array(a[:m*h]).reshape(-1,h)) for a in (mix,z)]
print('voix net/valide dB',{f'{l}-{u}':round(10*np.log10(B[(fr>=l)&(fr<u)].sum()/A[(fr>=l)&(fr<u)].sum()),2) for l,u in((80,250),(250,1000),(1000,3000),(3000,6000),(6000,10000),(10000,16000))})

# contrôle consonnes : aigus 4-10 kHz instant par instant là où la voix validée en a
sb=butter(4,[4000,10000],'band',fs=SR,output='sos');e=[10*np.log10(np.convolve(sosfilt(sb,a)**2,np.ones(960)/960,'same')[::480]+1e-12) for a in(mix,z)];q=e[0]>np.percentile(e[0],80)
D=(e[1]-e[0])[q];print('consonnes : ecart dB median',round(np.median(D),2),'p5',round(np.percentile(D,5),2),'pire',round(D.min(),1),'instants perdus >6 dB',int((D<-6).sum()),'/',q.sum())

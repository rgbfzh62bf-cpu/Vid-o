# Empreinte du souffle apprise dans les silences du rush, puis soustraite bande par bande. Ne touche pas aux fréquences où la voix domine.
# python3 tools/hiss_gate.py <entrée.wav> <sortie.wav>   (voix repérée par raw/islands.json)
import sys,json,wave,numpy as np
from scipy.signal import stft,istft
from scipy.ndimage import gaussian_filter,maximum_filter1d
w=wave.open(sys.argv[1]);a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768;SR=48000
f,t,Z=stft(a,SR,nperseg=2048,noverlap=1536);D=20*np.log10(abs(Z)+1e-9)
v=np.zeros(len(t),bool)
for s,e,_ in json.load(open('raw/islands.json')): v|=(t>s-.35)&(t<e+.6)
si=~v&(t>16)&(t<122);x=a[(np.interp(np.arange(len(a))/SR,t,si)>.99)]
k=((x-x.mean())**4).mean()/x.var()**2;print('silence analysé s',round(si.sum()*512/SR,1),'kurtosis (3 = souffle, >10 = craquements)',round(k,1))
N=np.percentile(D[:,si],90,axis=1);N=np.convolve(np.pad(N,2,'edge'),np.ones(5)/5,'valid')
S=gaussian_filter(D,(1.2,1.0))-N[:,None]                        # rapport voix/souffle lissé
G=np.clip((S-3)/9,0,1)                                          # 0 sous +3 dB, 1 au-dessus de +12 dB
fr=(10*np.log10((abs(Z[(f>150)&(f<6000)])**2).sum(0)+1e-12));n0=10*np.log10((10**(N[(f>150)&(f<6000)]/10)).sum())
A=np.clip((fr-n0-4)/8,0,1);A=maximum_filter1d(A,9);A=gaussian_filter(A,2)     # présence de voix (attaques et fins gardées)
g=10**((-32*(1-G)*(1-.45*A)-10*(1-A))/20);g=gaussian_filter(g,(.8,.8))
_,o=istft(Z*g,SR,nperseg=2048,noverlap=1536);o=o[:len(a)]
q=wave.open(sys.argv[2],'wb');q.setnchannels(1);q.setsampwidth(2);q.setframerate(SR);q.writeframes((o.clip(-1,1)*32767).round().astype(np.int16).tobytes())

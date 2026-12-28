# Son identique d'une vidéo à l'autre : voix nettoyée -> même timbre et même niveau que les vidéos de référence.
# python3 tools/voice_master.py            (lit plan.json + raw/dn/out/voix.wav -> raw/final.wav stéréo, -14 LUFS)
# python3 tools/voice_master.py profil a.mp4 b.wav   (recrée tools/voice_profile.json depuis des vidéos validées)
# Volontairement SANS compresseur rapide ni gros limiteur : ils durcissent les aigus (V2 refusée par user 22/12).
import sys,json,subprocess as sp,numpy as np
from scipy.signal import firwin2,fftconvolve,butter,sosfiltfilt,resample_poly
from scipy.ndimage import minimum_filter1d,uniform_filter1d
SR=48000;F=[70,100,140,200,280,400,560,800,1100,1600,2200,3200,4500,6300,9000,12500,15000,18000]
def load(p): return np.frombuffer(sp.run(['ffmpeg','-v','error','-i',p,'-map','0:a:0','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def bands(a):
    n=4096;s=np.array([a[i:i+n]*np.hanning(n) for i in range(0,len(a)-n,n//2)]);d=20*np.log10(np.sqrt((s**2).mean(1))+1e-9)
    P=(abs(np.fft.rfft(s[d>np.percentile(d,95)-18]))**2).mean(0);fr=np.fft.rfftfreq(n,1/SR)
    b=np.array([10*np.log10(P[(fr>=f/1.26)&(fr<f*1.26)].mean()+1e-20) for f in F]);return b-10*np.log10(P[(fr>300)&(fr<3000)].mean())
if sys.argv[1:2]==['profil']:
    json.dump(list(np.mean([bands(load(p)) for p in sys.argv[2:]],0).round(2)),open('tools/voice_profile.json','w'));sys.exit()
ref=np.array(json.load(open('tools/voice_profile.json')));src=load('raw/dn/out/voix.wav');P=json.load(open('plan.json'));fd=int(.008*SR);out=[]
rms=lambda x:(lambda e:np.sqrt((e[e>np.percentile(e,95)*.02]).mean()))((x[:len(x)//960*960].reshape(-1,960)**2).mean(1))
seg=[src[(i:=round(p['src_in']*SR)):i+round((p['end']-p['start'])*SR)].copy() for p in P];R=[rms(x) for x in seg];m=np.median(R)
for x,r in zip(seg,R):
    x*=np.clip(m/r,.6,1.7)                       # niveau égal d'une phrase à l'autre : gain FIXE par phrase
    w=np.linspace(0,1,fd);x[:fd]*=w;x[-fd:]*=w[::-1];out.append(x)
a=np.concatenate(out);a=sosfiltfilt(butter(2,60,'high',fs=SR,output='sos'),a)
for _ in range(2):                               # timbre : égalisation douce vers la référence
    g=np.clip(ref-bands(a),-6,6);print('correction dB',g.round(1))
    f=np.array([0]+F+[SR/2]);a=fftconvolve(a,firwin2(4097,f/(SR/2),10**(np.r_[g[0],g,g[-1]]/20)),'same')
def lufs(x):
    q=sp.run(['ffmpeg','-hide_banner','-f','f32le','-ar','48000','-ac','2','-i','-','-af','ebur128','-f','null','-'],input=np.repeat(x.astype(np.float32),2).tobytes(),capture_output=True).stderr.decode()
    return float([l for l in q.split('\n') if ' I: ' in l][-1].split()[1])
y=a
for _ in range(4):
    y=y*10**((-14.1-lufs(y))/20)
    pk=np.abs(resample_poly(y,4,1)).reshape(-1,4).max(1);n=int(.005*SR)*2+1   # limiteur doux avec anticipation 5 ms
    red=np.minimum(1,10**(-1.5/20)/np.maximum(pk,1e-9));red=uniform_filter1d(minimum_filter1d(red,n),n);z=y*red;print('LUFS',lufs(z),'reduction max dB',round(20*np.log10(red.min()),1),'part du temps',round((red<.98).mean(),3))
    if abs(lufs(z)+14.1)<.25:break
    y=y*10**((-14.1-lufs(z))/20) if False else z
sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-c:a','pcm_s24le','raw/final.wav'],input=np.repeat(z.astype(np.float32),2).tobytes(),check=True)

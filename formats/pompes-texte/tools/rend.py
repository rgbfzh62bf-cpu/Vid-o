# python3 rend.py <1|2|3> : calcule le fond+user une fois, sort en + fr
import sys,subprocess
from comp2 import *
cv2.setNumThreads(1);v=int(sys.argv[1])
def rd(k,p):return cv2.imread(D+f'mt/{p}{k:03d}.png',1 if p=='f' else 0)
Ms=[rd(k,'m').astype(np.float32)/255 for k in range(180)]
def pipe(o,loops):return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','15','-preset','fast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',o],stdin=subprocess.PIPE)
T={l:cv2.imread(D+f'../refs/{l}{v}.png',-1).astype(np.float32)/255 for l in('en','fr')}
P={l:pipe(D+f'out/v{v}_{l}.mp4',1) for l in T}
TP=np.array([np.flatnonzero((m[:,250:420]>.5).mean(1)>.3).min() for m in Ms],float);TP=np.convolve(np.pad(TP,2,'edge'),np.ones(5)/5,'valid');LF=1-(TP-TP.min())/np.ptp(TP);print('haut',int(LF.argmax()),'depart',LF[0],'fin',LF[-1])
rng=np.random.default_rng(3);N=[rng.normal(0,1.6,(1920,1080,1)).astype(np.float32) for _ in range(6)]
for k in range(180):
    a,b,c=Ms[max(k-1,0)],Ms[k],Ms[min(k+1,179)]
    m=np.where(np.abs(b-np.median([a,b,c],0))>.5,np.median([a,b,c],0),b).astype(np.float32)   # anti-scintillement
    base=comp(rd(k,'f'),m,v,LF[k]).astype(np.float32)+N[k%6]
    for l,t in T.items():
        P[l].stdin.write(np.clip(base*(1-t[...,3:])+255*t[...,:3]*t[...,3:],0,255).astype(np.uint8).tobytes())
for p in P.values():p.stdin.close();p.wait()

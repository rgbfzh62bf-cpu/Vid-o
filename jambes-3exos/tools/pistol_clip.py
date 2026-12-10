# pistol_clip.py in.mov out.mp4 "s1-e1,s2-e2" : garde segments, recadre 16:9 (795x444) en suivant la tête (pull noir)
import sys,subprocess,numpy as np
src,out,segs=sys.argv[1],sys.argv[2],[tuple(map(float,s.split('-'))) for s in sys.argv[3].split(',')]
W,H=1080,1920; CH=1150; OW=int(CH*795/444)//2*2; PAD=(OW-W)//2; FPS=30
frames=[]
for s,e in segs:
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(s),'-t',str(e-s),'-i',src,'-vf',f'fps={FPS},scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True)
    a=np.frombuffer(p.stdout,np.uint8).reshape(-1,H,W,3); frames.append(a)
tops=[]
for seg in frames:
    for f in seg:
        g=f[::4,::4].mean(2); rows=(g<70).sum(1)>6
        idx=np.nonzero(rows)[0]; tops.append(idx[0]*4 if len(idx) else 0)
tops=np.array(tops,float)
k=9; sm=np.convolve(np.pad(tops,(k,k),'edge'),np.ones(2*k+1)/(2*k+1),'valid')
ys=np.clip(sm-70,0,H-CH).astype(int)
allf=np.concatenate(frames)
L=np.percentile(allf[::6,:,4:40],85,axis=(0,2)); R=np.percentile(allf[::6,:,-40:-4],85,axis=(0,2))
def vb(a,s=25):
    k=np.exp(-0.5*(np.arange(-3*s,3*s+1)/s)**2); k/=k.sum()
    return np.stack([np.convolve(np.pad(a[:,c],(3*s,3*s),'edge'),k,'valid') for c in range(3)],1)
L=vb(L); R=vb(R)  # bords fixes (caméra fixe), par ligne
ramp=np.linspace(0,1,160)[None,:,None]
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{OW}x{CH}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-an','-movflags','+faststart',out],stdin=subprocess.PIPE)
i=0
for seg in frames:
    for f in seg:
        y=ys[i]; c=f[y:y+CH].astype(np.float32); o=np.empty((CH,OW,3),np.float32)
        o[:,:PAD]=L[y:y+CH,None]; o[:,PAD+W:]=R[y:y+CH,None]; o[:,PAD:PAD+W]=c
        o[:,PAD:PAD+160]=c[:,:160]*ramp+L[y:y+CH,None]*(1-ramp); o[:,PAD+W-160:PAD+W]=c[:,-160:]*ramp[:,::-1]+R[y:y+CH,None]*(1-ramp[:,::-1])
        enc.stdin.write(o.clip(0,255).astype(np.uint8).tobytes()); i+=1
enc.stdin.close(); enc.wait(); print(i/FPS,'s',OW,CH)

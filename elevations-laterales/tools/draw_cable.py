# câble vert lumineux poulie → poignée (suivi main mediapipe). usage: draw_cable.py in96.mp4 hand_lm.json out.mp4 [D]
import cv2,json,sys,numpy as np,subprocess
from scipy.signal import savgol_filter
src,lmf,out=sys.argv[1:4]; D=float(sys.argv[4]) if len(sys.argv)>4 else 70
PUL=np.array([890.,885.])
L=json.load(open(lmf)); n=len(L)
def arr(k): return savgol_filter(np.array([l[str(k)] for l in L]),7,2,axis=0)
W,I,P=arr(16),arr(20),arr(18)
C=(W+I+P)/3*0.4+(I+P)/2*0.6   # centre poing
c=cv2.VideoCapture(src); fr=[]
while 1:
    r,f=c.read()
    if not r: break
    fr.append(f)
h,w=fr[0].shape[:2]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','96','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
for j,f in enumerate(fr):
    u=min(j/4,n-1); a=int(u); b=min(a+1,n-1); t=u-a
    cc=C[a]*(1-t)+C[b]*t; v=PUL-cc; v/=np.linalg.norm(v); A=cc+D*v
    m=np.zeros((h,w),np.float32); cv2.line(m,tuple(np.int32(A*4)),tuple(np.int32(PUL*4)),1.0,9,cv2.LINE_AA,shift=2)
    g=cv2.GaussianBlur(m,(0,0),9)*0.9; core=cv2.GaussianBlur(m,(0,0),1.2)
    o=f.astype(np.float32)
    o=o*(1-core[...,None])+core[...,None]*np.array([80,235,70],np.float32)   # câble
    hl=np.zeros_like(m); cv2.line(hl,tuple(np.int32(A*4)),tuple(np.int32(PUL*4)),1.0,3,cv2.LINE_AA,shift=2)
    o=o*(1-hl[...,None]*0.6)+hl[...,None]*0.6*np.array([170,255,160],np.float32)  # reflet
    o+=g[...,None]*np.array([30,140,25],np.float32)  # halo
    p.stdin.write(np.clip(o,0,255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print('ok',out,len(fr))

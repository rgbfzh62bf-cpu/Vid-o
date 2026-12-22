# build.py frame out_dir x y w h Y  -> out_dir/frame.png 1080x1920 (crop x4 ESRGAN, width 1080, top at Y, fond flou)
import sys,os,cv2,numpy as np,onnxruntime as o
src,d=sys.argv[1],sys.argv[2]; x,y,w,h,Y=map(int,sys.argv[3:8]); os.makedirs(d,exist_ok=True)
s=o.InferenceSession('/tmp/claude-0/s/762148353628/models/upscaler-x4.onnx')
im=cv2.imread(src)[y:y+h,x:x+w,::-1].astype(np.float32)/255
def up(t): return s.run(None,{'rgb':np.ascontiguousarray(t.transpose(2,0,1)[None])})[0][0].transpose(1,2,0)
T,O=256,16; U=np.zeros((h*4,w*4,3),np.float32)
for ty in range(0,h,T):
    for tx in range(0,w,T):
        y0,x0=max(ty-O,0),max(tx-O,0); y1,x1=min(ty+T+O,h),min(tx+T+O,w)
        r=up(im[y0:y1,x0:x1]); U[ty*4:min(ty+T,h)*4,tx*4:min(tx+T,w)*4]=r[(ty-y0)*4:(min(ty+T,h)-y0)*4,(tx-x0)*4:(min(tx+T,w)-x0)*4]
U=(np.clip(U,0,1)*255)[:,:,::-1].astype(np.float32)
U=U*(255/np.percentile(U,99.7)) if np.percentile(U,99.7)<240 else U
U=cv2.resize(np.clip(U,0,255),(1080,round(h*1080/w)),interpolation=cv2.INTER_AREA); H=U.shape[0]
# fond : bords répliqués + flou
if len(sys.argv)>8:  # balance des blancs partielle (gray world)
    k=float(sys.argv[8]); m=U.reshape(-1,3).mean(0); U=U*((m.mean()/m)*k+(1-k))
U=np.clip(U,0,255)
top=np.linspace(U[40:80,:60].reshape(-1,3).mean(0),U[40:80,-60:].reshape(-1,3).mean(0),1080)
bot=cv2.GaussianBlur(U[-12:].mean(0)[None],(0,0),150)[0]
bg=np.zeros((1920,1080,3),np.float32); bg[:]=top[None]
yb=Y+H
if yb<1920: bg[yb:]=bot[None]*np.linspace(1,0.8,1920-yb)[:,None,None]
bg[max(Y,0):min(yb,1920)]=cv2.GaussianBlur(U,(0,0),30)[max(-Y,0):max(-Y,0)+min(yb,1920)-max(Y,0)]
bg=cv2.GaussianBlur(bg,(0,0),25)
# bande : réplique haut/bas floutée
canvas=bg.copy(); y0,y1=max(Y,0),min(Y+H,1920); part=U[y0-Y:y1-Y]
m=np.ones(part.shape[:2],np.float32); f=40
if y0>0: m[:f]*=np.linspace(0,1,f)[:,None]
if y1<1920: m[-f:]*=np.linspace(1,0,f)[:,None]
canvas[y0:y1]=part*m[...,None]+canvas[y0:y1]*(1-m[...,None])
cv2.imwrite(d+'/frame.png',np.clip(canvas,0,255).astype(np.uint8)); print(H)

import cv2,numpy as np,onnxruntime as o
S='/tmp/claude-0/s/762148353628'
s=o.InferenceSession(S+'/models/upscaler-x4.onnx')
def up(im):
    t=im[:,:,::-1].astype(np.float32)/255;h,w=t.shape[:2];U=np.zeros((h*4,w*4,3),np.float32);T,O=200,16
    for ty in range(0,h,T):
        for tx in range(0,w,T):
            y0,x0=max(ty-O,0),max(tx-O,0);y1,x1=min(ty+T+O,h),min(tx+T+O,w)
            r=s.run(None,{'rgb':np.ascontiguousarray(t[y0:y1,x0:x1].transpose(2,0,1)[None])})[0][0].transpose(1,2,0)
            U[ty*4:min(ty+T,h)*4,tx*4:min(tx+T,w)*4]=r[(ty-y0)*4:(min(ty+T,h)-y0)*4,(tx-x0)*4:(min(tx+T,w)-x0)*4]
    return (np.clip(U,0,1)*255)[:,:,::-1]
A=cv2.imread('ep/23.png');B=cv2.imread('ep/18.png');W=np.load(S+'/W.npy');x0,y0=330,1110
cx,cy,cw,ch=280,1100,520,640          # crop héros (= build.py)
hx0,hy0,hx1,hy1=330,1110,540,1350     # zone tête dans 23
U23=up(A[cy:cy+ch,cx:cx+cw])
# région 18 correspondante
pts=np.array([[0,0,1],[hx1-x0,0,1],[0,hy1-y0,1],[hx1-x0,hy1-y0,1]],np.float32)@W.T
bx0,by0=np.floor(pts.min(0)).astype(int)-10;bx1,by1=np.ceil(pts.max(0)).astype(int)+10
U18=up(B[by0:by1,bx0:bx1])
# grille : pixels U23 de la zone tête
gy,gx=np.mgrid[(hy0-cy)*4:(hy1-cy)*4,(hx0-cx)*4:(hx1-cx)*4].astype(np.float32)
fx=gx/4+cx-x0;fy=gy/4+cy-y0
X=W[0,0]*fx+W[0,1]*fy+W[0,2];Y=W[1,0]*fx+W[1,1]*fy+W[1,2]
patch=cv2.remap(U18.astype(np.float32),((X-bx0)*4).astype(np.float32),((Y-by0)*4).astype(np.float32),cv2.INTER_LANCZOS4)
H,Wd=patch.shape[:2];m=np.zeros((H,Wd),np.float32);cv2.ellipse(m,(int(Wd*.47),int(H*.42)),(int(Wd*.36),int(H*.42)),0,0,360,1,-1);m=cv2.GaussianBlur(m,(0,0),18)[...,None]
reg=U23[(hy0-cy)*4:(hy1-cy)*4,(hx0-cx)*4:(hx1-cx)*4]
U23[(hy0-cy)*4:(hy1-cy)*4,(hx0-cx)*4:(hx1-cx)*4]=patch*m+reg*(1-m)
cv2.imwrite(S+'/U23.png',U23.clip(0,255).astype(np.uint8))
Ur=cv2.resize(U23,(1080,round(ch*1080/cw)),interpolation=cv2.INTER_AREA)
F=cv2.imread('ep_hero3/frame.png').astype(np.float32);h=Ur.shape[0];Yp=520
mm=np.ones((h,1080,1),np.float32);mm[:40]*=np.linspace(0,1,40)[:,None,None];mm[-40:]*=np.linspace(1,0,40)[:,None,None]
F[Yp:Yp+h]=Ur*mm+F[Yp:Yp+h]*(1-mm);cv2.imwrite('ep_hero3/frame.png',F.clip(0,255).astype(np.uint8))
cv2.imwrite(S+'/hs.png',cv2.resize(U23[(hy0-cy)*4-40:(hy1-cy)*4,(hx0-cx)*4-40:(hx1-cx)*4+40],None,fx=.5,fy=.5))

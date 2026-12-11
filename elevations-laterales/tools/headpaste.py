# colle la VRAIE tête (découpée du selfie) sur le perso. usage: headpaste.py out in(png|mp4) head_rgba.png
# head_rgba.png = selfie découpé (alpha) ; alignement par 5 points du visage, couleur calée sur la peau cible.
import sys,cv2,numpy as np,subprocess
from insightface.app import FaceAnalysis
app=FaceAnalysis(name="buffalo_l",providers=["CPUExecutionProvider"],allowed_modules=["detection"]); app.prepare(ctx_id=-1,det_size=(640,640))
out,inp,hp=sys.argv[1:4]
H=cv2.imread(hp,cv2.IMREAD_UNCHANGED); hb,ha=H[:,:,:3],H[:,:,3].astype(np.float32)/255
sf=max(app.get(hb),key=lambda f:f.bbox[2]-f.bbox[0]); sk=sf.kps.astype(np.float32)
# coupe sous le menton : garde tête + haut du cou, fondu
chin=sf.bbox[3]; fh=sf.bbox[3]-sf.bbox[1]
yy=np.arange(H.shape[0])[:,None]*np.ones((1,H.shape[1]))
ha=ha*np.clip((chin+0.06*fh-yy)/(0.08*fh),0,1)
# sous les pommettes : ne garder que la largeur du visage (pas les épaules/col)
xx=np.arange(H.shape[1])[None,:]*np.ones((H.shape[0],1)); fw=sf.bbox[2]-sf.bbox[0]; cx=(sf.bbox[0]+sf.bbox[2])/2
low=yy>sf.bbox[1]+0.85*fh; ha=np.where(low,ha*np.clip((0.42*fw-np.abs(xx-cx))/(0.1*fw),0,1),ha)
# retire objets rouges/saturés (déco derrière la tête)
hsv=cv2.cvtColor(hb,cv2.COLOR_BGR2HSV); red=((hsv[:,:,0]<12)|(hsv[:,:,0]>165))&(hsv[:,:,1]>120)&(hsv[:,:,2]>80)&(yy<sf.bbox[1]+0.1*fh)
ha[cv2.dilate(red.astype(np.uint8),np.ones((15,15)))>0]=0
# anti-liseré : érosion + bords assombris (fond cible sombre)
a8=(ha*255).astype(np.uint8); a8=cv2.erode(a8,np.ones((5,5))); ha=cv2.GaussianBlur(a8,(0,0),2).astype(np.float32)/255
edge=np.clip(1-np.abs(ha-0.5)*2,0,1); hb=(hb*(1-0.6*edge[:,:,None])).astype(np.uint8)
def lab_stats(img,m):
    L=cv2.cvtColor(img,cv2.COLOR_BGR2LAB).reshape(-1,3).astype(np.float32)[m.reshape(-1)>0.5]
    return L.mean(0),L.std(0)+1e-3
x0,y0,x1,y1=sf.bbox.astype(int); sm=np.zeros(ha.shape);sm[y0+int(.3*fh):y1-int(.15*fh),x0+int(.2*(x1-x0)):x1-int(.2*(x1-x0))]=1
sm_,ss_=lab_stats(hb,sm)
prev=None
def do(img):
    global prev
    fa=app.get(img)
    if fa: prev=max(fa,key=lambda f:f.bbox[2]-f.bbox[0])
    if prev is None: return img
    t=prev; M,_=cv2.estimateAffinePartial2D(sk,t.kps.astype(np.float32))
    SC=float(__import__('os').environ.get('HSCALE','1.12')); c=t.kps[:,].mean(0)
    M=np.vstack([M,[0,0,1]]); S=np.array([[SC,0,c[0]*(1-SC)],[0,SC,c[1]*(1-SC)+0.04*(t.bbox[3]-t.bbox[1])],[0,0,1]]); M=(S@M)[:2]
    h,w=img.shape[:2]
    wb=cv2.warpAffine(hb,M,(w,h),flags=cv2.INTER_LANCZOS4); wa=cv2.warpAffine(ha.astype(np.float32),M,(w,h))
    # couleur : peau cible
    bx0,by0,bx1,by1=t.bbox.astype(int); th=by1-by0; tm=np.zeros((h,w))
    tm[max(by0+int(.3*th),0):max(by1-int(.15*th),1),max(bx0+int(.2*(bx1-bx0)),0):max(bx1-int(.2*(bx1-bx0)),1)]=1
    tmu,tsd=lab_stats(img,tm)
    L=cv2.cvtColor(wb,cv2.COLOR_BGR2LAB).astype(np.float32)
    L=(L-sm_)/ss_*(0.5*ss_+0.5*tsd)+tmu
    wb=cv2.cvtColor(np.clip(L,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
    wa=cv2.GaussianBlur(wa,(0,0),1.2)[:,:,None]; wb=cv2.GaussianBlur(wb,(0,0),0.8)
    return (wb*wa+img*(1-wa)).astype(np.uint8)
if inp.endswith((".png",".jpg")): cv2.imwrite(out,do(cv2.imread(inp)))
else:
    cap=cv2.VideoCapture(inp); fps=cap.get(5); w=int(cap.get(3)); h=int(cap.get(4))
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{w}x{h}","-r",str(fps),"-i","-","-c:v","libx264","-crf","14","-pix_fmt","yuv420p",out],stdin=subprocess.PIPE)
    while True:
        ok,f=cap.read()
        if not ok: break
        p.stdin.write(do(f).tobytes())
    p.stdin.close(); p.wait()
print("ok",out)

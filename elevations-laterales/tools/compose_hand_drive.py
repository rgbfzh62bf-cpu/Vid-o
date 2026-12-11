# vidéo pilote poulie avec la prise du user : sa rep (miroir) découpée, mise à l'échelle du gars de la réf sur le plate,
# + bras de la réf qui tient la machine. usage: compose_hand_drive.py scratch out.mp4
import cv2,numpy as np,glob,sys,mediapipe as mp
from rembg import remove,new_session
from mediapipe.tasks.python import vision,BaseOptions
S=sys.argv[1]; out=sys.argv[2]
lm=vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path=S+'/models/pose.task')))
def pose(img):
    r=lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)))
    if not r.pose_landmarks: return None
    L=r.pose_landmarks[0]; h,w=img.shape[:2]; return {i:np.array([L[i].x*w,L[i].y*h]) for i in range(33)}
H=np.array([[8.18543431e-01,6.46359968e-04,-2.41285869e+00],[4.70622447e-04,8.17899508e-01,2.73019311e+00],[8.83459012e-07,6.46420948e-07,1]])
P=cv2.warpPerspective(cv2.imread('img/fond_bas.png'),H,(888,735))
ses=new_session('u2net_human_seg')
ref=cv2.imread(S+'/rc0.png')[76:811]; pr=pose(ref)
rm=np.array(remove(cv2.cvtColor(ref,cv2.COLOR_BGR2RGB),session=ses,only_mask=True))>100
# bras réf qui tient la machine (côté droit image : 11-13-15) + main
arm=np.zeros(ref.shape[:2],np.uint8)
cv2.line(arm,tuple((pr[11]*0.35+pr[13]*0.65).astype(int)),tuple(pr[13].astype(int)),255,62); cv2.line(arm,tuple(pr[13].astype(int)),tuple(pr[15].astype(int)),255,62)
cv2.circle(arm,tuple(pr[15].astype(int)),40,255,-1)
arm=((arm>0)&rm).astype(np.float32); arm=cv2.GaussianBlur(arm,(0,0),3)[...,None]
fs=sorted(glob.glob(S+'/hd/*.png'))
u0=pose(cv2.imread(fs[0]))
rs=(pr[11]+pr[12])/2; rh=(pr[23]+pr[24])/2; us=(u0[11]+u0[12])/2; uh=(u0[23]+u0[24])/2
sc=np.linalg.norm(rh-rs)/np.linalg.norm(uh-us); M=np.array([[sc,0,rs[0]-sc*us[0]],[0,sc,rs[1]-sc*us[1]]])
print('échelle',round(sc,3))
vw=cv2.VideoWriter(out,cv2.VideoWriter_fourcc(*'mp4v'),24,(888,888))
last_free=None
for f in fs:
    u=cv2.imread(f); pu=pose(u)
    if pu is not None:  # bras libre (11-13-15) : rejeté s'il passe du côté du bras de travail (erreur de détection)
        ok=all(pu[j][0]>pu[11][0]-60 for j in (13,15,19))
        if ok: last_free={j:pu[j] for j in (11,13,15,19)}
        elif last_free: pu.update(last_free)
    m=np.array(remove(cv2.cvtColor(u,cv2.COLOR_BGR2RGB),session=ses,only_mask=True)).astype(np.float32)/255
    uw=cv2.warpAffine(u,M,(888,735)); mw=cv2.warpAffine(m,M,(888,735))
    # efface son bras libre (côté machine : 11-13-15 après miroir)
    if pu is not None:
        e=np.zeros((735,888),np.uint8); T=lambda p:tuple((M[:, :2]@p+M[:,2]).astype(int))
        cv2.line(e,T(pu[13]),T(pu[15]),255,int(150*sc)); cv2.line(e,T((pu[11]*0.4+pu[13]*0.6)),T(pu[13]),255,int(150*sc)); cv2.circle(e,T(pu[15]),int(90*sc),255,-1)
        cv2.circle(e,T(pu[19]),int(80*sc),255,-1)
        mw=mw*(1-cv2.GaussianBlur((e>0).astype(np.float32),(0,0),3))
    if pu is not None:  # bras de travail (12-14-16 + main) toujours gardé, même flou de bougé
        k=np.zeros((735,888),np.uint8)
        cv2.line(k,T(pu[12]),T(pu[14]),255,int(120*sc)); cv2.line(k,T(pu[14]),T(pu[16]),255,int(100*sc))
        for j in (16,18,20,22): cv2.circle(k,T(pu[j]),int(70*sc),255,-1)
        mw=np.maximum(mw,cv2.GaussianBlur((k>0).astype(np.float32),(0,0),2))
    hs=cv2.cvtColor(uw,cv2.COLOR_BGR2HSV); org=(hs[...,0]>=5)&(hs[...,0]<=22)&(hs[...,1]>140)&(hs[...,2]>120)  # lampe orange de la pièce
    mw[cv2.dilate(org.astype(np.uint8),np.ones((15,15),np.uint8))>0]=0
    mw=cv2.GaussianBlur(mw,(0,0),1.2)[...,None]
    c=(P*(1-mw)+uw*mw)
    c=c*(1-arm)+ref*arm
    c=c.astype(np.uint8); pad=(888-735)//2
    vw.write(cv2.copyMakeBorder(c,pad,888-735-pad,0,0,cv2.BORDER_REPLICATE))
vw.release()

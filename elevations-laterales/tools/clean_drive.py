# nettoie la video pilote (UI Insta) avec le plate aligne, protege perso+cable
import cv2,numpy as np,glob,sys
from rembg import remove,new_session
S=sys.argv[1]; out=sys.argv[2]
H=np.array([[8.18543431e-01,6.46359968e-04,-2.41285869e+00],[4.70622447e-04,8.17899508e-01,2.73019311e+00],[8.83459012e-07,6.46420948e-07,1]])
b=cv2.imread('img/fond_bas.png'); fs=sorted(glob.glob(S+'/dv/*.png'))
h,w=cv2.imread(fs[0]).shape[:2]
P=cv2.warpPerspective(b,H,(w,h))
R=np.zeros((h,w),np.uint8)
R[20:570,30:235]=255; R[50:700,755:875]=255; R[640:735,0:180]=255
ses=new_session('u2net_human_seg')
vw=cv2.VideoWriter(out,cv2.VideoWriter_fourcc(*'mp4v'),24,(888,888))
for f in fs:
    a=cv2.imread(f)
    m=np.array(remove(cv2.cvtColor(a,cv2.COLOR_BGR2RGB)[...,::-1].copy(),session=ses,only_mask=True))
    hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV)
    g=cv2.inRange(hsv,(40,80,90),(85,255,255))
    g[R>0]=0
    prot=cv2.dilate(((m>128)|(g>0)).astype(np.uint8)*255,np.ones((9,9),np.uint8))
    k=(R>0)&(prot==0)
    a[k]=P[k]
    a=a[:735]
    pad=(888-735)//2
    a=cv2.copyMakeBorder(a,pad,888-735-pad,0,0,cv2.BORDER_REPLICATE)
    vw.write(a)
vw.release()

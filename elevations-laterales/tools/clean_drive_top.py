# vidéo pilote haut : réf 6.35-8.35 s, lignes 90-791, UI Insta/jauge effacées (plate aligné + inpaint), perso protégé
import cv2,numpy as np,glob,sys
from rembg import remove,new_session
S=sys.argv[1]; out=sys.argv[2]; H=np.load(S+'/Htop.npy')
b=cv2.imread('img/fond_haut.png'); fs=sorted(glob.glob(S+'/dt/*.png'))
P=cv2.warpPerspective(b,H,(888,791))
ses=new_session('u2net_human_seg')
vw=cv2.VideoWriter(out,cv2.VideoWriter_fourcc(*'mp4v'),24,(888,888))
for f in fs:
    a=cv2.imread(f)[:791]
    m=np.array(remove(cv2.cvtColor(a,cv2.COLOR_BGR2RGB),session=ses,only_mask=True))
    prot=cv2.dilate((m>100).astype(np.uint8),np.ones((11,11),np.uint8))>0
    hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV)
    R=np.zeros((791,888),bool); R[150:775,35:200]=True
    lab=(hsv[...,0]>35)&(hsv[...,0]<90)&(hsv[...,1]>90)&(hsv[...,2]>90); lab[:, :120]=False; lab[:, 240:]=False; lab[:150]=False
    red=(hsv[...,2]>90)&((hsv[...,0]<10)|(hsv[...,0]>170))&(hsv[...,1]>120); red[:, 240:]=False; red[:700]=False
    lab=cv2.dilate((lab|red).astype(np.uint8),np.ones((9,9),np.uint8))>0
    k=(R|lab)&~prot
    a[k]=P[k]
    # haut (y<150) : icônes « < », « + », vignette → inpaint
    I=np.zeros((791,888),np.uint8); I[130:200,30:105]=1; I[130:200,780:845]=1; I[100:250,828:888]=1
    I=(I>0)&~prot
    a=cv2.inpaint(a,I.astype(np.uint8)*255,7,cv2.INPAINT_TELEA)
    a=a[90:791]
    pad=(888-701)//2
    a=cv2.copyMakeBorder(a,pad,888-701-pad,0,0,cv2.BORDER_REPLICATE)
    vw.write(a)
vw.release()

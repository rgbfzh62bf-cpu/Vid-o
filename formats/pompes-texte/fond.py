import numpy as np,subprocess,io,sys
from PIL import Image
from scipy.ndimage import gaussian_filter1d as g1, binary_dilation
i=int(sys.argv[1]);a,b,foot0,foot1={1:(1072,1098,820,1200),2:(1112,1142,870,1255),3:(1072,1098,820,1200)}[i]
fr=[]
for t in np.linspace(2.5,4.8,8):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',f'v{i}.mp4','-frames:v','1','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout
    fr.append(np.array(Image.open(io.BytesIO(r)).convert('RGB')).astype(float)[:1731])
im=np.median(fr,0);H,W,_=im.shape
import cv2
sl={1:-3/880,2:19/880,3:-3/880}[i];SH=np.float32([[1,0,0],[sl,1,0]])
m=np.ones((H,W),bool)
m[:85]=0;m[125:200,40:100]=0;m[125:200,780:860]=0       # barre d'etat, boutons
m[790:1700,765:872]=0;m[foot0:foot1,55:872]=0;m[1000:foot1,:872]&=(np.arange(872)<55);m[1455:1700,:700]=0                    # interface Instagram
m[{1:1158,2:1200,3:1158}[i]:{1:1200,2:1245,3:1200}[i]]=0                                       # corps + ombre
txt={1:(285,1450,110,775),2:(280,870,65,815),3:(240,1500,90,800)}[i]
hi=(im.max(2)-np.median(im,axis=1).max(1)[:,None])>14
sat=(im.max(2)-im.min(2))>45
if i==3: m[232:340,82:808]=0
t=np.zeros_like(m);t[txt[0]:txt[1],txt[2]:txt[3]]=(hi|sat)[txt[0]:txt[1],txt[2]:txt[3]]
m&=~binary_dilation(t,iterations=9)
im=cv2.warpAffine(im,SH,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE);m=cv2.warpAffine(m.astype(np.uint8),SH,(W,H),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP)>0
u=np.linspace(-1,1,W)
def zone(y0,y1,sig):
    Y=im[y0:y1];M=m[y0:y1];n=y1-y0;out=np.zeros_like(Y);yy=np.arange(n)
    for c in range(3):
        col=np.zeros(W);row=np.zeros(n)
        for _ in range(12):
            Z=np.where(M,Y[...,c]-col,np.nan);ok=M.sum(1)>8
            rr=np.full(n,np.nan);rr[ok]=np.nanmedian(Z[ok],axis=1);row=g1(np.interp(yy,yy[ok],rr[ok]),sig,mode='nearest')
            R=np.where(M,Y[...,c]-row[:,None],np.nan);okc=M.sum(0)>40
            cc=np.nanmedian(R[:,okc],axis=0);p=np.polyfit(u[okc],cc,2);col=np.polyval(p,u)
        out[...,c]=row[:,None]+col
    return out
o=im.copy();o[:a]=zone(0,a,14);o[b:]=zone(b,H,10)
L=np.median(im[a-6:b+8,5:50],1)[:,None];Rr=np.median(im[a-6:b+8,874:886],1)[:,None];q=np.linspace(0,1,W)[None,:,None]
S=L*(1-q)+Rr*q;n=len(S);r=np.linspace(0,1,n)[:,None,None]
da=o[a-7][None]-S[0][None];db=o[b+8][None]-S[-1][None];o[a-6:b+8]=np.maximum(S+da*np.clip(1-r*3.2,0,1)+db*np.clip(1-(1-r)*3.2,0,1),4)
o=cv2.warpAffine(o,SH,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
o=np.clip(o,0,255);c=np.array(Image.fromarray(o.astype('uint8')).resize((985,1920),3)).astype(float)
c=np.pad(c,((0,0),(47,48),(0,0)),'edge')+np.random.default_rng(1).normal(0,1.3,(1920,1080,1))
Image.fromarray(np.clip(c,0,255).astype('uint8')).save(f'plate{i}.png')

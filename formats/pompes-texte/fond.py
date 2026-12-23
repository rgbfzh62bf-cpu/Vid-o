import numpy as np,subprocess,io,sys
from PIL import Image
from scipy.ndimage import gaussian_filter1d as g1, binary_dilation
i=int(sys.argv[1]);a,b,foot0,foot1={1:(1072,1098,820,1200),2:(1112,1142,870,1255),3:(1072,1098,820,1200)}[i]
fr=[]
for t in np.linspace(2.5,4.8,8):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',f'v{i}.mp4','-frames:v','1','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout
    fr.append(np.array(Image.open(io.BytesIO(r)).convert('RGB')).astype(float)[:1731])
im=np.median(fr,0);H,W,_=im.shape
m=np.ones((H,W),bool)
m[:85]=0;m[125:200,40:100]=0;m[125:200,780:860]=0       # barre d'etat, boutons
m[790:1700,765:]=0;m[1455:1700,:700]=0                    # interface Instagram
m[foot0:foot1,55:]=0                                       # corps + ombre
txt={1:(285,1450,110,775),2:(280,870,65,815),3:(240,1500,90,800)}[i]
hi=(im.max(2)-np.median(im,axis=1).max(1)[:,None])>14
sat=(im.max(2)-im.min(2))>45
if i==3: m[232:340,82:808]=0
t=np.zeros_like(m);t[txt[0]:txt[1],txt[2]:txt[3]]=(hi|sat)[txt[0]:txt[1],txt[2]:txt[3]]
m&=~binary_dilation(t,iterations=9)
u=np.linspace(-1,1,W)
def zone(y0,y1,sig):
    Y=im[y0:y1];M=m[y0:y1];n=y1-y0;out=np.zeros_like(Y);yy=np.arange(n)
    for c in range(3):
        col=np.zeros(W);row=np.zeros(n)
        for _ in range(12):
            Z=np.where(M,Y[...,c]-col,np.nan);ok=M.sum(1)>12
            rr=np.full(n,np.nan);rr[ok]=np.nanmedian(Z[ok],axis=1);row=g1(np.interp(yy,yy[ok],rr[ok]),sig,mode='nearest')
            R=np.where(M,Y[...,c]-row[:,None],np.nan);okc=M.sum(0)>40
            cc=np.nanmedian(R[:,okc],axis=0);p=np.polyfit(u[okc],cc,2);col=np.polyval(p,u)
        out[...,c]=row[:,None]+col
    return out
o=im.copy();o[:a]=zone(0,a,14);o[b:]=zone(b,H,10)
lft=np.median(im[a:b,5:50],axis=1);o[a:b]=lft[:,None,:]
o=np.clip(o,0,255);c=np.array(Image.fromarray(o.astype('uint8')).resize((985,1920),3)).astype(float)
c=np.pad(c,((0,0),(47,48),(0,0)),'edge')+np.random.default_rng(1).normal(0,1.3,(1920,1080,1))
Image.fromarray(np.clip(c,0,255).astype('uint8')).save(f'plate{i}.png')

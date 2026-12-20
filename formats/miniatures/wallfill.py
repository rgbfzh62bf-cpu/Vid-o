import cv2,numpy as np,sys,json
# remplit les grandes zones (mask rect) par un modèle de mur lisse ajusté sur le mur voisin
k=sys.argv[1]
f=cv2.imread(f's2/full{k}.png').astype(np.float32); H,W=f.shape[:2]
src=open('clean.py').read(); exec(src[src.index('CFG={'):src.index('def lama')])
WID={'1':8,'7':8,'4':8,'6':8}
mb=np.zeros((H,W),np.uint8)
for (a,b,cc,d) in CFG[int(k)]['rect']:
    if a<50: mb[b:max(d,json.load(open('s2/card.json'))[k][1]+40),a:cc+WID.get(k,0)]=255
a=cv2.imread(f's2/bb{k}.png',cv2.IMREAD_UNCHANGED)[...,3]
person=cv2.dilate((a>10).astype(np.uint8),np.ones((25,25)))>0
ring=cv2.dilate(mb,np.ones((181,181)))>0
known=ring&~(mb>0)&~person
g=f.mean(2); known&=(np.abs(g-np.median(g[known]))<45)   # mur seulement (pas d'objets sombres)
ys,xs=np.where(known); sel=np.random.RandomState(0).choice(len(ys),min(20000,len(ys)),replace=False); ys,xs=ys[sel],xs[sel]
def feats(y,x):
    y=y/H; x=x/W; return np.stack([np.ones_like(x),x,y,x*x,y*y,x*y],1)
Fk=feats(ys.astype(float),xs.astype(float)); out=f.copy()
my,mx=np.where(mb>0); Fm=feats(my.astype(float),mx.astype(float))
rs=np.random.RandomState(1); grain=cv2.GaussianBlur(rs.randn(H,W).astype(np.float32),(0,0),0.8)*2.2
YY,XX=np.mgrid[0:H,0:W]
for c in range(3):
    coef,*_=np.linalg.lstsq(Fk,f[ys,xs,c],rcond=None)
    fit=(feats(YY.ravel().astype(float),XX.ravel().astype(float))@coef).reshape(H,W).astype(np.float32)
    kn=known.astype(np.float32); r=(f[...,c]-fit)*kn
    R=cv2.GaussianBlur(r,(0,0),35)/np.maximum(cv2.GaussianBlur(kn,(0,0),35),1e-3)
    out[my,mx,c]=fit[my,mx]+R[my,mx]+grain[my,mx]
# épaule cachée : symétrie de la silhouette, remplie couleur t-shirt
info=json.load(open('s2/info.json'))[k]; x0,x1,y0,y1=info['face']; fw=x1-x0; cx=(x0+x1)/2
p=a.astype(np.float32)/255
# ligne d'épaule droite : premier pixel personne sous le menton, par colonne
xsR=np.arange(int(cx+0.55*fw),W-2); tops=[]
for x in xsR:
    col=np.where(p[int(y1-0.1*fw):,x]>0.5)[0]
    tops.append(col[0]+int(y1-0.1*fw) if len(col) else np.nan)
tops=np.array(tops,float); ok=~np.isnan(tops)
cf=np.polyfit(xsR[ok]-cx,tops[ok],1) if ok.sum()>10 else np.array([0.35,y1+0.3*fw])
def top_at(dx):
    dx=np.abs(dx); return np.polyval(cf,dx)
TOP=top_at(XX-cx)
Sh=(mb>0)&(YY>TOP)&(XX<cx)
Sh=cv2.GaussianBlur(Sh.astype(np.float32),(0,0),3)>0.5
if Sh.any():
    pers=(p>0.9)&~(mb>0)&(YY>y1)
    for c in range(3):
        v=np.where(pers,f[...,c],0); n=pers.astype(np.float32)
        cs=cv2.GaussianBlur(v,(0,0),60)/np.maximum(cv2.GaussianBlur(n,(0,0),60),1e-3)
        xm=np.clip(np.round(2*cx-XX).astype(int),0,W-1)
        mir=f[YY,xm,c]; okm=~(mb[YY,xm]>0)
        out[...,c]=np.where(Sh,np.where(okm,mir,cs+grain),out[...,c])
kf=cv2.GaussianBlur(mb,(0,0),9).astype(np.float32)[...,None]/255
kf=np.maximum(kf,(mb>0)[...,None]*1.0)*np.where(person[...,None],0,1)+np.where(person[...,None],(mb>0)[...,None]*1.0,0)
res=f*(1-kf)+out*kf
P=40
srcI=cv2.copyMakeBorder(np.clip(out,0,255).astype(np.uint8),P,P,P,P,cv2.BORDER_REFLECT)
dstI=cv2.copyMakeBorder(f.astype(np.uint8),P,P,P,P,cv2.BORDER_REFLECT)
mm=cv2.copyMakeBorder(cv2.dilate(mb,np.ones((9,9))),P,P,P,P,cv2.BORDER_REFLECT)
mm[:, :P]=0; mm[:, -P:]=0; mm[:P]=0; mm[-P:]=0
mm[:,P:P+3]=np.where(mm[:,P+3:P+4]>0,255,0)  # garde le bord image
x,y,w,h=cv2.boundingRect(mm)
cl=cv2.seamlessClone(srcI,dstI,mm,(x+w//2,y+h//2),cv2.NORMAL_CLONE)[P:-P,P:-P]
cv2.imwrite(f's2/full{k}.png',cl); print(k,'ok',len(my))

# compose : décor barre (bg) + perso découpé d'un ancien dessin, mis à l'échelle de la réf. usage: compcf.py src.png out.png hx hy scale HX HY
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFilter
src,out=sys.argv[1],sys.argv[2]; hx,hy,k,HX,HY=map(float,sys.argv[3:8]); BL=list(map(float,sys.argv[8].split(','))) if len(sys.argv)>8 else [190,478,630,150]
im=Image.open(src).convert('RGB'); a=np.asarray(im).astype(float); g=a.mean(2); H,W=g.shape
m=(g<236)
yy,xx=np.mgrid[0:H,0:W]
m&=~((xx>=95)&(xx<=205)&(yy>=465))          # poteau gauche
m&=~((xx>=605)&(xx<=670)&(yy>=100)&(yy<=730)) # poteau droit
x1,y1,x2,y2=BL                   # barre
d=np.abs((y2-y1)*xx-(x2-x1)*yy+x2*y1-y2*x1)/np.hypot(x2-x1,y2-y1)
m&=~((d<34)&((np.hypot(xx-hx,yy-hy)>75)|(g<90)))   # barre retirée sauf sous les mains
m&=~(yy>1050)                                   # ombre au sol
al=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1))
X=[0,33,82,128,159,180,202,223,255]; Yt=[0,15,45,62,72,80,92,110,150]   # teinte réf (tone.py) sur le perso seul
t=np.interp(g,X,Yt)/np.maximum(g,1); a2=np.clip(a*t[...,None]*1.25,0,255)
p=Image.fromarray(a2.astype('uint8')).convert('RGBA'); p.putalpha(al)
p=p.resize((int(W*k),int(H*k)),Image.LANCZOS)
bg=Image.open('dessins17/bg.png').convert('RGBA')
bg.alpha_composite(p,(int(HX-hx*k),int(HY-hy*k)))
o=np.asarray(bg.convert('RGB')).copy(); b0=np.asarray(Image.open('dessins17/bg.png').convert('RGB'))
Yy,Xx=np.mgrid[0:o.shape[0],0:o.shape[1]]
bar=(b0.mean(2)<110)&(np.hypot(Xx-HX,Yy-HY)>75*k)   # la barre du décor passe devant (sauf aux mains)
o[bar]=b0[bar]
Image.fromarray(o).save(out)

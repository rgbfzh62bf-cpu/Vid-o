# peint les grands dorsaux en rouge (fibres) sur le panneau du dos. usage: latred.py in.png out.png
import sys,math
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
MAR=len(sys.argv)>3 and sys.argv[3]=='maroon'  # style loupe de la réf : bordeaux posé sur le dessin
im=Image.open(sys.argv[1]).convert('RGB'); W,H=im.size; s=1.5  # coords relevées sur vue 660x520
L=[(122,135),(175,150),(240,170),(300,215),(330,260),(332,330),(305,400),(255,445),(200,420),(160,330),(130,230)]
m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
for side in (1,-1):
    d.polygon([((x if side==1 else 680-x)*s,y*s) for x,y in L],fill=255)
m=m.filter(ImageFilter.GaussianBlur(5 if MAR else 14))
f=Image.new('L',(W,H),128); fd=ImageDraw.Draw(f)  # fibres en éventail : bord externe/haut -> bas du dos près de la colonne
import random; random.seed(3)
for side in (1,-1):
    for k in range(70):
        u=k/69; ang=math.radians(205-75*u)   # départs le long du bord externe puis haut
        x0=300+330*math.cos(ang); y0=430+330*math.sin(ang)
        x1=300+random.uniform(-15,15); y1=430+random.uniform(-10,10)
        if side==-1: x0,x1=680-x0,680-x1
        fd.line([(x0*s,y0*s),(x1*s,y1*s)],fill=random.choice((175,190,80,95)),width=random.choice((2,3)))
f=f.filter(ImageFilter.GaussianBlur(1.2))
a=np.asarray(im).astype(float); Lm=a.mean(2,keepdims=True)/255
# fascia thoraco-lombaire (zone claire rosée entre les dorsaux, comme la réf)
fm=Image.new('L',(W,H),0); ImageDraw.Draw(fm).polygon([(x*s,y*s) for x,y in [(340,250),(305,330),(262,445),(418,445),(375,330)]],fill=255)
fm=np.asarray(fm.filter(ImageFilter.GaussianBlur(16))).astype(float)[...,None]/255*(a.mean(2,keepdims=True)<200)
pink=np.concatenate([150+330*Lm,105+300*Lm,105+300*Lm],2).clip(0,245)
if not MAR: a=a*(1-fm*0.75)+pink*fm*0.75; Lm=a.mean(2,keepdims=True)/255
fib=(np.asarray(f).astype(float)[...,None]-128)/128*0.4
red=np.clip(np.concatenate([40+560*Lm,18+150*Lm,22+150*Lm],2),0,235)*(1+fib)
body=(a.mean(2,keepdims=True)<200).astype(float)
edge=np.asarray(m.filter(ImageFilter.GaussianBlur(25))).astype(float)[...,None]/255
red=red*(0.72+0.28*edge)
if MAR: red=a*np.array([1.2,0.46,0.44])*(1+0.5*fib)
al=np.asarray(m).astype(float)[...,None]/255*(0.92 if MAR else 0.8)*body
o=a*(1-al)+red*al
Image.fromarray(np.clip(o,0,255).astype('uint8')).save(sys.argv[2])

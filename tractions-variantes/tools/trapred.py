# peint le trapèze (losange cou -> épaules -> milieu du dos) en rouge sur le panneau du dos. usage: trapred.py in.png out.png
import sys,math,random
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
MAR=len(sys.argv)>3 and sys.argv[3]=='maroon'  # style loupe de la réf : bordeaux posé sur le dessin
im=Image.open(sys.argv[1]).convert('RGB'); W,H=im.size; s=1.5  # coords vue 660x520
P=[(340,-20),(285,-10),(200,25),(140,50),(205,85),(285,200),(340,380),(395,200),(475,85),(540,50),(480,25),(395,-10)]
m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon([(x*s,y*s) for x,y in P],fill=255); m=m.filter(ImageFilter.GaussianBlur(5 if MAR else 12))
f=Image.new('L',(W,H),128); fd=ImageDraw.Draw(f); random.seed(5)
for k in range(80):  # fibres : de la colonne vers l'épaule
    y0=-20+k*4.2; side=1 if k%2 else -1
    x1=340+side*random.uniform(150,210); y1=random.uniform(20,60)
    fd.line([(340*s,y0*s),(x1*s,y1*s)],fill=random.choice((175,190,80,95)),width=random.choice((2,3)))
f=f.filter(ImageFilter.GaussianBlur(1.2))
a=np.asarray(im).astype(float); Lm=a.mean(2,keepdims=True)/255
fib=(np.asarray(f).astype(float)[...,None]-128)/128*0.4
red=np.clip(np.concatenate([40+560*Lm,18+150*Lm,22+150*Lm],2),0,235)*(1+fib)
edge=np.asarray(m.filter(ImageFilter.GaussianBlur(25))).astype(float)[...,None]/255
red=red*(0.72+0.28*edge)
body=(a.mean(2,keepdims=True)<200).astype(float)
if MAR: red=a*np.array([1.2,0.46,0.44])*(1+0.5*fib)
al=np.asarray(m).astype(float)[...,None]/255*(0.95 if MAR else 0.85)*body
Image.fromarray(np.clip(a*(1-al)+red*al,0,255).astype('uint8')).save(sys.argv[2])

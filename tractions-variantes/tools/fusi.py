# muscle fusiforme anatomique (fibres le long du muscle). usage: fusi.py out.png W H style(glow|maroon)
import sys,math,random
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
out,W,H,st=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
S=3; w,h=W*S,H*S; pad=0.18 if st=='glow' else 0.04
cx,cy=w/2,h/2; a=w*(0.5-pad); b=h*(0.5-pad)
def edge(t,sgn): # forme en fuseau (bouts pointus)
    return cy+sgn*b*(math.sin(math.pi*t))**0.8
pts=[(cx-a+2*a*t/100,edge(t/100,-1)) for t in range(101)]+[(cx-a+2*a*t/100,edge(t/100,1)) for t in range(100,-1,-1)]
m=Image.new('L',(w,h),0); ImageDraw.Draw(m).polygon(pts,fill=255)
f=Image.new('L',(w,h),128); d=ImageDraw.Draw(f); random.seed(7)
for k in range(46):  # fibres : de bout à bout, suivent le fuseau
    v=-1+2*k/45+random.uniform(-.01,.01)
    line=[(cx-a+2*a*t/60,cy+v*b*0.97*(math.sin(math.pi*t/60))**0.8) for t in range(61)]
    d.line(line,fill=random.choice((40,60,200,215)),width=random.choice((2*S//2+1,S)))
f=f.filter(ImageFilter.GaussianBlur(S*0.6))
fib=(np.asarray(f).astype(float)-128)/128
yy=(np.arange(h)[:,None]-cy)/b; xx=(np.arange(w)[None,:]-cx)/a
shade=np.clip(1-0.55*yy**2-0.25*xx**2,0,1)  # volume (centre clair)
if st=='glow':
    base=np.stack([235+20*shade,35+65*shade,40+60*shade],2)
    col=base*(1+0.3*fib[...,None])
else:
    base=np.stack([95+70*shade,28+22*shade,30+22*shade],2)
    col=base*(1+0.45*fib[...,None])
    # tendon blanc au bout droit
    td=Image.new('L',(w,h),0); ImageDraw.Draw(td).polygon([(cx+a*0.86,cy-b*0.35),(cx+a*1.04,cy-b*0.05),(cx+a*1.02,cy+b*0.3),(cx+a*0.8,cy+b*0.3)],fill=255)
    tdm=np.asarray(td.filter(ImageFilter.GaussianBlur(S))).astype(float)[...,None]/255
    col=col*(1-tdm)+np.array([235,205,190])*tdm
al=np.asarray(m).astype(float)/255
if st=='glow':
    halo=np.asarray(m.filter(ImageFilter.GaussianBlur(w*0.06))).astype(float)/255
    rgb=col*al[...,None]+np.array([255,40,40])*(1-al[...,None])
    A=np.maximum(al,halo*0.9)
else:
    ol=np.asarray(m.filter(ImageFilter.MaxFilter(2*S+1))).astype(float)/255
    rgb=col*al[...,None]+np.array([25,15,15])*(1-al[...,None])
    A=np.maximum(al,ol)
img=Image.fromarray(np.dstack([np.clip(rgb,0,255),A*255]).astype('uint8'),'RGBA').resize((W,H),Image.LANCZOS)
img.save(out)

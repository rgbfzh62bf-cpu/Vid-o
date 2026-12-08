# similarité 2 points src -> 2 points dst, sur le canevas de ref. usage: warp.py src ref out "x1,y1,x2,y2" "X1,Y1,X2,Y2" [k_echelle]
import sys,math
from PIL import Image
src,ref,out=sys.argv[1:4]; s=list(map(float,sys.argv[4].split(','))); d=list(map(float,sys.argv[5].split(',')))
k=float(sys.argv[6]) if len(sys.argv)>6 else 1.0
vs=(s[2]-s[0],s[3]-s[1]); vd=(d[2]-d[0],d[3]-d[1])
r=math.hypot(*vd)/math.hypot(*vs); r=1+(r-1)*k
a=math.atan2(vd[1],vd[0])-math.atan2(vs[1],vs[0])
cs,sn=r*math.cos(a),r*math.sin(a)
ms=((s[0]+s[2])/2,(s[1]+s[3])/2); md=((d[0]+d[2])/2,(d[1]+d[3])/2)
# dst = M*(src-ms)+md ; inverse pour PIL
det=cs*cs+sn*sn; ia,ib=cs/det,sn/det
# src = R^-1 (dst-md)+ms ; R=[[cs,-sn],[sn,cs]] -> R^-1=[[cs,sn],[-sn,cs]]/det
A=ia; B=ib; C=ms[0]-(ia*md[0]+ib*md[1])
D=-ib; E=ia; F=ms[1]-(-ib*md[0]+ia*md[1])
im=Image.open(src).convert('RGB'); W,H=Image.open(ref).size
o=im.transform((W,H),Image.AFFINE,(A,B,C,D,E,F),Image.BICUBIC,fillcolor=(255,255,255))
o.save(out); print(out,'scale',round(r,3),'rot',round(math.degrees(a),2))

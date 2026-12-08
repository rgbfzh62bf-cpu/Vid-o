# redessine les mains en SUPINATION vue de face : dos de la main visible, jointures posées sur la barre, doigts qui passent derrière.
# usage: handfix.py in.png out.png "cx,bartop,wrist,w,side;..."  side=-1 : pouce à gauche de l'image, +1 : à droite
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFilter
im=Image.open(sys.argv[1]).convert('RGB'); S=8
def bez(p0,p1,p2,n=24): return [((1-t)**2*p0[0]+2*(1-t)*t*p1[0]+t*t*p2[0],(1-t)**2*p0[1]+2*(1-t)*t*p1[1]+t*t*p2[1]) for t in np.linspace(0,1,n)]
def draw_hand(cx,bt,wr,w,side):
    a=np.asarray(im.convert('L')).astype(float)
    base=float(np.percentile(a[int(wr)+4:int(wr)+30,int(cx-w*.2):int(cx+w*.2)],60))
    pad=int(w*.8); x0,y0,x1,y1=int(cx-w-pad),int(bt-w*.6),int(cx+w+pad),int(wr+w*.6)
    bw,bh=(x1-x0)*S,(y1-y0)*S; X=lambda x:(x-x0)*S; Y=lambda y:(y-y0)*S
    hw=w*.5; kt=bt-w*.12          # demi-largeur, sommet des jointures
    sh=Image.new('L',(bw,bh),0); d=ImageDraw.Draw(sh)
    left=bez((cx-w*.33,wr+w*.35),(cx-hw*1.08,wr-w*.25),(cx-hw,kt+w*.18))
    right=bez((cx+hw,kt+w*.18),(cx+hw*1.08,wr-w*.25),(cx+w*.33,wr+w*.35))
    top=[]
    for k in range(4):                              # 4 jointures arrondies (arc)
        fx0=cx-hw+2*hw*k/4; fx1=cx-hw+2*hw*(k+1)/4; dy=w*.035*abs(k-1.5)
        top+=bez((fx0,kt+w*.1+dy),((fx0+fx1)/2,kt-w*.07+dy),(fx1,kt+w*.1+dy),10)
    poly=[(X(x),Y(y)) for x,y in left+top+right]
    d.polygon(poly,fill=255)
    # pouce côté extérieur, sous la barre
    tx=cx+side*hw*.92; d.ellipse([X(tx-w*.15),Y(bt+w*.08),X(tx+w*.15),Y(bt+w*.62)],fill=255)
    yy,xx=np.mgrid[0:bh,0:bw].astype(float)
    g=base+16*np.exp(-((xx-X(cx-side*w*.12))**2)/(2*(w*.28*S)**2))-20*np.clip((yy-Y(kt))/(Y(wr)-Y(kt)),0,1)
    for k in range(4):                              # reflets jointures + sillons
        fx=X(cx-hw+2*hw*(k+.5)/4); g+=12*np.exp(-((xx-fx)**2+(yy-Y(kt+w*.02))**2)/(2*(w*.09*S)**2))
    for k in range(1,4):
        fx=X(cx-hw+2*hw*k/4); g-=24*np.exp(-((xx-fx)**2)/(2*(w*.035*S)**2))*np.clip((Y(kt+w*.3)-yy)/(w*.25*S),0,1)
    for k in range(4):                              # tendons discrets
        fx=X(cx-hw*.62+hw*1.24*k/3+ (cx-cx)); g-=7*np.exp(-((xx-fx)**2)/(2*(w*.025*S)**2))*((yy>Y(kt+w*.28))&(yy<Y(wr)))
    m=np.asarray(sh).astype(float)/255
    edge=np.asarray(sh.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(2*S+1))).astype(float)/255
    edge*=np.clip((Y(wr)-yy)/(w*.4*S),0,1)          # pas de contour au poignet
    g=g*(1-.5*edge)
    alpha=m*np.clip((Y(wr+w*.35)-yy)/(w*.45*S),0,1) # fondu dans l'avant-bras
    tile=Image.fromarray(np.clip(g,0,255).astype(np.uint8)).resize((x1-x0,y1-y0),Image.LANCZOS).convert('RGB')
    am=Image.fromarray((alpha*255).astype(np.uint8)).resize((x1-x0,y1-y0),Image.LANCZOS)
    # effacer l'ancien poing au-dessus de la barre (fond blanc) avant de poser la main
    era=Image.new('L',(x1-x0,y1-y0),0); de=ImageDraw.Draw(era)
    de.rectangle([int(cx-w*.56-x0),0,int(cx+w*.75-x0),int(bt-1-y0)],fill=255)
    im.paste((255,255,255),(x0,y0,x1,y1),era.filter(ImageFilter.GaussianBlur(1)))
    im.paste(tile,(x0,y0),am)
for spec in sys.argv[3].split(';'):
    cx,bt,wr,w,side=map(float,spec.split(',')); draw_hand(cx,bt,wr,w,int(side))
im.save(sys.argv[2])

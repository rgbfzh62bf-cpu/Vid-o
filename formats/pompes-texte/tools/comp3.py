# compositeur v3 : contour SAM2 stabilise, image du rush nette, aucune retouche locale qui depend du contour
from comp2 import *
def key3(f,s):
    f=f.astype(np.float32);g=np.median(f[:60,700:]/P[:60,700:].clip(1),(0,1));B=P*g;a=np.clip(s+.5-.6,0,1)          # .6 px rentre : pas de lisere
    core=ss(3,5,s);W=bl(core,9);F0=np.dstack([bl(f[...,c]*core,9)/(W+1e-4) for c in range(3)])
    h=s>0;hx=np.flatnonzero(h[:330].any(0)).min();hy=np.flatnonzero(h[:,hx:hx+110].any(1)).min()
    head=(1-ss(hx+100,hx+135,XX))*(1-ss(hy+70,hy+100,YY))
    dv=B-F0;den=(dv**2).sum(2);a2=ss(.1,.6,((B-f)*dv).sum(2)/(den+1));w=ss(60,100,np.sqrt(den))*ss(.002,.01,W)*head*(1-ss(4,8,np.abs(s)))
    a=a*(1-w)+a2*w
    hair=((1-ss(36,70,F0.max(2)))*head)[...,None]
    q=bl(f,1.5);hair=hair*(1-ss(12,26,q[...,2]-q[...,0])*ss(28,45,q.max(2))*(s>4))[...,None];Yh=f.mean(2,keepdims=True);H=30*(1-np.exp(-Yh/30.))*np.array([.92,.97,1.1]);F=f*(1-hair)+H*hair
    # frange de 2-3 px : couleur du tissu juste a l'interieur
    c4=ss(2.2,3.2,s);w4=bl(c4,1.8);I=np.dstack([bl(F[...,c]*c4,1.8)/(w4+1e-3) for c in range(3)])
    e=((1-ss(1.8,3.2,s))*ss(.01,.05,w4)*(1-w*.5))[...,None];F=F*(1-e)+I*e
    return np.clip(F,0,255).astype(np.float32),a.astype(np.float32),head
_J=None
def jambe(s,k):
    # remplace le haut de la jambe du fond par la courbe de jambe.py
    global _J
    if _J is None:_J=np.load(D+'jb.npz')['y'].astype(np.float32)
    y=np.empty(1080,np.float32);y[520:925]=_J[k]+1.5;y[:520]=y[520];y[925:]=y[924];c=1/np.sqrt(1+np.gradient(y)**2)
    t=(YY-y)*c;h=s>0;ys=np.where(h.any(0),np.argmax(h,0),0).astype(np.float32);n=ss(12,30,YY-ys-0*y);n=n*(YY>ys)
    w=ss(520,545,XX)*(1-ss(900,924,XX));z=np.where(YY<y+14,t,np.maximum(s,np.minimum(t,14)*(YY<ys+16)));return (s*(1-w)+np.where(YY<ys+16,np.where(YY<y+14,t,np.maximum(s,14)),s)*w).astype(np.float32)
def topline(s):
    h=s>0;y=np.where(h.any(0),np.argmax(h,0),np.nan).astype(np.float32);i=np.arange(1080);ok=~np.isnan(y);y=np.interp(i,i[ok],y[ok]).astype(np.float32);return cv2.GaussianBlur(y[None],(0,0),28,borderType=cv2.BORDER_REPLICATE)
def grade3(F,s,head):
    b=cv2.bilateralFilter(F.astype(np.float32),9,7,3);n=(1-ss(5,14,bl(F.mean(2),1.5)))[...,None];F=F*(1-n)+b*n;F=F+.22*(1-n)*(F-bl(F,1.1))      # noirs profonds : blocs de compression lisses
    x=np.clip(F,0,255)/255;Y=x.mean(2,keepdims=True)
    y=np.interp(Y,[0,.03,.08,.16,.35,.7,1],[.014,.07,.135,.2,.33,.55,.68]);x=x*(y/(Y+4e-3));g=x.mean(2,keepdims=True)
    skin=np.clip((x[...,2:]-x[...,:1]-.02)/.1,0,1);x=g*np.array([.98,.97,1.])+(x-g)*(.18+.5*skin)
    top=np.exp(-np.maximum(YY-topline(s),0)/62.)[...,None]
    hd=head[...,None];li=((.74+.95*top)*(1-hd)+.62*hd)*(1-skin)+1.12*skin
    return np.clip(x*li,0,1).astype(np.float32),skin[...,0].astype(np.float32)
def comp3(f,s,v,lift):
    F,a,head=key3(f,s);fg0,skin=grade3(F,s,head);hy,fy=G[v]
    A0,A1=np.float32([140,476]),np.float32([1005,499]);c,d=np.float32([163,hy]),np.float32([1003,fy]);u,w=A1-A0,d-c
    q=np.hypot(*w)/np.hypot(*u);r=np.arctan2(w[1],w[0])-np.arctan2(u[1],u[0]);R=q*np.array([[np.cos(r),-np.sin(r)],[np.sin(r),np.cos(r)]]);M=np.float32(np.c_[R,c-R@A0])
    W=lambda i,b=0:cv2.warpAffine(i,M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=b)
    al=bl(np.clip(W(a),0,1),.5);fg=np.clip(W(fg0,cv2.BORDER_REPLICATE),0,1);sk=bl(np.clip(W(skin),0,1),2)
    fh=ss(hy-60,hy-15,Y2)*(1-ss(290,310,X2))*sk;bh=ss(hy-140,hy-85,Y2)*ss(300,320,X2)*(1-ss(440,470,X2))*sk;ft=ss(fy-50,fy-5,Y2)*ss(880,920,X2)
    fg=fg*((1-.6*fh)*(1-.42*bh)*(1-.45*ft))[...,None]
    sh=shadow(v,lift);bx=np.exp(-((X2-392)/56.)**4-((Y2-(hy-59))/5.5)**2)*.62
    ao=np.exp(-((X2-225)/75.)**2-((Y2-hy+3)/7.)**2)*.45+np.exp(-((X2-955)/70.)**2-((Y2-fy+1)/7.)**2)*.45
    fall=np.clip(bl(np.roll(al,26,0),22),0,1)*ss(hy-120,hy-60,Y2)*.28
    bg=PL[v]*((1-sh)*(1-bx)*(1-np.clip(ao,0,.6))*(1-fall))[...,None];al=al[...,None]
    return np.clip((bg*(1-al)+fg*al)*255,0,255)

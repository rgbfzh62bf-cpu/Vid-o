from prep import *
cv2.setNumThreads(1)
PL={i:cv2.imread(D+f'../refs/plate{i}.png').astype(np.float32)/255 for i in(1,2,3)}
ss=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
YY,XX=np.mgrid[0:576,0:1080].astype(np.float32)
def clean(m):
    m=m.copy();h=m>.5
    # talon : dans la bande sombre sous le canape, bord = droite entre mollet (y378) et pied (y442)
    def right(y):
        r=np.flatnonzero(h[y-2:y+3].mean(0)>.5);r=r[(r>880)&(r<1060)];return r.max() if len(r) else 1000
    xt=min(right(376),1030);xb=min(right(442),1022)
    for y in range(377,442):
        q=(y-377)/65.;x=int(xt*(1-q)+xb*q+7*np.sin(np.pi*q));m[y,x:]=0
    m[:377,1040:]=0;m[442:,1035:]=0
    # barre sous le canape, sous les cuisses
    def left(y):
        r=np.flatnonzero(h[y-2:y+3,430:900].mean(0)>.5);return 430+r.min() if len(r) else None
    a,b=left(362),left(396)
    if a is not None and a>445:
        b=max(b if b is not None else a+60,a)
        for y in range(363,397):
            q=(y-363)/33.;m[y,430:int(a*(1-q)+b*q)]=0
    r=m[330:460,430:640];m[330:460,430:640]=cv2.morphologyEx(r,cv2.MORPH_OPEN,np.ones((6,6)))   # cordon
    n,l,s,_=cv2.connectedComponentsWithStats((m>.4).astype(np.uint8));k=np.zeros_like(m)
    for i in range(1,n):
        if s[i,4]>900:k[l==i]=1
    m*=cv2.dilate(k,np.ones((5,5)))
    n,l,s,_=cv2.connectedComponentsWithStats((m<.6).astype(np.uint8))
    for i in range(1,n):
        if s[i,4]<1500 and s[i,3]<130 and s[i,0]>450 and not(s[i,0]>890 and s[i,1]>425):m[l==i]=1
    sm=ss(.32,.68,bl(m,4));w=ss(440,520,XX)*(1-ss(870,885,XX)*ss(422,434,YY));return m*(1-w)+sm*w   # bord du pantalon lisse
def desofa(f,m):
    f=f.astype(np.float32);g=np.median(f[:60,700:]/P[:60,700:].clip(1),(0,1));p=P*g;m=m.copy()
    # tete : l'ecart avec la piece vide complete le modele quand il la rate
    d=np.abs(np.log((bl(f,1.2)+6)/(bl(p,1.2)+6))).max(2);hd=((d>.5)&(bl(p,1.2).max(2)>55)).astype(np.uint8);hd[330:]=0;hd[:,300:]=0
    hd=cv2.morphologyEx(hd,cv2.MORPH_OPEN,np.ones((7,7)));u=np.maximum(hd,(m>.5).astype(np.uint8));u2=cv2.morphologyEx(u,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(21,21)));u2[330:]=u[330:];u2[:,300:]=u[:,300:]
    n,l,s,_=cv2.connectedComponentsWithStats(u2);big=l==(1+np.argmax(s[1:,4]));add=(u2>0)&big&(XX<300)&(YY<330);add&=~((XX>215)&(YY>230))
    m=np.maximum(m,bl(add.astype(np.float32),1)*(cv2.dilate(add.astype(np.uint8),np.ones((3,3)))>0))
    # canape = vert ; vetements = noir / bleu nuit
    F,B=bl(f,2.5),bl(p,2.5);gc=lambda a:(a[...,1]-a[...,0])/(a.sum(2)+10)
    s=((gc(F)>.012)&(gc(B)>.025)&(F.max(2)>9)).astype(np.uint8);s[:150]=0;s[400:]=0;s[:,:225]=0;s[:,640:]=0
    s=cv2.morphologyEx(cv2.morphologyEx(s,cv2.MORPH_OPEN,np.ones((9,9))),cv2.MORPH_CLOSE,np.ones((21,21)))
    n,l,st,_=cv2.connectedComponentsWithStats(s);k=np.zeros_like(m)
    for i in range(1,n):
        if st[i,4]>250:k[l==i]=1
    m=m*(1-ss(.35,.65,bl(cv2.dilate(k,np.ones((5,5))),2)))
    top=np.flatnonzero((m[:,250:420]>.5).mean(1)>.3).min()
    if top<200:                                                    # position haute : triangle de canape tres sombre sous le ventre
        q=bl(f,4.5);r=((gc(q)>-.034)&(q.max(2)<70)).astype(np.uint8);r[:300]=0;r[388:]=0;r[:,398:][:, 190:]=0;r[:,:398]=0
        br=((f.max(2)>20)&(cv2.erode(m,np.ones((23,23)))>.5)).astype(np.uint8);r[cv2.dilate(br,np.ones((23,23)))>0]=0      # bandes et logo du pantalon
        r=cv2.morphologyEx(r,cv2.MORPH_OPEN,np.ones((7,7)));r=cv2.morphologyEx(r,cv2.MORPH_CLOSE,np.ones((19,19)))
        n,l,st,_=cv2.connectedComponentsWithStats(r);k=np.zeros_like(m)
        for i in range(1,n):
            if st[i,4]>200 and st[i,1]+st[i,3]>338:k[l==i]=1
        m=m*(1-ss(.3,.6,bl(cv2.dilate(k,np.ones((7,7))),3)))
    # parquet orange colle au bas des cuisses
    o=bl((f[...,2]-f[...,0])/(f.sum(2)+10),2.5);dn=np.cumsum((m>.5)[::-1],0)[::-1]
    m=m*(1-ss(.045,.09,o)*(dn<34)*(XX>430)*(XX<900)*(YY>340))
    # pieds du canape et cordon : pieces etroites sous le ventre
    r=m[290:420,395:540];m[290:420,395:540]=np.minimum(r,cv2.dilate(cv2.morphologyEx(r,cv2.MORPH_OPEN,np.ones((1,25)),borderType=cv2.BORDER_REPLICATE),np.ones((3,3))))
    r=m[290:400,383:440];m[290:400,383:440]=np.minimum(r,cv2.morphologyEx(r,cv2.MORPH_OPEN,np.ones((17,1)),borderType=cv2.BORDER_REPLICATE))
    return m
def key(f,m):
    f=f.astype(np.float32);g=np.median(f[:60,700:]/P[:60,700:].clip(1),(0,1));B=P*g
    core=(cv2.erode(m,np.ones((11,11)))>.95).astype(np.float32);W=bl(core,9)
    F0=np.dstack([bl(f[...,c]*core,9)/(W+1e-4) for c in range(3)]);dv=B-F0;den=(dv**2).sum(2)
    a2=((B-f)*dv).sum(2)/(den+1);h=(m>.5).astype(np.uint8)
    hx=np.flatnonzero(h[:330].any(0)).min();hy=np.flatnonzero(h[:,hx:hx+110].any(1)).min()                      # boite de la tete
    head=(1-ss(hx+112,hx+140,XX))*(1-ss(hy+70,hy+100,YY))
    ok=ss(60,100,np.sqrt(den))*ss(.002,.01,W)*head
    band=bl(cv2.dilate(h,np.ones((13,13))).astype(np.float32)-cv2.erode(h,np.ones((13,13))),2)
    w=ok*np.clip(band,0,1);sm=ss(.42,.82,bl(m,2.2));a=m*(1-w)+ss(.1,.6,a2)*w*cv2.dilate(h,np.ones((7,7)))
    sh=(1-head)*(1-ss(440,520,XX))*(1-ss(320,350,YY));a=a*(1-sh)+sm*sh                                           # sweat : bord net et regulier
    hand=ss(335,365,YY)*(1-ss(430,450,XX));er=ss(.55,.98,bl(m,1.3));a=a*(1-hand)+er*hand
    F=f.copy()
    hair=((1-ss(36,70,F0.max(2)))*head)[...,None]
    F=F*(1-hair)+(np.minimum(F,30+.12*F)*np.array([.9,.95,1.05]))*hair
    # bord : couleur prise a l'interieur du corps, jamais dans la piece d'origine
    c4=(cv2.erode(m,np.ones((11,11)))>.9).astype(np.float32);w4=bl(c4,4);I=np.dstack([bl(F[...,c]*c4,4)/(w4+1e-3) for c in range(3)])
    e=(np.clip(bl(1-c4,1.2),0,1)*ss(.01,.06,w4)*(1-ss(470,560,XX)))[...,None];F=F*(1-e)+I*e
    return np.clip(F,0,255).astype(np.float32),np.clip(a,0,1)
def grade(F,a):
    F=cv2.bilateralFilter(F,5,14,3);x=F/255;Y=x.mean(2,keepdims=True)
    y=np.interp(Y,[0,.03,.08,.16,.35,.7,1],[.012,.075,.15,.215,.33,.55,.68]);x=x*(y/(Y+4e-3))
    g=x.mean(2,keepdims=True);skin=np.clip((x[...,2:]-x[...,:1])/.1,0,1);x=g*np.array([.98,.97,1.])+(x-g)*(.18+.5*skin)
    # lumiere du plafond : profondeur sous le bord haut de la silhouette
    dep=np.cumsum(a>.5,0).astype(np.float32);top=np.exp(-bl(dep,3)/34.)[...,None];n=bl(a,5);up=np.clip(np.roll(n,-6,0)-np.roll(n,6,0),0,1)[...,None]
    tex=bl(x.mean(2),1)[...,None];hx=np.flatnonzero((a[:330]>.5).any(0)).min();hd=((1-ss(hx+100,hx+130,XX))*(YY<330))[...,None]
    li=(.72+1.35*top)*(1-skin)+(1.05+.3*top)*skin
    li=li*(1-hd*(1-skin))+.62*hd*(1-skin)
    return np.clip(x*li+up*np.array([.075,.075,.082])*(.4+tex*3)*(1-skin)*(1-hd),0,1).astype(np.float32)
G={1:(1314,1302),2:(1361,1366),3:(1314,1302)}
def shadow(v,lift):
    # trace sur l'ombre de l'original (coordonnees ecran) ; lift 0 = bas, 1 = haut
    top=[(-50,1206),(60,1208),(110,1211),(150,1207),(200,1205),(300,1204),(400,1210),(600,1216),(780,1221),(940,1227)]
    bot=[(940,1231),(780,1231),(500,1231),(320,1230),(240,1231),(140,1227),(60,1219),(-50,1213)]
    top=[(x,y+2.5*(1-lift)*np.exp(-((x-330)/200.)**2)) for x,y in top]
    pt=np.array([((x+42.9)*1.1092,(y if v==2 else y-36-23*x/888.)*1.1092) for x,y in top+bot])
    im=np.zeros((1920,1080),np.float32);cv2.fillPoly(im,[np.round(pt*16).astype(np.int32)],1,cv2.LINE_AA,4)
    x=np.arange(1080)[None];fade=.5+.5*ss(60,230,x)
    im=bl(im,1.6)*.6+bl(im,4)*.4;return im*fade*.74
Y2,X2=np.mgrid[0:1920,0:1080].astype(np.float32)
X0,X1=412,885
def lower(c):
    # bas du corps, colonne par colonne
    h=c[:470,X0:X1]>.5;y=470-np.argmax(h[::-1],0).astype(np.float32);y[~h.any(0)]=np.nan
    i=np.arange(len(y));ok=~np.isnan(y);return np.interp(i,i[ok],y[ok])
def stabil(L):
    # L (images, colonnes) : mediane + lissage dans le temps, lissage le long du corps
    L=np.array(L);n=len(L);p=np.pad(L,((3,3),(0,0)),'edge')
    M=np.median(np.stack([p[i:i+n] for i in range(7)]),0)
    M=np.stack([np.median(np.pad(M,((0,0),(12,12)),'edge')[:,i:i+M.shape[1]],1) for i in range(0)]) if 0 else M
    return cv2.GaussianBlur(M.astype(np.float32),(0,0),sigmaX=11,sigmaY=1.1,borderType=cv2.BORDER_REPLICATE)
def comp(f,m,v,lift=1.,pre=None):
    if pre is None:F,a=key(f,clean(desofa(f,m)))
    else:
        c,yo,yn=pre;F,a=key(f,c);yy=YY[:,X0:X1];w=ss(0,14,XX[:,X0:X1]-X0)*ss(0,14,X1-XX[:,X0:X1])
        src=np.minimum(yy,np.minimum(yo,yn)[None]-9).astype(np.float32);xs=XX[:,X0:X1]
        low=yy>(np.minimum(yo,yn)[None]-9);R=cv2.remap(F,xs,src,cv2.INTER_LINEAR);R=bl(R,1.5)
        S=F[:,X0:X1];ww=(low*w)[...,None];F[:,X0:X1]=S*(1-ww)+R*ww
        na=np.where(low,np.clip(yn[None]-yy+.5,0,1),a[:,X0:X1]);na=bl(na.astype(np.float32),.8)
        lw=low*w;a[:,X0:X1]=a[:,X0:X1]*(1-lw)+na*lw
    hy,fy=G[v]
    A0,A1=np.float32([140,476]),np.float32([1005,499]);c,d=np.float32([163,hy]),np.float32([1003,fy]);u,w=A1-A0,d-c
    s=np.hypot(*w)/np.hypot(*u);r=np.arctan2(w[1],w[0])-np.arctan2(u[1],u[0]);R=s*np.array([[np.cos(r),-np.sin(r)],[np.sin(r),np.cos(r)]]);M=np.float32(np.c_[R,c-R@A0])
    al=np.clip(cv2.warpAffine(a,M,(1080,1920),flags=cv2.INTER_CUBIC),0,1);fg=cv2.warpAffine(grade(F,a),M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    fg=bl(fg,.6);al=bl(al,.7)
    # chaque main tombe dans l'ombre : assombrie vers le sol
    fh=ss(hy-95,hy-22,Y2)*(X2<300);bh=ss(hy-140,hy-85,Y2)*((X2>=300)&(X2<470));ft=ss(fy-60,fy-5,Y2)*(X2>850)
    k=(1-.62*fh)*(1-.42*bh)*(1-.5*ft);fg=fg*k[...,None]
    sh=shadow(v,lift);bx=np.exp(-((X2-392)/56.)**4-((Y2-(hy-59))/5.5)**2)*.62
    ao=np.exp(-((X2-225)/75.)**2-((Y2-hy+3)/7.)**2)*.45+np.exp(-((X2-955)/70.)**2-((Y2-fy+1)/7.)**2)*.45
    fall=np.clip(bl(np.roll(al,26,0),22),0,1)*(Y2>hy-120)*ss(hy-120,hy-60,Y2)*.28      # occlusion douce sous le corps
    T=(1-sh)*(1-bx)*(1-np.clip(ao,0,.6))*(1-fall);bg=PL[v]*T[...,None]
    e=bl(al,2.5)[...,None]*al[...,None]
    fg=fg*(.9+.1*e)+.1*(1-e)*bg                                                        # leger melange de lumiere au contour
    return np.clip((bg*(1-al[...,None])+fg*al[...,None])*255,0,255)

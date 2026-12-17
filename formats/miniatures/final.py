import cv2,numpy as np,json
info=json.load(open('s2/info.json')); CUT=1370; FADE=320
for k,v in info.items():
    c=cv2.imread(f's2/cc{k}.png',cv2.IMREAD_UNCHANGED); H,W=c.shape[:2]
    a=c[...,3].astype(np.float32)/255
    n,lab,st,_=cv2.connectedComponentsWithStats((a>0.15).astype(np.uint8))
    if n>1: a[lab!=1+np.argmax(st[1:,4])]=0
    a=cv2.erode(a,np.ones((3,3)),iterations=1); a=cv2.GaussianBlur(a,(0,0),0.8)
    # decontaminate fringe: darken semi-transparent edge colors toward interior color
    rgb=c[...,:3].astype(np.float32); inner=cv2.blur(rgb*(a[...,None]>0.95),(15,15)); wsum=cv2.blur((a>0.95).astype(np.float32),(15,15))[...,None]
    est=np.where(wsum>0.01,inner/np.maximum(wsum,1e-3),rgb); edge=((a>0.02)&(a<0.95))[...,None]
    rgb=np.where(edge,est*0.6+rgb*0.4,rgb)
    fx=np.ones(W,np.float32)
    R=False
    for d in range(90):
        fx[d]=min(fx[d],d/90)
        if not R: fx[W-1-d]=min(fx[W-1-d],d/90)
    fy=np.ones(H,np.float32); fy[CUT:]=0
    for y in range(CUT-FADE,CUT): fy[y]=((CUT-y)/FADE)**1.2
    fade=fy[:,None]*fx[None,:]
    solid=(a>0.5).astype(np.uint8)
    ol=cv2.GaussianBlur(cv2.dilate(solid,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))).astype(np.float32),(0,0),1.2)
    x0,x1,y0,y1=v['face']; s=440/(x1-x0)
    # composite: white outline under person
    A_p=a*fade; A_o=np.clip(ol-a,0,1)*fade*0.95
    out_rgb=rgb*A_p[...,None]+255*(A_o*(1-A_p))[...,None]
    out_a=A_p+A_o*(1-A_p)
    out_rgb=out_rgb/np.maximum(out_a[...,None],1e-3)
    o=np.dstack([np.clip(out_rgb,0,255),np.clip(out_a*255,0,255)]).astype(np.uint8)
    img=cv2.resize(o,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_LANCZOS4)
    head=y0-0.6*(y1-y0); cx=(x0+x1)/2*s; Wc,Hc=992,1832
    ox=int(Wc/2-cx); oy=int(640-head*s); can=np.zeros((Hc,Wc,4),np.uint8)
    xa,ya=max(0,ox),max(0,oy); xb,yb=min(Wc,ox+img.shape[1]),min(Hc,oy+img.shape[0])
    can[ya:yb,xa:xb]=img[ya-oy:yb-oy,xa-ox:xb-ox]
    cv2.imwrite(f'/home/user/Vid-o/formats/miniatures/photos/videos/detoure-{k}.png',can)

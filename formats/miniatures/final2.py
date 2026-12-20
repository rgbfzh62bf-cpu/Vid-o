import cv2,numpy as np,json,sys
info=json.load(open('s2/info.json')); bnd=json.load(open('s2/bnd.json'))
E=cv2.getStructuringElement
for k in (sys.argv[1:] or info.keys()):
    v=info[k]; c=cv2.imread(f's2/bb{k}.png',cv2.IMREAD_UNCHANGED); H,W=c.shape[:2]
    a=c[...,3].astype(np.float32)/255; rgb=c[...,:3].astype(np.float32)
    n,lab,st,_=cv2.connectedComponentsWithStats((a>0.3).astype(np.uint8))
    keep=cv2.dilate((lab==1+np.argmax(st[1:,4])).astype(np.uint8),E(2,(9,9)))
    a=a*keep; a[a<0.04]=0
    core=cv2.morphologyEx((a>0.5).astype(np.uint8),cv2.MORPH_OPEN,E(2,(17,17)))
    core=cv2.GaussianBlur(cv2.dilate(core,E(2,(7,7))).astype(np.float32),(0,0),2)
    a=a*np.clip(core*1.2,0,1)
    x0,x1,y0,y1=v['face']; fw=x1-x0
    side=np.maximum(a[:,:4].max(1),a[:,-4:].max(1)); rows=np.where(side>0.3)[0]
    ey=rows.min() if len(rows) else H
    if ey<y1: print(k,'BORD AU NIVEAU DU VISAGE',ey,y1)
    hd=y0-0.6*(y1-y0); CUT=int(min(y1+0.75*fw,bnd[k]-4,hd+1120*fw/440)); FADE=int(max(40,min(0.5*fw,CUT-(y1+0.3*fw))))
    cx=(x0+x1)/2; yb=y1-0.15*fw
    Y=np.arange(H)[:,None]; X=np.arange(W)[None,:]
    tt=np.clip((Y-yb)/max(1,CUT-yb),0,1); wd=np.minimum(fw*(0.6+0.45*np.sqrt(tt)),min(cx,W-cx)-0.06*fw)
    Rr=0.55*fw; q=np.clip((Y-(CUT-Rr))/Rr,0,1); wd=wd*np.sqrt(np.clip(1-q*q*0.85,0,1))
    bm=np.clip((wd-np.abs(X-cx))/(3.0),0,1); bm=bm*bm*(3-2*bm)
    bm=np.where(Y<yb,1,bm).astype(np.float32)
    sx=np.ones(W,np.float32); d=np.arange(40); sx[:40]=d/40; sx[-40:]=sx[:40][::-1]
    bm=bm*np.where(Y<yb,1,sx[None,:])
    a=a*bm
    fy=np.ones(H,np.float32); fy[CUT:]=0
    yy=np.arange(CUT-FADE,CUT); fy[yy]=((CUT-yy)/FADE)**1.3
    blur=cv2.GaussianBlur(rgb,(0,0),1.0); rgb=np.clip(rgb+0.45*(rgb-blur),0,255)
    sol=(cv2.GaussianBlur(a,(0,0),2)>0.5).astype(np.uint8)
    sol=cv2.morphologyEx(sol,cv2.MORPH_CLOSE,E(2,(31,31)))
    ol=cv2.dilate(sol,E(2,(17,17))); ol=cv2.morphologyEx(ol,cv2.MORPH_OPEN,E(2,(15,15)))
    ol=cv2.GaussianBlur(ol.astype(np.float32),(0,0),1.3)
    P=a; O=ol*np.where(Y<yb,1,sx[None,:])
    base=P+O*(1-P)
    out_rgb=(rgb*P[...,None]+255*(O*(1-P))[...,None])/np.maximum(base[...,None],1e-3)
    out_a=base*fy[:,None]
    o=np.dstack([np.clip(out_rgb,0,255),np.clip(out_a*255,0,255)]).astype(np.uint8)
    s=440/fw
    img=cv2.resize(o,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_LANCZOS4)
    head=y0-0.6*(y1-y0); cx=(x0+x1)/2*s; Wc,Hc=992,1832
    ox=int(Wc/2-cx); oy=int(640-head*s); can=np.zeros((Hc,Wc,4),np.uint8)
    xa,ya=max(0,ox),max(0,oy); xb,yb=min(Wc,ox+img.shape[1]),min(Hc,oy+img.shape[0])
    can[ya:yb,xa:xb]=img[ya-oy:yb-oy,xa-ox:xb-ox]
    cv2.imwrite(f'/home/user/Vid-o/formats/miniatures/photos/videos/detoure-{k}.png',can)
    print(k,'cut',CUT,'fade',FADE,'chin',int(y1),'y0',int(y0),'edge',ey,'bnd',bnd[k])

import cv2,numpy as np,sys,json
# face boxes (x0,x1,y0,y1) from mediapipe; cut = bottom y in source; rank = left overlay right edge; ig = IG column left edge
F={1: (400, 818, 740, 1262), 2: (292, 616, 409, 794), 3: (275, 652, 414, 874), 4: (362, 730, 759, 1213), 5: (219, 593, 411, 875), 6: (460, 790, 801, 1205), 7: (482, 823, 705, 1134), 8: (194, 549, 409, 841)}
P=json.load(open('params.json'))
for k,(x0,x1,y0,y1) in F.items():
    p=P[str(k)]; c=cv2.imread(f'sel/c{k}.png',cv2.IMREAD_UNCHANGED); src=cv2.imread(f'sel/v{k}.png')
    rgb=src.copy(); a=c[...,3].copy(); H,W=a.shape
    # inpaint white caption text / IG icons
    m=np.zeros((H,W),np.uint8)
    for (bx0,by0,bx1,by1,thr) in p.get('txt',[]):
        reg=rgb[by0:by1,bx0:bx1]; mm=(reg.min(2)>thr).astype(np.uint8)*255
        m[by0:by1,bx0:bx1]=cv2.dilate(mm,np.ones((7,7)))
    rgb=cv2.inpaint(rgb,m,7,cv2.INPAINT_TELEA)
    a[:, :p.get('rank',0)]=0
    cut=p['cut']; a[cut:]=0
    fade=p.get('fade',220); 
    for yy in range(cut-fade,cut): a[yy]=(a[yy]*((cut-yy)/fade)).astype(np.uint8)
    # soft left/right edges where overlay was cut
    for edge,dirn in ():
        if 0<edge<W:
            for d in range(60):
                x=edge+dirn*d
                if 0<=x<W: a[:,x]=(a[:,x]*(d/60)).astype(np.uint8)
    a=cv2.GaussianBlur(a,(0,0),1.5)
    out=np.dstack([rgb,a])
    fw=x1-x0; fh=y1-y0; s=p.get('fwout',400)/fw
    top=int(y0-0.55*fh); cx=(x0+x1)//2
    cw=int(992/s); ch=int(1500/s)
    canvas=np.zeros((ch,cw,4),np.uint8)
    sx=cx-cw//2; sy=top
    xa,ya=max(0,sx),max(0,sy); xb,yb=min(W,sx+cw),min(H,sy+ch)
    canvas[ya-sy:yb-sy, xa-sx:xb-sx]=out[ya:yb,xa:xb]
    canvas=cv2.resize(canvas,(992,1500),interpolation=cv2.INTER_LANCZOS4)
    cv2.imwrite(f'prep{k}.png',canvas)

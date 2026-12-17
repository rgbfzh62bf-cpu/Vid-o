import cv2,numpy as np,json,sys
from PIL import Image
J=json.load(open('cuts.json')); pal=json.load(open('/home/user/Vid-o/formats/miniatures/palette.json'))
CFG={'1':('gym','entrainement'),'2':('kitchen','nutrition'),'3':('room','entrainement'),'4':('rack','entrainement'),
     '5':('cardio','idees'),'6':('dark','entrainement'),'7':('color','entrainement'),'8':('parc','mental')}
Wc,Hc=992,1832; FW=float(sys.argv[1]) if len(sys.argv)>1 else 230; HEAD=620
def hexbgr(h): h=h.lstrip('#'); return np.array([int(h[4:6],16),int(h[2:4],16),int(h[0:2],16)],np.float32)
import os
ALT=os.environ.get('ALT')
SRC={} if ALT else {'4':'1','6':'1','7':'1'}
def harmonize(fg,a,back):
    a=cv2.GaussianBlur(a[...,0],(0,0),0.7)[...,None]
    m=a[...,0]>0.5
    # 1. couleur/lumière : transfert LAB partiel depuis le fond autour du sujet
    ring=(cv2.dilate(m.astype(np.uint8),np.ones((121,121)))>0)&~m
    L=lambda x: cv2.cvtColor(np.clip(x,0,255).astype(np.uint8),cv2.COLOR_BGR2LAB).astype(np.float32)
    fl,bl=L(fg),L(back)
    if m.any() and ring.any():
        d=bl[ring].mean(0)-fl[m].mean(0); fl[...,0]+=0.10*d[0]; fl[...,1:]+=0.30*d[1:]
    fg=cv2.cvtColor(np.clip(fl,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR).astype(np.float32)
    # 2. lumière directionnelle : luminosité du fond gauche/droite
    lum=bl[...,0]; Wd=lum.shape[1]; l0,l1=lum[:,:Wd//3].mean(),lum[:,-Wd//3:].mean()
    gx=np.linspace(-1,1,Wd)[None,:,None]; fg=fg*(1+0.10*np.clip((l1-l0)/60,-1,1)*gx)
    # 3. light wrap : le fond flouté déborde sur les bords du sujet
    bb=cv2.GaussianBlur(back,(0,0),14); edge=(a*(1-cv2.GaussianBlur(a[...,0],(0,0),9)[...,None]))
    fg=fg*(1-0.75*edge)+np.maximum(fg,bb)*0.75*edge
    # 4. ombre douce derrière le sujet
    sh=cv2.GaussianBlur(a[...,0],(0,0),25)[...,None]*0.30
    out=fg*a+back*(1-sh)*(1-a)
    # 5. unification : voile commun, vignette, grain identique partout
    out=out*0.94+back.reshape(-1,3).mean(0)*0.06
    H,W=out.shape[:2]; yy,xx=np.mgrid[0:H,0:W]; v=1-0.22*(((xx-W/2)/(W*0.75))**2+((yy-H*0.55)/(H*0.7))**2)
    out=out*v[...,None]
    rng=np.random.default_rng(1); n=cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),0.6)*5
    return out+n[...,None]
for k,(bg,theme) in CFG.items():
    if ALT and k not in '467': continue
    kk=SRC.get(k,k); bg='gym' if kk=='1' else bg; c=J['p'+kk]; x0,x1,y0,y1=c['face']; fw=x1-x0; s=FW/fw
    cut=cv2.imread(f'cut_p{kk}.png',cv2.IMREAD_UNCHANGED); 
    img=cv2.resize(cut,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    a0=cut[...,3]>127; xs=np.where(a0.any(0))[0]; bx0,bx1=xs[0],xs[-1]
    s=min(s*(0.82 if kk=='6' else 1),(Wc-90)/(bx1-bx0))
    cs=(x0+x1)/2; s=min(s*(1 if kk=='6' else 1.1),(Wc/2-45)/(bx1-cs))
    if bx0>0: s=min(s,(Wc/2-45)/(cs-bx0))
    elif Wc/2-cs*s>0: s=min(Wc/2/cs,(Wc-40)/bx1)  # bord coupé : collé à gauche
    img=cv2.resize(cut,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    rgb=img[...,:3].astype(np.float32); img[...,:3]=np.clip(rgb+0.6*(rgb-cv2.GaussianBlur(rgb,(0,0),1.3)),0,255).astype(np.uint8)
    ht=(y0-0.65*(y1-y0))*s; cx=(x0+x1)/2*s; ox=int(Wc*0.5-cx); oy=int(HEAD-ht)
    ox=int(Wc/2-cx) if (bx0>0 or Wc/2-cx<=0) else 0;
    print(k,'s',round(s,3),'bbox',int(ox+bx0*s),int(ox+bx1*s),'face',round((ox+cx)/Wc,2))
    if bg=='room':
        import onnxruntime as ort
        src=cv2.imread(c['src'])[c['top']:].copy()
        sf=src.astype(np.float32); red=((sf[...,2]>110)&(sf[...,2]>1.9*sf[...,1])&(sf[...,2]>1.9*sf[...,0])).astype(np.uint8)
        red[int(y1):]=0; red[int(y0):int(y1),int(x0):int(x1)]=0; red=cv2.dilate(red,np.ones((25,25)))
        ys,xs=np.where(red>0)
        if len(ys):
            sess=ort.InferenceSession('../lama.onnx',providers=['CPUExecutionProvider'])
            cy,cxr=int(ys.mean()),int(xs.mean()); T=1024
            y_=max(0,min(src.shape[0]-T,cy-T//2)); x_=max(0,min(src.shape[1]-T,cxr-T//2))
            tile=cv2.resize(src[y_:y_+T,x_:x_+T],(512,512),interpolation=cv2.INTER_AREA); mt=cv2.resize(red[y_:y_+T,x_:x_+T],(512,512))
            o=sess.run(None,{'image':(tile[:,:,::-1].astype(np.float32)/255).transpose(2,0,1)[None],'mask':(mt>0).astype(np.float32)[None,None]})[0][0].transpose(1,2,0)
            if o.max()<=1.5: o=o*255
            o=cv2.resize(np.clip(o,0,255).astype(np.uint8)[:,:,::-1],(T,T),interpolation=cv2.INTER_CUBIC)
            kf=cv2.GaussianBlur(red[y_:y_+T,x_:x_+T]*255,(0,0),3).astype(np.float32)[...,None]/255
            src[y_:y_+T,x_:x_+T]=(src[y_:y_+T,x_:x_+T]*(1-kf)+o*kf).astype(np.uint8)
            # remettre le sujet détouré par-dessus
            cutp=cv2.imread(f'cut_p{k}.png',cv2.IMREAD_UNCHANGED); ap=cutp[...,3:]/255.
            src=(cutp[...,:3]*ap+src*(1-ap)).astype(np.uint8)
        full=cv2.resize(src,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
        can=np.zeros((Hc,Wc,3),np.float32)
        # fond pièce : on remplit avec l'image complète décalée (bord répliqué si besoin)
        pad=cv2.copyMakeBorder(full,max(0,oy),max(0,Hc),max(0,ox),max(0,Wc),cv2.BORDER_REPLICATE)
        can=pad[max(0,oy)-oy:max(0,oy)-oy+Hc, max(0,ox)-ox:max(0,ox)-ox+Wc].astype(np.float32)
        out=can
    else:
        if bg=='color':
            col=hexbgr(pal[theme]['c']); yy,xx=np.mgrid[0:Hc,0:Wc]
            g=np.exp(-(((xx-Wc/2)/700)**2+((yy-900)/800)**2))[...,None]
            back=col*1.25*(0.75+0.5*g)
        else:
            b=np.array(Image.open(f'bg/{bg}.webp').convert('RGB'))[:,:,::-1]
            sc=max(Wc/b.shape[1],Hc/b.shape[0]); b=cv2.resize(b,None,fx=sc,fy=sc,interpolation=cv2.INTER_CUBIC)
            yb=(b.shape[0]-Hc)//2; xb=(b.shape[1]-Wc)//2; b=b[yb:yb+Hc,xb:xb+Wc]
            back=cv2.GaussianBlur(b,(0,0),7).astype(np.float32)*0.82
        lay=np.zeros((Hc,Wc,4),np.float32)
        xa,ya=max(0,ox),max(0,oy); xb_,yb_=min(Wc,ox+img.shape[1]),min(Hc,oy+img.shape[0])
        lay[ya:yb_,xa:xb_]=img[ya-oy:yb_-oy,xa-ox:xb_-ox]
        a=lay[...,3:]/255; fg=lay[...,:3]
        out=harmonize(fg,a,back)
    cv2.imwrite(f'/home/user/Vid-o/formats/miniatures/photos/videos/detoure-{k}{"-alt" if ALT else ""}.png',np.clip(out,0,255).astype(np.uint8)); print(k,bg,round(s,3))

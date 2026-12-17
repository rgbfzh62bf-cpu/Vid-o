import cv2,numpy as np,onnxruntime as ort,json,sys,os
src=open('clean.py').read(); exec(src[src.index('CFG={'):src.index('def lama')])
sess=ort.InferenceSession('../lama.onnx',providers=['CPUExecutionProvider'])
info=json.load(open('s2/info.json'))
EXTRA={  # coins UI du haut + titres incrustés
 '1':[('t',0,250,888,370,200)], '4':[('t',0,280,888,390,200)], '6':[('t',0,250,888,360,200)], '7':[('t',0,270,888,380,200)],
 '2':[('r',0,0,250,240),('r',700,0,888,240),('r',540,0,888,115)], '3':[('r',0,0,250,240),('r',700,0,888,240),('r',540,0,888,115)],
 '5':[('r',0,0,250,240),('r',700,0,888,240),('r',540,0,888,115)], '8':[('r',0,0,250,240),('r',700,0,888,240),('r',540,0,888,115)]}
def lama512(t,m):
    a=t[:,:,::-1].astype(np.float32)/255; mm=(m>127).astype(np.float32)
    o=sess.run(None,{'image':a.transpose(2,0,1)[None],'mask':mm[None,None]})[0][0].transpose(1,2,0)
    if o.max()<=1.5: o=o*255
    return np.clip(o,0,255)[:,:,::-1]
for k in sys.argv[1:]:
    i=int(k); c=CFG[i]
    f=cv2.imread(f's2/ub{k}.png' if os.path.exists(f's2/ub{k}.png') else f's2/v{k}.png'); H,W=f.shape[:2]
    x0,x1,y0,y1=info[k]['face']; fw=x1-x0; ht=y0-0.6*(y1-y0)
    ct=int(max(0,ht-0.2*fw)); cb=int(min(ct+1150,max(1345,y1+0.9*fw),1700))
    WID={'1':8,'7':8,'4':8,'6':8}
    mb=np.zeros((H,W),np.uint8)
    for (a,b,cc,d) in c['rect']: mb[b:d,a:(cc+WID.get(k,0) if a<50 else cc)]=255
    m=np.zeros((H,W),np.uint8)
    txt=list(c['txt'])
    for e in EXTRA.get(k,[]):
        if e[0]=='r': mb[e[2]:e[4],e[1]:e[3]]=255
        else: txt.append(e[1:])
    if cb>1345:
        txt.append((0,1335,888,cb+40,165)); mb[1335:1430,0:120]=255; mb[1480:1580,0:150]=255; mb[1470:1580,790:888]=255
    for (a,b,cc,d,thr) in txt:
        w=(f[b:d,a:cc].min(2)>thr).astype(np.uint8)*255; m[b:d,a:cc]|=cv2.dilate(w,np.ones((19,19)))
    if os.path.exists(f's2/ring{k}.png'): m|=cv2.dilate(cv2.imread(f's2/ring{k}.png',0),np.ones((7,7)))
    m[:max(0,ct-60)]=0; m[min(H,cb+60):]=0; mb[:max(0,ct-60)]=0; mb[min(H,cb+60):]=0
    out=f.astype(np.float32)
    S=888
    for t0 in sorted(set([max(0,min(H-S,ct-40)),max(0,min(H-S,(ct+cb)//2-S//2)),max(0,min(H-S,cb+40-S))])):
        ms=mb[t0:t0+S]
        if ms.max()==0: continue
        sq=out[t0:t0+S].astype(np.uint8)
        a_=cv2.resize(sq,(512,512),interpolation=cv2.INTER_AREA); mm=cv2.resize(ms,(512,512),interpolation=cv2.INTER_NEAREST)
        o=cv2.resize(lama512(a_,mm),(S,S),interpolation=cv2.INTER_CUBIC)
        kf=cv2.GaussianBlur(cv2.dilate(ms,np.ones((5,5))),(0,0),2).astype(np.float32)[...,None]/255
        out[t0:t0+S]=out[t0:t0+S]*(1-kf)+o*kf
    ys,xs=np.where(m>0)
    if len(ys):
        Y0,Y1,X0,X1=ys.min(),ys.max(),xs.min(),xs.max()
        for ty in list(range(max(0,Y0-64),max(1,Y1-448+64),384))+[min(H-512,max(0,Y1+64-512))]:
            ty=min(max(0,ty),H-512)
            for tx in sorted(set([min(max(0,x),W-512) for x in range(X0-64,X1,384)]+[min(W-512,max(0,X1+64-512))])):
                mt=m[ty:ty+512,tx:tx+512]
                if mt.max()==0: continue
                o=lama512(out[ty:ty+512,tx:tx+512].astype(np.uint8),mt)
                kf=cv2.GaussianBlur(cv2.dilate(mt,np.ones((5,5))),(0,0),1.5).astype(np.float32)[...,None]/255
                out[ty:ty+512,tx:tx+512]=out[ty:ty+512,tx:tx+512]*(1-kf)+o*kf
    cv2.imwrite(f's2/full{k}.png',out.astype(np.uint8)); cv2.imwrite(f's2/fmask{k}.png',m)
    j=json.load(open('s2/card.json')) if os.path.exists('s2/card.json') else {}
    j[k]=[ct,cb]; json.dump(j,open('s2/card.json','w')); print(k,ct,cb,len(ys))

import cv2,numpy as np,onnxruntime as ort,mediapipe as mp,json,sys
from mediapipe.tasks.python import vision, BaseOptions
lm=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path='../fl.task'),num_faces=1))
sess=ort.InferenceSession('../lama.onnx')
# rects (x0,y0,x1,y1) fully masked ; txt = bands where white text pixels are masked
CFG={
1:dict(rect=[(0,455,392,1275),(0,1275,230,1640)],txt=[(780,500,888,1500,190),(30,1330,840,1480,190)]),
2:dict(rect=[(760,780,888,1600),(690,1140,888,1320)],txt=[(40,730,860,880,190)]),
3:dict(rect=[(262,1110,625,1600),(780,700,888,1600),(680,1150,850,1260),(515,1035,705,1195)],txt=[(100,925,760,1045,215),(780,500,888,1500,190)]),
4:dict(rect=[(0,420,392,1390),(780,700,888,1400)],txt=[]),
5:dict(rect=[(262,1110,627,1600),(425,1040,590,1190),(555,1115,690,1225),(650,1170,888,1600),(780,860,888,1600)],txt=[(60,925,800,1045,190)]),
6:dict(rect=[(40,410,455,1310),(770,680,888,1420),(600,440,888,520)],txt=[]),
7:dict(rect=[(0,420,382,1320),(770,680,888,1420),(395,510,485,690),(668,1305,752,1398),(640,440,888,520)],txt=[]),
8:dict(rect=[(262,1035,622,1600),(780,700,888,1600),(440,1090,730,1210),(695,1140,760,1210)],txt=[(80,915,780,1035,215)]),
}
def lama(img,mask):
    a=cv2.resize(img,(512,512),interpolation=cv2.INTER_AREA)[:,:,::-1].astype(np.float32)/255
    m=(cv2.resize(mask,(512,512))>127).astype(np.float32)
    o=sess.run(None,{'image':a.transpose(2,0,1)[None],'mask':m[None,None]})[0][0].transpose(1,2,0)
    if o.max()<=1.5: o=o*255
    return np.clip(o,0,255).astype(np.uint8)[:,:,::-1]
import os
info=json.load(open("s2/info.json")) if os.path.exists("s2/info.json") else {}
import sys
for i,c in [(k,CFG[k]) for k in map(int,sys.argv[1:])] or CFG.items():
    f=cv2.imread(f's2/v{i}.png'); H,W=f.shape[:2]
    p=lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(f,cv2.COLOR_BGR2RGB))).face_landmarks[0]
    xs=[q.x*W for q in p]; ys=[q.y*H for q in p]; x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys)
    m=np.zeros((H,W),np.uint8)
    for (a,b,cc,d) in c['rect']: m[b:d,a:cc]=255
    for (a,b,cc,d,thr) in c['txt']:
        w=(f[b:d,a:cc].min(2)>thr).astype(np.uint8)*255; m[b:d,a:cc]|=cv2.dilate(w,np.ones((19,19)))
    top=max(0,int(y0-0.75*(x1-x0))); S=888; out=f.copy()
    for t0 in (top+420,top):
        t0=min(t0,H-S); sq=out[t0:t0+S].copy(); ms=m[t0:t0+S]
        if ms.max()==0: continue
        o=cv2.resize(lama(sq,ms),(S,S),interpolation=cv2.INTER_CUBIC)
        k=cv2.GaussianBlur(cv2.dilate(ms,np.ones((5,5))),(0,0),2).astype(np.float32)[...,None]/255
        out[t0:t0+S]=(sq*(1-k)+o*k).astype(np.uint8)
    cv2.imwrite(f's2/clean{i}.png',out); cv2.imwrite(f's2/mask{i}.png',m)
    info[str(i)]=dict(top=top,face=[x0,x1,y0,y1])
json.dump(info,open('s2/info.json','w'))

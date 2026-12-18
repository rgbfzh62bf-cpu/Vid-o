# Détourage propre + fond flou sans halo : BiRefNet (portrait) -> trimap -> matting closed-form (cheveux) -> premier plan décontaminé
# -> fond flouté par convolution normalisée (le sujet ne bave pas dans le flou) -> photo.png 992x1832
import cv2, numpy as np, onnxruntime as ort
from pymatting import estimate_alpha_cf, estimate_foreground_ml
f=cv2.imread('frame.png'); H,W=f.shape[:2]
so=ort.SessionOptions(); so.enable_cpu_mem_arena=False; so.enable_mem_pattern=False; so.intra_op_num_threads=4
so.graph_optimization_level=ort.GraphOptimizationLevel.ORT_ENABLE_BASIC
s=ort.InferenceSession('/home/user/Vid-o/formats/models/birefnet-portrait.onnx',so,providers=['CPUExecutionProvider']); n=s.get_inputs()[0].name
def run(img):
    x=cv2.resize(img,(1024,1024),interpolation=cv2.INTER_AREA)[:,:,::-1].astype(np.float32)/255
    x=(x-[0.485,0.456,0.406])/[0.229,0.224,0.225]
    o=s.run(None,{n:x.transpose(2,0,1)[None].astype(np.float32)})[-1][0,0]
    return cv2.resize(1/(1+np.exp(-o)),(img.shape[1],img.shape[0]),interpolation=cv2.INTER_CUBIC).clip(0,1)
# deux tuiles carrées (haut / bas) pour garder la résolution, fusion en fondu
a=np.zeros((H,W),np.float32); wsum=np.zeros((H,W),np.float32)
for y0 in (0,H-W):
    t=run(f[y0:y0+W]); w=np.ones_like(t); r=np.linspace(0,1,200)
    if y0>0: w[:200]*=r[:,None]
    if y0==0: w[-200:]*=r[::-1][:,None]
    a[y0:y0+W]+=t*w; wsum[y0:y0+W]+=w
a=a/np.maximum(wsum,1e-6); del s; import gc; gc.collect()
cv2.imwrite('alpha_raw.png',(a*255).astype(np.uint8))
# trimap : bande d'incertitude large sur les cheveux (haut), fine ailleurs
fg=(a>0.97).astype(np.uint8); bg=(a<0.03).astype(np.uint8)
k=lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(r,r))
tri=np.full((H,W),0.5)
fgc=cv2.erode(fg,k(9)); bgc=cv2.erode(bg,k(9))
hair=np.zeros((H,W),np.uint8); ys,xs=np.where(fg>0); top=ys.min(); hair[top-40:top+int(0.33*W)]=1
fgc=np.where(hair>0,cv2.erode(fg,k(25)),fgc); bgc=np.where(hair>0,cv2.erode(bg,k(25)),bgc)
tri[fgc>0]=1; tri[bgc>0]=0
sc=0.5; im=cv2.resize(f,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA)[:,:,::-1].astype(np.float64)/255
tr=cv2.resize(tri,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_NEAREST)
al=estimate_alpha_cf(im,tr)
al=cv2.resize(al.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1)
al=np.where(tri==1,1,np.where(tri==0,0,al)).astype(np.float32)
al=cv2.GaussianBlur(al,(0,0),0.6)
cv2.imwrite('alpha.png',(al*255).astype(np.uint8))
F=estimate_foreground_ml(f[:,:,::-1].astype(np.float64)/255,al.astype(np.float64))[:,:,::-1]*255
# fond : flou normalisé hors sujet (aucun débordement de la silhouette)
wb=(cv2.erode((al<0.02).astype(np.uint8),k(15))).astype(np.float32)
G=lambda x: cv2.GaussianBlur(x,(0,0),16)
fb=f.astype(np.float32)
blur=G(fb*wb[...,None])/np.maximum(G(wb)[...,None],1e-3)
blur=np.where(G(wb)[...,None]>1e-3,blur,G(fb))*0.85
Fs=F+0.45*(F-cv2.GaussianBlur(F,(0,0),2))           # netteté sujet
Fs=np.clip(Fs*1.10+6,0,255)
o=Fs*al[...,None]+blur*(1-al[...,None])
yy,xx=np.mgrid[0:H,0:W]; v=1-0.20*(((xx-W/2)/(W*0.75))**2+((yy-H*0.55)/(H*0.7))**2)
cv2.imwrite('photo.png',cv2.resize(np.clip(o*v[...,None],0,255).astype(np.uint8),(992,1832),interpolation=cv2.INTER_AREA))
print('ok')

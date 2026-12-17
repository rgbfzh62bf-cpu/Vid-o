import cv2,numpy as np,onnxruntime as ort,json,sys
from pymatting import estimate_foreground_ml
s=ort.InferenceSession('../models/birefnet.onnx',providers=['CPUExecutionProvider'])
iname=s.get_inputs()[0].name
info=json.load(open('s2/info.json'))
def run(img):
    x=cv2.resize(img,(1024,1024),interpolation=cv2.INTER_AREA if img.shape[0]>1024 else cv2.INTER_CUBIC)[:,:,::-1].astype(np.float32)/255
    x=(x-[0.485,0.456,0.406])/[0.229,0.224,0.225]
    o=s.run(None,{iname:x.transpose(2,0,1)[None].astype(np.float32)})[-1][0,0]
    o=1/(1+np.exp(-o))
    return cv2.resize(o,(img.shape[1],img.shape[0]),interpolation=cv2.INTER_CUBIC).clip(0,1)
for k in sys.argv[1:]:
    f=cv2.imread(f's2/clean{k}.png'); H,W=f.shape[:2]
    x0,x1,y0,y1=info[k]['face']; fw=x1-x0
    t=int(max(0,y0-0.9*fw)); b=min(H,t+W+200)
    a=np.zeros((H,W),np.float32); a[t:b]=run(f[t:b])
    fg=estimate_foreground_ml(f[:,:,::-1].astype(np.float64)/255,a.astype(np.float64))
    out=np.dstack([(fg[:,:,::-1]*255).clip(0,255).astype(np.uint8),(a*255).astype(np.uint8)])
    cv2.imwrite(f"s2/bb{k}.png",out); B=json.load(open("s2/bnd.json")) if __import__("os").path.exists("s2/bnd.json") else {}; B[k]=b; json.dump(B,open("s2/bnd.json","w")); print(k,t,b)

import cv2,numpy as np,onnxruntime as ort,mediapipe as mp,json,sys
from mediapipe.tasks.python import vision, BaseOptions
from pymatting import estimate_foreground_ml
lm=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path='../fl.task'),num_faces=1))
so=ort.SessionOptions(); so.enable_cpu_mem_arena=False; so.enable_mem_pattern=False
s=ort.InferenceSession('../models/birefnet.onnx',so,providers=['CPUExecutionProvider']); iname=s.get_inputs()[0].name
J=json.load(open('cuts.json')) if __import__('os').path.exists('cuts.json') else {}
for arg in sys.argv[1:]:
    name,src=arg.split('=')
    f=cv2.imread(src); H,W=f.shape[:2]
    sm=cv2.resize(f,(W//2,H//2))
    r=lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(sm,cv2.COLOR_BGR2RGB)))
    P=np.array([(q.x*W,q.y*H) for q in r.face_landmarks[0]]); x0,x1,y0,y1=P[:,0].min(),P[:,0].max(),P[:,1].min(),P[:,1].max(); fw=x1-x0
    ht=y0-0.65*(y1-y0); t=int(max(0,min(H-W,ht-0.6*fw))); sq=f[t:t+W]
    def bir(img):
        x=cv2.resize(img,(1024,1024),interpolation=cv2.INTER_AREA)[:,:,::-1].astype(np.float32)/255
        x=(x-[0.485,0.456,0.406])/[0.229,0.224,0.225]
        o=s.run(None,{iname:x.transpose(2,0,1)[None].astype(np.float32)})[-1][0,0]; o=1/(1+np.exp(-o))
        return cv2.resize(o,(W,W),interpolation=cv2.INTER_CUBIC).clip(0,1)
    sq=f[t:]; h2=H-t
    a=np.zeros((h2,W),np.float32); a[:W]=bir(f[t:t+W])
    if h2>W:
        b2=bir(f[H-W:H]); off=H-W-t
        wgt=np.clip((np.arange(h2)-(W-300))/250,0,1)[:,None]
        bb=np.zeros_like(a); bb[off:]=b2
        a=a*(1-wgt)+bb*wgt
    # bonnet rouge derrière la tête : retirer les rouges saturés au-dessus des yeux
    sqf=sq.astype(np.float32); B_,G_,R_=sqf[...,0],sqf[...,1],sqf[...,2]
    red=((R_>110)&(R_>1.9*G_)&(R_>1.9*B_)).astype(np.uint8); red[int(P[159,1]-t):]=0
    red=cv2.dilate(red,np.ones((15,15)))
    a=a*(1-red)
    n,lab,st,_=cv2.connectedComponentsWithStats((a>0.3).astype(np.uint8))
    if n>1: a*=cv2.dilate((lab==1+np.argmax(st[1:,4])).astype(np.uint8),np.ones((9,9)))
    sh_=(720,int(720*h2/W)); small=cv2.resize(sq,sh_,interpolation=cv2.INTER_AREA); asm=cv2.resize(a,sh_)
    fg=estimate_foreground_ml(small[:,:,::-1]/255.,asm.astype(np.float64))
    fg=cv2.resize((fg[:,:,::-1]*255).clip(0,255).astype(np.uint8),(W,h2),interpolation=cv2.INTER_CUBIC)
    # garder le détail natif là où alpha~1, fg estimé sur les bords
    w=np.clip((a-0.85)/0.15,0,1)[...,None]; rgb=(sq*w+fg*(1-w)).astype(np.uint8)
    cv2.imwrite(f'cut_{name}.png',np.dstack([rgb,(a*255).astype(np.uint8)]))
    J[name]=dict(src=src,top=t,face=[float(x0),float(x1),float(y0-t),float(y1-t)])
    json.dump(J,open('cuts.json','w')); print(name,'ok',int(fw))

# agrandissement Real-ESRGAN (realesr-general-x4v3, onnx) des frames poulie : crop utile → x4 → 1080x960
import cv2,numpy as np,onnxruntime as ort,sys,time
m=sys.argv[1]; src=sys.argv[2]; out=sys.argv[3]; nmax=int(sys.argv[4]) if len(sys.argv)>4 else 10**9
MODE=sys.argv[5] if len(sys.argv)>5 else 'poulie'  # 'haut' : lignes 76-643 + plafond reconstitué (cadrage réf lignes 0-791)
s=ort.InferenceSession(m,providers=['CPUExecutionProvider']); inp=s.get_inputs()[0]; print(inp.name,inp.shape)
c=cv2.VideoCapture(src); vw=None; n=0
while n<nmax:
    ok,f=c.read()
    if not ok: break
    f=f[62:658,25:696] if MODE=='poulie' else f[76:643]
    x=cv2.cvtColor(f,cv2.COLOR_BGR2RGB).astype(np.float32).transpose(2,0,1)[None]/255
    t=time.time(); y=s.run(None,{inp.name:x})[0][0]
    y=(np.clip(y.transpose(1,2,0),0,1)*255).round().astype(np.uint8); y=cv2.cvtColor(y,cv2.COLOR_RGB2BGR)
    sz=(1080,960) if MODE=='poulie' else (1080,int(round(f.shape[0]*1080/f.shape[1])))
    y=cv2.resize(y,sz,interpolation=cv2.INTER_AREA)
    y=cv2.addWeighted(y,0.75,cv2.resize(f,sz,interpolation=cv2.INTER_LANCZOS4),0.25,0)  # garde le grain
    if MODE=='haut':  # plafond : 960-h lignes reconstituées (reflet flouté qui s'assombrit)
        e=960-y.shape[0]; row=cv2.GaussianBlur(y[2:6].astype(np.float32).mean(0,keepdims=True),(0,0),25)
        top=np.repeat(row,e,0)*np.linspace(0.75,1,e)[:,None,None]
        top+=np.random.default_rng(len(y)).normal(0,1.2,top.shape)  # grain
        y=np.vstack([np.clip(top,0,255).astype(np.uint8),y])
    if vw is None: vw=cv2.VideoWriter(out,cv2.VideoWriter_fourcc(*'mp4v'),24,(1080,960))
    vw.write(y); n+=1; print(n,round(time.time()-t,1),flush=True)
vw.release()

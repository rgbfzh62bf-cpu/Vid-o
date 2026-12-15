# Détourage gratuit local : BiRefNet-portrait (onnx, modèle ~/.u2net, source github danielgatis/rembg releases) image par image + lissage temporel de l'alpha -> assets/hook_cut.webm (VP9 alpha)
import sys, os, subprocess, glob, numpy as np
from PIL import Image, ImageFilter
STEP=2  # BiRefNet 1 image sur STEP, alpha interpolé entre (CPU ~20 s/image)
import onnxruntime as ort
M=os.path.expanduser('~/.u2net/BiRefNet-portrait-epoch_150.onnx')
def mask(sess,im):
    x=np.asarray(im.convert('RGB').resize((1024,1024),Image.BICUBIC),np.float32)/255
    x=((x-[0.485,0.456,0.406])/[0.229,0.224,0.225]).transpose(2,0,1)[None].astype(np.float32)
    y=sess.run(None,{sess.get_inputs()[0].name:x})[0][0,0]
    y=1/(1+np.exp(-y))
    return np.asarray(Image.fromarray((y*255).astype(np.uint8)).resize(im.size,Image.BICUBIC),np.float32)
D='/home/user/Vid-o/proteines/'; T=D+'raw/cut/'; os.makedirs(T+'in',exist_ok=True); os.makedirs(T+'out',exist_ok=True)
src=sys.argv[1] if len(sys.argv)>1 else D+'raw/seg/hook_0.mp4'; N=int(sys.argv[2]) if len(sys.argv)>2 else 0
subprocess.run(['ffmpeg','-v','error','-y','-i',src]+(['-frames:v',str(N)] if N else [])+[T+'in/%04d.png'],check=True)
o=ort.SessionOptions(); o.intra_op_num_threads=4; o.enable_cpu_mem_arena=False; o.enable_mem_pattern=False; s=ort.InferenceSession(M,o,providers=['CPUExecutionProvider']); F=sorted(glob.glob(T+'in/*.png')); K=list(range(0,len(F),STEP));
if K[-1]!=len(F)-1: K.append(len(F)-1)
M_={}
for k in K: M_[k]=mask(s,Image.open(F[k])); print(k,flush=True)
A=[]
for i in range(len(F)):
    a=max(k for k in K if k<=i); b=min(k for k in K if k>=i); t=0 if a==b else (i-a)/(b-a); A.append(M_[a]*(1-t)+M_[b]*t); print(os.path.basename(f),flush=True)
for i,f in enumerate(F):
    a=np.mean(A[max(0,i-1):i+2],axis=0) if len(A)>2 else A[i]   # lissage 3 images = contour stable
    al=Image.fromarray(a.clip(0,255).astype(np.uint8)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.2))  # anti-liseré
    im=Image.open(f).convert('RGB'); im.putalpha(al); im.save(T+'out/'+os.path.basename(f))
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',T+'out/%04d.png','-c:v','libvpx-vp9','-pix_fmt','yuva420p','-b:v','0','-crf','18','-auto-alt-ref','0',D+'assets/hook_cut.webm'],check=True)
print('ok',len(F))

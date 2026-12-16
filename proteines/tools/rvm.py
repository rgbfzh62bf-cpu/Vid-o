# Détourage vidéo GRATUIT local : RobustVideoMatting ResNet50 (onnx, ~/.u2net, github PeterL1n/RobustVideoMatting v1.0.0)
# Stable d'une image à l'autre (mémoire récurrente), cheveux fins. Usage : rvm.py in.mp4 out.webm [N images]
import sys, subprocess, numpy as np, onnxruntime as ort
src,dst=sys.argv[1],sys.argv[2]; N=int(sys.argv[3]) if len(sys.argv)>3 else 0
W,H=1080,1920
o=ort.SessionOptions(); o.intra_op_num_threads=4
s=ort.InferenceSession('/root/.u2net/rvm_resnet50_fp32.onnx',o,providers=['CPUExecutionProvider'])
dec=subprocess.Popen(['ffmpeg','-v','error','-i',src]+(['-frames:v',str(N)] if N else [])+['-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libvpx-vp9','-pix_fmt','yuva420p','-b:v','0','-crf','18','-auto-alt-ref','0',dst],stdin=subprocess.PIPE)
r=[np.zeros([1,1,1,1],np.float32)]*4; ds=np.array([0.375],np.float32); n=0
while True:
    b=dec.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    x=np.frombuffer(b,np.uint8).reshape(H,W,3).astype(np.float32)/255
    fgr,pha,*r=s.run(None,{'src':x.transpose(2,0,1)[None],'r1i':r[0],'r2i':r[1],'r3i':r[2],'r4i':r[3],'downsample_ratio':ds})
    a=pha[0,0]; f=fgr[0].transpose(1,2,0)   # fgr = couleurs décontaminées (pas de liseré du mur)
    enc.stdin.write(np.dstack([f,a]).clip(0,1).__mul__(255).astype(np.uint8).tobytes()); n+=1
    if n%10==0: print(n,flush=True)
enc.stdin.close(); enc.wait(); print('ok',n)

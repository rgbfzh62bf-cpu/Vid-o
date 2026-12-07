# usage: clipfx.py SRC OUT W H OUTW OUTH WALL_Y "seg1s:seg1e,seg2s:seg2e" CROPY CROPH
import sys,subprocess,numpy as np
from PIL import Image,ImageFilter
src,out=sys.argv[1],sys.argv[2]; W,H,OW,OH,WY=map(int,sys.argv[3:8]); segs=sys.argv[8]; cy,ch=int(sys.argv[9]),int(sys.argv[10])
# W,H = size after crop+scale (body region), OW,OH final; WY = wall limit (rows in W,H space)
parts=[s.split(':') for s in segs.split(',')]
fc=''.join(f'[0:v]trim={a}:{b},setpts=PTS-STARTPTS[s{i}];' for i,(a,b) in enumerate(parts))
fc+=''.join(f'[s{i}]' for i in range(len(parts)))+f'concat=n={len(parts)}:v=1,crop=2160:{ch}:0:{cy},scale={W}:{H},fps=30,format=rgb24'
dec=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-an','-filter_complex',fc,'-f','rawvideo','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{OW}x{OH}','-r','30','-i','-','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
G=np.array([44,52,40],float)
rng=np.random.default_rng(0); tex=rng.normal(0,3,(H,W,1))
yy=np.arange(H)[:,None]
while True:
    b=dec.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    a=np.frombuffer(b,np.uint8).reshape(H,W,3).astype(float)
    m=((a.max(2)>95)&(yy<WY)).astype(np.uint8)*255
    mi=Image.fromarray(m).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(3))
    k=np.asarray(mi,float)[...,None]/255
    a=a*(1-k)+(G+tex)*k
    im=Image.fromarray(a.clip(0,255).astype(np.uint8))
    if (OW,OH)!=(W,H):
        A=np.asarray(im,float); body=(A[...,2]>=A[...,1])&(A[...,2]>=A[...,0])&(A.max(2)<110)
        w=(~body)[...,None]; med=(A*w).sum(1)/np.maximum(w.sum(1),1); med[w.sum(1)[:,0]<5]=G  # per-row bg colour
        med=np.asarray(Image.fromarray(med[:,None,:].clip(0,255).astype(np.uint8)).resize((1,OH)).filter(ImageFilter.GaussianBlur(6)),float)
        bg=Image.fromarray(np.repeat(med,OW,axis=1).astype(np.uint8))
        bg.paste(im,((OW-W)//2,(OH-H)//2)); im=bg
    enc.stdin.write(im.tobytes())
enc.stdin.close(); enc.wait()

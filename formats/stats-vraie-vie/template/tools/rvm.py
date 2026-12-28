# Détourage vidéo GRATUIT local : RobustVideoMatting ResNet50 (onnx, ~/.u2net, github PeterL1n/RobustVideoMatting v1.0.0)
# Stable d'une image à l'autre (mémoire récurrente), cheveux fins. Usage : rvm.py in.mp4 out.webm [N images|0] [lampe x0,y0,x1,y1]
import sys, subprocess, numpy as np, onnxruntime as ort
from scipy import ndimage as ndi
src,dst=sys.argv[1],sys.argv[2]; N=int(sys.argv[3]) if len(sys.argv)>3 else 0
W,H=1080,1920
o=ort.SessionOptions(); o.intra_op_num_threads=4
s=ort.InferenceSession('/root/.u2net/rvm_resnet50_fp32.onnx',o,providers=['CPUExecutionProvider'])
dec=subprocess.Popen(['ffmpeg','-v','error','-i',src]+(['-frames:v',str(N)] if N else [])+['-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libvpx-vp9','-pix_fmt','yuva420p','-b:v','0','-crf','18','-auto-alt-ref','0',dst],stdin=subprocess.PIPE)
r=[np.zeros([1,1,1,1],np.float32)]*4; ds=np.array([0.5],np.float32); n=0
FR=[]
while True:
    b=dec.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    FR.append(np.frombuffer(b,np.uint8).reshape(H,W,3).astype(np.float32)/255)
run=lambda x,r: s.run(None,{'src':x.transpose(2,0,1)[None],'r1i':r[0],'r2i':r[1],'r3i':r[2],'r4i':r[3],'downsample_ratio':ds})
for x in FR[:20][::-1]: _,_,*r=run(x,r)   # préchauffage de la mémoire : 1re image aussi propre que les autres
# Objet clair fixe du décor (lampe) : zone (x0,y0,x1,y1) en coords 1080x1920 ; on y efface les pixels clairs (cheveux = foncés, gardés)
# Défaut = lampe du décor habituel (angle face cam standard, crop 1440:2560:380:740). Passer 'none' pour désactiver.
LAMP=None if (len(sys.argv)>4 and sys.argv[4]=='none') else [int(v) for v in (sys.argv[4] if len(sys.argv)>4 else '640,0,1080,500').split(',')]
for x in FR:
    fgr,pha,*r=run(x,r)
    a=pha[0,0]; f=fgr[0].transpose(1,2,0)   # fgr = couleurs décontaminées (pas de liseré du mur)
    # Remplissage : vêtement clair sur mur clair -> trous semi-transparents dans le corps. On remplit l'intérieur
    # de la silhouette (bas de l'image considéré fermé : la personne sort du cadre), contour d'origine gardé.
    if LAMP:
        x0,y0,x1,y1=LAMP; L=x[y0:y1,x0:x1].mean(2); a[y0:y1,x0:x1]*=1-ndi.gaussian_filter(np.clip((L-0.36)/0.1,0,1).astype(np.float32),1.5)
    lab,nl=ndi.label(ndi.binary_erosion(a>0.6,iterations=3))   # on ne garde que la silhouette (plus grande zone) : supprime lampe, objets clairs
    if nl>1:
        big=1+np.argmax(ndi.sum(np.ones_like(a),lab,range(1,nl+1)))
        keep=ndi.gaussian_filter(ndi.binary_dilation(lab==big,iterations=6).astype(np.float32),2)
        a=a*keep
    m=a>0.5; c=np.where(m[-1])[0]
    if len(c): m=np.vstack([m,np.zeros((1,W),bool)]); m[-1,c[0]:c[-1]+1]=True
    fill=ndi.binary_fill_holes(m); hl,hn=ndi.label(fill&~m)   # trou franchement vide (entre bras et buste, doigts en O) = décor : NE PAS remplir
    for q in range(1,hn+1):
        z=hl==q
        if z[:H].any() and np.median(a[z[:H]])<0.08: fill[z]=False
    core=ndi.binary_erosion(fill,iterations=4)[:H]
    a=np.maximum(a,ndi.gaussian_filter(core.astype(np.float32),1.5))
    f=np.where(core[...,None],x,f)
    enc.stdin.write(np.dstack([f,a]).clip(0,1).__mul__(255).astype(np.uint8).tobytes()); n+=1
    if n%10==0: print(n,flush=True)
enc.stdin.close(); enc.wait(); print('ok',n)

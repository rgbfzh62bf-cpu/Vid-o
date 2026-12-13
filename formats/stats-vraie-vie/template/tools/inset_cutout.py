# incrustation accroche : crop rush 2160x2250 -> détourage VEED (RunComfy, vidéo, bords affinés) -> décontamination bords -> assets/inset.webm 960x1000
# étapes 1-2 (src.mp4 + appel VEED vp9) faites une fois : work/veed/alpha.webm ; ce script = étape 3
import glob,os,subprocess,numpy as np,cv2
B='/home/user/Vid-o/stats-vraie-vie/'; V=B+'work/veed/'; O=V+'out/'; os.makedirs(O,exist_ok=True)
if not glob.glob(V+'raw/*.png'):
    os.makedirs(V+'raw',exist_ok=True); subprocess.run(['ffmpeg','-v','error','-c:v','libvpx-vp9','-i',V+'alpha.webm',V+'raw/%04d.png'],check=True)
def ss(x,a,b): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
for f in sorted(glob.glob(V+'raw/*.png')):
    im=cv2.resize(cv2.imread(f,cv2.IMREAD_UNCHANGED),(960,1000),interpolation=cv2.INTER_AREA)
    rgb=im[:,:,:3].astype(np.float32); a=im[:,:,3].astype(np.float32)/255
    a=ss(a,0.3,0.8)                                  # bord net, pas de voile
    m=(a>0.5).astype(np.uint8); nl,l,st,_=cv2.connectedComponentsWithStats(m)
    if nl>2: k=1+np.argmax(st[1:,4]); a[(l!=k)&(l!=0)&(a<0.99)]=0   # miettes isolées
    inner=cv2.erode((a>0.98).astype(np.float32),np.ones((7,7),np.uint8))
    num=cv2.blur(rgb*inner[:,:,None],(25,25)); den=cv2.blur(inner,(25,25))[:,:,None]
    ok=den[:,:,0]>1e-3; fg=num/np.maximum(den,1e-3)
    edge=cv2.dilate(((a>0.01)&(a<0.98)).astype(np.uint8),np.ones((5,5),np.uint8))>0
    sel=edge&ok; rgb[sel]=fg[sel]                     # bords = couleur intérieure (cheveux/peau), plus de liseré
    im[:,:,:3]=np.clip(rgb,0,255).astype(np.uint8); im[:,:,3]=np.clip(a*255,0,255).astype(np.uint8)
    cv2.imwrite(O+os.path.basename(f),im)
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',O+'%04d.png','-c:v','libvpx-vp9','-pix_fmt','yuva420p','-b:v','0','-crf','15','-auto-alt-ref','0',B+'assets/inset.webm'],check=True)
print('ok')

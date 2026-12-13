# incrustation accroche : crop rush -> détourage IA -> lampe plafond effacée -> assets/inset.webm
import json,subprocess,os,glob,numpy as np,cv2
B='/home/user/Vid-o/stats-vraie-vie/'; SRC=B+'raw/IMG_1698.MOV'; W=B+'work/cut/'
CLI=['node','/home/user/Vid-o/.claude/skills/hyperframes/scripts/plugin-cli.mjs']
P=json.load(open(B+'plan.json')); b0=P[0]; n=round((b0[2]-b0[1])*30)
subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{b0[1]:.3f}','-i',SRC,'-vf','crop=2160:2250:0:1000,scale=960:1000:flags=lanczos,unsharp=5:5:0.4:5:5:0,fps=30,format=yuv420p','-frames:v',str(n),'-an','-c:v','libx264','-crf','12',B+'assets/inset.mp4'],check=True)
if not os.path.exists(B+'work/inset_raw.webm'): subprocess.run(CLI+['remove-background',B+'assets/inset.mp4','-o',B+'work/inset_raw.webm','--quality','best'],check=True,cwd=B)
os.makedirs(W,exist_ok=True); [os.remove(f) for f in glob.glob(W+'*.png')]
subprocess.run(['ffmpeg','-v','error','-y','-c:v','libvpx-vp9','-i',B+'work/inset_raw.webm',W+'%04d.png'],check=True)
for f in sorted(glob.glob(W+'*.png')):
    im=cv2.imread(f,cv2.IMREAD_UNCHANGED); h,w=im.shape[:2]
    hsv=cv2.cvtColor(im[:,:,:3],cv2.COLOR_BGR2HSV)
    lamp=(hsv[:,:,2]>150)&(hsv[:,:,1]<45)
    lamp[int(h*0.42):]=False; lamp[:, :int(w*0.6)]=False
    lamp=cv2.dilate(lamp.astype(np.uint8),np.ones((9,9),np.uint8))>0
    a=im[:,:,3].copy(); a[lamp]=0
    # lampe plafond (caméra fixe) : zone x590-830 y0-310, on ne garde que le foncé (cheveux)
    z=np.zeros((h,w),bool); z[0:310,590:830]=True
    a[z&(hsv[:,:,2]>95)]=0
    # ne garder que la plus grande zone (la personne)
    nl,l,st,_=cv2.connectedComponentsWithStats((a>40).astype(np.uint8))
    if nl>2:
        k=1+np.argmax(st[1:,4]); a[(l!=k)&(l!=0)]=0
    a=cv2.erode(a,np.ones((3,3),np.uint8)); im[:,:,3]=cv2.GaussianBlur(a,(3,3),0); cv2.imwrite(f,im)
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',W+'%04d.png','-c:v','libvpx-vp9','-pix_fmt','yuva420p','-b:v','0','-crf','18','-auto-alt-ref','0',B+'assets/inset.webm'],check=True)
print('ok')

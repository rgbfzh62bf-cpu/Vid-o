# Photo miniature : image fixe du rush -> photo.png (fond flouté, haut prolongé AVANT flou = pas de couture) + fg.png (sujet net, RVM)
import subprocess,sys,numpy as np,onnxruntime as ort
from PIL import Image,ImageFilter
D='/home/user/Vid-o/complements/raw/'; t,x,y=float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); SH=200
subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',D+'IMG_1963.MOV','-frames:v','1','-vf',f'crop=1360:2166:{x}:{y},scale=1080:1720:flags=lanczos,unsharp=5:5:0.4',D+'th.png'],check=True)
im=np.array(Image.open(D+'th.png').convert('RGB')); X=im.astype(np.float32)/255
s=ort.InferenceSession('/root/.u2net/rvm_resnet50_fp32.onnx',providers=['CPUExecutionProvider'])
r=[np.zeros([1,1,1,1],np.float32)]*4
for _ in range(6): f,a,*r=s.run(None,{'src':X.transpose(2,0,1)[None],'r1i':r[0],'r2i':r[1],'r3i':r[2],'r4i':r[3],'downsample_ratio':np.array([0.4],np.float32)})
a=a[0,0]; f=f[0].transpose(1,2,0); f=np.where(a[...,None]>.98,X,f)
full=np.vstack([im[:SH][::-1],im]); Image.fromarray(full).filter(ImageFilter.GaussianBlur(22)).save(D+'photo.png')
fg=np.zeros((1920,1080,4),np.uint8); fg[SH:]=(np.dstack([f,a]).clip(0,1)*255).astype(np.uint8); Image.fromarray(fg).save(D+'fg.png')
# modèle « échelle » (index 11) : pas de calque sujet -> on assemble ici fond flou assombri + sujet net
from PIL import ImageEnhance
b=ImageEnhance.Brightness(Image.open(D+'photo.png').convert('RGB')).enhance(.72); g=Image.open(D+'fg.png'); b.paste(g,(0,0),g); b.save(D+'compo.png')

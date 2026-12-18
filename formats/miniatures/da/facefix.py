# python3 facefix.py <dir> cx cy size  -> restaure le visage (GFPGAN onnx) dans photo_t.png + fg_t.png (coords sur 1080x1920)
import sys,numpy as np,onnxruntime as o
from PIL import Image,ImageFilter
d,cx,cy,sz=sys.argv[1],*map(int,sys.argv[2:5])
M='/tmp/claude-0/s/762148353628/models/face-restorer.onnx'
s=o.InferenceSession(M)
def fix(path):
    im=Image.open(path);mode=im.mode;W,H=im.size;k=W/1080
    x0,y0,S=int((cx-sz/2)*k),int((cy-sz/2)*k),int(sz*k)
    rgb=im.convert('RGB').crop((x0,y0,x0+S,y0+S)).resize((512,512),Image.LANCZOS)
    a=np.array(rgb).astype(np.float32)/255
    out=s.run(None,{'rgb':a.transpose(2,0,1)[None]})[0][0].transpose(1,2,0)
    out=Image.fromarray((np.clip(out,0,1)*255).astype('uint8')).resize((S,S),Image.LANCZOS)
    m=Image.new('L',(S,S),0);from PIL import ImageDraw;ImageDraw.Draw(m).ellipse((S*.30,S*.36,S*.86,S*.96),fill=255);m=m.filter(ImageFilter.GaussianBlur(S*.04))
    im=im.filter(ImageFilter.UnsharpMask(radius=3*k,percent=90,threshold=2)) if 'fg' in path or True else im
    base=im.convert('RGBA');patch=out.convert('RGBA');patch.putalpha(m)
    reg=base.crop((x0,y0,x0+S,y0+S));al=reg.getchannel('A');reg2=Image.alpha_composite(reg.convert('RGBA').copy().convert('RGB').convert('RGBA'),patch);reg2.putalpha(al)
    base.paste(reg2,(x0,y0));base=base if mode=='RGBA' else base.convert('RGB');base.save(path.replace('.png','_f.png'))
for f in ('photo_t.png','fg_t.png'):fix(f'{d}/{f}')

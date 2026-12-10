# Assemble début|fin en carte 16:9 blanche (rognage auto du blanc) -> assets/ex/<rang>.jpg
from PIL import Image, ImageChops
G='/home/user/Vid-o/top10-triceps/raw/ex_gen/'
PAIRS={'10':('a_10_0A','a_10_1A'),'09':('a_09_1A','a_09_0A'),'08':('a_08_0A','a_08_1A'),'07':('a_07_0A','a_07_1A'),'06':('a_06_0A','a_06_1E'),
       '05':('a_05_0A','a_05_1D'),'04':('a_04_0C','a_04_1C'),'03':('a_03_1A','a_03_0A'),'02':('a_02_0A','a_02_1A')}
def trim(im):
    bg=Image.new('RGB',im.size,(255,255,255)); d=ImageChops.difference(im,bg).convert('L').point(lambda v:255 if v>18 else 0); b=d.getbbox(); return im.crop(b) if b else im
W,H=1920,1080; M=50
CROPL={'a_06_1E':0.38}  # rogner la gauche (fond de salle resté)
for k,(a,b) in PAIRS.items():
    c=Image.new('RGB',(W,H),'white')
    for j,n in enumerate((a,b)):
        im=Image.open(G+n+'.png').convert('RGB')
        if n in CROPL: im=im.crop((int(im.width*CROPL[n]),0,im.width,im.height))
        im=trim(im); bw,bh=W//2-2*M,H-2*M
        s=min(bw/im.width,bh/im.height); im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
        c.paste(im,(j*W//2+(W//2-im.width)//2,(H-im.height)//2))
    c.resize((960,540),Image.LANCZOS).save(f'/home/user/Vid-o/top10-triceps/assets/ex/{k}.jpg',quality=92)
print('ok')

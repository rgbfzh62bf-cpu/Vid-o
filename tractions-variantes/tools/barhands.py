# barre horizontale + centres des mains. usage: barhands.py img...
import sys,numpy as np
from PIL import Image
for f in sys.argv[1:]:
    im=np.asarray(Image.open(f).convert('L')).astype(int); H,W=im.shape
    dark=im<70
    cnt=dark[:H*2//3].sum(1); y=int(cnt.argmax())
    band=dark[max(0,y-3):y+4].mean(0)>0.5   # colonnes où la barre est visible
    xs=np.where(band)[0]; x0,x1=xs.min(),xs.max()
    gaps=[];g=None
    for x in range(x0,x1):
        if not band[x]:
            if g is None: g=x
        elif g is not None:
            if x-g>12: gaps.append((g,x))
            g=None
    print(f,'bar y',y,'x',x0,x1,'gaps',[(a,b,(a+b)//2) for a,b in gaps])

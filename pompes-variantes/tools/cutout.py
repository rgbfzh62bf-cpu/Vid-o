# fond quasi blanc relié au bord -> transparent. usage: cutout.py in.png out.png
import sys,numpy as np
from PIL import Image
from scipy import ndimage
im=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)
lum=im.min(axis=2)
near=lum>222
lab,_=ndimage.label(near)
border=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
bg=np.isin(lab,list(border))
sizes=ndimage.sum(near,lab,range(1,lab.max()+1)); means=ndimage.mean(lum,lab,range(1,lab.max()+1))
holes=[i+1 for i,(n,mu) in enumerate(zip(sizes,means)) if n>1500 and mu>242]
bg|=np.isin(lab,holes)
bg=ndimage.binary_dilation(bg,iterations=1)
a=np.where(bg,np.clip((250-lum)/28,0,1),1.0)
a=ndimage.gaussian_filter(a,0.6)
out=np.dstack([im,a*255]).astype(np.uint8)
Image.fromarray(out,'RGBA').save(sys.argv[2])

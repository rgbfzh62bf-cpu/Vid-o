# teinte gris foncé de la réf : LUT luminance (mesurée réf vs dessins). usage: tone.py in.png out.png
import sys,numpy as np
from PIL import Image
X=[0,33,82,128,159,180,202,223,255]; Y=[0,15,45,62,72,80,92,110,150]
im=Image.open(sys.argv[1]).convert('RGBA'); a=np.asarray(im).astype(float)
lut=np.interp(np.arange(256),X,Y)
for c in range(3): a[...,c]=lut[a[...,c].astype(np.uint8)]
Image.fromarray(a.astype(np.uint8),'RGBA').save(sys.argv[2])

# fg.py <dir avec photo.png + alpha.png> -> fg.png (sujet détouré RGBA 992x1832)
import cv2,sys,numpy as np
d=sys.argv[1]; p=cv2.imread(d+'/photo.png'); a=cv2.imread(d+'/alpha.png',0)
a=cv2.resize(a,(p.shape[1],p.shape[0]),interpolation=cv2.INTER_AREA)
cv2.imwrite(d+'/fg.png',np.dstack([p,a]))

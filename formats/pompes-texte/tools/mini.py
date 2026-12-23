# scenes des miniatures : image la plus haute (bras tendus) avec le compositeur v3
from comp3 import *
A=np.load(D+'B.npy',mmap_mode='r');n=len(A);T=[np.flatnonzero((np.array(A[k])[:,250:420]>0).mean(1)>.3).min() for k in range(n)]
k=int(np.argmin(T));print('image',k,'sur',n)
for v in(1,2,3):cv2.imwrite(f'/home/user/Vid-o/formats/pompes-texte/miniatures/scene{v}.png',comp3(cv2.imread(D+f'mt/d{k:03d}.png'),np.array(A[k],np.float32),v,1.).astype(np.uint8))

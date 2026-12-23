from comp2 import *
T=[]
for k in range(150):
    m=cv2.imread(D+f'mt/m{k:03d}.png',0)>127;T.append(np.flatnonzero(m[:,250:420].mean(1)>.3).min())
k=int(np.argmin(T));print('image',k,T[k])
for v in(1,2,3):cv2.imwrite(f'/home/user/Vid-o/formats/pompes-texte/miniatures/scene{v}.png',comp(cv2.imread(D+f'mt/f{k:03d}.png'),cv2.imread(D+f'mt/m{k:03d}.png',0).astype(np.float32)/255,v).astype(np.uint8))

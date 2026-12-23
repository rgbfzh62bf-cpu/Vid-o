import sys
from comp3 import *
v=int(sys.argv[2]);A=np.load(D+'A.npy',mmap_mode='r');R=[]
for k in map(int,sys.argv[3:]):
    im=comp3(cv2.imread(D+f'mt/d{k:03d}.png'),jambe(np.array(A[k],np.float32),k),v,.5)[940:1420]
    R.append((255*(im/255)**.7).astype(np.uint8))
if len(R)%2:R.append(R[-1]*0)
cv2.imwrite(D+sys.argv[1],np.vstack([np.hstack(R[i:i+2]) for i in range(0,len(R),2)]))

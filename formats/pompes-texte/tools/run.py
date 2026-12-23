import sys,os;os.environ['OMP_NUM_THREADS']='4'
import onnxruntime as ort
_o=ort.InferenceSession
def IS(p,**k):
    o=ort.SessionOptions();o.intra_op_num_threads=4;o.enable_cpu_mem_arena=False;return _o(p,o,providers=['CPUExecutionProvider'])
ort.InferenceSession=IS
import cv2,numpy as np
cv2.setNumThreads(1)
from mat import mat;from prep import *
h=int(sys.argv[1]);want={}
for k in range(180):want.setdefault(4+round(494*k/180),[]).append(k)
c=cv2.VideoCapture(D+'b60.mp4');i=-1
while 1:
    ok,f=c.read()
    if not ok:break
    i+=1
    for k in want.get(i,[]):
        if h<0 or os.path.exists(D+f'mt/m{k:03d}.png'):continue
        m=mat(prep(f));cv2.imwrite(D+f'mt/f{k:03d}.png',f);cv2.imwrite(D+f'mt/m{k:03d}.png',m*255)

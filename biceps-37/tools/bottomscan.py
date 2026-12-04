import cv2, numpy as np, sys
cap=cv2.VideoCapture(sys.argv[1]); P=cv2.imread(sys.argv[2]).astype(np.float32)
i=0; prev=None
while True:
    ok,f=cap.read()
    if not ok: break
    if i%6==0:
        d=np.abs(f[1460:1740,0:740].astype(np.float32)-P[1460:1740,0:740]).mean()
        on=d>6
        if on!=prev: print(f"{i/30:6.2f} {'ON ' if on else 'off'} {d:.1f}"); prev=on
    i+=1

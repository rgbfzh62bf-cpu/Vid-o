# hauteur des poignets (pose mediapipe) : relative épaule, normalisée longueur bras. usage: arm_height.py video y0 y1 out.json [step]
import cv2,numpy as np,json,sys,mediapipe as mp
from mediapipe.tasks.python import vision,BaseOptions
lm=vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path=sys.argv[5] if len(sys.argv)>5 else '/tmp/claude-0/s/389469474022/scratchpad/models/pose.task'),running_mode=vision.RunningMode.IMAGE))
c=cv2.VideoCapture(sys.argv[1]);fps=c.get(5);y0,y1=float(sys.argv[2]),float(sys.argv[3]);out=[];i=0
while 1:
    r,x=c.read()
    if not r:break
    t=i/fps;i+=1
    if fps>40 and i%2==0: continue
    h=x.shape[0]; x=x[int(h*y0):int(h*y1)]
    res=lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(x,cv2.COLOR_BGR2RGB)))
    if not res.pose_landmarks: out.append([t,None]); continue
    L=res.pose_landmarks[0]
    v=[]
    for s,e,w in ((11,13,15),(12,14,16)):
        arm=np.hypot(L[s].x-L[w].x,L[s].y-L[w].y)+1e-6
        la=np.hypot(L[s].x-L[e].x,L[s].y-L[e].y)+np.hypot(L[e].x-L[w].x,L[e].y-L[w].y)
        v.append((L[s].y-L[w].y)/la)  # 1 = poignet au-dessus, 0 = horizontal, -1 = en bas
    out.append([t,max(v)] if len(sys.argv)<7 else [t,v[int(sys.argv[6])]])
json.dump(out,open(sys.argv[4],'w')); print(len(out))

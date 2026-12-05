# regard sur tout le rush à 10 i/s (cadre entier) -> raw/gaze_rush.npy [t, yaw, ix, nez_x, nez_y]
import subprocess, numpy as np, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
R='/home/user/Vid-o/top10-gras/raw/'
fl=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path=R+'models/face_landmarker.task'),output_facial_transformation_matrixes=True,num_faces=1))
W,H=540,960
p=subprocess.Popen(['ffmpeg','-v','error','-i',R+'rush.MOV','-map','0:v:0','-vf','fps=10,scale=540:960','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
def ratio(lm,a,b,i):
    pa,pb,pi=np.array([lm[a].x,lm[a].y]),np.array([lm[b].x,lm[b].y]),np.array([lm[i].x,lm[i].y]); v=pb-pa; return float(np.dot(pi-pa,v)/np.dot(v,v))
out=[];n=0
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    r=fl.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.frombuffer(b,np.uint8).reshape(H,W,3)))
    if r.face_landmarks:
        lm=r.face_landmarks[0];M=np.array(r.facial_transformation_matrixes[0])
        yaw=float(np.degrees(np.arctan2(-M[2,0],np.hypot(M[2,1],M[2,2]))))
        out.append([n/10,yaw,(ratio(lm,33,133,468)+ratio(lm,362,263,473))/2,lm[1].x,lm[1].y])
    else: out.append([n/10,-99,0,-1,-1])
    n+=1
np.save(R+'gaze_rush.npy',np.array(out)); print('ok',n)

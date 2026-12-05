# regard via blendshapes mediapipe (haut/bas/côtés) sur une vidéo, 10 i/s -> npy [t, down, up, out_side, yaw]
import sys, subprocess, numpy as np, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
R='/home/user/Vid-o/top10-gras/raw/'
fl=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path=R+'models/face_landmarker.task'),output_face_blendshapes=True,output_facial_transformation_matrixes=True,num_faces=1))
W,H=540,960
p=subprocess.Popen(['ffmpeg','-v','error','-i',sys.argv[1],'-vf',f'fps=10,scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
out=[];n=0
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    r=fl.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.frombuffer(b,np.uint8).reshape(H,W,3)))
    if r.face_blendshapes:
        d={c.category_name:c.score for c in r.face_blendshapes[0]}
        m=np.array(r.facial_transformation_matrixes[0]); yaw=np.degrees(np.arctan2(m[0,2],m[2,2]))
        side=max(d['eyeLookOutLeft']+d['eyeLookInRight'],d['eyeLookOutRight']+d['eyeLookInLeft'])/2
        out.append([n/10,(d['eyeLookDownLeft']+d['eyeLookDownRight'])/2,(d['eyeLookUpLeft']+d['eyeLookUpRight'])/2,side,yaw,(d['eyeBlinkLeft']+d['eyeBlinkRight'])/2])
    else: out.append([n/10,-1,-1,-1,0,0])
    n+=1
np.save(sys.argv[2],np.array(out)); print('ok',n)

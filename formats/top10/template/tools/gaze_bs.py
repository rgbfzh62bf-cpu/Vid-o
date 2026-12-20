# regard (blendshapes mediapipe) image par image -> npy [t, down, up, side, yaw, blink] ; usage: gaze_bs.py video.mp4 out.npy [fps]
import sys, subprocess, numpy as np, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
M='/home/user/Vid-o/top10-triceps/raw/models/face_landmarker.task'
fl=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path=M),output_face_blendshapes=True,output_facial_transformation_matrixes=True,num_faces=1))
F=float(sys.argv[3]) if len(sys.argv)>3 else 30; W,H=540,960
p=subprocess.Popen(['ffmpeg','-v','error','-i',sys.argv[1],'-map','0:v:0','-vf',f'fps={F},scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
out=[];n=0
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    r=fl.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.frombuffer(b,np.uint8).reshape(H,W,3)))
    if r.face_blendshapes:
        d={c.category_name:c.score for c in r.face_blendshapes[0]}
        m=np.array(r.facial_transformation_matrixes[0]); yaw=np.degrees(np.arctan2(m[0,2],m[2,2]))
        side=max(d['eyeLookOutLeft']+d['eyeLookInRight'],d['eyeLookOutRight']+d['eyeLookInLeft'])/2
        out.append([n/F,(d['eyeLookDownLeft']+d['eyeLookDownRight'])/2,(d['eyeLookUpLeft']+d['eyeLookUpRight'])/2,side,yaw,(d['eyeBlinkLeft']+d['eyeBlinkRight'])/2])
    else: out.append([n/F,-1,-1,-1,0,0])
    n+=1
np.save(sys.argv[2],np.array(out)); print('ok',n)

# regard image par image (30 i/s) sur le rush, uniquement sur les prises choisies (+1 s) -> raw/gaze_src.npy
# colonnes : t_src, down, up, side, blink, ix (iris horiz 0..1), iy (iris vert), yaw, pitch
import json, subprocess, numpy as np, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
B='/home/user/Vid-o/top10-triceps/'; R=B+'raw/'
fl=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path=R+'models/face_landmarker.task'),output_face_blendshapes=True,output_facial_transformation_matrixes=True,num_faces=1))
W,H=540,960
def proj(lm,a,b,i):
    pa,pb,pi=np.array([lm[a].x,lm[a].y]),np.array([lm[b].x,lm[b].y]),np.array([lm[i].x,lm[i].y]); v=pb-pa; return float(np.dot(pi-pa,v)/np.dot(v,v))
T=json.load(open(B+'takes.json')); WE={round(s,2):e for s,e,_ in json.load(open(R+'words.json'))}
out=[]
for k,ws,we in T:
    a=ws-1.0; b=WE[we]+1.0
    raw=subprocess.run(['ffmpeg','-v','error','-ss',f'{a:.3f}','-t',f'{b-a:.3f}','-i',R+'IMG_1629.MOV','-map','0:v:0','-vf',f'fps=30,scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    for n in range(len(raw)//(W*H*3)):
        r=fl.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.frombuffer(raw[n*W*H*3:(n+1)*W*H*3],np.uint8).reshape(H,W,3)))
        t=a+n/30
        if not r.face_blendshapes: out.append([t,-1,-1,-1,-1,0,0,0,0]); continue
        d={c.category_name:c.score for c in r.face_blendshapes[0]}; lm=r.face_landmarks[0]; M=np.array(r.facial_transformation_matrixes[0])
        side=max(d['eyeLookOutLeft']+d['eyeLookInRight'],d['eyeLookOutRight']+d['eyeLookInLeft'])/2
        ix=(proj(lm,33,133,468)+proj(lm,362,263,473))/2; iy=(proj(lm,159,145,468)+proj(lm,386,374,473))/2
        yaw=np.degrees(np.arctan2(M[0,2],M[2,2])); pitch=np.degrees(np.arcsin(-M[1,2]))
        out.append([t,(d['eyeLookDownLeft']+d['eyeLookDownRight'])/2,(d['eyeLookUpLeft']+d['eyeLookUpRight'])/2,side,(d['eyeBlinkLeft']+d['eyeBlinkRight'])/2,ix,iy,yaw,pitch])
    print(k,flush=True)
np.save(R+'gaze_src.npy',np.array(out)); print('ok',len(out))

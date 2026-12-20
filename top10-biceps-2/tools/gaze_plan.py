# regard image par image sur chaque plan de plan.json (rush, 30 i/s) -> raw/gaze_plan.npy
# colonnes : t_src, down, up, side, blink, ix, iy, yaw, pitch
import json, subprocess, numpy as np, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
B='/home/user/Vid-o/top10-biceps-2/'; R=B+'raw/'
fl=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path=R+'models/face_landmarker.task'),output_face_blendshapes=True,output_facial_transformation_matrixes=True,num_faces=1))
W,H=540,960
def proj(lm,a,b,i):
    pa,pb,pi=np.array([lm[a].x,lm[a].y]),np.array([lm[b].x,lm[b].y]),np.array([lm[i].x,lm[i].y]); v=pb-pa; return float(np.dot(pi-pa,v)/np.dot(v,v))
import sys
WIN=[tuple(map(float,x.split(':'))) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else None
OUT=sys.argv[2] if len(sys.argv)>2 else R+'gaze_plan.npy'
out=[]
for p in (WIN or json.load(open(B+'plan.json'))):
    if WIN: a,b=p; p={'src':'IMG_1896.MOV','id':f'{a}'}
    else: a=p['src_in']-0.5; b=p['src_out']+0.5
    raw=subprocess.run(['ffmpeg','-v','error','-ss',f'{a:.3f}','-t',f'{b-a:.3f}','-i',R+p['src'],'-map','0:v:0','-vf',f'fps=30,scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    for n in range(len(raw)//(W*H*3)):
        r=fl.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.frombuffer(raw[n*W*H*3:(n+1)*W*H*3],np.uint8).reshape(H,W,3)))
        t=a+n/30
        if not r.face_blendshapes: out.append([t,-1,-1,-1,-1,0,0,0,0]); continue
        d={c.category_name:c.score for c in r.face_blendshapes[0]}; lm=r.face_landmarks[0]; M=np.array(r.facial_transformation_matrixes[0])
        side=max(d['eyeLookOutLeft']+d['eyeLookInRight'],d['eyeLookOutRight']+d['eyeLookInLeft'])/2
        ix=(proj(lm,33,133,468)+proj(lm,362,263,473))/2; iy=(proj(lm,159,145,468)+proj(lm,386,374,473))/2
        yaw=np.degrees(np.arctan2(M[0,2],M[2,2])); pitch=np.degrees(np.arcsin(-M[1,2]))
        out.append([t,(d['eyeLookDownLeft']+d['eyeLookDownRight'])/2,(d['eyeLookUpLeft']+d['eyeLookUpRight'])/2,side,(d['eyeBlinkLeft']+d['eyeBlinkRight'])/2,ix,iy,yaw,pitch])
    print(p['id'],flush=True)
np.save(OUT,np.array(out)); print('ok',len(out))

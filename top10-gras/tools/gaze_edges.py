# regard (blendshapes) à 30 i/s sur les bords de chaque plan du rush -> raw/edges.json {id:{'out':[[t,down,up,side,yaw,blink]...],'in':[...]}}
import json, subprocess, numpy as np, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
B='/home/user/Vid-o/top10-gras/'; R=B+'raw/'
fl=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path=R+'models/face_landmarker.task'),output_face_blendshapes=True,output_facial_transformation_matrixes=True,num_faces=1))
W,H=540,960
def win(a,b):
    p=subprocess.run(['ffmpeg','-v','error','-ss',f'{a:.3f}','-t',f'{b-a:.3f}','-i',R+'rush.MOV','-vf',f'fps=30,scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    out=[]
    for k in range(len(p)//(W*H*3)):
        r=fl.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.frombuffer(p[k*W*H*3:(k+1)*W*H*3],np.uint8).reshape(H,W,3)))
        t=round(a+k/30,3)
        if not r.face_blendshapes: out.append([t,-1,-1,-1,0,0]); continue
        d={c.category_name:c.score for c in r.face_blendshapes[0]}
        m=np.array(r.facial_transformation_matrixes[0]); yaw=float(np.degrees(np.arctan2(m[0,2],m[2,2])))
        side=max(d['eyeLookOutLeft']+d['eyeLookInRight'],d['eyeLookOutRight']+d['eyeLookInLeft'])/2
        out.append([t,round((d['eyeLookDownLeft']+d['eyeLookDownRight'])/2,3),round((d['eyeLookUpLeft']+d['eyeLookUpRight'])/2,3),round(side,3),round(yaw,1),round((d['eyeBlinkLeft']+d['eyeBlinkRight'])/2,3)])
    return out
P=json.load(open(B+'plan.json')); E={}
for p in P:
    E[p['id']]={'out':win(p['src_out']-0.8,p['src_out']+0.4),'in':win(p['src_in']-0.4,p['src_in']+0.6)}
    print(p['id'],flush=True)
json.dump(E,open(R+'edges.json','w'))

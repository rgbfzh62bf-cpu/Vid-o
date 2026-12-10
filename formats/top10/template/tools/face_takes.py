# visage médian par prise (yeux, largeur) en coords source 2160x3840 -> raw/face_takes.json
import json,subprocess,numpy as np,mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
fl=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path='raw/models/face_landmarker.task'),num_faces=1))
W,H=540,960;plan=json.load(open('plan.json'));out={}
takes={}
for s in plan: takes.setdefault(s['take'],[]).append(s)
for t,ss in takes.items():
    pts=[]
    for s in ss:
        d=s['src_out']-s['src_in'];n=max(1,int(d*3))
        raw=subprocess.run(['ffmpeg','-v','error','-ss',str(s['src_in']),'-t',str(d),'-i','raw/IMG_1629.MOV','-vf',f'fps={n/d:.3f},scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
        for k in range(len(raw)//(W*H*3)):
            a=np.frombuffer(raw[k*W*H*3:(k+1)*W*H*3],np.uint8).reshape(H,W,3)
            r=fl.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=a.copy()))
            if not r.face_landmarks: continue
            L=r.face_landmarks[0];P=lambda i:np.array([L[i].x*2160,L[i].y*3840])
            e=(P(33)+P(263))/2;pts.append([e[0],e[1],np.linalg.norm(P(234)-P(454))])
    p=np.array(pts);out[t]=[*np.median(p,0).round(1).tolist(),*p.min(0)[:2].round().tolist(),*p.max(0)[:2].round().tolist(),len(p)]
    print(t,out[t],flush=True)
json.dump(out,open('raw/face_takes.json','w'))

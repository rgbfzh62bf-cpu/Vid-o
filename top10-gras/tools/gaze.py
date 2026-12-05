# regard par image (10 i/s) sur les segments rendus (raw/seg) -> raw/gaze.json {plan_id: [[t_src, yaw, pitch, irisx, irisy], ...]}
import json, cv2, numpy as np, re, os, sys
import mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
B='/home/user/Vid-o/top10-gras/'; R=B+'raw/'
opt=vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path=R+'models/face_landmarker.task'),output_facial_transformation_matrixes=True,num_faces=1)
fl=vision.FaceLandmarker.create_from_options(opt)
P=json.load(open(B+'plan.json')); segs=os.listdir(R+'seg'); out={}
def ratio(lm,a,b,i):  # position iris entre deux coins (0..1)
    pa,pb,pi=np.array([lm[a].x,lm[a].y]),np.array([lm[b].x,lm[b].y]),np.array([lm[i].x,lm[i].y])
    v=pb-pa; return float(np.dot(pi-pa,v)/np.dot(v,v))
for s in P:
    f=[x for x in segs if x.startswith(s['id']+'_'+str(s['src_in'])+'_')]
    if not f: print('manque',s['id']); continue
    cap=cv2.VideoCapture(R+'seg/'+f[0]); n=0; L=[]
    while True:
        ok,fr=cap.read()
        if not ok: break
        if n%3==0:
            img=mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(cv2.resize(fr,(540,960)),cv2.COLOR_BGR2RGB))
            r=fl.detect(img)
            if r.face_landmarks:
                lm=r.face_landmarks[0]; M=np.array(r.facial_transformation_matrixes[0])
                yaw=float(np.degrees(np.arctan2(-M[2,0],np.hypot(M[2,1],M[2,2])))); pitch=float(np.degrees(np.arctan2(M[2,1],M[2,2])))
                ix=(ratio(lm,33,133,468)+ratio(lm,362,263,473))/2
                iy=(ratio(lm,159,145,468)+ratio(lm,386,374,473))/2
                L.append([round(s['src_in']+n/30,3),round(yaw,1),round(pitch,1),round(ix,3),round(iy,3)])
            else: L.append([round(s['src_in']+n/30,3),None,None,None,None])
        n+=1
    out[s['id']]=L
json.dump(out,open(R+'gaze.json','w'))
print('ok',sum(len(v) for v in out.values()))

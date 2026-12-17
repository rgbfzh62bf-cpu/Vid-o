import cv2, mediapipe as mp, sys, numpy as np
from mediapipe.tasks.python import vision, BaseOptions
lm=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path='fl.task'),output_face_blendshapes=True,num_faces=1))
for i in range(1,9):
    cap=cv2.VideoCapture(f'v8/v{i}.mp4'); fps=cap.get(5); n=0; res=[]
    while True:
        ok,f=cap.read()
        if not ok: break
        if n%3==0:
            r=lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(f,cv2.COLOR_BGR2RGB)))
            if r.face_landmarks:
                b={c.category_name:c.score for c in r.face_blendshapes[0]}
                xs=[p.x for p in r.face_landmarks[0]]; w=max(xs)-min(xs)
                if 0.3<w<0.56:
                    s=b['jawOpen']*3+max(b['eyeBlinkLeft'],b['eyeBlinkRight'])*2+b['mouthFunnel']+b['mouthPucker']-0.5*min(.4,(b['mouthSmileLeft']+b['mouthSmileRight'])/2)+abs(b['eyeLookOutLeft']-b['eyeLookInLeft'])*0.5
                    res.append((round(s,3),round(n/fps,2),round(b['jawOpen'],2),round(max(b['eyeBlinkLeft'],b['eyeBlinkRight']),2),round(w,2)))
        n+=1
    res.sort(); print(i,[r for r in res if (i==4 and r[1]>9.5) or (i==6 and 3<r[1]<9.9)][:8])

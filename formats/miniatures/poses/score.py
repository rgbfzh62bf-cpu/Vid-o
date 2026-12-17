import cv2,numpy as np,mediapipe as mp,glob,os,json
from mediapipe.tasks.python import vision, BaseOptions
lm=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path='../fl.task'),output_face_blendshapes=True,num_faces=1))
res={}
for d in sorted(glob.glob('fr/*')):
    R=[]
    for p in sorted(glob.glob(d+'/*.jpg')):
        f=cv2.imread(p); s=cv2.resize(f,(1080,1920)); H,W=s.shape[:2]
        r=lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(s,cv2.COLOR_BGR2RGB)))
        if not r.face_landmarks: continue
        P=np.array([(q.x*W,q.y*H) for q in r.face_landmarks[0]]); b={c.category_name:c.score for c in r.face_blendshapes[0]}
        fw=P[:,0].max()-P[:,0].min()
        yaw=abs((P[1,0]-P[234,0])/(P[454,0]-P[234,0])-0.5)
        gap=(P[14,1]-P[13,1])/fw
        look=max(b['eyeLookOutLeft'],b['eyeLookInLeft'],b['eyeLookUpLeft'],b['eyeLookDownLeft'],b['eyeLookOutRight'],b['eyeLookInRight'],b['eyeLookUpRight'],b['eyeLookDownRight'])
        x0,x1,y0,y1=[max(0,int(v*2)) for v in (P[:,0].min(),P[:,0].max(),P[:,1].min(),P[:,1].max())]
        if x1-x0<20 or y1-y0<20: continue
        sharp=cv2.Laplacian(cv2.cvtColor(f[y0:y1,x0:x1],cv2.COLOR_BGR2GRAY),cv2.CV_64F).var()
        sc=b['eyeBlinkLeft']+b['eyeBlinkRight']+b['jawOpen']+gap*8+look*0.8+yaw*2+b['browInnerUp']*0.5-min(sharp,400)/800
        R.append((sc,p,[x0,x1,y0,y1]))
    R.sort(); res[os.path.basename(d)]=R
    t=[]
    for sc,p,(x0,x1,y0,y1) in R[:6]:
        f=cv2.imread(p); fw=x1-x0; c=f[max(0,y0-fw//3):y1+fw//5,max(0,x0-fw//4):x1+fw//4]
        c=cv2.resize(c,(240,300)); cv2.putText(c,os.path.basename(p)[:3]+' %.2f'%sc,(4,22),0,0.6,(0,255,0),2); t.append(c)
    while len(t)<6: t.append(np.zeros((300,240,3),np.uint8))
    cv2.imwrite(f'best_{os.path.basename(d)}.jpg',np.hstack(t))
json.dump({k:[(s,p) for s,p,_ in v[:6]] for k,v in res.items()},open('best.json','w'),indent=0)

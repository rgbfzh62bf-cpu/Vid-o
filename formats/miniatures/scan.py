import cv2,numpy as np,mediapipe as mp,sys
from mediapipe.tasks.python import vision, BaseOptions
lm=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path='../fl.task'),output_face_blendshapes=True,num_faces=1))
v=sys.argv[1]; cap=cv2.VideoCapture(f'v{v}.mp4'); n=0; R=[]
while True:
    ok,f=cap.read()
    if not ok: break
    H,W=f.shape[:2]
    r=lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(f,cv2.COLOR_BGR2RGB)))
    if r.face_landmarks:
        P=np.array([(q.x*W,q.y*H) for q in r.face_landmarks[0]])
        b={c.category_name:c.score for c in r.face_blendshapes[0]}
        fw=P[:,0].max()-P[:,0].min()
        # hair margin: face width*0.35 each side
        if P[:,0].min()-0.12*fw>0 and P[:,0].max()+0.12*fw<W:
            gap=(P[14,1]-P[13,1])/fw
            bad=b['eyeBlinkLeft']+b['eyeBlinkRight']+b['browInnerUp']+b['jawOpen']+abs(b['eyeLookOutLeft']-b['eyeLookInLeft'])
            R.append((gap+bad*0.05,n,f[int(P[10,1]):int(P[152,1]),int(P[234,0]):int(P[454,0])].copy()))
    n+=1
R.sort(key=lambda x:x[0]); sel=[]
for s in R:
    if all(abs(s[1]-q[1])>4 for q in sel): sel.append(s)
    if len(sel)==8: break
t=[]
for s in sel:
    c=cv2.resize(s[2],(240,300)); cv2.putText(c,str(s[1]),(5,25),0,0.8,(0,255,0),2); t.append(c)
while len(t)<8: t.append(np.zeros((300,240,3),np.uint8))
cv2.imwrite(f'scan{v}.jpg',np.vstack([np.hstack(t[:4]),np.hstack(t[4:])]))
print(v,len(R),[s[1] for s in sel])

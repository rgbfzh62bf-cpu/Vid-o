# position visage -> coords 1080x1920 ; ref = capture 888x1920 (reel 0..1735)
import sys,numpy as np,mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
from PIL import Image
fl=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path='raw/models/face_landmarker.task'),num_faces=1))
def pos(fn,ref):
    im=Image.open(fn).convert('RGB')
    if ref:
        S=1735/1920; im2=Image.new('RGB',(976,1735)); im2.paste(im.crop((0,0,888,1735)),(44,0)); im=im2.resize((1080,1920))
    W,H=im.size;r=fl.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.asarray(im)))
    L=r.face_landmarks[0];P=lambda i:np.array([L[i].x*W,L[i].y*H])
    eye=(P(33)+P(263))/2; fw=np.linalg.norm(P(234)-P(454)); chin=P(152); top=P(10)
    return eye,fw,top[1],chin[1],W,H
for fn in sys.argv[1:]:
    e,fw,t,c,W,H=pos(fn,'ref' in fn); print(fn,W,H,'eye',e.round(),'facew',round(fw),'top',round(t),'chin',round(c))

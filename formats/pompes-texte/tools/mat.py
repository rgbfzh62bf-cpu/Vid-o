import cv2,numpy as np,onnxruntime as ort
from prep import D
ort.set_default_logger_severity(3)
S=ort.InferenceSession(D+'../models/lite.onnx')
def mat(im):
    im=np.clip(im,0,255).astype(np.uint8);x=cv2.resize(im,(1024,1024),interpolation=cv2.INTER_AREA)[:,:,::-1]/255.
    x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float32)
    y=S.run(None,{S.get_inputs()[0].name:x})[-1].squeeze()
    if y.min()<-.01 or y.max()>1.01:y=1/(1+np.exp(-y))
    return cv2.resize(y,(1080,576))

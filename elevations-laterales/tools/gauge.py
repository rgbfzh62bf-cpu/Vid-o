# relève jauges réf : position curseur (y) + % (OCR) par frame. usage: gauge.py ref.mp4 out.json
import sys,json,subprocess,numpy as np
from rapidocr_onnxruntime import RapidOCR
ocr=RapidOCR(); W,H=888,1920; fps=30
raw=subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-vf",f"fps={fps}","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
fr=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3)
G={"top":(230,780),"bot":(810,1360)}
res=[]
for i,f in enumerate(fr):
    row={"t":round(i/fps,3)}
    for k,(y0,y1) in G.items():
        reg=f[y0:y1,60:125].astype(int)
        lum=reg.mean(axis=(1,2)); red=(reg[:,:,0]-reg[:,:,1]).mean(axis=1)
        # curseur = bande la plus claire
        y=int(np.argmax(lum)); bright=float(lum[y])
        yr=int(np.argmax(red)); 
        cy=y0+y
        lab=f[max(cy-40,0):cy+40,110:260]
        txt=""
        r,_=ocr(lab)
        if r: txt=" ".join(x[1] for x in r)
        row[k]={"y":cy,"lum":round(bright,1),"red_y":y0+yr,"red":round(float(red[yr]),1),"txt":txt}
    res.append(row)
json.dump(res,open(sys.argv[2],"w"))
print(len(res))

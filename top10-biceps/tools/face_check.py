# mesure le bord gauche du visage par prise dans assets/facecam.mp4 -> face_left.json
import cv2,subprocess,numpy as np,json
B='/home/user/Vid-o/top10-biceps/'
cas=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml')
C=json.load(open(B+'cuts.json')); D={}
ends=[c['start'] for c in C[1:]]+[1e9]
for c,e in zip(C,ends):
    for t in np.linspace(c['start']+0.05,min(e,c['start']+3)-0.05,4):
        p=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',B+'assets/facecam.mp4','-frames:v','1','-vf','scale=540:960','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
        if len(p)<518400: continue
        g=np.frombuffer(p,np.uint8).reshape(960,540); f=[r for r in cas.detectMultiScale(g,1.1,6,minSize=(150,150)) if r[2]/540>0.3]
        if f: x,y,w,h=max(f,key=lambda r:r[2]); D.setdefault(c['take'],[]).append(x/540)
R={k:round(float(np.median(v)),3) for k,v in D.items()}
json.dump(R,open(B+'face_left.json','w')); print(sorted(R.items(),key=lambda kv:kv[1])[:8])

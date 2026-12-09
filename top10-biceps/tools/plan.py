# Prises gardées -> plan.json (bornes énergie, pauses internes > 0.22 s coupées, recadrage visage par prise)
import json, subprocess, numpy as np, cv2
B='/home/user/Vid-o/top10-biceps/'; R=B+'raw/'; SRC='IMG_1621.MOV'
T=[('h1',8.5,13.1),('a1',18.0,20.8),('a2',34.1,39.9),('b1',48.6,51.4),('b2',84.0,90.7),('c1',97.3,100.3),('c2',126.0,131.8),
   ('d1',140.0,142.7),('d2',150.3,152.3),('d3',155.3,156.75),('d4',163.0,165.1),('e1',173.6,177.2),('e2',186.1,188.8),('e3',193.5,197.4),
   ('f1',204.3,207.8),('f2',214.1,218.5),('g1',224.8,227.8),('g2',233.3,237.7),('g3',243.3,246.0),('t1',254.4,256.4),('t2',265.0,271.6),
   ('i1',276.4,278.8),('i2',300.6,305.2),('i3',312.0,314.4),('j1',319.4,322.4),('j2',336.4,338.3),('j3',339.1,346.1),('j4',349.4,351.9),
   ('k1',367.2,372.6),('k2',394.7,399.5),('k3',400.1,403.3),('k4',410.0,414.7),('k5',416.3,418.7),('k6',424.0,428.9),
   ('z1',440.1,444.4),('z2',449.6,451.5),('z3',464.0,466.0),('z4',471.9,473.1),('z5',475.7,477.8)]
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',R+'rush.wav','-f','f32le','-'],capture_output=True).stdout,np.float32)
hop=160; e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same')[::hop]); db=20*np.log10(e+1e-9); th=-50
P0,P1,GAP,KEEP=0.04,0.08,0.22,0.10
cas=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml')
def facex(t):
    xs=[]
    for dt in (0.15,0.35,0.5,0.65,0.85):
        p=subprocess.run(['ffmpeg','-v','error','-ss',str(t[0]+(t[1]-t[0])*dt),'-i',R+SRC,'-frames:v','1','-vf','scale=540:960','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
        g=np.frombuffer(p,np.uint8).reshape(960,540); f=cas.detectMultiScale(g,1.1,6,minSize=(60,60))
        f=[r for r in f if 0.3<(r[1]+r[3]/2)/960<0.55 and r[2]>70]
        if len(f): x,y,w,h=max(f,key=lambda r:r[2]); xs.append(((x+w/2)/540,(y+h/2)/960))
    return np.median(np.array(xs),0) if xs else (None,None)
out=[];Tt=0
for n,(sid,s0,s1) in enumerate(T):
    i0,i1=int(s0*100),int(s1*100); v=db[i0:i1]>=th; idx=np.where(v)[0]
    s0,s1=s0+idx[0]/100,s0+(idx[-1]+1)/100; i0,i1=int(s0*100),int(s1*100); sil=db[i0:i1]<th
    parts=[];st=s0;j=0;m=len(sil)
    while j<m:
        if sil[j]:
            k=j
            while k<m and sil[k]: k+=1
            if (k-j)/100>=GAP: parts.append((st,s0+j/100+KEEP/2)); st=s0+k/100-KEEP/2
            j=k
        else: j+=1
    parts.append((st,s1))
    fx,fy=facex((s0,s1)); Z=1.3 if n%2==0 else 1.5
    for q,(p0,p1) in enumerate(parts):
        x0=p0-(P0 if q==0 else 0); x1=p1+(P1 if q==len(parts)-1 else 0)
        out.append({'id':f'{sid}_{q}','take':sid,'src_in':round(x0,3),'src_out':round(x1,3),'start':round(Tt,3),'zoom':Z,'fx':None if fx is None else round(float(fx),3),'fy':None if fy is None else round(float(fy),3)})
        Tt+=x1-x0; out[-1]['end']=round(Tt,3)
gx=float(np.median([o['fx'] for o in out if o['fx'] is not None])); gy=float(np.median([o['fy'] for o in out if o['fy'] is not None]))
for o in out:
    if o['fx'] is None: o['fx'],o['fy']=round(gx,3),round(gy,3)
json.dump(out,open(B+'plan.json','w'),indent=1)
print('plans',len(out),'total',round(Tt,2)); print({o['take']:(o['fx'],o['fy']) for o in out})

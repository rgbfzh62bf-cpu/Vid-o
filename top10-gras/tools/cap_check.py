# sous-titres vs début réel de la voix (audio final) au début de chaque phrase
import numpy as np,subprocess,re,json
B='/home/user/Vid-o/top10-gras/'
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',B+'assets/facecam.mp4','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
e=20*np.log10(np.sqrt(np.convolve(a**2,np.ones(160)/160,'same')[::160])+1e-9); th=np.percentile(e,10)
P=json.load(open(B+'plan.json')); gst=[]
for k,p in enumerate(P):
    if k==0 or re.match(r'p\d+[a-z]?',P[k-1]['id']).group(0)!=re.match(r'p\d+[a-z]?',p['id']).group(0): gst.append(p['f0'])
caps=[(float(s),t) for s,t in re.findall(r'class="clip abs cap" data-start="([\d.]+)"[^>]*>([^<]*)',open(B+'compositions/overlay.html').read())]
d=[]
for g in gst:
    s,t=min(caps,key=lambda c:abs(c[0]-g))
    j=next((k for k in range(int(g*100),int(g*100)+80) if e[k]>=th+25),None)
    while e[j-1]>=th+14: j-=1
    d.append((round(j/100-s,2),round(s,2),t))
v=np.array([x[0] for x in d]); print('phrases',len(d),'voix-sous-titre médian',np.median(v),'min',v.min(),'max',v.max())
print([x for x in d if abs(x[0])>0.1])

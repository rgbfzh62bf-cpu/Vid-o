# plan.json -> assets/facecam.mp4 (1080x1920 30 i/s, cadre fixe par plan, SPEED 1.05, -14 LUFS). Gestes : n°3 (doigt sous l'échelle), n°1 (doigt sur la case 1)
import json,subprocess,wave,numpy as np,os
from concurrent.futures import ThreadPoolExecutor as T
B='/home/user/Vid-o/complements/';SP=1.05;P=json.load(open(B+'plan.json'));os.makedirs(B+'raw/seg',exist_ok=True)
KEEP={k for k in os.environ.get('ONLY','').split(',') if k}
SPC={'n1':(.85,600,950)}
fc=0;alt=0;prev=None
for p in P:
    p['n']=max(3,round((p['src_out']-p['src_in'])/SP*30));p['start']=round(fc/30,4);fc+=p['n'];p['end']=round(fc/30,4)
    fx,fy,_=p['face'];b=p['base']
    if b!=prev: base=[q['face'] for q in P if q['base']==b];mx,my=np.median([q[0] for q in base]),np.median([q[1] for q in base])
    prev=b;alt^=1
    s,tx,ty=SPC.get(b,(.735 if alt else .775,629,979))
    if b in SPC: fx,fy=mx,my
    w,h=1080/s,1920/s;x=min(max(fx-tx/s,0),2160-w);y=min(max(fy-ty/s,0),3840-h);p['crop']=[round(v/2)*2 for v in(w,h,x,y)]
json.dump(P,open(B+'plan_tight.json','w'),indent=0);print(len(P),'plans',fc/30,'s')
def f(p):
    o=f"{B}raw/seg/{p['id']}.mp4";w,h,x,y=p['crop']
    if KEEP and p['base'] not in KEEP and os.path.exists(o):return
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(p['src_in']),'-t',str(p['n']/30*SP+.3),'-i',B+'raw/IMG_1963.MOV','-an','-vf',f"crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos,unsharp=5:5:0.4:5:5:0,setpts=(PTS-STARTPTS)/{SP},fps=30,format=yuv420p",'-frames:v',str(p['n']),'-c:v','libx264','-crf','14','-preset','fast',o],check=True)
with T(2) as e:list(e.map(f,P))
w=wave.open(B+'raw/rush.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32);A=[]
for p in P:
    m=round(p['n']/30*SP*48000);i=int(p['src_in']*48000);x=a[i:i+m].copy();r=np.linspace(0,1,288);x[:288]*=r;x[-288:]*=r[::-1];A.append(x)
x=np.concatenate(A).astype(np.int16);w=wave.open(B+'raw/v.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes(x.tobytes());w.close()
open(B+'raw/l.txt','w').write('\n'.join(f"file 'seg/{p['id']}.mp4'" for p in P))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',B+'raw/l.txt','-i',B+'raw/v.wav','-map','0:v','-map','1:a','-c:v','copy','-af',f'atempo={SP},highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11,apad','-t',str(fc/30),'-ar','48000','-c:a','aac','-b:a','256k',B+'assets/facecam.mp4'],check=True)

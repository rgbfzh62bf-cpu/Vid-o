# synchro image/son : pour des instants du montage, retrouve l'image du rush correspondante (MSE) et compare au temps attendu
import json,subprocess,numpy as np,sys,re
B='/home/user/Vid-o/top10-gras/'; R=B+'raw/'
P=json.load(open(B+sys.argv[2] if len(sys.argv)>2 else B+'plan.json'))
exec(open(B+'tools/render_cam2.py').read().split('sent=[]')[0].split("P=json.load")[0])  # imports
O=91.106667
def geo(z,t):
    FX,FY=(941,1260) if t<O else (1070,1300)
    W=int(1500/z)//2*2; H=int(W*16/9)//2*2; x=max(0,int(FX-0.62*W)); y=max(0,int(FY-0.39*H))
    return f"crop={W}:{H}:{x}:{y},scale=108:192"
def grab(f,t,vf,n=1,fps=None):
    args=['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',f,'-frames:v',str(n),'-vf',vf+(f',fps={fps}' if fps else ''),'-f','rawvideo','-pix_fmt','gray','-']
    b=subprocess.run(args,capture_output=True).stdout; return np.frombuffer(b,np.uint8).reshape(-1,192,108).astype(float)
sent=[];Z={}
for p in P:
    k=re.match(r'p\d+',p['id']).group(0)
    if k not in sent: sent.append(k)
    Z[p['id']]=1.15 if sent.index(k)%2 else 1.0
for p in P[::int(sys.argv[1])]:
    tm=(p['f0']+p['f1'])/2 if 'f0' in p else ((p['start']+p['end'])/2)/1.15
    fr=grab(B+'assets/facecam.mp4',tm,'scale=108:192')[0]
    ts=p['src_in']+(tm-(p['f0'] if 'f0' in p else p['start']/1.15))*(p.get('sp',1.15))
    c=grab(R+'rush.MOV',ts-0.6,geo(Z[p['id']],ts),n=72,fps=60)
    e=[((x-fr)**2).mean() for x in c]; best=ts-0.6+np.argmin(e)/60
    print(p['id'],'attendu',round(ts,2),'trouvé',round(best,2),'écart',round(best-ts,2),flush=True)

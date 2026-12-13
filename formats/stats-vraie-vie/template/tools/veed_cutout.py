# détourage pro face cam accroche : rush -> work/veed/src.mp4 -> VEED (RunComfy, vp9 alpha, bords affinés) -> work/veed/alpha.webm
# puis lancer inset_cutout.py. Coût ~0,02 $/s.
import json,subprocess,base64,urllib.request,time,os,sys
B=sys.argv[1] if len(sys.argv)>1 else os.getcwd()+'/'
SRC=B+'raw/'+os.environ.get('RUSH','IMG.MOV'); V=B+'work/veed/'; os.makedirs(V,exist_ok=True)
P=json.load(open(B+'plan.json')); b0=P[0]; n=round((b0[2]-b0[1])*30)
CROP=os.environ.get('CROP','crop=2160:2250:0:1000')   # tête entière + épaules, cheveux non coupés
subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{b0[1]:.3f}','-i',SRC,'-vf',CROP+',scale=1440:1500:flags=lanczos,fps=30,format=yuv420p','-frames:v',str(n),'-an','-c:v','libx264','-crf','16','-preset','slow',V+'src.mp4'],check=True)
U="https://model-api.runcomfy.net/v1"
def req(u,d=None):
    r=urllib.request.Request(u,json.dumps(d).encode() if d else None,{"Content-Type":"application/json"})
    return json.loads(urllib.request.urlopen(r,timeout=300).read())
j=req(U+"/models/veed/video-background-removal/video-to-video",{"video_url":"data:video/mp4;base64,"+base64.b64encode(open(V+'src.mp4','rb').read()).decode(),"output_codec":"vp9","refine_foreground_edges":True,"subject_is_person":True})
for _ in range(120):
    time.sleep(5); st=req(j["status_url"])["status"]
    if st in("completed","failed","cancelled"): break
r=req(j["result_url"]); urllib.request.urlretrieve(r['output']['video'],V+'alpha.webm'); print('ok',st)

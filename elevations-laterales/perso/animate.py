# transfert de mouvement (RunComfy wan-2.2 animate). usage: animate.py image_url video_url out.mp4
import json,sys,time,urllib.request
B="https://model-api.runcomfy.net/v1"
def req(u,d=None):
    r=urllib.request.Request(u,json.dumps(d).encode() if d is not None else None,{"Content-Type":"application/json"})
    try: return json.loads(urllib.request.urlopen(r,timeout=180).read())
    except urllib.error.HTTPError as e: raise SystemExit(e.read().decode()[:600])
j=req(B+"/models/community/wan-2-2/animate/video-to-video",dict({"57_image":sys.argv[1],"63_video":sys.argv[2]},**({"150_valuex151_value":sys.argv[4]} if len(sys.argv)>4 else {})))
print(j.get("request_id"),flush=True)
for _ in range(360):
    time.sleep(5); s=req(j["status_url"])["status"]
    if s in("completed","failed","cancelled"): break
r=req(j["result_url"]); print(json.dumps(r)[:600])
o=r.get("output") or {}
u=None
def find(x):
    global u
    if isinstance(x,str) and x.startswith("http") and (".mp4" in x or ".webm" in x): u=u or x
    elif isinstance(x,dict): [find(v) for v in x.values()]
    elif isinstance(x,list): [find(v) for v in x]
find(r)
if not u: raise SystemExit("FAIL")
urllib.request.urlretrieve(u,sys.argv[3]); print("ok",sys.argv[3])

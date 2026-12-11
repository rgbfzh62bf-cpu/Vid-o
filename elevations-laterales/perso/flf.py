# première + dernière image -> vidéo (RunComfy seedance 2.0 mini). usage: flf.py first.png last.png "prompt" out.mp4 [durée]
import json,sys,time,urllib.request,io
from PIL import Image
B="https://model-api.runcomfy.net/v1"
def req(u,d=None):
    r=urllib.request.Request(u,json.dumps(d).encode() if d else None,{"Content-Type":"application/json"})
    try: return json.loads(urllib.request.urlopen(r,timeout=180).read())
    except urllib.error.HTTPError as e: raise SystemExit(e.read().decode()[:600])
def up(p):
    b=io.BytesIO(); Image.open(p).convert('RGB').save(b,'JPEG',quality=95); data=b.getvalue()
    u=req(B+"/uploads",{"file_name":p.split('/')[-1].rsplit('.',1)[0]+'.jpg',"size_bytes":len(data),"content_type":"image/jpeg"})
    urllib.request.urlopen(urllib.request.Request(u["upload_url"],data,{"Content-Type":"image/jpeg","Content-Length":str(len(data))},method="PUT"),timeout=120).read(); return u["file_url"]
import os
URLIN=os.environ.get("URLIN")
d={"image":URLIN or up(sys.argv[1]),"last_image":URLIN or up(sys.argv[2]),"prompt":sys.argv[3],"duration":int(sys.argv[5]) if len(sys.argv)>5 else 4,"resolution":"720p","aspect_ratio":(sys.argv[6] if len(sys.argv)>6 else "9:16"),"generate_audio":False}
j=req(B+"/models/bytedance/seedance-2.0-mini/image-to-video",d)
for _ in range(240):
    time.sleep(5); s=req(j["status_url"])["status"]
    if s in("completed","failed","cancelled"): break
r=req(j["result_url"]); o=r.get("output",{})
u=o.get("video") or (o.get("videos") or [None])[0]
if isinstance(u,dict): u=u.get('url')
if not u: raise SystemExit("FAIL "+json.dumps(r)[:500])
urllib.request.urlretrieve(u,sys.argv[4]); print("ok",sys.argv[4])

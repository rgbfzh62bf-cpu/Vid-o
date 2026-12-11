# image -> vidéo (RunComfy seedance 1.0 pro fast). usage: i2v.py start.png "prompt" out.mp4 [durée] [résolution]
import base64,json,sys,time,urllib.request,io
from PIL import Image
B="https://model-api.runcomfy.net/v1"
im=Image.open(sys.argv[1]).convert('RGB'); b=io.BytesIO(); im.save(b,'JPEG',quality=95)
def req(u,d=None):
    r=urllib.request.Request(u,json.dumps(d).encode() if d else None,{"Content-Type":"application/json"})
    try: return json.loads(urllib.request.urlopen(r,timeout=180).read())
    except urllib.error.HTTPError as e: raise SystemExit(e.read().decode()[:500])
def upload(data,name):
    u=req(B+"/uploads",{"file_name":name,"size_bytes":len(data),"content_type":"image/jpeg"})
    r=urllib.request.Request(u["upload_url"],data,{"Content-Type":"image/jpeg","Content-Length":str(len(data))},method="PUT")
    urllib.request.urlopen(r,timeout=120).read(); return u["file_url"]
uri=upload(b.getvalue(),sys.argv[1].split('/')[-1].rsplit('.',1)[0]+'.jpg')
d={"text":sys.argv[2],"image_url":uri,"duration":int(sys.argv[4]) if len(sys.argv)>4 else 10,"resolution":sys.argv[5] if len(sys.argv)>5 else "1080p","ratio":(sys.argv[6] if len(sys.argv)>6 else "9:16")}
j=req(B+"/models/bytedance/seedance-1.0/pro-fast/image-to-video",d)
for _ in range(240):
    time.sleep(5); s=req(j["status_url"])["status"]
    if s in("completed","failed","cancelled"): break
r=req(j["result_url"]); o=r.get("output",{})
u=o.get("video") or (o.get("videos") or [None])[0]
if isinstance(u,dict): u=u.get('url')
if not u: raise SystemExit("FAIL "+json.dumps(r)[:400])
urllib.request.urlretrieve(u,sys.argv[3]); print("ok",sys.argv[3])

# édition d un dessin. usage: rc_edit.py "consigne" in.png[,in2.png] out.png
import base64,json,sys,time,urllib.request,io
from PIL import Image
B="https://model-api.runcomfy.net/v1"
def uri(p):
    im=Image.open(p).convert('RGB'); b=io.BytesIO(); im.save(b,'JPEG',quality=92); return "data:image/jpeg;base64,"+base64.b64encode(b.getvalue()).decode()
def req(u,d=None):
    r=urllib.request.Request(u,json.dumps(d).encode() if d else None,{"Content-Type":"application/json"})
    return json.loads(urllib.request.urlopen(r,timeout=120).read())
ims=sys.argv[2].split(",")
j=req(B+"/models/"+__import__("os").environ.get("M","google/nano-banana/edit"),{"prompt":sys.argv[1],"image_urls":[uri(x) for x in ims]})
for _ in range(80):
    time.sleep(5); s=req(j["status_url"])["status"]
    if s in("completed","failed","cancelled"): break
u=req(j["result_url"]).get("output",{}).get("image"); urllib.request.urlretrieve(u,sys.argv[3]); print("ok",sys.argv[3])

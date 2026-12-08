# édition d'UNE image (nano-banana edit). usage: rc1.py shots.json outdir   shots = {clé:[consigne, image]}
import base64,json,sys,time,urllib.request,io,concurrent.futures as cf
from PIL import Image
B="https://model-api.runcomfy.net/v1"
def uri(p):
    im=Image.open(p).convert('RGB'); b=io.BytesIO(); im.save(b,'JPEG',quality=92); return "data:image/jpeg;base64,"+base64.b64encode(b.getvalue()).decode()
shots=json.load(open(sys.argv[1])); out=sys.argv[2]
def req(u,d=None):
    r=urllib.request.Request(u,json.dumps(d).encode() if d else None,{"Content-Type":"application/json"})
    return json.loads(urllib.request.urlopen(r,timeout=120).read())
def run(k):
    txt,img=shots[k]
    j=req(B+"/models/google/nano-banana/edit",{"prompt":txt,"image_urls":[uri(img)]})
    for _ in range(80):
        time.sleep(5); s=req(j["status_url"])["status"]
        if s in("completed","failed","cancelled"): break
    u=req(j["result_url"]).get("output",{}).get("image")
    if not u: return k,"FAIL"
    urllib.request.urlretrieve(u,f"{out}/{k}.png"); return k,"ok"
with cf.ThreadPoolExecutor(4) as ex:
    for f in cf.as_completed([ex.submit(run,k) for k in shots]): print(*f.result(),flush=True)

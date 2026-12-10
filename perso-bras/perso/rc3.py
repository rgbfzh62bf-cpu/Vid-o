# perso exact (img1) dans la pose de img2. usage: rc2.py perso_ref.png shots2.json outdir   shots2 = {clé:[consigne, image_pose]}
import base64,json,sys,time,urllib.request,concurrent.futures as cf
from PIL import Image
import io
B="https://model-api.runcomfy.net/v1"
def uri(p):
    im=Image.open(p).convert('RGB'); b=io.BytesIO(); im.save(b,'JPEG',quality=92); return "data:image/jpeg;base64,"+base64.b64encode(b.getvalue()).decode()
ref=uri(sys.argv[1]); shots=json.load(open(sys.argv[2])); out=sys.argv[3]
S=("Redraw the man from the first image in exactly the same body pose, limb positions and camera angle as the person in the second image. "
   "Keep the man of the first image identical: same face, same dark tight curly hair on top with faded sides and short curly mullet at the nape, same thin mustache and short goatee, "
   "same lean muscular body, black shorts, barefoot, same grayscale semi-realistic airbrushed digital painting style. Ignore the colors, clothes, face and background of the second image. "
   "Pure white background, same framing and crop as the second image (same body parts visible, same scale), soft shadow only, no text, no logos, no UI. ")
def req(u,d=None):
    r=urllib.request.Request(u,json.dumps(d).encode() if d else None,{"Content-Type":"application/json"})
    try: return json.loads(urllib.request.urlopen(r,timeout=120).read())
    except urllib.error.HTTPError as e: raise RuntimeError(e.read().decode()[:300])
def run(k):
    txt,pose=shots[k]
    j=req(B+"/models/google/nano-banana/edit",{"prompt":S+txt,"image_urls":[ref,uri(pose)]})
    for _ in range(80):
        time.sleep(5); s=req(j["status_url"])["status"]
        if s in("completed","failed","cancelled"): break
    r=req(j["result_url"]); u=r.get("output",{}).get("image")
    if not u: return k,"FAIL "+json.dumps(r)[:200]
    urllib.request.urlretrieve(u,f"{out}/{k}.png"); return k,"ok"
with cf.ThreadPoolExecutor(7) as ex:
    fs={ex.submit(run,k):k for k in shots}
    for f in cf.as_completed(fs):
        try: print(*f.result(),flush=True)
        except Exception as e: print(fs[f],"ERR",e,flush=True)

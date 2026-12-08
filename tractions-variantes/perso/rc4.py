# 3 images : perso_ref, notre dessin (cadrage/barre/mains), pose réf. usage: rc4.py shots.json outdir  shots={clé:[consigne,dessin,pose]}
import base64,json,sys,time,urllib.request,io,concurrent.futures as cf
from PIL import Image
B="https://model-api.runcomfy.net/v1"
def uri(p):
    im=Image.open(p).convert('RGB'); b=io.BytesIO(); im.save(b,'JPEG',quality=92); return "data:image/jpeg;base64,"+base64.b64encode(b.getvalue()).decode()
S=("Image 1 is the character reference. Image 2 is our drawing: keep its exact framing, image size, camera, the black bar at exactly the same position, and BOTH HANDS at exactly the same places on the bar with the same grip. "
   "Image 3 shows the target body pose: redraw the man of image 2 moving into the pose of image 3 (arms bent, body raised). Ignore the headband, the faceless head, icons and text of image 3. "
   "Same man as image 1: same face, dark tight curly hair with faded sides and short curly mullet, thin mustache, short goatee, lean muscular body, black shorts, grayscale semi-realistic airbrushed painting style like image 2. White background, no text. ")
shots=json.load(open(sys.argv[1])); out=sys.argv[2]; R=uri('perso/perso_ref.png')
def req(u,d=None):
    r=urllib.request.Request(u,json.dumps(d).encode() if d else None,{"Content-Type":"application/json"})
    return json.loads(urllib.request.urlopen(r,timeout=120).read())
def run(k):
    txt,i2,i3=shots[k]
    for att in range(2):
        j=req(B+"/models/google/nano-banana/edit",{"prompt":S+txt,"image_urls":[R,uri(i2),uri(i3)]})
        for _ in range(80):
            time.sleep(5); s=req(j["status_url"])["status"]
            if s in("completed","failed","cancelled"): break
        u=req(j["result_url"]).get("output",{}).get("image")
        if u: urllib.request.urlretrieve(u,f"{out}/{k}.png"); return k,"ok"
    return k,"FAIL"
with cf.ThreadPoolExecutor(6) as ex:
    for f in cf.as_completed([ex.submit(run,k) for k in shots]): print(*f.result(),flush=True)

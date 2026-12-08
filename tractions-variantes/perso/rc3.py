# img1 = notre dessin (perso, style, décor), img2 = pose réf. usage: rc3.py shots.json outdir  shots={clé:[consigne,img1,img2]}
import base64,json,sys,time,urllib.request,io,concurrent.futures as cf
from PIL import Image
B="https://model-api.runcomfy.net/v1"
def uri(p):
    im=Image.open(p).convert('RGB'); b=io.BytesIO(); im.save(b,'JPEG',quality=92); return "data:image/jpeg;base64,"+base64.b64encode(b.getvalue()).decode()
S=("Redraw the first image so that the man takes exactly the same body pose, arm bend, head height relative to the bar, camera angle and framing as the faceless figure in the second image. "
   "Keep the man of the first image identical: same face, same dark tight curly hair with faded sides and short curly mullet, same thin mustache and short goatee, same lean muscular body, black shorts, "
   "same grayscale semi-realistic airbrushed digital painting style, same grey tones, same black bar. Ignore the headband, the faceless head, the UI icons, the text and the circles of the second image. "
   "Pure white background, no text, no headband, portrait image same size as the first image. ")
shots=json.load(open(sys.argv[1])); out=sys.argv[2]
def req(u,d=None):
    r=urllib.request.Request(u,json.dumps(d).encode() if d else None,{"Content-Type":"application/json"})
    return json.loads(urllib.request.urlopen(r,timeout=120).read())
def run(k):
    txt,i1,i2=shots[k]
    for att in range(2):
        j=req(B+"/models/google/nano-banana/edit",{"prompt":S+txt,"image_urls":[uri(i1),uri(i2)]})
        for _ in range(80):
            time.sleep(5); s=req(j["status_url"])["status"]
            if s in("completed","failed","cancelled"): break
        u=req(j["result_url"]).get("output",{}).get("image")
        if u: urllib.request.urlretrieve(u,f"{out}/{k}.png"); return k,"ok"
    return k,"FAIL"
with cf.ThreadPoolExecutor(6) as ex:
    for f in cf.as_completed([ex.submit(run,k) for k in shots]): print(*f.result(),flush=True)

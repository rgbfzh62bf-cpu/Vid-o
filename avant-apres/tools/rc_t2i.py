# Images texte->image (RunComfy nano-banana). usage: rc_t2i.py k "prompt" [k "prompt"...] -> assets/img/k.png
import json,sys,time,urllib.request,concurrent.futures as cf
B="https://model-api.runcomfy.net/v1"; D='/home/user/Vid-o/avant-apres/assets/img/'
def req(u,d=None):
    r=urllib.request.Request(u,json.dumps(d).encode() if d else None,{"Content-Type":"application/json"})
    try: return json.loads(urllib.request.urlopen(r,timeout=120).read())
    except urllib.error.HTTPError as e: raise RuntimeError(e.read().decode()[:300])
a=sys.argv[1:]; S=dict(zip(a[::2],a[1::2]))
def run(k):
    j=req(B+"/models/google/nano-banana/text-to-image",{"prompt":S[k]+", realistic candid photo, natural light, vertical 3:4, no text, no logo, no watermark","aspect_ratio":"3:4"})
    for _ in range(80):
        time.sleep(5); st=req(j["status_url"])["status"]
        if st in("completed","failed","cancelled"): break
    r=req(j["result_url"]); u=r.get("output",{}).get("image") or (r.get("output",{}).get("images") or [None])[0]
    if not u: return k,"FAIL "+json.dumps(r)[:300]
    urllib.request.urlretrieve(u,D+k+".png"); return k,"ok"
with cf.ThreadPoolExecutor(8) as ex:
    fs={ex.submit(run,k):k for k in S}
    for f in cf.as_completed(fs):
        try: print(*f.result(),flush=True)
        except Exception as e: print(fs[f],"ERR",e,flush=True)

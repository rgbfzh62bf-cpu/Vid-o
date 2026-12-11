# édition nano-banana multi-images (RunComfy). usage: rc_edit.py shots.json outdir
# shots.json: {"nom": {"images": ["a.png", ...], "prompt": "..."}}
import base64,json,sys,time,urllib.request,concurrent.futures as cf
B="https://model-api.runcomfy.net/v1"
def uri(p):
    t='png' if p.endswith('png') else 'jpeg'
    return f"data:image/{t};base64,"+base64.b64encode(open(p,'rb').read()).decode()
def req(u,d=None):
    r=urllib.request.Request(u,json.dumps(d).encode() if d else None,{"Content-Type":"application/json"})
    try: return json.loads(urllib.request.urlopen(r,timeout=120).read())
    except urllib.error.HTTPError as e: raise RuntimeError(e.read().decode()[:300])
shots=json.load(open(sys.argv[1])); out=sys.argv[2]
def run(k):
    s=shots[k]; j=req(B+"/models/google/nano-banana/edit",{"prompt":s["prompt"],"image_urls":[uri(p) for p in s["images"]]})
    for _ in range(80):
        time.sleep(5); st=req(j["status_url"])["status"]
        if st in("completed","failed","cancelled"): break
    r=req(j["result_url"]); u=r.get("output",{}).get("image")
    if not u: return k,"FAIL "+json.dumps(r)[:200]
    urllib.request.urlretrieve(u,f"{out}/{k}.png"); return k,"ok"
with cf.ThreadPoolExecutor(6) as ex:
    fs={ex.submit(run,k):k for k in shots}
    for f in cf.as_completed(fs):
        try: print(*f.result(),flush=True)
        except Exception as e: print(fs[f],"ERR",e,flush=True)

import base64,json,sys,time,urllib.request,concurrent.futures as cf
B="https://model-api.runcomfy.net/v1"
ref="data:image/jpeg;base64,"+base64.b64encode(open(sys.argv[1],'rb').read()).decode()
shots=json.load(open(sys.argv[2])); out=sys.argv[3]
S=" Same man as the reference image: same face, same dark tight curly hair on top with faded sides and short curly mullet at the nape, same thin mustache and short goatee, same lean muscular body and black shorts. Same grayscale semi-realistic airbrushed digital painting style. Pure white background, character isolated, no text, no floor."
def req(u,d=None):
    r=urllib.request.Request(u,json.dumps(d).encode() if d else None,{"Content-Type":"application/json"})
    try: return json.loads(urllib.request.urlopen(r,timeout=90).read())
    except urllib.error.HTTPError as e: raise RuntimeError(e.read().decode()[:300])
def run(k):
    j=req(B+"/models/google/nano-banana/edit",{"prompt":shots[k]+S,"image_urls":[ref]})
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

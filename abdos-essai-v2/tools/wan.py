# wan3.py space img out dur seed W H prompt
import sys,json,time,requests,uuid
sp,img,out,dur,seed,W,H,prompt=sys.argv[1:9]
B=f'https://{sp}.hf.space'; A=B+'/gradio_api'; s=requests.Session(); sh=uuid.uuid4().hex[:11]
cfg=s.get(B+'/config',timeout=40).json(); print('cookies',list(s.cookies.keys()))
fn=[d for d in cfg['dependencies'] if d.get('api_name')=='generate_video'][0]
p=s.post(A+'/upload',files={'files':open(img,'rb')},timeout=60).json()[0]
f={"path":p,"meta":{"_type":"gradio.FileData"}}
neg="色调艳丽, 过曝, 静态, 字幕, 最差质量, 低质量, 丑陋的, 残缺的, 多余的手指, 画得不好的手部, 画得不好的脸部, 畸形的, 三条腿, camera movement, zoom, cut, background change, extra limbs"
if sp.startswith('zero'): data=[f,prompt,6,neg,float(dur),1,1,int(seed),False]
else: data=[f,prompt,int(H),int(W),neg,float(dur),1,4,int(seed),False]
r=s.post(A+'/queue/join',json={"data":data,"fn_index":fn['id'],"session_hash":sh,"trigger_id":None,"event_data":None},timeout=60); print(r.status_code,r.text[:200])
t=time.time()
with s.get(A+'/queue/data?session_hash='+sh,stream=True,timeout=230) as q:
    for l in q.iter_lines():
        if not l.startswith(b'data:'): continue
        d=json.loads(l[5:]); m=d.get('msg')
        if m in('heartbeat','progress'): continue
        print(round(time.time()-t),json.dumps(d)[:500])
        if m=='process_completed' and d.get('success'):
            v=d['output']['data'][0]; v=v.get('video',v); open(out,'wb').write(s.get(v['url'],timeout=60).content); print('OK')
        if m in('process_completed','unexpected_error','close_stream'): break

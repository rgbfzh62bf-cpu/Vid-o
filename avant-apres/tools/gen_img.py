# Images GRATUITES : Space HF FLUX.1-schnell (Apache 2.0) -> assets/img/<k>.webp. Usage : gen_img.py k "prompt" [k "prompt"...]
import sys, json, subprocess, time
H='https://black-forest-labs-flux-1-schnell.hf.space'; D='/home/user/Vid-o/avant-apres/assets/img/'
a=sys.argv[1:]
for k,p in zip(a[::2],a[1::2]):
    for t in range(3):
        try:
            e=json.loads(subprocess.run(['curl','-s','-m','60','-X','POST',H+'/gradio_api/call/infer','-H','Content-Type: application/json','-d',json.dumps({'data':[p+', realistic photo, natural light, no text, no logo, no watermark',7,False,768,1088,4]})],capture_output=True,text=True).stdout)['event_id']
            o=subprocess.run(['curl','-s','-m','240',H+'/gradio_api/call/infer/'+e],capture_output=True,text=True).stdout
            u=json.loads(o.split('data: ')[-1])[0]['url']; subprocess.run(['curl','-s','-m','60','-o',D+k+'.webp',u],check=True); print('ok',k,flush=True); break
        except Exception as ex: print('retry',k,str(ex)[:80],o[-200:] if 'o' in dir() else '',flush=True); time.sleep(5)

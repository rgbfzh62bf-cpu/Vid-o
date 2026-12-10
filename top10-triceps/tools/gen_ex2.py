# Illustrations à partir des photos libres (free-exercise-db) -> style schéma anatomique. usage: gen_ex2.py "10,09" [modèle] [graine]
import json,subprocess,sys
U='https://raw.githubusercontent.com/yuhonas/free-exercise-db/main/exercises/'
M={'10':'Bench_Dips','09':'Tricep_Dumbbell_Kickback','08':'Push-Ups_-_Close_Triceps_Position','07':'Close-Grip_Barbell_Bench_Press','06':'Triceps_Pushdown_-_Rope_Attachment',
   '05':'Triceps_Pushdown','04':'Cable_One_Arm_Tricep_Extension','03':'EZ-Bar_Skullcrusher','02':'Triceps_Pushdown_-_V-Bar_Attachment','01':'Cable_Rope_Overhead_Triceps_Extension'}
P=("Redraw these two gym photos as ONE clean fitness exercise guide illustration. Two figures side by side on a pure white background: "
   "the left figure copies EXACTLY the body pose, grip and equipment of image 1, the right figure copies EXACTLY the pose, grip and equipment of image 2. "
   "Same athletic man in both, short dark hair, grey shorts, bare torso, smooth grey shaded digital illustration style like an anatomy exercise app, "
   "triceps muscles highlighted bright red. Equipment drawn in light grey. Remove the gym background entirely. No text, no labels, no watermark.")
model=sys.argv[2] if len(sys.argv)>2 else 'blackforestlabs/flux-2/pro/edit'; seed=int(sys.argv[3]) if len(sys.argv)>3 else 1
ids={}
for k in sys.argv[1].split(','):
    body=json.dumps({"prompt":P,"image_urls":[U+M[k]+'/0.jpg',U+M[k]+'/1.jpg'],"image_size":"landscape_16_9","output_format":"png","seed":seed})
    r=subprocess.run(["curl","-s","-m","60","-X","POST",f"https://model-api.runcomfy.net/v1/models/{model}","-H","Authorization: Bearer x","-H","Content-Type: application/json","-d",body],capture_output=True,text=True).stdout
    ids[k]=json.loads(r).get("request_id") or print(k,r)
json.dump(ids,open('raw/ex_gen/ids2.json','w')); print(ids)

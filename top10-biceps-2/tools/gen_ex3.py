# Une photo libre -> une illustration (même pose exacte). usage: gen_ex3.py "10_0,10_1,..." modèle graine suffixe
import json,subprocess,sys
U='https://raw.githubusercontent.com/yuhonas/free-exercise-db/main/exercises/'
M={'10':'Bench_Dips','09':'Tricep_Dumbbell_Kickback','08':'Push-Ups_-_Close_Triceps_Position','07':'Close-Grip_Barbell_Bench_Press','06':'Triceps_Pushdown_-_Rope_Attachment',
   '05':'Triceps_Pushdown','04':'Cable_One_Arm_Tricep_Extension','03':'EZ-Bar_Skullcrusher','02':'Triceps_Pushdown_-_V-Bar_Attachment','01':'Cable_Rope_Overhead_Triceps_Extension'}
P=("Convert this gym photo into a clean fitness exercise guide illustration. Keep EXACTLY the same body pose, arm angles, grip, camera angle and the same equipment as the photo. "
   "Smooth grey shaded digital anatomy-app illustration style, athletic man with short dark hair, bare torso, grey shorts. "
   "Color in bright red ONLY the triceps: the muscle on the BACK of the upper arm, between the shoulder and the elbow. The shoulders, chest, forearms stay grey. "
   "Keep only the man and the equipment he uses (bench, bar, dumbbell, cable, rope, handle), drawn in light grey. Remove everything else: the background, walls, racks, plates on the floor and other machines must be pure flat white. No text, no watermark.")
model=sys.argv[2]; seed=int(sys.argv[3]); suf=sys.argv[4]
ids={}
for kk in sys.argv[1].split(','):
    k,i=kk.split('_')
    body=json.dumps({"prompt":P,"image_urls":[U+M[k]+f'/{i}.jpg'],"output_format":"png","seed":seed})
    r=subprocess.run(["curl","-s","-m","60","-X","POST",f"https://model-api.runcomfy.net/v1/models/{model}","-H","Authorization: Bearer x","-H","Content-Type: application/json","-d",body],capture_output=True,text=True).stdout
    try: ids[kk+suf]=json.loads(r)["request_id"]
    except Exception: print(kk,r[:200])
json.dump(ids,open(f'raw/ex_gen/ids3{suf}.json','w')); print(len(ids))

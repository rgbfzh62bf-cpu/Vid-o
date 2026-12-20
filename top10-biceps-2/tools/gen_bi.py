# Photo libre (free-exercise-db) -> illustration même pose, biceps en rouge. usage: gen_bi.py "10_0,10_1,..." graine suffixe
import json,subprocess,sys
U='https://raw.githubusercontent.com/yuhonas/free-exercise-db/main/exercises/'
M={'10':'Reverse_Barbell_Curl','09':'Drag_Curl','08':'Spider_Curl','07':'Concentration_Curls','06':'EZ-Bar_Curl',
   '05':'Chin-Up','04':'Barbell_Curl','03':'Hammer_Curls','02':'Standing_One-Arm_Cable_Curl','01':'Preacher_Curl'}
X={'02':" The man stands facing AWAY from the cable machine: the cable comes from BEHIND him and his working arm stays slightly BEHIND his torso (Bayesian cable curl)."}
P=("Convert this gym photo into a clean fitness exercise guide illustration. Keep EXACTLY the same body pose, arm angles, grip, camera angle and the same equipment as the photo. "
   "Smooth grey shaded digital anatomy-app illustration style, athletic man with short dark hair, bare torso, grey shorts. "
   "Color in bright red ONLY the biceps: the muscle on the FRONT of the upper arm, between the shoulder and the elbow. The shoulders, chest, forearms stay grey. "
   "Keep only the man and the equipment he uses (bench, pad, bar, dumbbell, cable, handle, pull-up bar), drawn in light grey. Remove everything else: background, walls, racks and other machines must be pure flat white. No text, no watermark.")
seed=int(sys.argv[2]); suf=sys.argv[3]; ids={}
for kk in sys.argv[1].split(','):
    k,i=kk.split('_')
    body=json.dumps({"prompt":P+X.get(k,''),"image_urls":[U+M[k]+f'/{i}.jpg'],"output_format":"png","seed":seed})
    r=subprocess.run(["curl","-s","-m","60","-X","POST","https://model-api.runcomfy.net/v1/models/blackforestlabs/flux-2/pro/edit","-H","Authorization: Bearer x","-H","Content-Type: application/json","-d",body],capture_output=True,text=True).stdout
    try: ids[kk+suf]=json.loads(r)["request_id"]
    except Exception: print(kk,r[:200])
json.dump(ids,open(f'raw/ex_gen/ids{suf}.json','w')); print(len(ids))

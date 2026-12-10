# Génère les illustrations (RunComfy FLUX 2 Pro), 2 graines par exo -> raw/ex_gen/w_<rang>_<graine>.png
import json,subprocess,sys
S=("Professional gym exercise guide illustration, clean digital drawing with soft grey shading on a pure white background, no text, no labels. "
   "Exactly two figures side by side showing the same athletic man (short dark hair, grey shorts, bare torso, grey skin tone) in SIDE VIEW: left = start position, right = end position. "
   "Triceps highlighted in bright red. Anatomically correct, two arms and two hands per figure, equipment drawn accurately in light grey. Exercise: {e}")
E={
 "10":"BENCH DIPS. A flat bench is behind him. He faces away from the bench, both palms on the bench edge just behind his hips, fingers forward, legs straight out in front with heels on the floor. Left: elbows bent 90 degrees pointing straight back, hips lowered below bench level. Right: arms straight, hips raised to bench level.",
 "09":"DUMBBELL TRICEPS KICKBACK. He leans forward with his left knee and left hand on a flat bench, back flat and parallel to the floor; his right hand holds ONE dumbbell, upper arm pinned parallel to his torso. Left: elbow bent 90 degrees, dumbbell hanging under the elbow. Right: arm fully straight backward, dumbbell behind his hip.",
 "08":"DIAMOND PUSH-UPS on the floor. Both hands close together directly under the chest, thumbs and index fingers touching to form a diamond shape, body in a straight plank. Left: chest lowered close to the hands, elbows bent back along the body. Right: arms fully straight at the top.",
 "07":"CLOSE-GRIP BARBELL BENCH PRESS on a FLAT horizontal bench (not inclined). Lying on his back, hands on the barbell shoulder-width apart (narrow grip), elbows tucked close to the body. Left: bar lowered to the lower chest. Right: bar pressed up with arms straight above the chest. Barbell with weight plates.",
 "06":"ROPE TRICEPS PUSHDOWN at a cable machine with a high pulley. In BOTH figures he holds a ROPE attachment (two rope ends with knobs) with both hands, elbows pinned at his sides. Left: forearms horizontal, rope at chest height. Right: arms fully straight down, rope ends pulled apart beside the thighs.",
 "05":"STRAIGHT BAR TRICEPS PUSHDOWN at a cable machine with a high pulley. In BOTH figures he holds a short HORIZONTAL straight metal bar with both hands, overhand grip, bar parallel to the floor, elbows pinned at his sides. Left: forearms horizontal, bar at lower chest. Right: arms fully straight, bar touching the front of the thighs.",
 "04":"SINGLE-ARM CABLE TRICEPS PUSHDOWN at a cable machine with a high pulley. He uses ONE arm only, holding a single D-handle; the other hand rests on his hip. Elbow pinned at his side. Left: forearm horizontal, handle at chest height. Right: that arm fully straight down, handle beside the thigh.",
 "03":"LYING EZ-BAR SKULL CRUSHER on a FLAT bench. He lies on his back holding an EZ curl bar with both hands, upper arms pointing vertically up and staying still. Left: elbows bent about 90 degrees, the bar lowered to just above his forehead / slightly behind the top of his head, elbows pointing up to the ceiling. Right: arms fully straight, bar above his eyes.",
 "02":"V-BAR TRICEPS PUSHDOWN at a cable machine with a high pulley. In BOTH figures he holds a small V-shaped handle (two angled grips joined at the top, like an upside-down V) with both hands, elbows pinned at his sides. Left: forearms horizontal, handle at chest. Right: arms fully straight down, handle at the thighs.",
}
keys=sys.argv[1].split(',') if len(sys.argv)>1 else list(E); seeds=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else [3,17]
ids={}
for k in keys:
  for sd in seeds:
    body=json.dumps({"prompt":S.format(e=E[k]),"image_size":"landscape_16_9","output_format":"png","seed":sd})
    r=subprocess.run(["curl","-s","-m","60","-X","POST","https://model-api.runcomfy.net/v1/models/blackforestlabs/flux-2/pro/text-to-image","-H","Authorization: Bearer x","-H","Content-Type: application/json","-d",body],capture_output=True,text=True).stdout
    ids[f"{k}_{sd}"]=json.loads(r)["request_id"]
json.dump(ids,open("ids.json","w")); print(len(ids))

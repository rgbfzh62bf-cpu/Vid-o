# Illustrations style réf (RunComfy FLUX 2 Pro, ~0,10 $/img). usage: gen_ex.py "10,09,..." graine  -> raw/ex_gen/<k>_<graine>.png
import json, subprocess, sys, time, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/raw/ex_gen/'
S = ("Professional gym exercise guide illustration in the style of a 3D anatomy app: smooth light grey shaded 3D muscular male figure "
     "(grey skin, black shorts, barefoot or grey shoes) on a pure flat white background, absolutely no text, no letters, no captions, no labels, no floor, no shadow. "
     "Exactly two figures side by side of the same man: left = start position, right = end position. "
     "ONLY the quadriceps are bright red: the front of the thighs, between the hip and the knee. Shins, calves, glutes and the rest of the body stay grey. "
     "Equipment drawn in light grey and white. Anatomically correct, two arms and two legs per figure. Exercise: {e}")
E = {
 "10": "WALL SIT, seen from the side. Each figure has its OWN plain light grey vertical wall panel directly BEHIND HIS BACK (on the left side of each figure). Left figure: standing upright, back touching his wall. Right figure: back flat against his wall, sitting in the air with NO chair, thighs horizontal, knees bent exactly 90 degrees, shins vertical, arms crossed on the chest.",
 "09": "WALKING LUNGES with a dumbbell in each hand, seen from the side. Left: standing tall, feet together. Right: long step forward, front knee bent 90 degrees, back knee almost touching the floor, torso upright.",
 "08": "DUMBBELL STEP-UP onto a flat bench, a dumbbell in each hand, seen from the side. Left: one foot placed on top of the bench, the other on the floor. Right: standing fully on top of the bench on that leg, knee straight.",
 "07": "SISSY SQUAT, bodyweight, seen exactly from the side, one hand holding a thin vertical pole next to him for balance. Left figure: standing upright on tiptoes. Right figure (the key position): up on his TOES with heels high off the floor, knees bent and pushed FAR FORWARD in front of the toes, knees close to the floor, hips completely straight (NO bend at the hips) so that thighs, torso and head form ONE straight diagonal line leaning far BACKWARD, like a limbo dancer. The buttocks never go back. Free arm stretched forward.",
 "06": "GOBLET SQUAT, holding ONE dumbbell vertically against the chest with both hands, seen from the front at a slight angle. Left: standing upright. Right: deep squat, thighs below parallel, elbows inside the knees, torso upright.",
 "05": "BULGARIAN SPLIT SQUAT, seen from the side: the rear foot rests on top of a flat bench behind him, front foot on the floor, a dumbbell in each hand. Left: standing tall on the front leg. Right: front knee bent 90 degrees, back knee lowered toward the floor.",
 "04": "45-DEGREE LEG PRESS MACHINE, seen from the side: he sits reclined in the seat, feet on the big angled footplate. Left: knees deeply bent near the chest. Right: legs pushed almost straight, footplate pushed up the rails.",
 "03": "BARBELL BACK SQUAT, barbell with weight plates on the upper back, seen from the side. Left: standing upright. Right: deep squat, hips below the knees, back straight.",
 "02": "HACK SQUAT MACHINE (plate-loaded, 45-degree angled rails), seen from the side. He stands with his back leaning against a padded back sled that slides on diagonal rails, shoulder pads resting on top of his shoulders, hands on the handles, feet on a large angled footplate at the bottom. Left figure: standing almost straight at the top of the rails. Right figure: deep squat down the rails, knees bent well past 90 degrees. The two figures must be in clearly different positions.",
 "01": "SEATED LEG EXTENSION MACHINE with the backrest clearly reclined backward about 30 degrees, seen exactly from the side, hands on the side handles. Left: knees bent 90 degrees, shins under the padded roller. Right: legs fully straight, roller lifted.",
}
keys = sys.argv[1].split(','); seed = int(sys.argv[2]) if len(sys.argv) > 2 else 3
ids = {}
for k in keys:
    body = json.dumps({"prompt": S.format(e=E[k]), "image_size": "landscape_4_3", "output_format": "png", "seed": seed})
    r = subprocess.run(["curl", "-s", "-m", "60", "-X", "POST", "https://model-api.runcomfy.net/v1/models/blackforestlabs/flux-2/pro/text-to-image",
                        "-H", "Authorization: Bearer x", "-H", "Content-Type: application/json", "-d", body], capture_output=True, text=True).stdout
    ids[k] = json.loads(r)["request_id"]
todo = dict(ids)
for _ in range(60):
    for k, i in list(todo.items()):
        r = json.loads(subprocess.run(["curl", "-s", "-m", "30", f"https://model-api.runcomfy.net/v1/requests/{i}/result", "-H", "Authorization: Bearer x"], capture_output=True, text=True).stdout or "{}")
        if r.get("status") == "completed":
            subprocess.run(["curl", "-s", "-o", f"{D}{k}_{seed}.png", r["output"]["image"]]); del todo[k]
        elif r.get("status") in ("failed", "cancelled"): print(k, r); del todo[k]
    if not todo: break
    time.sleep(5)
print("ok", [k for k in keys if k not in todo], "manque", list(todo))

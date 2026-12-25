# Pose exacte = dessins Everkinetic (CC BY-SA 4.0) -> style réf via RunComfy FLUX 2 Pro edit. usage: gen_edit.py "04,02" graine
import json, subprocess, sys, time, os, base64, io
from PIL import Image
EK = '/home/user/everkinetic/data/src/images-web/'
FX = '/tmp/claude-0/s/879851017815/scratchpad/hk/'  # photos free-exercise-db (domaine public), ex. Hack_Squat/0.jpg, 1.jpg
def pair(n):  # 2 images côte à côte (fond blanc) -> data URI ; n = nom Everkinetic, ou "fx:<dossier>" pour les photos free-exercise-db
    a, b = ([Image.open(FX + f'{i}.jpg').convert('RGB') for i in (0, 1)] if n.startswith('fx:')
            else [Image.open(EK + n + f'-{i}.png').convert('RGB') for i in (1, 2)])
    h = max(a.height, b.height); im = Image.new('RGB', (a.width + b.width, h), 'white'); im.paste(a, (0, 0)); im.paste(b, (a.width, 0))
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=90); return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/raw/ex_gen/'
U = 'https://raw.githubusercontent.com/everkinetic/data/master/src/images-web/'
M = {"09": "walking-lunges", "08": "step-ups-with-dumbbells", "07": "weighted-sissy-squat-with-weight-plate", "06": "squats-using-dumbbells",
     "05": "one-leg-squat-with-barbell", "04": "leg-press", "03": "barbell-squat", "02": "fx:Hack_Squat", "01": "leg-extensions"}
P = ("Redraw this picture as a clean illustration. It shows the SAME man TWICE side by side (left figure = start position, right figure = end position). Keep BOTH figures, side by side. "
     "Keep EXACTLY the same body poses, camera angle and the same equipment (machine shape) as the picture. Remove the gym background completely. "
     "Style: smooth light grey shaded 3D anatomy-app render of a muscular man (grey skin, black shorts, grey shoes), equipment in light grey and white, "
     "pure flat white background, no text, no labels, no floor, no shadow. "
     "ONLY the quadriceps are bright red: the front of the thighs between the hip and the knee. Shins, calves, glutes and everything else stay grey.")
keys = sys.argv[1].split(','); seed = int(sys.argv[2]) if len(sys.argv) > 2 else 3
ids = {}
for k in keys:
    body = json.dumps({"prompt": P, "image_urls": [pair(M[k])], "output_format": "png", "seed": seed})
    r = subprocess.run(["curl", "-s", "-m", "60", "-X", "POST", "https://model-api.runcomfy.net/v1/models/blackforestlabs/flux-2/pro/edit",
                        "-H", "Authorization: Bearer x", "-H", "Content-Type: application/json", "-d", "@-"], input=body, capture_output=True, text=True).stdout
    try: ids[k] = json.loads(r)["request_id"]
    except Exception: print(k, r[:300])
todo = dict(ids)
for _ in range(60):
    for k, i in list(todo.items()):
        r = json.loads(subprocess.run(["curl", "-s", "-m", "30", f"https://model-api.runcomfy.net/v1/requests/{i}/result", "-H", "Authorization: Bearer x"], capture_output=True, text=True).stdout or "{}")
        if r.get("status") == "completed":
            subprocess.run(["curl", "-s", "-o", f"{D}e{k}_{seed}.png", r["output"]["image"]]); del todo[k]
        elif r.get("status") in ("failed", "cancelled"): print(k, r); del todo[k]
    if not todo: break
    time.sleep(5)
print("ok", [k for k in ids if k not in todo])

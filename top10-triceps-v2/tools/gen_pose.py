# Pose dessinée à la main (mannequin) -> illustration style réf via RunComfy FLUX 2 Pro edit. usage: gen_pose.py pose.png sortie_prefix "exercice" graine...
import json, subprocess, sys, time, base64
img, out, ex = sys.argv[1], sys.argv[2], sys.argv[3]; seeds = [int(x) for x in sys.argv[4:]] or [3]
uri = 'data:image/png;base64,' + base64.b64encode(open(img, 'rb').read()).decode()
P = ("This is a simple mannequin pose sketch of the exercise: " + ex + ". It shows the SAME man TWICE side by side (left = start position, right = end position). "
     "Redraw it as a clean professional illustration, keeping EXACTLY the same body poses, joint angles, camera angle (pure side view) and the vertical pole. "
     "Style: smooth light grey shaded 3D anatomy-app render of a muscular man (grey skin, black shorts, grey shoes), pure flat white background, no text, no labels, no floor, no shadow. "
     "ONLY the quadriceps are bright red: the front of the thighs between the hip and the knee. Shins, calves, glutes, torso and everything else stay grey.")
ids = {}
for sd in seeds:
    body = json.dumps({"prompt": P, "image_urls": [uri], "output_format": "png", "seed": sd})
    r = subprocess.run(["curl", "-s", "-m", "60", "-X", "POST", "https://model-api.runcomfy.net/v1/models/blackforestlabs/flux-2/pro/edit",
                        "-H", "Authorization: Bearer x", "-H", "Content-Type: application/json", "-d", "@-"], input=body, capture_output=True, text=True).stdout
    ids[sd] = json.loads(r)["request_id"]
todo = dict(ids)
for _ in range(60):
    for sd, i in list(todo.items()):
        r = json.loads(subprocess.run(["curl", "-s", "-m", "30", f"https://model-api.runcomfy.net/v1/requests/{i}/result", "-H", "Authorization: Bearer x"], capture_output=True, text=True).stdout or "{}")
        if r.get("status") == "completed": subprocess.run(["curl", "-s", "-o", f"{out}_{sd}.png", r["output"]["image"]]); del todo[sd]
        elif r.get("status") in ("failed", "cancelled"): print(sd, r); del todo[sd]
    if not todo: break
    time.sleep(5)
print("ok", [s for s in seeds if s not in todo])

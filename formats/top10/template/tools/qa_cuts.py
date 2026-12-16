# Planche des raccords : pour chaque coupe, image juste avant | juste après (vidéo finale). Usage : qa_cuts.py video.mp4 sortie.jpg [SPEED]
import json, math, subprocess, sys, os
from PIL import Image, ImageDraw
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
v, out = sys.argv[1], sys.argv[2]; sp = float(sys.argv[3]) if len(sys.argv) > 3 else 1.15
P = json.load(open(B + 'plan.json')); T = 0; cuts = []
for q in P: cuts.append((q['id'], T / sp)); T += math.ceil((q['src_out'] - q['src_in']) * 30 - 1e-6) / 30
tiles = []
def grab(t):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{max(t,0):.3f}', '-i', v, '-frames:v', '1', '-vf', 'scale=144:256', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return Image.frombytes('RGB', (144, 256), raw)
for sid, t in cuts[1:]:
    a, b = grab(t - 0.07), grab(t + 0.02); im = Image.new('RGB', (292, 256), 'red'); im.paste(a, (0, 0)); im.paste(b, (148, 0))
    ImageDraw.Draw(im).text((4, 4), f'{sid} {t:.2f}s', fill=(255, 255, 0)); tiles.append(im)
n = 6; o = Image.new('RGB', (292 * n, 256 * math.ceil(len(tiles) / n)))
for i, m in enumerate(tiles): o.paste(m, ((i % n) * 292, (i // n) * 256))
o.save(out, quality=85); print(len(tiles), 'raccords ->', out)

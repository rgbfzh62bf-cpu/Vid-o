# Illustrations = photos free-exercise-db (domaine public, MÊME source/studio pour tout le format). Départ | arrivée, recadrés sur la personne.
# usage: ex_fdb.py  (lit CROP ci-dessous, photos dans raw/fdb/<id>/0.jpg 1.jpg -> assets/ex/<n>.jpg)
import os, subprocess
from PIL import Image
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
U = 'https://raw.githubusercontent.com/yuhonas/free-exercise-db/main/exercises/'
# n° : (id free-exercise-db, (x0,x1) photo départ, (x0,x1) photo arrivée) en px sur une largeur de référence 850 (mis à l'échelle de la photo)
CROP = {
 "10": ("Bench_Dips", (40, 700), (40, 700)),
 "09": ("Tricep_Dumbbell_Kickback", (150, 720), (180, 720)),
 "08": ("Push-Ups_-_Close_Triceps_Position", (0, 660), (0, 720)),
 "07": ("Close-Grip_Barbell_Bench_Press", (120, 800), (120, 800)),
 "06": ("Triceps_Pushdown_-_Rope_Attachment", (330, 620), (330, 620)),
 "05": ("Triceps_Pushdown", (330, 620), (330, 620)),
 "04": ("Cable_One_Arm_Tricep_Extension_rev", (250, 600), (250, 600)),
 "03": ("EZ-Bar_Skullcrusher", (40, 830), (40, 830)),
 "02": ("Triceps_Pushdown_-_V-Bar_Attachment", (320, 620), (320, 620)),
 "01": ("Cable_Rope_Overhead_Triceps_Extension", (420, 690), (420, 690)),
}
for n, (i, c0, c1) in CROP.items():
    d = B + f'raw/fdb/{i}/'; os.makedirs(d, exist_ok=True)
    for k in (0, 1):
        if not os.path.exists(d + f'{k}.jpg'): subprocess.run(['curl', '-sS', '-o', d + f'{k}.jpg', U + f'{i}/{k}.jpg'], check=True)
    a, b = [Image.open(d + f'{k}.jpg').convert('RGB') for k in (0, 1)]
    f = lambda im, c: im.crop((int(c[0] * im.width / 850), 0, int(c[1] * im.width / 850), im.height))
    a, b = f(a, c0), f(b, c1)
    if a.height != b.height: b = b.resize((int(b.width * a.height / b.height), a.height))
    g = 8
    o = Image.new('RGB', (a.width + b.width + g, max(a.height, b.height)), 'white'); o.paste(a, (0, 0)); o.paste(b, (a.width + g, 0))
    o.save(B + f'assets/ex/{n}.jpg', quality=92); print(n, i, o.size, round(o.width / o.height, 2))

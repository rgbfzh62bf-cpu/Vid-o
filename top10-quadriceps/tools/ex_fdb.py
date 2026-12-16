# Illustrations = photos free-exercise-db (domaine public, MÊME source/studio pour tout le format). Départ | arrivée, recadrés sur la personne.
# usage: ex_fdb.py  (lit CROP ci-dessous, photos dans raw/fdb/<id>/0.jpg 1.jpg -> assets/ex/<n>.jpg)
import os, subprocess
from PIL import Image
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
U = 'https://raw.githubusercontent.com/yuhonas/free-exercise-db/main/exercises/'
# n° : (id free-exercise-db, (x0,x1) photo départ, (x0,x1) photo arrivée) en px sur une largeur de référence 850 (mis à l'échelle de la photo)
CROP = {
 "09": ("Dumbbell_Lunges", (280, 700), (250, 770)),
 "08": ("Dumbbell_Step_Ups", (100, 480), (260, 660)),
 "07": ("Weighted_Sissy_Squat", (230, 560), (230, 560)),
 "06": ("Goblet_Squat", (260, 600), (260, 620)),
 "05": ("Split_Squat_with_Dumbbells", (120, 750), (120, 750)),
 "04": ("Leg_Press", (60, 620), (60, 620)),
 "03": ("Barbell_Full_Squat", (190, 660), (190, 660)),
 "02": ("Hack_Squat", (80, 700), (80, 700)),
 "01": ("Leg_Extensions", (180, 640), (180, 800)),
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

# Remplit INTRO / E / S de compositions/overlay.html + durée de index.html, à partir de :
#   top10.json       : {"title": "Top 10 Exercices Quadriceps", "exos": {"10": ["10", "fentes"], ...}}  (fichier assets/ex/<f>.jpg, 1er mot du nom de l'exo)
#   raw/fcwords.json : [[mot, début, fin], ...] = whisper (mots) sur assets/facecam.mp4 FINAL
# Règles réf : sous-titres 2-3 mots (≤ 24 car.), coupe après ponctuation, « Numéro 10 » -> « N°10 », fondu 0,1 s géré par overlay.
#   Grande image ON au 1er mot du nom de l'exo ; OFF + vignette ON au « Numéro » suivant ; n°1 = reste jusqu'à la fin, pas de vignette.
#   Intro : photo assets/ex/intro.jpg de 0 s jusqu'au « Numéro 10 ».
import json, re, sys, unicodedata
B = sys.argv[1] if len(sys.argv) > 1 else '.'
cfg = json.load(open(B + '/top10.json')); W = json.load(open(B + '/raw/fcwords.json'))
norm = lambda s: unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode().strip(".,;:!?…'\" ")
NUM = {'10': ['10', 'dix'], '9': ['9', 'neuf'], '8': ['8', 'huit'], '7': ['7', 'sept'], '6': ['6', 'six'],
       '5': ['5', 'cinq'], '4': ['4', 'quatre'], '3': ['3', 'trois'], '2': ['2', 'deux'], '1': ['1', 'un']}
# 1) mots -> « N°X »
words = []
i = 0
while i < len(W):
    w = W[i]
    if norm(w[0]) in ('numero', 'n°', 'no') and i + 1 < len(W):
        n = next((k for k, v in NUM.items() if norm(W[i + 1][0]) in v), None)
        if n: words.append(['N°' + n + W[i + 1][0][len(W[i + 1][0].rstrip('.,:;')):], w[1], W[i + 1][2], n]); i += 2; continue
    words.append([w[0], w[1], w[2], None]); i += 1
# 2) blocs de sous-titres
KEEP = {' '.join(norm(x) for x in n.split()[i:i+2]) for n in cfg.get('noms', []) for i in range(len(n.split()) - 1)}
S, cur = [], []
for k, w in enumerate(words):
    cur.append(w)
    txt = ' '.join(x[0] for x in cur)
    nxt = words[k + 1] if k + 1 < len(words) else None
    glue = nxt and (norm(w[0]) + ' ' + norm(nxt[0])) in KEEP          # ne jamais couper un nom d'exo (« LEG EXTENSION. »)
    if not glue and (re.search(r'[.,!?…:]$', w[0]) or len(cur) >= 3 or (nxt and len(txt + ' ' + nxt[0]) > 24) or not nxt or (nxt and nxt[3])):
        S.append([txt, cur[0][1], None]); cur = []
END = words[-1][2] + 0.15
for k in range(len(S)): S[k][2] = S[k + 1][1] if k + 1 < len(S) else END
# 3) temps des images
nums = [(w[3], w[1]) for w in words if w[3]]
first = {}
for n, t in nums: first.setdefault(n, t)
E = []
order = [str(r) for r in range(10, 0, -1)]
for k, n in enumerate(order):
    f, nm = cfg['exos'][n]; t0 = first[n]
    on = next(w[1] for w in words if w[1] > t0 and norm(w[0]).startswith(norm(nm)))
    off = None if n == '1' else first[order[k + 1]]
    E.append([int(n), f, round(on, 2), None if off is None else round(off, 2)])
p = B + '/compositions/overlay.html'; s = open(p).read()
from PIL import Image
import glob, os
ar = {os.path.basename(f)[:-4]: round(Image.open(f).width / Image.open(f).height, 3) for f in glob.glob(B + '/assets/ex/*.jpg')}
s = re.sub(r'window.T10_AR = \{.*?\};', 'window.T10_AR = ' + json.dumps(ar) + ';', s)
s = re.sub(r'var INTRO = \[.*?\];', 'var INTRO = ["intro", 0, %.2f];' % first['10'], s)
s = re.sub(r'      var E = \[.*?\];', '      var E = [\n' + ',\n'.join('        [%d, "%s", %.2f, %s]' % (e[0], e[1], e[2], 'null' if e[3] is None else '%.2f' % e[3]) for e in E) + '\n      ];', s, flags=re.S)
s = re.sub(r'      var S = \[.*?\];', '      var S = [\n' + ',\n'.join('        [%s, %.2f, %.2f]' % (json.dumps(c[0], ensure_ascii=False), c[1], c[2]) for c in S) + '\n      ];', s, flags=re.S)
s = re.sub(r'(<span id="tt">)[^<]*', r'\g<1>' + cfg['title'], s)
open(p, 'w').write(s)
i = open(B + '/index.html').read(); i = re.sub(r'data-duration="[0-9.]+"', 'data-duration="%.3f"' % END, i); open(B + '/index.html', 'w').write(i)
print('ok', round(END, 2), 's |', len(S), 'sous-titres')

# Remplit INTRO / E / S de compositions/overlay.html + durée de index.html, à partir de :
#   top10.json       : {"title": "Top 10 Exercices Quadriceps", "exos": {"10": ["10", "fentes"], ...}}  (fichier assets/ex/<f>.jpg, 1er mot du nom de l'exo)
#   raw/fcwords.json : [[mot, début, fin], ...] = whisper (mots) sur assets/facecam.mp4 FINAL
# Règles réf : sous-titres 2-3 mots (≤ 24 car.), coupe après ponctuation, « Numéro 10 » -> « N°10 », fondu 0,1 s géré par overlay.
#   Grande image ON au 1er mot du nom de l'exo ; OFF + vignette ON au « Numéro » suivant ; n°1 = reste jusqu'à la fin, pas de vignette.
#   Intro : photo assets/ex/intro.jpg de 0 s jusqu'au « Numéro 10 ».
import json, re, sys, unicodedata
B = sys.argv[1] if len(sys.argv) > 1 else '.'
cfg = json.load(open(B + '/top10.json')); W = json.load(open(B + '/raw/fcwords.json'))
M = []                                   # recoller « l 'équilibre », « trois -là », « abonne -toi »
for w in W:
    if M and (w[0][:1] in "'-" or w[0] in ('!', '?', ':', ';')): M[-1] = [M[-1][0] + w[0], M[-1][1], w[2]]
    else: M.append(list(w))
W = M
i = 0                                    # corrections sur 2 mots (top10.json "corr" : {"step up": "step-up"})
while i < len(W) - 1:
    k2 = (W[i][0] + ' ' + W[i + 1][0]).lower().rstrip('.,')
    if k2 in cfg.get('corr', {}):
        W[i] = [cfg['corr'][k2] + W[i + 1][0][len(W[i + 1][0].rstrip('.,')):], W[i][1], W[i + 1][2]]; del W[i + 1]
    i += 1
for w in W:                              # corrections d'orthographe (top10.json "corr" : {"si-si": "sissy"})
    for k, v in cfg.get('corr', {}).items():
        if w[0].lower().strip('.,') == k: w[0] = v + w[0][len(w[0].rstrip('.,')):]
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
    glue = nxt and ((norm(w[0]) + ' ' + norm(nxt[0])) in KEEP          # ne jamais couper un nom d'exo (« LEG EXTENSION. »)
                    or re.fullmatch(r'\d+[.,!?]*', nxt[0]))                 # ni « TOP / 5 »
    if not glue and (re.search(r'[.,!?…:]$', w[0]) or len(cur) >= 3 or (nxt and len(txt + ' ' + nxt[0]) > 24) or not nxt):
        S.append([txt, cur[0][1], None]); cur = []
import subprocess
fc = B + '/assets/facecam.mp4'                 # fin = fin de la face cam (pas d'image figée)
END = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', fc], capture_output=True, text=True).stdout or 0) or words[-1][2] + 0.15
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
t_intro = first['10'] if os.path.exists(B + '/assets/ex/intro.jpg') else 0   # pas de photo -> pas d'intro
s = re.sub(r'var INTRO = \[.*?\];', 'var INTRO = ["intro", 0, %.2f];' % t_intro, s)
s = re.sub(r'      var E = \[.*?\];', '      var E = [\n' + ',\n'.join('        [%d, "%s", %.2f, %s]' % (e[0], e[1], e[2], 'null' if e[3] is None else '%.2f' % e[3]) for e in E) + '\n      ];', s, flags=re.S)
s = re.sub(r'      var S = \[.*?\];', '      var S = [\n' + ',\n'.join('        [%s, %.2f, %.2f]' % (json.dumps(c[0], ensure_ascii=False), c[1], c[2]) for c in S) + '\n      ];', s, flags=re.S)
s = re.sub(r'(<span id="tt">)[^<]*', r'\g<1>' + cfg['title'], s)
open(p, 'w').write(s)
i = open(B + '/index.html').read(); i = re.sub(r'data-duration="[0-9.]+"', 'data-duration="%.3f"' % END, i); open(B + '/index.html', 'w').write(i)
# musique bouclée sur toute la durée (bed.mp3 = 27 s)
# bed.mp3 commence par ~10,7 s de silence -> on le retire (sinon musique audible qu'à 10 s, et trous à chaque boucle), fondus 15 ms aux raccords
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', B + '/assets/music/bed.mp3', '-af', 'silenceremove=start_periods=1:start_threshold=-60dB,afade=t=in:d=0.015,areverse,afade=t=in:d=0.015,areverse', B + '/assets/music/bed_trim.wav'])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-stream_loop', '-1', '-i', B + '/assets/music/bed_trim.wav', '-t', '%.2f' % (END + 1), '-af', 'afade=t=out:st=%.2f:d=2' % (END - 1), '-b:a', '192k', B + '/assets/music/bed_loop.mp3'])
i = open(B + '/index.html').read().replace('assets/music/bed.mp3', 'assets/music/bed_loop.mp3'); open(B + '/index.html', 'w').write(i)
print('ok', round(END, 2), 's |', len(S), 'sous-titres')

# cam_words.json (whisper du montage) + cuts.json -> compositions/overlay.html + index.html
import json, re, difflib, unicodedata
B = '/home/user/Vid-o/top10-biceps/'
W = json.load(open(B + 'cam_words.json'))
C = json.load(open(B + 'cuts.json'))
DUR = json.load(open(B + 'meta.json'))['duration']

# Texte affiché (orthographe corrigée), dans l'ordre du montage
TXT = """Voici mon top 10 des exercices biceps, du pire au meilleur.
Numéro 10 de la liste : le curl 21.
Tu te fatigues vite avec des charges ridicules. Tu progresses peu, passe ton tour.
Numéro 9 : le curl concentration.
Bonne contraction en haut, mais tu bosses une main à la fois. Tu perds un temps fou, oublie-le.
Numéro 8 : le curl à la machine guidée.
Pratique, mais la trajectoire est imposée et elle colle rarement à ton bras. Passons à autre chose.
Numéro 7 : le curl inversé.
Super pour les avant-bras, beaucoup moins pour les triceps. Donc numéro 7.
Numéro 6 : les tractions en supination.
Excellent exercice, mais c'est un polyarticulaire. Ton dos fait une grosse partie du travail.
Numéro 5 : le curl alterné debout.
Efficace, mais la plupart des gens balancent le buste pour soulever la charge.
Numéro 4 : le curl à la barre EZ.
Tu peux charger lourd et tu peux progresser semaine après semaine, sans casser tes poignets. Il y a juste mieux.
Maintenant, place au top 3.
Et avant de commencer, comme toujours, enregistre cette vidéo et abonne-toi pour voir plus de contenu comme celui-là.
Numéro 3 : le curl marteau.
Il travaille le brachial. Il pousse ton biceps vers le haut et le rend plus épais. Très sous-coté, fais-le.
Numéro 2 : le curl incliné aux haltères.
Ton bras reste derrière ton buste, donc ton biceps est étiré durant toute la répétition. Lui aussi est très sous-coté.
Et le numéro 1… avec lui, ton bras est fixé à la poulie derrière toi.
Zéro triche, tension maximale tout le temps. L'étirement est énorme.
Si tu l'as déjà testé, tu sais. Sinon, teste-le.
Numéro 1 : le curl bayésien à la poulie.
Et si tu veux vraiment transformer ton physique sans perdre des mois à tâtonner, je suis là pour t'accompagner.
Réserve ton appel gratuit sur mon site. Le lien dans ma bio. On fait le point ensemble sur ton objectif."""

def norm(w):
    w = unicodedata.normalize('NFD', w.lower()); w = ''.join(c for c in w if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]", '', w)

disp = TXT.replace(' :', ':').split()          # mots affichés (ponctuation collée)
disp = [w for w in disp if norm(w)]
wn = [norm(w['w']) for w in W]
dn = [norm(w) for w in disp]
sm = difflib.SequenceMatcher(None, dn, wn, autojunk=False)
t = [None] * len(disp)
for a, b, n in sm.get_matching_blocks():
    for k in range(n): t[a + k] = W[b + k]['s']
for op, a1, a2, b1, b2 in sm.get_opcodes():   # remplacements : répartir les temps
    if op == 'replace':
        for k in range(a1, a2): t[k] = W[min(b1 + (k - a1) * (b2 - b1) // (a2 - a1), b2 - 1)]['s']
for k in range(len(t)):                         # trous restants : interpoler
    if t[k] is None:
        p = next(t[j] for j in range(k - 1, -1, -1) if t[j] is not None)
        q = next((t[j] for j in range(k + 1, len(t)) if t[j] is not None), p + 0.3)
        t[k] = p + (q - p) * 0.5
for k in range(1, len(t)): t[k] = max(t[k], t[k - 1] + 0.05)
miss = [disp[k] for k in range(len(disp)) if dn[k] not in wn]
print('mots sans correspondance exacte :', miss)

# Groupes de sous-titres : <=3 mots, <=17 car., coupure après ponctuation
G = []; cur = []
for k, w in enumerate(disp):
    if cur and (len(cur) == 4 or len(' '.join(disp[i] for i in cur + [k])) > 17): G.append(cur); cur = []
    cur.append(k)
    if re.search(r"[.,!?…:]$", w): G.append(cur); cur = []
if cur: G.append(cur)
i = 1                                           # fusion des groupes trop courts (< 0,25 s)
while i < len(G):
    if i + 1 < len(G) and t[G[i + 1][0]] - t[G[i][0]] < 0.25:
        if len(' '.join(disp[k] for k in G[i] + G[i + 1])) <= 19: G[i] = G[i] + G.pop(i + 1); continue
        if len(' '.join(disp[k] for k in G[i - 1] + G[i])) <= 19: G[i - 1] = G[i - 1] + G.pop(i); continue
    i += 1
caps = []
for gi, g in enumerate(G):
    s = t[g[0]] - 0.03
    e = (t[G[gi + 1][0]] - 0.03) if gi + 1 < len(G) else DUR
    txt = ' '.join(disp[i] for i in g).upper().replace('…', '').replace(':', ' :')
    caps.append((max(s, 0), e, txt))
caps[0] = (0, caps[0][1], caps[0][2])

def at(pattern, start=0):
    """temps du 1er mot de la suite `pattern` (mots normalisés) après l'index start"""
    p = [norm(x) for x in pattern.split()]
    for k in range(start, len(dn)):
        if dn[k:k + len(p)] == p: return t[k], k
    raise SystemExit('introuvable: ' + pattern)

# Exos : (rang, nom affiché pour le pop -> mot déclencheur, "numéro" suivant)
EX = [(10, 'curl 21'), (9, 'curl concentration'), (8, 'curl a la machine'), (7, 'curl inverse'),
      (6, 'tractions en supination'), (5, 'curl alterne'), (4, 'curl a la barre'),
      (3, 'curl marteau'), (2, 'curl incline'), (1, 'curl bayesien')]
pops = []; k0 = 0
for rank, trig in EX:
    s, k0 = at(trig, k0)
    s -= 0.03
    if rank >= 5:
        e, _ = at('numero', k0 + 2); e -= 0.03            # jusqu'au « Numéro » suivant
    elif rank == 4:
        e, _ = at('maintenant place', k0); e -= 0.03
    else:
        e = s + 2.2                                        # top 3 : image courte
    pops.append((rank, round(s, 3), round(e, 3)))
hook_end = pops[0][1]
cta_s, _ = at('reserve ton appel')
print('pops', pops, 'cta', round(cta_s, 2))

ROW0, PITCH, RH = 422, 98, 90
COL = ['#27F125', '#56F122', '#85F124', '#B0F024', '#DEF022', '#F4DA26', '#F3AB23', '#F47C24', '#F55024', '#F52225']
rows = []
for i in range(10):
    y = ROW0 + PITCH * i
    rows.append(f'<div class="num" style="top:{y}px;background:{COL[i]}"><span>{i + 1}</span></div>'
                f'<div class="slot" style="top:{y}px"></div>')
el = []
el.append(f'<img id="hook" class="clip pop" src="assets/img/hook.jpg" data-start="0" data-duration="{hook_end:.3f}" data-track-index="2">')
el.append(f'<div id="pill" class="clip" data-start="0" data-duration="2.6" data-track-index="3"><span>enregistre pour plus tard 📌</span></div>')
for rank, s, e in pops:
    el.append(f'<img id="pop{rank}" class="clip pop" src="assets/img/ex{rank}.jpg" data-start="{s:.3f}" data-duration="{e - s:.3f}" data-track-index="2">')
    y = ROW0 + PITCH * (rank - 1)
    el.append(f'<div id="th{rank}" class="clip thumb" style="top:{y + 6}px" data-start="{e:.3f}" data-duration="{DUR - e:.3f}" data-track-index="4">'
              f'<img src="assets/img/ex{rank}.jpg"></div>')
for i, (s, e, txt) in enumerate(caps):
    el.append(f'<div id="c{i}" class="clip cap" data-start="{s:.3f}" data-duration="{e - s:.3f}" data-track-index="5">{txt}</div>')
el.append(f'<div id="cta" class="clip" data-start="{cta_s - 0.03:.3f}" data-duration="{DUR - cta_s + 0.03:.3f}" data-track-index="6">'
          f'<div class="l1">📞 Réserve ton appel gratuit</div><div class="l2">Lien en bio 👆</div></div>')

html = f'''<template id="overlay-template">
  <div id="root" data-composition-id="overlay" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-layout-allow-overlap>
    <style>
      @font-face {{ font-family: 'Emoji'; src: url('assets/fonts/NotoColorEmoji.ttf'); }}
      #root {{ position: absolute; inset: 0; width: 1080px; height: 1920px; overflow: hidden; }}
      #shade {{ position: absolute; left: 0; right: 0; top: 0; height: 560px; background: linear-gradient(rgba(0,0,0,.55), rgba(0,0,0,.32) 55%, rgba(0,0,0,0)); }}
      #title {{ position: absolute; left: 0; right: 0; top: 176px; text-align: center; color: #fff; font: 600 62px 'Montserrat', 'Emoji', sans-serif; letter-spacing: -0.5px; text-shadow: 0 2px 10px rgba(0,0,0,.45), 0 1px 2px rgba(0,0,0,.5); }}
      #pill {{ position: absolute; left: 0; right: 0; top: 308px; text-align: center; }}
      #pill span {{ display: inline-block; background: #000; color: #fff; font: 500 32px 'Montserrat', 'Emoji', sans-serif; padding: 6px 16px 8px; border-radius: 10px; }}
      .num {{ position: absolute; left: 39px; width: 221px; height: {RH}px; border-radius: 9px; box-shadow: inset 0 3px 0 rgba(255,255,255,.28), inset 0 -3px 0 rgba(0,0,0,.12); display: flex; align-items: center; justify-content: center; }}
      .num span {{ font: italic 800 44px 'Poppins', sans-serif; color: #111; }}
      .slot {{ position: absolute; left: 268px; width: 219px; height: {RH}px; border-radius: 8px; background: rgba(70,70,70,.38); border: 1.5px solid rgba(255,255,255,.14); }}
      .thumb {{ position: absolute; left: 290px; width: 175px; height: {RH - 12}px; background: #fff; border-radius: 4px; overflow: hidden; }}
      .thumb img {{ width: 100%; height: 100%; object-fit: contain; }}
      .pop {{ position: absolute; left: 545px; top: 1070px; width: 500px; height: 286px; object-fit: cover; background: #fff; }}
      #hook {{ left: 560px; top: 940px; width: 460px; height: 460px; }}
      .cap {{ position: absolute; left: 60px; right: 60px; top: 1462px; text-align: center; color: #fff; font: italic 800 70px 'Poppins', sans-serif; letter-spacing: -1px; text-shadow: 0 4px 0 rgba(0,0,0,.35), 0 0 18px rgba(0,0,0,.55); white-space: nowrap; }}
      #cta {{ position: absolute; left: 0; right: 0; top: 1600px; text-align: center; }}
      #cta .l1 {{ display: inline-block; background: #000; color: #fff; font: 700 44px 'Montserrat', 'Emoji', sans-serif; padding: 10px 26px 14px; border-radius: 14px; }}
      #cta .l2 {{ margin-top: 12px; color: #fff; font: 600 38px 'Montserrat', 'Emoji', sans-serif; text-shadow: 0 2px 10px rgba(0,0,0,.6); }}
    </style>
    <div id="shade"></div>
    <div id="title">Top 10 exercices biceps 💪</div>
    {''.join(rows)}
    {chr(10).join('    ' + x for x in el)}
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["overlay"] = gsap.timeline({{ paused: true }});
    </script>
  </div>
</template>
'''
open(B + 'compositions/overlay.html', 'w').write(html)

idx = f'''<!doctype html>
<html lang="fr">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
      #cam {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <video id="cam" class="clip" src="assets/facecam.mp4" data-start="0" data-duration="{DUR}" data-track-index="0" data-has-audio="true" data-volume="1"></video>
      <div id="ov" data-composition-id="overlay" data-composition-src="compositions/overlay.html" data-start="0" data-duration="{DUR}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:2"></div>
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
'''
open(B + 'index.html', 'w').write(idx)
print('caps', len(caps), 'dur', DUR)

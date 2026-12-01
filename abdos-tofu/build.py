# Builds compositions/abdos.html + index.html + captions words from assets/voice/l*.wav
# usage: python3 build.py   (needs librosa)
import json, re, librosa
CAP = ["Tu fais 100 crunchs par jour et ton ventre ne bouge pas ?",
       "Il existe 5 exercices, et chacun cible une zone différente.",
       "Numéro 1, le crunch, la base. Le haut des abdos.",
       "Numéro 2, les relevés de jambes, suspendu ou au sol. Le bas du ventre.",
       "Numéro 3, la planche, sur les avant-bras. La sangle profonde, celle qui protège ton dos.",
       "Numéro 4, le russian twist. Buste incliné en arrière. Les obliques, pour dessiner la taille.",
       "Numéro 5, la roue abdominale. Tout le monde en a peur, mais c'est la plus complète. Tout ton ventre travaille d'un coup.",
       "Lequel tu ajoutes à ta séance ? Réponds en commentaire, et sauvegarde la vidéo pour ton prochain entraînement."]
BEAT = 0.6735; MOFF = 0.0
t = 0.12; lines = []; words = []
for i, cap in enumerate(CAP, 1):
    y, sr = librosa.load(f"assets/voice/l{i}.wav", sr=None); d = len(y) / sr
    iv = librosa.effects.split(y, top_db=30); s0, s1 = iv[0][0] / sr, iv[-1][1] / sr
    ws = cap.split(); Lc = sum(len(w) + 2 for w in ws); c = t + s0
    for w in ws:
        dw = (len(w) + 2) / Lc * (s1 - s0)
        if i > 1: words.append({"text": w, "start": round(c, 2), "end": round(c + dw, 2)})
        c += dw
    lines.append({"id": f"l{i}", "start": round(t, 2), "dur": round(d, 2)}); t += d + 0.15
    if i < len(CAP):
        k = -(-(t - 0.1 - MOFF) // BEAT); t = round(MOFF + k * BEAT + 0.1, 3)
C = [0] + [round(l["start"] - 0.1, 2) for l in lines[1:]]
D = round(t + 0.9, 2); LOOP = 0.4
W = {n: (C[k], C[k + 1] if k + 1 < len(C) else D) for k, n in enumerate(["hook", "intro", "crunch", "legs", "plank", "twist", "wheel", "outro"])}
TEASE = 0
D = round(D + TEASE, 2)
PER = {"bad": 0.45, "crunch": 1.1, "legs": 1.4, "plank": 1.6, "twist": 1.0, "wheel": 2.2}
VAR = [("crunch", "01", "CRUNCH", ["HAUT DES ABDOS"]), ("legs", "02", "RELEVÉS DE JAMBES", ["BAS DU VENTRE"]),
       ("plank", "03", "PLANCHE", ["SANGLE PROFONDE", "DOS PROTÉGÉ"]), ("twist", "04", "RUSSIAN TWIST", ["OBLIQUES", "TAILLE"]),
       ("wheel", "05", "ROUE ABDOMINALE", ["TOUT LE VENTRE"])]
HL = {"crunch": ["up"], "legs": ["low"], "plank": ["deep"], "twist": ["obl"], "wheel": ["up", "low", "deep"]}
clips, js = [], []
def clip(id_, a, b, inner, cls, track, style=""):
    clips.append(f'<div id="{id_}" class="clip {cls}" data-start="{a}" data-duration="{round(b-a,2)}" data-track-index="{track}" style="{style}">{inner}</div>')
hook_html = '100 CRUNCHS<br />ET <span class="a">RIEN</span> ?'
clip("t-hook", 0, W["hook"][1], hook_html, "ttl big", 1, "top:306px;font-size:64px")
js.append('tl.from("#t-hook", { scale: 1.12, duration: 0.35, ease: "power3.out" }, 0);')
js.append('tl.fromTo("#fig-svg", { scale: 1.3 }, { scale: 1, duration: 0.45, ease: "power3.inOut", immediateRender: true }, 2.0);')
js.append('tl.set("#fig-svg", { transformOrigin: "540px 960px" }, 0);')
js.append('tl.fromTo("#fig-svg", { x: 0 }, { x: 12, duration: 0.04, yoyo: true, repeat: 7, ease: "none" }, 1.4);')
js.append(f'reps(0, {W["hook"][1]}, "bad", 0.8);')
a, b = W["intro"]
clip("t-intro", a, b, '<div id="i-a" class="big" style="font-size:96px"><span class="a">5</span> ABDOS</div><div id="i-b" class="mid" style="margin-top:20px">5 RÉSULTATS</div>', "ttl", 1, "top:300px")
js.append(f'tl.from("#i-a", {{ scale: 0.4, opacity: 0, duration: 0.3, ease: "back.out(2)" }}, {a+0.05});')
js.append(f'tl.from("#i-b", {{ y: 60, opacity: 0, duration: 0.25, ease: "power3.out" }}, {a+0.5});')
js.append(f'reps({a}, {b}, "crunch", 1.1);')
pb = "".join(f'<div class="seg"><i id="pf-{k}"></i></div>' for k in range(5))
clip("prog", W["crunch"][0], W["outro"][0], pb, "prog", 6)
for vi, (n, num, title, chips) in enumerate(VAR):
    a, b = W[n]
    js.append(f'tl.fromTo("#pf-{vi}", {{ scaleX: 0 }}, {{ scaleX: 1, duration: {round(b-a,2)}, ease: "none" }}, {a});')
    clip(f"t-{n}", a, b, f'<span class="num">{num}</span>{title}', "ttl big", 1, "top:330px")
    clip(f"c-{n}", a, b, "".join(f'<span class="chip">{c}</span>' for c in chips), "chips", 2)
    js.append(f'tl.from("#t-{n}", {{ x: -120, opacity: 0, duration: 0.25, ease: "power3.out" }}, {a+0.02});')
    js.append(f'tl.from("#c-{n} .chip", {{ y: 40, opacity: 0, duration: 0.22, stagger: 0.1, ease: "back.out(2)" }}, {a+0.25});')
    js.append(f'reps({a}, {b}, "{n}", {PER[n]});')
    js.append(f'lights({a}, {json.dumps(HL[n])});')
    if n == "wheel":
        pt = round(b - 2.4, 2)
        clip("poll", pt, b, '<div class="pq">TU OSES ?</div><div class="pr"><span>OUI</span><span>NON</span></div>', "poll", 3)
        js.append(f'tl.from("#poll .pq, #poll .pr span", {{ scale: 0.5, opacity: 0, duration: 0.25, stagger: 0.12, ease: "back.out(2.4)" }}, {pt});')
    if n == "twist":
        clips.append(f'<svg id="in-twist" class="clip full" data-start="{a}" data-duration="{round(b-a,2)}" data-track-index="3" viewBox="0 0 1080 1920"><g id="ig-twist"><rect x="130" y="660" width="230" height="210" rx="20" fill="#15161a" stroke="#2a2c33" stroke-width="3" /><circle cx="245" cy="752" r="58" fill="none" stroke="#2a2c33" stroke-width="3" stroke-dasharray="8 8" /><g id="tw-rot"><rect x="185" y="740" width="120" height="24" rx="12" fill="#fff" /><circle cx="245" cy="752" r="20" fill="#fff" /><rect x="236" y="700" width="18" height="40" rx="9" fill="#c8ff2e" /></g><text x="245" y="852" text-anchor="middle" class="inset-lbl">VUE DE DESSUS</text></g></svg>')
        js.append(f'tl.from("#ig-twist", {{ opacity: 0, x: -40, duration: 0.25 }}, {a+0.1});')
        js.append(f'tl.set("#tw-rot", {{ svgOrigin: "245 752" }}, {a});')
        tt = a + 0.2
        while tt + PER["twist"] * 0.9 < b:
            js.append(f'tl.to("#tw-rot", {{ rotation: 35, duration: {PER["twist"]*0.45}, ease: "power2.inOut" }}, {round(tt,2)});')
            js.append(f'tl.to("#tw-rot", {{ rotation: -35, duration: {PER["twist"]*0.45}, ease: "power2.inOut" }}, {round(tt+PER["twist"]*0.5,2)});')
            js.append(f'tl.to("#lr-l", {{ opacity: 1, scale: 1.15, duration: 0.2 }}, {round(tt,2)});')
            js.append(f'tl.to("#lr-l", {{ opacity: 0.3, scale: 1, duration: 0.2 }}, {round(tt+PER["twist"]*0.5,2)});')
            js.append(f'tl.to("#lr-r", {{ opacity: 1, scale: 1.15, duration: 0.2 }}, {round(tt+PER["twist"]*0.5,2)});')
            js.append(f'tl.to("#lr-r", {{ opacity: 0.3, scale: 1, duration: 0.2 }}, {round(tt+PER["twist"],2)});')
            tt += PER["twist"] + 0.1
        clip("lr", a, b, '<span id="lr-l">◀ GAUCHE</span><span id="lr-r">DROITE ▶</span>', "lr", 4)
        js.append(f'tl.from("#lr", {{ y: 40, opacity: 0, duration: 0.25, ease: "power3.out" }}, {a+0.3});')
a, b = W["outro"]
clip("t-outro", a, round(D - LOOP - TEASE, 2), '<span class="a">LEQUEL</span><br />TU AJOUTES ?', "ttl big", 1, "top:300px")
rows = "".join(f'<div class="row"><b>{i}</b>{t}</div>' for i, t in enumerate(["CRUNCH", "RELEVÉS DE JAMBES", "PLANCHE", "RUSSIAN TWIST", "ROUE ABDOMINALE"], 1))
clip("grid", a, round(D - LOOP - TEASE, 2), rows, "grid5", 2)
clip("save", a, round(D - LOOP - TEASE, 2), '<span>ENREGISTRE-LA POUR TA SÉANCE</span>', "save", 3)
TS = round(D - LOOP - TEASE, 2)
clip("t-hook2", round(D - LOOP, 2), D, hook_html, "ttl big", 1, "top:306px;font-size:64px")
js.append(f'tl.to(P, {{ show: 0, duration: 0.15 }}, {a});')
js.append(f'tl.from("#grid .row", {{ x: 160, opacity: 0, duration: 0.25, stagger: 0.12, ease: "power3.out" }}, {a+0.3});')
js.append(f'tl.from("#save span", {{ scale: 0.6, opacity: 0, duration: 0.3, ease: "back.out(2)" }}, {a+1.6});')
js.append(f'tl.set(P, {{ show: 1, mode: "bad", d: 0 }}, {round(D-LOOP,2)});')
js.append(f'tl.set(A, {{ up: 0, low: 0, obl: 0, deep: 0 }}, {round(D-LOOP,2)});')
js.append(f'tl.set("#fig-svg", {{ scale: 1.3 }}, {round(D-LOOP,2)});')
js.append(f'{json.dumps(C[1:])}.forEach(function (c) {{ tl.fromTo("#flash", {{ opacity: 0.35 }}, {{ opacity: 0, duration: 0.18, ease: "power2.out", immediateRender: false }}, c); }});')
tpl = open("abdos.tpl").read()
open("compositions/abdos.html", "w").write(tpl.replace("/*CLIPS*/", "\n    ".join(clips)).replace("/*JS*/", "\n      ".join(js)).replace("/*D*/", str(D)))
aud = "".join(f'\n      <audio id="vo-{l["id"]}" class="clip" src="assets/voice/{l["id"]}.wav" data-start="{l["start"]}" data-duration="{l["dur"]}" data-track-index="2" data-volume="1"></audio>' for l in lines)

taps = []
for n, md in [("hook", "bad"), ("intro", "crunch"), ("crunch", "crunch"), ("legs", "legs"), ("twist", "twist"), ("wheel", "wheel")]:
    a0, b0 = W[n]; per = PER[md]; tt = a0 + 0.2
    while tt + per * 0.9 < b0:
        x = round(tt + per * 0.5, 2)
        if n in ("hook", "intro") or x > a0 + 2.0: taps.append(x)
        tt += per + 0.1
tapx = "".join(f'\n      <audio id="tap-{k}" class="clip" src="assets/sfx/tap.mp3" data-start="{x}" data-duration="0.18" data-track-index="{7+k%2}" data-volume="0.35"></audio>' for k, x in enumerate(taps))
dingx = "".join(f'\n      <audio id="ding-{k}" class="clip" src="assets/sfx/ding.mp3" data-start="{W[n][0]-0.3:.2f}" data-duration="0.5" data-track-index="9" data-volume="0.18"></audio>' for k, n in enumerate(["crunch", "legs", "plank", "twist", "wheel"]))
import subprocess
v0 = W["crunch"][0]
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "18.666", "-i", "assets/music/beat.mp3", "-t", str(D + 0.5), "-af", f"lowpass=f=1100:enable='lt(t,{v0})',volume='0.8+0.35*t/{D}':eval=frame,afade=t=in:d=0.2,afade=t=out:st={D-1.2}:d=1.2", "assets/music/bed.mp3"])
sfx = "".join(f'\n      <audio id="sfx-{i}" class="clip" src="assets/sfx/whoosh.mp3" data-start="{c-0.15:.2f}" data-duration="0.45" data-track-index="{4+i%2}" data-volume="0.3"></audio>' for i, c in enumerate(C[1:]))
open("index.html", "w").write(f'''<!doctype html>
<html lang="fr">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #0b0b0d; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
      <div id="abdos" data-composition-id="abdos" data-composition-src="compositions/abdos.html" data-start="0" data-duration="{D}" data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920"></div>
{aud}
      <audio id="music" class="clip" src="assets/music/bed.mp3" data-start="0" data-duration="{D}" data-track-index="3" data-volume="0.14"></audio>{sfx}{tapx}{dingx}
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
''')
print(W, "D", D)

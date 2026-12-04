# Génère index.html + compositions/captions.html + compositions/overlay.html
# à partir de captions.txt et des temps des mots (whisper).
#   guide : python3 tools/build.py guide   (voix d'origine comme repère, temps de l'enregistrement)
#   voix  : python3 tools/build.py voice   (build/voice_words.json + build/warp.json produits par tools/voice.py)
import json, re, sys, difflib, html, os

MODE = sys.argv[1] if len(sys.argv) > 1 else "guide"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INTRO = 1.3          # gros plan d'ouverture (début du réel absent de l'enregistrement)
REC0 = 0.9           # début de assets/base.mp4 dans l'enregistrement
REC_END = 77.73      # fin du réel dans l'enregistrement

NUM = {"2": "deux", "3": "trois", "4": "quatre", "5": "cinq", "6": "six", "7": "sept", "8": "huit", "9": "neuf",
       "10": "dix", "12": "douze", "15": "quinze", "17": "dix sept", "22": "vingt deux", "25": "vingt cinq",
       "30": "trente", "31": "trente et un", "1": "un", "0": "zéro", "11": "onze", "13": "treize", "14": "quatorze",
       "16": "seize", "18": "dix huit", "20": "vingt", "21": "vingt et un", "24": "vingt quatre"}


def norm_tokens(w):
    w = w.lower().replace("’", "'")
    w = w.replace("%", " pour cent ").replace(",", " virgule ") if re.search(r"\d", w) else w
    w = re.sub(r"(\d+)", lambda m: " " + NUM.get(m.group(1), m.group(1)) + " ", w)
    w = re.sub(r"[^\w' -]", " ", w).replace("-", " ").replace("'", " ")
    return [t for t in w.split() if t]


# ---------- warp : temps de l'enregistrement -> temps du film ----------
if MODE == "guide":
    ANCH = [(REC0, INTRO), (REC_END, REC_END - REC0 + INTRO)]
else:
    ANCH = [tuple(a) for a in json.load(open(f"{ROOT}/build/warp.json"))["anchors"]]


def T(rec):
    a = ANCH
    if rec <= a[0][0]: return a[0][1] + rec - a[0][0]
    for (r0, f0), (r1, f1) in zip(a, a[1:]):
        if rec <= r1: return f0 + (rec - r0) * (f1 - f0) / (r1 - r0)
    return a[-1][1] + rec - a[-1][0]


DUR = round(T(REC_END), 3)
if MODE != "guide": INTRO = round(T(REC0), 3)   # gros plan jusqu'au début de base_voice.mp4

# ---------- groupes de sous-titres ----------
groups = []
for line in open(f"{ROOT}/captions.txt", encoding="utf-8"):
    line = line.strip()
    if not line or line.startswith("#"): continue
    toks, box = [], 0
    for m in re.finditer(r"\[([^\]]+)\]|(\S+)", line):
        if m.group(1):
            box += 1
            for w in m.group(1).split(): toks.append({"w": w, "box": box})
        else:
            toks.append({"w": m.group(2), "box": 0})
    groups.append(toks)

# ---------- temps des mots ----------
if MODE == "guide":
    W = json.load(open(f"{ROOT}/../ref_dl/f/words.json"))
    W = [dict(w=x["w"], s=T(x["s"]), e=T(x["e"])) for x in W]
    W = [dict(w=w, s=0.12 + i * 0.27, e=0.36 + i * 0.27) for i, w in enumerate("Ton biceps peut grossir".split())] + W
else:
    W = json.load(open(f"{ROOT}/build/voice_words.json"))

cap_sub, cap_idx = [], []
flat = [t for g in groups for t in g]
for i, t in enumerate(flat):
    for s in norm_tokens(t["w"]): cap_sub.append(s); cap_idx.append(i)
w_sub, w_idx = [], []
for j, x in enumerate(W):
    for s in norm_tokens(x["w"]): w_sub.append(s); w_idx.append(j)
times = [None] * len(flat)
ends = [None] * len(flat)
sm = difflib.SequenceMatcher(a=cap_sub, b=w_sub, autojunk=False)
for blk in sm.get_matching_blocks():
    for k in range(blk.size):
        ci, wj = cap_idx[blk.a + k], w_idx[blk.b + k]
        if times[ci] is None: times[ci] = W[wj]["s"]
        ends[ci] = W[wj]["e"]
# interpolation des mots non trouvés
known = [i for i, t in enumerate(times) if t is not None]
for i in range(len(flat)):
    if times[i] is None:
        p = max([k for k in known if k < i], default=None); n = min([k for k in known if k > i], default=None)
        if p is None: times[i] = times[n] - 0.3 * (n - i)
        elif n is None: times[i] = (ends[p] or times[p]) + 0.3 * (i - p)
        else: times[i] = times[p] + (times[n] - times[p]) * (i - p) / (n - p)
        ends[i] = times[i] + 0.25
miss = [flat[i]["w"] for i in range(len(flat)) if i not in known]
print("mots non alignés:", len(miss), miss[:20])
for i, t in enumerate(flat): t["t"] = round(times[i], 3); t["e"] = round(ends[i], 3)
# un encadré apparaît d'un bloc : temps du premier mot
for g in groups:
    for b in {t["box"] for t in g if t["box"]}:
        t0 = min(t["t"] for t in g if t["box"] == b)
        for t in g:
            if t["box"] == b: t["t"] = t0

# fenêtres des groupes
for k, g in enumerate(groups):
    st = g[0]["t"]
    last_end = max(t["e"] for t in g)
    nxt = groups[k + 1][0]["t"] if k + 1 < len(groups) else DUR
    en = nxt if nxt - last_end < 1.2 else last_end + 0.6
    g_meta = {"s": round(max(0, st - 0.02), 3), "d": round(min(en, DUR) - max(0, st - 0.02), 3)}
    g.insert(0, g_meta)


def F(x): return f"{x:.3f}".rstrip("0").rstrip(".")


# ---------- captions.html ----------
cap_html, tl = [], []
for k, g in enumerate(groups):
    meta, toks = g[0], g[1:]
    parts, i = [], 0
    while i < len(toks):
        t = toks[i]
        if t["box"]:
            b = t["box"]; ws = []
            while i < len(toks) and toks[i]["box"] == b: ws.append(toks[i]); i += 1
            bid = f"g{k}b{b}"
            parts.append(f'<span class="box" id="{bid}"><i class="hd tl"></i>{" ".join(html.escape(x["w"]) for x in ws)}<i class="hd br"></i></span>')
            tl.append(f'tl.set("#{bid}",{{opacity:1}},{F(ws[0]["t"] - meta["s"] + meta["s"])});')
        else:
            wid = f"g{k}w{i}"
            parts.append(f'<span class="w" id="{wid}">{html.escape(t["w"])}</span>')
            tl.append(f'tl.set("#{wid}",{{opacity:1}},{F(t["t"])});')
            nxt = next((x["t"] for x in toks[i + 1:] if x["t"] > t["t"]), None)
            if nxt is not None: tl.append(f'tl.set("#{wid}",{{color:"#a9a39f"}},{F(nxt)});')
            i += 1
    cap_html.append(f'<div class="grp clip" id="g{k}" data-start="{F(meta["s"])}" data-duration="{F(meta["d"])}" data-track-index="0">{"".join(parts)}</div>')

open(f"{ROOT}/compositions/captions.html", "w").write(f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    .grp {{ position: absolute; left: 110px; top: 133px; width: 860px; display: flex; flex-wrap: wrap; justify-content: center;
      column-gap: 19px; font-family: "Poppins", sans-serif; font-weight: 700; font-size: 66px; line-height: 89px; color: #fff;
      letter-spacing: -0.005em; text-shadow: 0 2px 6px rgba(0,0,0,.35); white-space: nowrap; }}
    .w, .box {{ opacity: 0; }}
    .box {{ position: relative; padding: 0 12px; outline: 2.5px solid #4669dd; outline-offset: -2px; color: #fff; }}
    .hd {{ position: absolute; width: 19px; height: 19px; border-radius: 50%; background: #3868ea; border: 2.5px solid #fff; box-sizing: border-box; }}
    .hd.tl {{ left: -9px; top: -9px; }} .hd.br {{ right: -9px; bottom: -9px; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="1080" data-height="1920" data-layout-allow-overflow>
    {chr(10).join(cap_html)}
  </div>
  <script>
    (function () {{
      document.querySelectorAll("#root .grp > span").forEach(function (el) {{
        var w = el.offsetWidth; if (w > 860) el.style.fontSize = (66 * 860 / w).toFixed(1) + "px";
      }});
      var tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + x for x in tl).strip()}
      window.__timelines["captions"] = tl;
    }})();
  </script>
</template>
""")

# ---------- overlay.html (éléments sous l'interface IG, refaits) ----------
X = 96  # décalage 888 -> 1080
ts = {"hook_end": T(3.8), "src1": (T(22.4), T(28.0)), "src2": (T(58.6), T(62.4)), "label": (T(62.8), T(71.13)),
      "timer": (T(64.53), T(71.13)), "bubble": T(73.75), "pill": T(74.4), "sub": T(75.0)}
cd = []
t0, t1 = ts["timer"]; n = int((t1 - t0) * 30)
for f in range(0, n, 2):     # compte à rebours accéléré 2:14 -> 1:30
    sec = round(134 - 44 * f / n)
    cd.append(f'tl.set("#tval",{{textContent:"{sec // 60}:{sec % 60:02d}"}},{F(t0 + f / 30)});')
word = "CHANGEMENT"
typing = [f'tl.set("#bword",{{textContent:"{word[:k]}"}},{F(ts["bubble"] + 0.25 + k * 0.07)});' for k in range(1, len(word) + 1)]
open(f"{ROOT}/compositions/overlay.html", "w").write(f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; font-family: "Poppins", sans-serif; }}
    .a {{ position: absolute; }}
    #hook {{ left: 0; top: 1520px; width: 1080px; text-align: center; }}
    #hook1 {{ font-weight: 900; font-size: 79px; line-height: 100px; color: #fff; letter-spacing: 0.01em; }}
    #hook2 {{ font-weight: 800; font-size: 43px; line-height: 60px; color: #e3b04b; letter-spacing: 0.06em; }}
    .src {{ left: 0; top: 1547px; width: 1080px; text-align: center; font-weight: 600; font-size: 19.7px; color: #77706b; }}
    #label {{ left: {X + 662}px; top: 1366px; font-weight: 800; font-size: 25px; color: #fff; letter-spacing: 0.06em; }}
    #timer {{ left: {X + 628}px; top: 1444px; width: 226px; height: 108px; border-radius: 16px; background: linear-gradient(#f4efea, #e4ddd6);
      border: 4px solid #c8463d; box-shadow: 0 6px 16px rgba(0,0,0,.35); display: flex; align-items: center; justify-content: center; }}
    #tval {{ font-weight: 800; font-size: 64px; color: #c23a31; letter-spacing: 0.01em; }}
    #bubble {{ left: 256px; top: 480px; width: 586px; height: 117px; border-radius: 22px; background: #efe9e3; text-align: center; }}
    #bubble::after {{ content: ""; position: absolute; left: 62px; top: 112px; border: 15px solid transparent; border-top: 24px solid #efe9e3; border-bottom: 0; }}
    #bsmall {{ position: absolute; left: 0; top: 10px; width: 100%; font-weight: 600; font-size: 21px; color: #6b6560; }}
    #bword {{ position: absolute; left: 0; top: 40px; width: 100%; font-weight: 800; font-size: 50px; line-height: 70px; color: #1d1a17; letter-spacing: 0.03em; }}
    #pill {{ left: {X + 178}px; top: 1395px; width: 544px; height: 95px; border-radius: 48px; background: linear-gradient(#f3c75a, #d9a53a);
      box-shadow: 0 8px 22px rgba(0,0,0,.4); display: flex; align-items: center; justify-content: center;
      font-weight: 800; font-size: 34px; color: #3a2a10; letter-spacing: 0.01em; white-space: nowrap; }}
    #sub {{ left: 0; top: 1530px; width: 1080px; text-align: center; font-weight: 700; font-size: 26px; color: #6e6762; }}
  </style>
  <div id="root" data-composition-id="overlay" data-width="1080" data-height="1920">
    <div id="hook" class="a clip" data-start="0" data-duration="{F(ts['hook_end'])}" data-track-index="0">
      <div id="hook1" data-var-text="BICEPS PRESQUE ×2">BICEPS PRESQUE ×2</div>
      <div id="hook2">EN TE REPOSANT MOINS</div>
    </div>
    <div id="src1" class="a src clip" data-start="{F(ts['src1'][0])}" data-duration="{F(ts['src1'][1] - ts['src1'][0])}" data-track-index="1">Stragier et al., Eur J Appl Physiol, 2019 · 31 débutants, 12 semaines</div>
    <div id="src2" class="a src clip" data-start="{F(ts['src2'][0])}" data-duration="{F(ts['src2'][1] - ts['src2'][0])}" data-track-index="1">Stragier et al., Eur J Appl Physiol, 2019 · 31 débutants, 12 semaines</div>
    <div id="label" class="a clip" data-start="{F(ts['label'][0])}" data-duration="{F(ts['label'][1] - ts['label'][0])}" data-track-index="2">SÉRIE 3 / 8</div>
    <div id="timer" class="a clip" data-start="{F(t0)}" data-duration="{F(t1 - t0)}" data-track-index="3"><span id="tval">2:14</span></div>
    <div id="bubble" class="a clip" data-start="{F(ts['bubble'])}" data-duration="{F(DUR - ts['bubble'])}" data-track-index="4">
      <div id="bsmall">Commente</div><div id="bword"></div>
    </div>
    <div id="pill" class="a clip" data-start="{F(ts['pill'] - 0.07)}" data-duration="{F(DUR - ts['pill'] + 0.07)}" data-track-index="5"><span id="ptxt">COMMENTE « CHANGEMENT »</span></div>
    <div id="sub" class="a clip" data-start="{F(ts['sub'])}" data-duration="{F(DUR - ts['sub'])}" data-track-index="6">si tu veux changer physiquement</div>
  </div>
  <script>
    (function () {{
      var tl = gsap.timeline({{ paused: true }});
      tl.from("#hook1", {{ scale: 0.85, opacity: 0, duration: 0.25, ease: "back.out(2)" }}, 0.05);
      tl.from("#hook2", {{ y: 14, opacity: 0, duration: 0.25, ease: "power2.out" }}, 0.2);
      tl.from("#tval", {{ scale: 0.6, duration: 0.2, ease: "back.out(2)" }}, {F(t0)});
      {chr(10).join("      " + x for x in cd).strip()}
      {chr(10).join("      " + x for x in typing).strip()}
      tl.from("#ptxt", {{ scale: 0.7, opacity: 0, duration: 0.25, ease: "back.out(2)" }}, {F(ts['pill'])});
      tl.from("#sub", {{ opacity: 0, duration: 0.25 }}, {F(ts['sub'])});
      window.__timelines["overlay"] = tl;
    }})();
  </script>
</template>
""")

# ---------- index.html ----------
base = "assets/base.mp4" if MODE == "guide" else "assets/base_voice.mp4"
audio = ('<audio id="guide" class="clip" src="assets/guide.m4a" data-start="{0}" data-duration="{1}" data-media-start="0" data-track-index="5" data-volume="1"></audio>'
         .format(F(INTRO - REC0), F(DUR - (INTRO - REC0)))) if MODE == "guide" else \
        f'<audio id="voice" class="clip" src="assets/voice.m4a" data-start="0" data-duration="{F(DUR)}" data-track-index="5" data-volume="1"></audio>'
open(f"{ROOT}/index.html", "w").write(f"""<!doctype html>
<html lang="fr">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
      video {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
      #intro {{ transform-origin: 360px 700px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{F(DUR)}" data-width="1080" data-height="1920">
      <video id="intro" class="clip" src="{base}" muted playsinline data-start="0" data-duration="{F(INTRO)}" data-media-start="0" data-track-index="0"></video>
      <video id="base" class="clip" src="{base}" muted playsinline data-start="{F(INTRO)}" data-duration="{F(DUR - INTRO)}" data-media-start="0" data-track-index="0"></video>
      <div id="ov" data-composition-id="overlay" data-composition-src="compositions/overlay.html" data-start="0" data-duration="{F(DUR)}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:2"></div>
      <div id="cap" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{F(DUR)}" data-track-index="2" data-track-kind="captions" data-width="1080" data-height="1920" style="z-index:3"></div>
      {audio}
    </div>
    <script>
      var tl = gsap.timeline({{ paused: true }});
      tl.fromTo("#intro", {{ scale: 2.3 }}, {{ scale: 2.15, duration: {F(INTRO)}, ease: "none" }}, 0);
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
""")
print("durée", DUR, "groupes", len(groups))

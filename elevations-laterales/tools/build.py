# Montage « élévation latérale haltère vs poulie » calé sur la réf (boucle réf 1.2 → 11.6 s).
# usage: python3 tools/build.py out.mp4   (depuis elevations-laterales/)
import sys, json, subprocess, re, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FPS = 30; T0, T1 = 1.2, 11.6; N = int(round((T1 - T0) * FPS))
W, H, HH = 1080, 1920, 960
K = 1080 / 888  # échelle réf (888 px) -> sortie

# ---------- assets ----------
cap = cv2.VideoCapture("sw/haltere_rep2_96.mp4"); CF = []
while True:
    ok, f = cap.read()
    if not ok: break
    CF.append(f)
CFPS = 96.0; cw, ch = CF[0].shape[1], CF[0].shape[0]
def fit_like_clip(img):  # image -> géométrie du clip (cover + crop centre, comme le générateur)
    sc = max(cw / img.shape[1], ch / img.shape[0]); r = cv2.resize(img, (int(round(img.shape[1] * sc)), int(round(img.shape[0] * sc))), interpolation=cv2.INTER_AREA)
    y = (r.shape[0] - ch) // 2; x = (r.shape[1] - cw) // 2; return r[y:y + ch, x:x + cw]
EC_H = cv2.imread("sw/ecorche_haltere.png")
def paint(img, mask_path, ells, col):  # deltoïdes peints (texture gardée), limités au corps
    m = np.zeros(img.shape[:2], np.float32)
    for c, ax, an in ells: cv2.ellipse(m, c, ax, an, 0, 360, 1, -1)
    body = cv2.erode(cv2.imread(mask_path, 0).astype(np.float32) / 255, np.ones((5, 5)))
    m = (cv2.GaussianBlur(m, (0, 0), 5) * body)[..., None]
    l = np.clip(img.astype(np.float32).mean(2, keepdims=True) / 255 * 1.5, 0, 1)
    return np.clip(img * (1 - m) + (np.array(col, np.float32) * (0.45 + 0.75 * l)) * m, 0, 255).astype(np.uint8)
EC_H = fit_like_clip(paint(EC_H, "sw/ecorche_haltere_mask.png", [((398, 428), (36, 44), -25), ((556, 436), (20, 36), 10)], (120, 104, 92)))
# poulie : clip Wan Animate (mouvement réf 6.0-8.2 s) + écorché pose de repos (= frame 52)
cap = cv2.VideoCapture("clips/poulie_animate2_96.mp4"); BF = []
while True:
    r, f = cap.read()
    if not r: break
    BF.append(cv2.resize(f[62:658, 25:696], (1080, 960), interpolation=cv2.INTER_LANCZOS4))
P_B = BF[-1]; EC_B = cv2.imread("sw/ecorche_poulie2.png")
# lecture continue du clip (= mouvement réel de la réf) calée sur chaque rep ; repos = fondus lents
PREPS = [(1.25, 1.85), (6.99, 7.67), (9.52, 10.17), (11.65, 12.25)]  # décollage / retour bras (réf, bras de travail)
KL, KD, KA, KB = 24, 39, 7, 52  # 7 et 52 = seules images immobiles du clip  # clip : décollage, retour, début/fin de rep jouée
def bget(u):
    x = min(max(u, 0), 52) / 52 * (len(BF) - 1); i = int(x); f = x - i
    if f < 0.02 or i + 1 >= len(BF): return BF[i]
    return cv2.addWeighted(BF[i], 1 - f, BF[i + 1], f, 0)
PDIR = [1, 1, -1, 1]  # sens de lecture par rep (montée/descente symétriques) : enchaînement sans transition
def _span(l, d, dr=1):
    sp = (KD - KL) / (d - l)  # frames clip / s
    if dr > 0: return l - (KL - KA) / sp, d + (KB - KD) / sp, sp
    return l - (KB - KD) / sp, d + (KL - KA) / sp, sp
# sous l'écorché : la pose glisse de 52 vers 7 (flux optique), invisible
_g = lambda im: cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
FL = cv2.calcOpticalFlowFarneback(_g(bget(KA)), _g(BF[-1]), None, 0.5, 5, 41, 5, 7, 1.5, 0)
_gx, _gy = np.meshgrid(np.arange(1080, dtype=np.float32), np.arange(960, dtype=np.float32))
def fwarp(im, s): return cv2.remap(im, _gx + FL[..., 0] * (1 - s), _gy + FL[..., 1] * (1 - s), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
def morph_s(tr): return sstep((tr - 2.70) / 2.6)
def bot_frame(tr):
    for (l, d), dr in zip(PREPS, PDIR):
        t0, t1, sp = _span(l, d, dr)
        if t0 <= tr <= t1:
            ts = np.linspace(t0, t1, 600); r = 0.22
            w = np.array([sstep((x - t0) / r) * sstep((t1 - x) / r) for x in ts]); cw = np.concatenate([[0], np.cumsum((w[1:] + w[:-1]) / 2)]); cw /= cw[-1]
            u = float(np.interp(tr, ts, cw))
            return bget(KA + (KB - KA) * u) if dr > 0 else bget(KB - (KB - KA) * u)
    if 2.30 <= tr <= 5.90:
        q = sstep((tr - 4.9) / 0.5)
        f = fwarp(BF[-1], morph_s(tr)) if morph_s(tr) < 1 else bget(KA)
        return cv2.addWeighted(f, 1 - q, bget(KA), q, 0) if 0 < q < 1 else (bget(KA) if q >= 1 else f)
    # repos : image immobile de fin de la rep précédente
    prev = [(t1, dr) for (l, d), dr in zip(PREPS, PDIR) for t0, t1, sp in [_span(l, d, dr)] if t1 <= tr]
    if not prev: return bget(KB if PDIR[-1] > 0 else KA)
    if prev[-1][0] < 5.90 <= tr: return bget(KA)  # après l'écorché : pose 7
    return bget(KB if prev[-1][1] > 0 else KA)

# deltoïde (épaule côté poignée = gauche image) : masque vert lumineux
def delto_mask(shape):
    m = np.zeros(shape[:2], np.float32)
    cv2.ellipse(m, (452, 498), (58, 80), 15, 0, 360, 1, -1)
    body = cv2.imread("sw/poulie_mask2.png", 0).astype(np.float32) / 255
    body = cv2.erode(body, np.ones((5, 5)))
    return cv2.GaussianBlur(m, (0, 0), 5) * body
DM = DM0 = delto_mask(P_B.shape)
def green_delto(img, a):
    if a <= 0: return img
    g = img.astype(np.float32); lum = g.mean(2, keepdims=True) / 255
    l = np.clip((lum[..., 0] - 0.25) * 1.9, 0, 1)
    tint = np.dstack([10 + 110 * l, 70 + 185 * l, 15 + 100 * l])  # BGR vert fluo, texture gardée
    glow = cv2.GaussianBlur(DM, (0, 0), 14)[..., None] * np.array([40, 255, 60], np.float32) * 0.2
    m = (DM * a)[..., None]
    out = g * (1 - m) + tint * m + glow * a
    return np.clip(out, 0, 255).astype(np.uint8)

# ---------- temps / mapping clip haltère ----------
def sstep(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
REPS = [(0.55, 1.40, 1.55, 2.40), (6.45, 7.25, 7.40, 8.60), (8.80, 9.75, 9.85, 10.80), (10.95, 11.80, 11.95, 12.80)]  # mesurés sur le mouvement réel du bras (réf)
CR, CT, CFa, CE = 1.15, 1.75, 2.35, 3.10  # clip : début montée, haut, début descente, fin
CEND = (len(CF) - 1) / CFPS
def cget(t):  # mélange des 2 images voisines : lecture lente sans saccade
    x = min(max(t, 0), CEND) * CFPS; i = int(x); f = x - i
    if f < 0.02 or i + 1 >= len(CF): return CF[i]
    return cv2.addWeighted(CF[i], 1 - f, CF[i + 1], f, 0)
# hauteur réelle du bras (pose mediapipe, tools/arm_height.py) : réf → frame du clip à la même hauteur
def _load(f):
    d = [r for r in json.load(open(f)) if r[1] is not None]; return np.array([r[0] for r in d]), np.array([r[1] for r in d])
HRt, HRv = _load("top_height_ref.json")
HRv = np.convolve(np.pad(HRv, 3, mode="edge"), np.exp(-np.arange(-3, 4) ** 2 / 4.5) / np.exp(-np.arange(-3, 4) ** 2 / 4.5).sum(), "valid")
HCt, HCv = _load("top_height_clip.json")
_m = (HCt >= 0.9) & (HCt <= 1.88)  # montée du clip uniquement (rejouée à l'envers pour la descente)
HCt, HCv = HCt[_m], np.maximum.accumulate(HCv[_m])
TREPS = [(1.00, 1.45, 2.13), (6.67, 7.27, 7.96), (9.12, 9.76, 10.37), (11.40, 11.85, 12.53)]  # début / sommet / fin (bras réf)
CREST = 1.08  # clip : dernière image immobile avant montée
def top_frame(tr):
    for a, p, b in TREPS:  # trajectoire en cloche : départ doux, ralenti au sommet, retour doux
        if a <= tr <= b:
            cp = float(np.interp(float(np.interp(p, HRt, HRv)), HCv, HCt))
            u = sstep((tr - a) / (p - a)) if tr < p else 1 - sstep((tr - p) / (b - p))
            return cget(CREST + (cp - CREST) * u), min(max((float(np.interp(tr, HRt, HRv)) + 0.96) / 0.60, 0), 1)
    # repos vivant : léger balancement dans les images de repos, vitesse nulle aux raccords
    e = max([b for a, p, b in TREPS if b <= tr] + [TREPS[-1][2] - 10.4]); s0 = min([a for a, p, b in TREPS if a >= tr] + [TREPS[0][0] + 10.4])
    dur = s0 - e; A = min(0.5, 0.3 * dur / np.pi)
    return cget(CREST - A * np.sin(np.pi * (tr - e) / dur) ** 2), 0.0

def ana_alpha(tr):  # passage écorché (réf : fondu 2.25-2.65 puis 5.45-5.85)
    return sstep((tr - 2.25) / 0.4) * (1 - sstep((tr - 5.45) / 0.4))
def delto_alpha(tr):
    return sstep((tr - 2.10) / 0.25) * (1 - sstep((tr - 5.70) / 0.3))

# ---------- jauge bas : données réf nettoyées ----------
G = json.load(open("gauge_raw.json"))
def pnum(s):
    v = [int(x) for x in re.findall(r"\d+", s) if int(x) <= 100]
    return v[-1] if v else None
bt = np.array([r["t"] for r in G]); by = np.array([r["bot"]["y"] for r in G], float)
bp = np.array([pnum(r["bot"]["txt"]) if pnum(r["bot"]["txt"]) is not None else np.nan for r in G], float)
bp[bp < 45] = np.nan; ok = ~np.isnan(bp); bp = np.interp(bt, bt[ok], bp[ok])
def bot_state(tr):
    i = int(np.argmin(np.abs(bt - tr)))
    idx = int(round((1327 - by[i]) / (492 / 15))); return max(0, min(15, idx)), int(round(bp[i]))

# ---------- profils de remplissage des barres (mesurés sur la réf) ----------
ref = np.array(Image.open("/tmp/claude-0/s/389469474022/scratchpad/ref/f30.png").convert("RGB")).astype(int)
def profile(y0, y1):
    out = []
    for k in range(16):
        yc = int(round(y1 - k * (y1 - y0) / 15)); row = ref[yc - 3:yc + 4, 58:129]
        g = ((row[..., 1] > row[..., 0] + 30) & (row[..., 1] > 80)).any(0)
        out.append(max(g.mean(), 0.12))
    return out
PT = profile(261, 752); PB = profile(846, 1338)
PB = [p if p > 0.15 else 0.6 for p in PB]

FONT = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf", int(30 * K))
def gauge(layer, y0, y1, prof, idx, pct, red, redbase=True):
    d = ImageDraw.Draw(layer); x0, x1 = int(58 * K), int(129 * K); bh = int(22 * K)
    glow = Image.new("RGBA", layer.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
    for k in range(16):
        yc = (y1 - k * (y1 - y0) / 15) * K; ya, yb = int(yc - bh / 2), int(yc + bh / 2)
        d.rectangle([x0, ya, x1, yb], fill=(38, 38, 42, 235))
        fw = int(x0 + (x1 - x0) * prof[k])
        if k == 0 and redbase: d.rectangle([x0, ya, fw, yb], fill=(150, 30, 25, 255))
        else: d.rectangle([x0, ya, fw, yb], fill=(36, 160, 62, 255))
        if k == idx:
            col = (255, 120, 105, 255) if red else (160, 240, 170, 255)
            d.rectangle([x0, ya, x1 if not red else fw, yb], fill=col)
            gd.rectangle([x0 - 6, ya - 6, (x1 if not red else fw) + 6, yb + 6], fill=col[:3] + (150,))
            tc = (255, 95, 80, 255) if red else (60, 220, 90, 255)
            d.text((x1 + int(9 * K), yc), f"{pct}%", font=FONT, fill=tc, anchor="lm")
    layer.alpha_composite(glow.filter(ImageFilter.GaussianBlur(9)))
    layer.alpha_composite(Image.new("RGBA", layer.size, (0, 0, 0, 0)))

def crop_half(img, y0, sc=1.0):
    # y0 = ligne source en haut du cadre ; sc<1 = dézoom, côtés remplis par fond flou assombri
    s = W * sc / img.shape[1]; r = cv2.resize(img, (int(W * sc), int(round(img.shape[0] * s))), interpolation=cv2.INTER_LANCZOS4)
    y = int(y0 * s); part = r[y:y + HH]
    if part.shape[0] < HH: part = np.vstack([part, np.repeat(part[-1:], HH - part.shape[0], 0)])
    if sc >= 1: return part
    s2 = W / img.shape[1]; bg = cv2.resize(img, (W, int(round(img.shape[0] * s2))))[int(y0 * s2):int(y0 * s2) + HH]
    if bg.shape[0] < HH: bg = np.vstack([bg, np.repeat(bg[-1:], HH - bg.shape[0], 0)])
    bg = (cv2.GaussianBlur(bg, (0, 0), 30) * 0.55).astype(np.uint8)
    x = (W - part.shape[1]) // 2; m = np.ones(part.shape[:2], np.float32)
    f = 40; ramp = np.linspace(0, 1, f); m[:, :f] *= ramp; m[:, -f:] *= ramp[::-1]; m = m[..., None]
    bg[:, x:x + part.shape[1]] = (part * m + bg[:, x:x + part.shape[1]] * (1 - m)).astype(np.uint8); return bg

out = sys.argv[1]
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-stream_loop", "-1", "-i", "../ne-pas-faire-muscle/assets/music/beat.mp3", "-t", f"{N / FPS:.3f}",
                      "-filter:a", "volume=0.5,afade=t=out:st=%.2f:d=0.4" % (N / FPS - 0.4), "-c:v", "libx264", "-crf", "16",
                      "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", out], stdin=subprocess.PIPE)
for i in range(N):
    tr = T0 + i / FPS; a = ana_alpha(tr)
    top, hgt = top_frame(tr)
    if a > 0: top = cv2.addWeighted(top, 1 - a, EC_H, a, 0)
    br = 1 + 0.006 * np.sin(2 * np.pi * tr / 3.2)  # respiration légère
    bot = bot_frame(tr)
    ecb = fwarp(EC_B, morph_s(tr)) if 2.30 <= tr <= 5.95 else EC_B
    bot = cv2.addWeighted(bot, 1 - a, ecb, a, 0) if a > 0 else bot
    DM = fwarp(DM0, morph_s(tr)) if 2.30 <= tr else DM0
    bot = green_delto(bot, delto_alpha(tr))
    frame = np.vstack([crop_half(top, 0), crop_half(bot, 0)])
    img = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pct = int(round(96 * hgt)); idx = int(round(hgt * 15))
    gauge(lay, 261, 752, PT, 0 if pct < 3 else max(1, idx), 0 if pct < 3 else pct, pct < 3)
    bi, bpct = bot_state(tr); gauge(lay, 846, 1338, PB, bi, bpct, False, False)
    img.alpha_composite(lay)
    p.stdin.write(np.array(img.convert("RGB")).tobytes())
p.stdin.close(); p.wait(); print("ok", out, N / FPS)

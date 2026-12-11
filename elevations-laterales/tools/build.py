# Montage « élévation latérale haltère vs poulie » calé sur la réf (boucle réf 1.2 → 11.6 s).
# usage: python3 tools/build.py out.mp4   (depuis elevations-laterales/)
import sys, json, subprocess, re, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FPS = 30; LOOP = 10.29  # vraie période de la réf (rep 4 = rep 1 + 10.29 s, mesuré)
T0 = 1.245; T1 = T0 + LOOP; N = int(round(LOOP * FPS))  # départ = 1re image du clip A
W, H, HH = 1080, 1920, 960
K = 1080 / 888  # échelle réf (888 px) -> sortie

# ---------- assets ----------
# haut : clip Wan Animate (mouvement réf 6.35-8.35 s) + vrai visage (swap.py) + Real-ESRGAN, 96 i/s
cap = cv2.VideoCapture("sw/haltere_hd_96.mp4"); CF = []
while True:
    ok, f = cap.read()
    if not ok: break
    CF.append(f)
EC_H = cv2.imread("sw/ecorche_haltere2.png")  # écorché pose repos (= frame 48 du clip)
def paint(img, mask_path, ells, col):  # deltoïdes peints (texture gardée), limités au corps
    m = np.zeros(img.shape[:2], np.float32)
    for c, ax, an in ells: cv2.ellipse(m, c, ax, an, 0, 360, 1, -1)
    body = cv2.erode(cv2.imread(mask_path, 0).astype(np.float32) / 255, np.ones((5, 5)))
    m = (cv2.GaussianBlur(m, (0, 0), 5) * body)[..., None]
    l = np.clip(img.astype(np.float32).mean(2, keepdims=True) / 255 * 1.5, 0, 1)
    return np.clip(img * (1 - m) + (np.array(col, np.float32) * (0.45 + 0.75 * l)) * m, 0, 255).astype(np.uint8)
def poly(o, pts): return np.array([(o[0] + x / 2, o[1] + y / 2) for x, y in pts], np.int32)
def shape_mask(shape, polys, body_path):  # deltoïde : forme réelle du muscle, bord net (comme réf)
    m = np.zeros(shape[:2], np.float32)
    for p in polys: cv2.fillPoly(m, [p], 1)
    m = cv2.GaussianBlur(m, (0, 0), 1.6)
    body = cv2.erode(cv2.imread(body_path, 0).astype(np.float32) / 255, np.ones((3, 3)))
    return m * body
def tint(img, m, col, a=1.0):  # couleur réf, fibres et ombrage gardés (luminance relative)
    g = img.astype(np.float32); lum = g.mean(2)
    mu = (lum * m).sum() / max(m.sum(), 1); r = np.clip(lum / mu, 0.3, 1.8) ** 1.4
    out = np.array(col, np.float32) * r[..., None]
    mm = (m * a)[..., None]
    return np.clip(g * (1 - mm) + out * mm, 0, 255).astype(np.uint8)
DH = shape_mask(EC_H.shape, [poly((330, 260), [(262, 150), (205, 168), (165, 210), (148, 265), (158, 318), (200, 362), (240, 380), (285, 330), (318, 298), (335, 250), (330, 200), (300, 172)]),
                             poly((440, 260), [(405, 178), (470, 205), (505, 250), (515, 310), (505, 360), (490, 380), (465, 320), (450, 262), (428, 210)])], "sw/ecorche_haltere2_mask.png")
EC_H = tint(EC_H, DH, (66, 54, 55))
# poulie : clip Wan Animate (mouvement réf 6.0-8.2 s) + écorché pose de repos (= frame 52)
cap = cv2.VideoCapture("clips/poulie_hd_96.mp4"); BF = []  # Real-ESRGAN (tools/upscale.py) + interpolation 96 i/s
while True:
    r, f = cap.read()
    if not r: break
    BF.append(f)
P_B = BF[-1]; EC_B = cv2.imread("sw/ecorche_poulie2.png")
# lecture continue du clip (= mouvement réel de la réf) calée sur chaque rep ; repos = fondus lents
PREPS = [(1.25, 1.85), (6.99, 7.67), (9.52, 10.17), (11.65, 12.25)]  # décollage / retour bras (réf, bras de travail)
KL, KD, KA, KB = 24, 39, 17, 52  # 17 = bras déjà posé (-0.92, 7 = -0.84 remontait en fin de rep 3) ; 52 = fin descente  # clip : décollage, retour, début/fin de rep jouée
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
from scipy.interpolate import PchipInterpolator
def make_player(get, KA_, KB_, KEYF, DIRS_, R_=0.16):
    """reps calées sur 7 points de passage du bras (réf ↔ clip, keys json), vitesse du clip conservée entre les points"""
    K = json.load(open(KEYF)); C = K["clip"]; REF = K["ref"] + [[x + 10.4 for x in K["ref"][0]]]  # rep 4 = rep 1 (boucle)
    reps = []
    for R, dr in zip(REF, DIRS_):
        if dr > 0: ts, te, ks = R[0] - (C[0] - KA_) / 24, R[-1] + (KB_ - C[-1]) / 24, [KA_] + C + [KB_]
        else: ts, te, ks = R[0] - (KB_ - C[-1]) / 24, R[-1] + (C[0] - KA_) / 24, [KB_] + C[::-1] + [KA_]
        reps.append((ts - R_ / 2, te + R_ / 2, ts, te, PchipInterpolator([ts] + R + [te], ks)))
    fl = cv2.calcOpticalFlowFarneback(_g(get(KA_)), _g(get(KB_)), None, 0.5, 5, 41, 5, 7, 1.5, 0)
    def warp(im, s): return cv2.remap(im, _gx + fl[..., 0] * (1 - s), _gy + fl[..., 1] * (1 - s), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    def frame(tr):
        for e0, e1, ts, te, f in reps:
            if e0 <= tr <= e1:  # départ/arrivée adoucis localement (milieu du mouvement intact)
                t = ts + (tr - e0) ** 2 / (2 * R_) if tr < e0 + R_ else (te - (e1 - tr) ** 2 / (2 * R_) if tr > e1 - R_ else tr)
                return get(float(f(t)))
        if 2.30 <= tr <= 5.90:  # sous l'écorché : pose KB → KA par flux optique
            q = sstep((tr - 4.9) / 0.5); f = warp(get(KB_), morph_s(tr)) if morph_s(tr) < 1 else get(KA_)
            return cv2.addWeighted(f, 1 - q, get(KA_), q, 0) if 0 < q < 1 else (get(KA_) if q >= 1 else f)
        prev = [(r[1], dr) for r, dr in zip(reps, DIRS_) if r[1] <= tr]
        if not prev: return get(KB_ if DIRS_[-1] > 0 else KA_)
        if prev[-1][0] < 5.90 <= tr: return get(KA_)
        return get(KB_ if prev[-1][1] > 0 else KA_)
    return frame, warp
def make_player2(get, KA_, KB_, KEYF, DIRS_, R_=0.16):
    """reps calées sur les hauteurs du bras réf (rep_keys2.json) : même vitesse, même amplitude ; sommet trop haut du clip sauté (morph flux a→b)"""
    K = json.load(open(KEYF)); K = K + [dict(K[0], ref=[x + 10.4 for x in K[0]["ref"]])]
    FC = {}
    def morph(a, b, s):
        A, B = get(a), get(b)
        if (a, b) not in FC: FC[(a, b)] = (cv2.calcOpticalFlowFarneback(_g(A), _g(B), None, 0.5, 5, 41, 5, 7, 1.5, 0), cv2.calcOpticalFlowFarneback(_g(B), _g(A), None, 0.5, 5, 41, 5, 7, 1.5, 0))
        fab, fba = FC[(a, b)]
        IA = cv2.remap(A, _gx - s * fab[..., 0], _gy - s * fab[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        IB = cv2.remap(B, _gx - (1 - s) * fba[..., 0], _gy - (1 - s) * fba[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        return cv2.addWeighted(IA, 1 - s, IB, s, 0)
    reps = []
    for k, dr in zip(K, DIRS_):
        R, C, kb = k["ref"], k["clip"], k["KB"]
        if dr > 0: ts, te, ks = R[0] - (C[0] - KA_) / 24, R[-1] + (kb - C[-1]) / 24, [KA_] + C + [kb]
        else: ts, te, ks = R[0] - (kb - C[-1]) / 24, R[-1] + (C[0] - KA_) / 24, [kb] + C[::-1] + [KA_]
        a, b, sk = k["a"], k["b"], k["skip"]
        def gv(v, a=a, b=b, sk=sk):
            if not sk or v <= a: return get(v)
            if v >= a + 1: return get(v + b - a - 1)
            return morph(a, b, sstep(v - a))
        reps.append((ts - R_ / 2, te + R_ / 2, ts, te, PchipInterpolator([ts] + R + [te], ks), gv))
    fl = cv2.calcOpticalFlowFarneback(_g(get(KA_)), _g(get(KB_)), None, 0.5, 5, 41, 5, 7, 1.5, 0)
    def warp(im, s): return cv2.remap(im, _gx + fl[..., 0] * (1 - s), _gy + fl[..., 1] * (1 - s), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    def frame(tr):
        for e0, e1, ts, te, f, gv in reps:
            if e0 <= tr <= e1:
                t = ts + (tr - e0) ** 2 / (2 * R_) if tr < e0 + R_ else (te - (e1 - tr) ** 2 / (2 * R_) if tr > e1 - R_ else tr)
                return gv(float(f(t)))
        if 2.30 <= tr <= 5.90:
            q = sstep((tr - 4.9) / 0.5); f = warp(get(KB_), morph_s(tr)) if morph_s(tr) < 1 else get(KA_)
            return cv2.addWeighted(f, 1 - q, get(KA_), q, 0) if 0 < q < 1 else (get(KA_) if q >= 1 else f)
        prev = [(r[1], dr) for r, dr in zip(reps, DIRS_) if r[1] <= tr]
        if not prev: return get(KB_ if DIRS_[-1] > 0 else KA_)
        if prev[-1][0] < 5.90 <= tr: return get(KA_)
        return get(KB_ if prev[-1][1] > 0 else KA_)
    return frame, warp
def make_player3(get, KA_, KB_, KEYF, R_=0.16):
    """reps calées sur les hauteurs réf (rep_keys3) : montée du clip puis même montée à l'envers → amplitude + vitesse réf, sans fondu ; repos = KA"""
    K = json.load(open(KEYF)); K = K + [dict(K[0], ref=[x + 10.4 for x in K[0]["ref"]])]
    reps = []
    for k in K:
        R, C = k["ref"], k["clip"]
        ts, te = R[0] - abs(C[0] - KA_) / 24, R[-1] + abs(C[-1] - KA_) / 24
        reps.append((ts - R_ / 2, te + R_ / 2, ts, te, PchipInterpolator([ts] + R + [te], [KA_] + C + [KA_])))
    fl = cv2.calcOpticalFlowFarneback(_g(get(KA_)), _g(get(KB_)), None, 0.5, 5, 41, 5, 7, 1.5, 0)
    def to_ka(im): return cv2.remap(im, _gx + fl[..., 0], _gy + fl[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)  # écorché (pose KB) → pose KA
    def frame(tr):
        for e0, e1, ts, te, f in reps:
            if e0 <= tr <= e1:
                t = ts + (tr - e0) ** 2 / (2 * R_) if tr < e0 + R_ else (te - (e1 - tr) ** 2 / (2 * R_) if tr > e1 - R_ else tr)
                return get(float(f(t)))
        return get(KA_)
    return frame, to_ka
bot_play, _ = make_player3(bget, KB, KA, "poulie_keys4.json")  # repos = KB = pose de l'écorché : aucune déformation
# deltoïde (épaule côté poignée = gauche image) : masque vert lumineux
def delto_mask(shape):
    return shape_mask(shape, [poly((330, 380), [(240, 125), (180, 135), (130, 165), (100, 215), (98, 275), (120, 325), (165, 355), (225, 370), (255, 345), (285, 260), (310, 190), (320, 150), (285, 130)])], "sw/poulie_mask2.png")
DM = DM0 = delto_mask(P_B.shape)
def green_delto(img, a):
    if a <= 0: return img
    out = tint(img, DM, (54, 220, 34), a)
    glow = cv2.GaussianBlur(DM, (0, 0), 10)[..., None] * np.array([40, 255, 60], np.float32) * 0.18 * a  # halo léger (réf)
    return np.clip(out.astype(np.float32) + glow * (1 - DM[..., None]), 0, 255).astype(np.uint8)

# ---------- temps / mapping clip haltère ----------
def sstep(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
REPS = [(0.55, 1.40, 1.55, 2.40), (6.45, 7.25, 7.40, 8.60), (8.80, 9.75, 9.85, 10.80), (10.95, 11.80, 11.95, 12.80)]  # mesurés sur le mouvement réel du bras (réf)
CFPS = 96.0; CEND = (len(CF) - 1) / CFPS
def cget(t):  # mélange des 2 images voisines : lecture lente sans saccade
    x = min(max(t, 0), CEND) * CFPS; i = int(x); f = x - i
    if f < 0.02 or i + 1 >= len(CF): return CF[i]
    return cv2.addWeighted(CF[i], 1 - f, CF[i + 1], f, 0)
def tget(k): return cget(k / 24)
def _load(f):
    d = [r for r in json.load(open(f)) if r[1] is not None]; return np.array([r[0] for r in d]), np.array([r[1] for r in d])
HRt, HRv = _load("top_height_ref.json")
HRv = np.convolve(np.pad(HRv, 3, mode="edge"), np.exp(-np.arange(-3, 4) ** 2 / 4.5) / np.exp(-np.arange(-3, 4) ** 2 / 4.5).sum(), "valid")
def hr(t):  # hauteur bras réf, bouclée sur 10.4 s (raccord fin→début identique)
    f = lambda x: float(np.interp(x, HRt, HRv))
    if t <= 99: return f(t)  # boucle = vraie période : pas de fondu nécessaire
    w = sstep((t - 11.0) / 0.55); return f(t) * (1 - w) + f(t - 10.4) * w
# reps haltères réf (début, fin du mouvement des bras) ; clip = réf 6.35 s + k/24 → rep 2 = frames 7.7-38.6 ; immobiles 2 et 48
TREPS = [(1.00, 2.13), (6.67, 7.96), (9.12, 10.37), (11.40, 12.53)]
top_play, _ = make_player3(tget, 48, 2, "top_keys4.json")  # repos = 48 = pose de l'écorché
def top_frame(tr): return top_play(tr), min(max((hr(tr) + 0.96) / 0.60, 0), 1)
# ---------- V15 : clips Wan sur toute la durée visible (mouvement réel de la réf, aucun remappage) ----------
# pilote = réf 1.2-2.7 s (37 images) puis 5.4167-11.625 s (150 images), 24 i/s ; 2.7-5.42 caché sous l'écorché
CT0 = json.load(open("clips/poulie_ct_t0.json"))  # instant réf de la 1re image unique de chaque segment (A, B)
def full_pos(tr):  # (segment, index 96 i/s) : lecture au vrai instant de la réf (images doublées de la réf retirées)
    te = T0 + (N - 1) / FPS
    if tr <= 2.70: return "A", max(tr - CT0["A"], 0) * 96
    if tr >= 5.30: return "B", max(tr - CT0["B"], 0) * 96
    return ("A", 1e9) if tr < 4.05 else ("B", 0)
def _load_needed(p, seg):
    need = {int(round(full_pos(T0 + i / FPS)[1])) + d for i in range(N) if full_pos(T0 + i / FPS)[0] == seg for d in (-1, 0, 1)} | {0, 1}; F = {}; c = cv2.VideoCapture(p); k = 0
    while True:
        ok, f = c.read()
        if not ok: break
        if k in need or k == 0: F[k] = f
        last = f; k += 1
    F["last"] = last; return F, k - 1
CLIPS = {"bot": {s_: _load_needed(f"clips/poulie_ct_{s_}96.mp4", s_) for s_ in "AB"}, "top": {s_: _load_needed(f"sw/haltere_ct_{s_}96.mp4", s_) for s_ in "AB"}}
def _get(which, tr):
    seg, x = full_pos(tr); F, L = CLIPS[which][seg]; k = int(round(x))
    if k >= L: return F["last"]
    fs = [F.get(j, F[k]) for j in (max(k - 1, 0), k, min(k + 1, L - 1))]  # flou de bougé léger (obturateur ~20 ms, comme une vraie caméra)
    return cv2.addWeighted(cv2.addWeighted(fs[0], 0.5, fs[2], 0.5, 0), 0.5, fs[1], 0.5, 0)
def _fm(A, B, s):  # morph flux optique A→B (fraction s)
    fab = cv2.calcOpticalFlowFarneback(_g(A), _g(B), None, 0.5, 5, 41, 5, 7, 1.5, 0); fba = cv2.calcOpticalFlowFarneback(_g(B), _g(A), None, 0.5, 5, 41, 5, 7, 1.5, 0)
    IA = cv2.remap(A, _gx - s * fab[..., 0], _gy - s * fab[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    IB = cv2.remap(B, _gx - (1 - s) * fba[..., 0], _gy - (1 - s) * fba[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return IA if s < 0.5 else IB  # une seule image déformée (pas de fantôme)
SEAMK = 0  # raccord de boucle : 2 images glissées par flux (sans fondu) + fin rattrapée en vitesse
def _seam(which, tr):
    f = _get(which, tr); n = int(round((tr - T0) * FPS))
    if SEAMK == 0 or n < N - SEAMK: return f
    return _fm(f, _get(which, T0), (n - (N - SEAMK) + 1) / (SEAMK + 1))
HB = [(int(round(t * 96)), h) for t, h in json.load(open("hB96.json")) if h is not None]
R3 = [(k, h) for k, h in HB if 380 <= k <= 410]  # montée rep 3 (même génération) pour combler la fin de boucle
def bot_frame(tr):
    n = int(round((tr - T0) * FPS))
    if n < N - 2: return _seam("bot", tr)
    seg, x = full_pos(T0 + (N - 3) / FPS); h0 = min(HB, key=lambda kh: abs(kh[0] - x))[1]; h1 = -0.46  # 1re image A
    ht = h0 + (h1 - h0) * (n - (N - 3)) / 3; k = min(R3, key=lambda kh: abs(kh[1] - ht))[0]
    F, L = CLIPS["bot"]["B"]; return F.get(k) if k in F else _load_one("clips/poulie_ct_B96.mp4", k)
def top_frame(tr): return _seam("top", tr), min(max((hr(tr) + 0.96) / 0.60, 0), 1)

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
def _load_one(p, k):
    c = cv2.VideoCapture(p); c.set(cv2.CAP_PROP_POS_FRAMES, k); return c.read()[1]
def bot_state(tr):  # jauge bas réf (période 10.4) recalée sur la boucle 10.29 : légère avance sur la fin
    tr = tr + (10.4 - LOOP) * sstep((tr - 10.0) / (T1 - 10.0))
    if tr > 11.6: tr -= 10.4
    yv = lambda x: float(np.interp(x, bt, by)); pv = lambda x: float(np.interp(x, bt, bp))
    w = 0.0  # boucle = vraie période de la réf
    y = yv(tr) * (1 - w) + yv(tr - 10.4) * w; p = pv(tr) * (1 - w) + pv(tr - 10.4) * w
    idx = int(round((1327 - y) / (492 / 15))); return max(0, min(15, idx)), int(round(p))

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
# son en boucle parfaite : la fin de la musique se fond dans son début (pas de trou au rebouclage Insta)
D_ = N / FPS; XF = 0.6; SR = 44100
BAR = 1.3362; TEMPO = 8 * BAR / D_  # 8 mesures exactes dans la boucle → rythme raccordé
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", "21.36", "-i", "../ne-pas-faire-muscle/assets/music/beat.mp3", "-t", f"{(D_ + XF) * TEMPO + 0.1:.3f}",
                      "-af", f"atempo={TEMPO:.5f}", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True).stdout  # 21.36 s = début du passage plein
au = np.frombuffer(raw, np.float32).reshape(-1, 2).copy(); n = int(D_ * SR); k = int(XF * SR)
ramp = np.linspace(0, 1, k)[:, None]; head = au[:k] * ramp + au[n:n + k] * (1 - ramp)
au = np.vstack([head, au[k:n]]) * 0.6
WAV = "/tmp/claude-0/s/389469474022/scratchpad/loop_audio.f32"; au.astype(np.float32).tofile(WAV)
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", WAV, "-c:v", "libx264", "-crf", "16",
                      "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", out], stdin=subprocess.PIPE)
for i in range(N):
    tr = T0 + i / FPS; a = ana_alpha(tr)
    top, hgt = top_frame(tr)
    ech = EC_H
    if a > 0: top = cv2.addWeighted(top, 1 - a, ech, a, 0)
    br = 1 + 0.006 * np.sin(2 * np.pi * tr / 3.2)  # respiration légère
    bot = bot_frame(tr)
    ecb = EC_B
    bot = cv2.addWeighted(bot, 1 - a, ecb, a, 0) if a > 0 else bot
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

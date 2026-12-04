# Build static background plate + UI glyph mask from the screen recording.
import cv2, numpy as np, sys
src, out = sys.argv[1], sys.argv[2]
cap = cv2.VideoCapture(src); n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
fr = []
for i in range(30, n - 15, 12):
    cap.set(cv2.CAP_PROP_POS_FRAMES, i); ok, f = cap.read()
    if ok: fr.append(f)
A = np.stack(fr).astype(np.float32)
M = np.median(A, 0)
cap.set(cv2.CAP_PROP_POS_FRAMES, 53*30); ok, g = cap.read()
M[340:1440, 100:440] = g[340:1440, 100:440]  # character ghost -> clean frame (t=53 clean left half)
S = A.std(0).mean(2)
H, W = M.shape[:2]
lum = M.mean(2)
red = (M[..., 2] > 170) & (M[..., 1] < 90)
ui = np.zeros((H, W), np.uint8)
z = np.zeros((H, W), bool); z[840:1475, 750:] = True          # right icon column
ui[z & ((lum > 120) | red) & (S < 25)] = 255
ui = cv2.dilate(ui, np.ones((7, 7), np.uint8))
plate = cv2.inpaint(M.astype(np.uint8), ui, 7, cv2.INPAINT_TELEA)
cv2.imwrite(out + "/plate.png", plate); cv2.imwrite(out + "/uimask.png", ui)
cv2.imwrite(out + "/std.png", np.clip(S * 4, 0, 255).astype(np.uint8))
print(len(fr), "frames", H, W)

"""Build assets/edit.mp4 (1080x1920 30fps, original camera sound) from raw lift clips.
Segments: (src, in, out), real time, no zoom."""
import subprocess, os, sys
RAW = os.path.join(os.path.dirname(__file__), '../../raw/lifts')
OUT = os.path.join(os.path.dirname(__file__), '../assets')
B = 1/3
SEG = [  # V3: real time (speed 1), no zoom. src, in, out
 ('IMG_1869', 60.0, 61.0), ('IMG_1874', 71.4, 72.4), ('IMG_1879', 61.0, 62.0),  # teaser: ~1 s per lockout
 ('IMG_1869', 15.0, 16.0), ('IMG_1869', 20.0, 22.0),                            # squat belt, unrack
 ('IMG_1869', 50.1, 53.9), ('IMG_1869', 57.0, 60.9),                            # squat rep 1, rep 2
 ('IMG_1874', 34.0, 36.5), ('IMG_1874', 55.9, 57.4),                            # bench setup, liftoff
 ('IMG_1874', 62.6, 67.2), ('IMG_1874', 67.5, 72.4),                            # bench rep 1, rep 2
 ('IMG_1879', 32.7, 34.7), ('IMG_1879', 39.0, 41.0),                            # deadlift chalk, grip
 ('IMG_1879', 54.3, 56.9),                                                      # deadlift rep 1
 ('IMG_1879', 59.9, 71.1),                                                      # rep 2, bar down, walk off, bar alone (end)
]
# audio fade (in, out) per segment: soft at section changes, short elsewhere (no clicks)
FADE = {0: (0.3, 0.05), 2: (0.05, 0.3), 3: (0.35, 0.05), 6: (0.05, 0.3), 7: (0.35, 0.05),
        10: (0.05, 0.3), 11: (0.35, 0.05), 14: (0.05, 0.6)}
os.makedirs(OUT, exist_ok=True)
parts = []
t = 0.0
for i, (src, a, b) in enumerate(SEG):
    n = round((b - a) * 30)
    p = f'/tmp/claude-0/s/244681693390/scratchpad/seg{i:02d}.mp4'
    cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-i', f'{RAW}/{src}.MOV', '-t', f'{n/30:.4f}',
           '-vf', 'fps=30,scale=1080:1920:flags=lanczos', '-frames:v', str(n),
           '-af', f'aresample=48000,afade=t=in:d={FADE.get(i,(0.05,0.05))[0]},afade=t=out:st={n/30-FADE.get(i,(0.05,0.05))[1]:.4f}:d={FADE.get(i,(0.05,0.05))[1]},apad', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2',
           '-c:v', 'libx264', '-crf', '16', '-preset', 'fast', '-pix_fmt', 'yuv420p', p]
    subprocess.run(cmd, check=True)
    parts.append(p)
    print(i, src, a, b, f'start {t:.2f}', flush=True)
    t += n / 30
lst = '/tmp/claude-0/s/244681693390/scratchpad/list.txt'
open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', f'{OUT}/edit.mp4'], check=True)
print('done')

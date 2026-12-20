"""Build assets/edit.mp4 (1080x1920 30fps, silent) from raw lift clips.
Segments: (src, in, out, speed_out_duration, zoom). Durations land on the 0.333 s beat grid."""
import subprocess, os, sys
RAW = os.path.join(os.path.dirname(__file__), '../../raw/lifts')
OUT = os.path.join(os.path.dirname(__file__), '../assets')
B = 1/3
SEG = [  # src, in, out, beats, zoom
 ('IMG_1869', 53.55, 53.88, 1, 1.10),  # hook squat lockout
 ('IMG_1874', 67.00, 67.33, 1, 1.10),  # hook bench top
 ('IMG_1879', 56.45, 56.78, 1, 1.10),  # hook deadlift lockout
 ('IMG_1869', 15.0, 16.0, 2, 1.0),     # squat belt
 ('IMG_1869', 20.0, 22.0, 3, 1.0),     # unrack
 ('IMG_1869', 50.1, 51.6, 3, 1.0),     # descent
 ('IMG_1869', 51.6, 52.1, 3, 1.18),    # bottom slow
 ('IMG_1869', 52.1, 53.9, 4, 1.0),     # ascent
 ('IMG_1874', 33.5, 36.5, 3, 1.0),     # bench setup
 ('IMG_1874', 55.9, 57.4, 3, 1.0),     # liftoff
 ('IMG_1874', 62.6, 64.0, 4, 1.0),     # descent
 ('IMG_1874', 64.0, 64.5, 3, 1.18),    # chest slow
 ('IMG_1874', 64.5, 67.2, 4, 1.0),     # press
 ('IMG_1879', 32.7, 34.7, 3, 1.0),     # chalk clap
 ('IMG_1879', 38.6, 41.6, 3, 1.0),     # grip
 ('IMG_1879', 54.3, 55.3, 3, 1.0),     # wedge
 ('IMG_1879', 55.3, 56.3, 3, 1.0),     # pull
 ('IMG_1879', 56.3, 56.97, 4, 1.18),   # lockout slow
 ('IMG_1874', 74.6, 78.6, 12, 1.0),    # celebration
]
os.makedirs(OUT, exist_ok=True)
parts = []
for i, (src, a, b, beats, z) in enumerate(SEG):
    dur = beats * B
    f = (b - a) / dur  # speed factor
    p = f'/tmp/claude-0/s/244681693390/scratchpad/seg{i:02d}.mp4'
    vf = f'setpts=(PTS-STARTPTS)/{f:.5f}'
    if f < 0.9:  # slow-mo: interpolate to keep motion smooth
        vf += ',minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1'
    else:
        vf += ',fps=30'
    vf += f',scale={int(1080*z)//2*2}:{int(1920*z)//2*2}:flags=lanczos,crop=1080:1920'
    if f >= 0.9 and f < 1.0 or f < 0.9:
        pass
    pre = 'scale=1080:1920,' if f < 0.9 else ''
    cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', f'{a-0.0:.3f}', '-t', f'{b-a+0.1:.3f}', '-i', f'{RAW}/{src}.MOV',
           '-an', '-vf', pre + vf, '-t', f'{dur:.4f}', '-c:v', 'libx264', '-crf', '16', '-preset', 'fast', '-pix_fmt', 'yuv420p', p]
    subprocess.run(cmd, check=True)
    parts.append(p)
    print(i, src, a, b, f'x{f:.2f}', f'{dur:.3f}s', flush=True)
lst = '/tmp/claude-0/s/244681693390/scratchpad/list.txt'
open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', f'{OUT}/edit.mp4'], check=True)
print('done')

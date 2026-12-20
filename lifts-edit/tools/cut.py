"""Build assets/edit.mp4 (1080x1920 30fps, silent) from raw lift clips.
Segments: (src, in, out, speed_out_duration, zoom). Durations land on the 0.333 s beat grid."""
import subprocess, os, sys
RAW = os.path.join(os.path.dirname(__file__), '../../raw/lifts')
OUT = os.path.join(os.path.dirname(__file__), '../assets')
B = 1/3
SEG = [  # src, in, out, beats, zoom_start, zoom_end, focus_x, focus_y (0-1 of frame)
 ('IMG_1869', 53.55, 53.88, 1, 1.15, 1.25, .45, .35),  # hook squat lockout
 ('IMG_1874', 71.6, 71.93, 1, 1.15, 1.25, .60, .45),   # hook bench press
 ('IMG_1879', 61.6, 61.93, 1, 1.15, 1.25, .55, .30),   # hook deadlift lockout
 # SQUAT 200 x2 (t=1.0)
 ('IMG_1869', 15.0, 16.0, 2, 1.0, 1.08, .5, .45),      # belt
 ('IMG_1869', 20.0, 22.0, 3, 1.0, 1.0, .5, .5),        # unrack
 ('IMG_1869', 50.1, 51.6, 3, 1.0, 1.05, .45, .45),     # rep1 descent
 ('IMG_1869', 51.6, 53.9, 4, 1.05, 1.0, .45, .45),     # rep1 up
 ('IMG_1869', 57.0, 58.0, 3, 1.0, 1.1, .45, .42),      # rep2 descent
 ('IMG_1869', 58.0, 58.67, 4, 1.25, 1.6, .43, .40),    # rep2 grind slow, face zoom
 ('IMG_1869', 58.67, 60.8, 4, 1.3, 1.0, .45, .40),     # rep2 up, zoom out
 # BENCH 135 x2 (t=8.667)
 ('IMG_1874', 33.5, 36.5, 3, 1.0, 1.0, .5, .5),        # setup arch
 ('IMG_1874', 55.9, 57.4, 3, 1.0, 1.08, .6, .45),      # liftoff
 ('IMG_1874', 62.6, 67.2, 6, 1.0, 1.0, .5, .5),        # rep1
 ('IMG_1874', 67.5, 69.9, 4, 1.0, 1.15, .65, .45),     # rep2 descent
 ('IMG_1874', 69.9, 70.4, 3, 1.3, 1.5, .70, .45),      # rep2 touch slow, zoom
 ('IMG_1874', 70.4, 72.4, 4, 1.4, 1.0, .65, .45),      # rep2 press, zoom out
 # DEADLIFT 210 x2 (t=16.333)
 ('IMG_1879', 32.7, 34.7, 3, 1.0, 1.1, .5, .35),       # chalk clap
 ('IMG_1879', 38.6, 41.6, 3, 1.0, 1.0, .5, .5),        # grip
 ('IMG_1879', 54.3, 55.3, 3, 1.35, 1.5, .62, .30),     # wedge face zoom
 ('IMG_1879', 55.3, 56.8, 4, 1.0, 1.0, .5, .5),        # rep1
 ('IMG_1879', 57.0, 60.3, 3, 1.0, 1.0, .5, .5),        # reset fast
 ('IMG_1879', 60.3, 61.3, 3, 1.0, 1.1, .55, .35),      # rep2 pull
 ('IMG_1879', 61.3, 62.0, 4, 1.25, 1.55, .58, .25),    # rep2 lockout slow, face zoom
 # FINALE (t=24.0)
 ('IMG_1874', 74.6, 78.6, 12, 1.0, 1.0, .5, .5),       # celebration
]
os.makedirs(OUT, exist_ok=True)
parts = []
for i, (src, a, b, beats, z0, z1, fx, fy) in enumerate(SEG):
    dur = beats * B
    f = (b - a) / dur  # speed factor
    n = round(dur * 30)
    p = f'/tmp/claude-0/s/244681693390/scratchpad/seg{i:02d}.mp4'
    vf = f'setpts=(PTS-STARTPTS)/{f:.5f}'
    if f < 0.9:  # slow-mo: interpolate at 1080 then back to 4K for sub-pixel zoom
        vf = 'scale=1080:1920,' + vf + ',minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1,scale=2160:3840:flags=lanczos'
    else:
        vf += ',fps=30'
    z = f"({z0}+({z1}-{z0})*(1-pow(1-on/{n},2)))"  # ease-out zoom
    vf += (f",zoompan=z='{z}':x='max(0,min(iw-iw/zoom,{fx}*iw-iw/zoom/2))'"
           f":y='max(0,min(ih-ih/zoom,{fy}*ih-ih/zoom/2))':d=1:s=1080x1920:fps=30")
    cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-t', f'{b-a+0.1:.3f}', '-i', f'{RAW}/{src}.MOV',
           '-an', '-vf', vf, '-frames:v', str(n), '-c:v', 'libx264', '-crf', '16', '-preset', 'fast', '-pix_fmt', 'yuv420p', p]
    subprocess.run(cmd, check=True)
    parts.append(p)
    print(i, src, a, b, f'x{f:.2f}', f'{dur:.3f}s', flush=True)
lst = '/tmp/claude-0/s/244681693390/scratchpad/list.txt'
open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', f'{OUT}/edit.mp4'], check=True)
print('done')

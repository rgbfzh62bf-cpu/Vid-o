# Coupe les 9 phrases du rush (îlots d'énergie raw/isl.json), blancs retirés -> assets/rush.mp4 1080x1920 30 i/s
import json,subprocess
isl=json.load(open("raw/isl.json"))
keep=[]
for i,(a,b) in enumerate(isl):
    pre=0.10 if i==0 else 0.06
    post=0.16 if b in (15.5,19.38) or abs(b-15.5)<.01 or abs(b-19.38)<.01 else 0.12
    keep.append((round(a-pre-11,3),round(b+post-11,3)))
json.dump(keep,open("raw/keep.json","w"))
v="".join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];" for i,(a,b) in enumerate(keep))
au="".join(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.008,afade=t=out:st={b-a-0.008:.3f}:d=0.008[a{i}];" for i,(a,b) in enumerate(keep))
n=len(keep);cat="".join(f"[v{i}][a{i}]" for i in range(n))
fc=v+au+cat+f"concat=n={n}:v=1:a=1[cv][ca];[cv]format=yuv420p[ov];[ca]loudnorm=I=-14:TP=-1.5:LRA=7[oa]"
subprocess.run(["ffmpeg","-v","error","-y","-i","raw/sec.mov","-filter_complex",fc,"-map","[ov]","-map","[oa]","-c:v","libx264","-crf","16","-preset","medium","-c:a","aac","-b:a","192k","-ar","48000","assets/rush.mp4"],check=True)
t=0
for i,(a,b) in enumerate(keep): print(i+1,f"{t:.3f}"); t+=b-a
print("total",round(t,3))

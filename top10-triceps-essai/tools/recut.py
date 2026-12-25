# facecam propre du 10/12 (126,2 s, avant x1,1) -> assets/facecam.mp4 : ordre de la version essai, x SPEED
import json,subprocess,sys
SRC=sys.argv[1]; P=json.load(open('src/plan.json')); SPEED=1.15
O="tr1 tr2 n10 n10x n9 n9x n9y n8 n8y n7 n7x n6 n6x n6y n6z n5 n5x n4 n4x n4y n3 n3x n3t n3u n3v n2 n2x n2y n1e n1a n1b n1d n1f".split()
R=[];T=0
for b in O:
    s=[p for p in P if p['take']==b]; f0=round(s[0]['start']*30); f1=round(s[-1]['end']*30)
    R.append(dict(base=b,f0=f0,f1=f1,old=f0/30,start=T/30/SPEED,end=(T+f1-f0)/30/SPEED)); T+=f1-f0
N=int(T/SPEED); R[-1]['end']=N/30
json.dump(dict(speed=SPEED,r=R),open('raw/recut.json','w'),indent=1); print(N/30)
# plans qui se suivent dans l'original : fusionnés (pas de raccord inutile)
M=[]
for r in R:
    if M and M[-1][1]==r['f0']: M[-1][1]=r['f1']
    else: M.append([r['f0'],r['f1']])
V=[]
for i,(a,b) in enumerate(M):
    d=(b-a)/30
    V.append(f"[0:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim=start={a/30}:duration={d},asetpts=PTS-STARTPTS,apad,atrim=0:{d},afade=t=in:d=0.006,afade=t=out:st={d-.006}:d=0.006[a{i}]")
fc=';'.join(V)+';'+''.join(f'[v{i}][a{i}]' for i in range(len(M)))+f'concat=n={len(M)}:v=1:a=1[v0x][a0x];[v0x]setpts=PTS/{SPEED},fps=30[v];[a0x]atempo={SPEED}[a]'
subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-filter_complex',fc,'-map','[v]','-map','[a]','-frames:v',str(N),'-t',str(N/30),'-c:v','libx264','-crf','15','-preset','fast','-g','30','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-ar','48000','assets/facecam.mp4'],check=True)

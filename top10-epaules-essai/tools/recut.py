# facecam propre v1 (montage du 08/12, 99,1 s) -> assets/facecam.mp4 dans l'ordre de la version essai
import json,subprocess,sys
SRC=sys.argv[1]; P=json.load(open('raw/plan_tight.json'))
O="l11a n10 l3 l4 n9 l6 l7 n8 l10 l11b n7 l13a l13b n6 l15a l15b n5 l19 l20 n4 l22a l22b n3 l27 l28 n2 l30 l31a l31b n1pre l33 l34 n1".split()
R=[];T=0
for b in O:
    s=[p for p in P if p['parent'].rsplit('_',1)[0]==b]; f0=round(s[0]['start']*30); f1=round(s[-1]['end']*30)
    R.append(dict(base=b,f0=f0,f1=f1,old=f0/30,start=T/30,end=(T+f1-f0)/30)); T+=f1-f0
json.dump(R,open('raw/recut.json','w'),indent=1); print(T/30)
V=[];n=len(R)
for i,r in enumerate(R):
    d=(r['f1']-r['f0'])/30
    V.append(f"[0:v]trim=start_frame={r['f0']}:end_frame={r['f1']},setpts=PTS-STARTPTS[v{i}];[0:a]atrim=start={r['f0']/30}:duration={d},asetpts=PTS-STARTPTS,apad,atrim=0:{d},afade=t=in:d=0.006,afade=t=out:st={d-.006}:d=0.006[a{i}]")
fc=';'.join(V)+';'+''.join(f'[v{i}][a{i}]' for i in range(n))+f'concat=n={n}:v=1:a=1[v][a];[v]eq=contrast=1.07:saturation=1.12:brightness=0.012,colorbalance=rm=0.02:bm=-0.02,unsharp=5:5:0.5[vo]'
subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-filter_complex',fc,'-map','[vo]','-map','[a]','-r','30','-c:v','libx264','-crf','15','-preset','fast','-g','30','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-ar','48000','assets/facecam.mp4'],check=True)

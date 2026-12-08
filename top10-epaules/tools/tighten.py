# Recoupe serrée : dans chaque plan rendu (raw/seg2), coupe tout blanc > GAP -> plan_tight.json + assets/facecam.mp4
import json, wave, numpy as np, subprocess, os, sys
B='/home/user/Vid-o/top10-epaules/'; R=B+'raw/'
GAP,KEEP,P0,P1=0.12,0.05,0.03,0.05
w=wave.open(R+'a.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=160; e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same')[::hop]); db=20*np.log10(e+1e-9)
P=json.load(open(B+'plan.json')); out=[]; T=0; tot=0
fr=lambda t: round(t*30)/30
for s in P:
    s0,s1=s['src_in'],s['src_out']; d=db[int(s0*100):int(s1*100)]
    th=max(np.percentile(d,95)-30,-58); sp=d>th
    # bornes de parole
    idx=np.where(sp)[0]
    if len(idx)==0: continue
    j0,j1=idx[0],idx[-1]+1
    parts=[]; st=j0; j=j0
    while j<j1:
        if not sp[j]:
            k=j
            while k<j1 and not sp[k]: k+=1
            if (k-j)/100>=GAP: parts.append((st,j)); st=k
            j=k
        else: j+=1
    parts.append((st,j1))
    for m,(p,q) in enumerate(parts):
        l0=fr(max(p/100-(P0 if m==0 else KEEP/2),0)); l1=fr(min(q/100+(P1 if m==len(parts)-1 else KEEP/2),s['vdur']))
        if l1-l0<0.1: continue
        out.append({'id':f"{s['id']}_{m}",'parent':s['id'],'l_in':l0,'l_out':l1,'src_in':round(s0+l0,3),'src_out':round(s0+l1,3),'crop':s['crop'],'start':round(T,3)})
        T+=l1-l0; out[-1]['end']=round(T,3)
json.dump(out,open(B+'plan_tight.json','w'),indent=1)
print('plans',len(out),'total',round(T,2))
if len(sys.argv)>1:
    os.makedirs(R+'seg3',exist_ok=True); L=[]
    for o in out:
        f=R+f"seg3/{o['id']}.mov"; n=round((o['l_out']-o['l_in'])*30)
        a0=o['l_in']; dd=n/30
        subprocess.run(['ffmpeg','-v','error','-y','-i',R+f"seg2/{o['parent']}.mov",'-filter_complex',
          f"[0:v]trim=start={a0}:duration={dd},setpts=PTS-STARTPTS[v];[0:a]atrim=start={a0}:duration={dd},asetpts=PTS-STARTPTS,apad,atrim=0:{dd},afade=t=in:d=0.008,areverse,afade=t=in:d=0.008,areverse[au]",
          '-map','[v]','-map','[au]','-frames:v',str(n),'-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p','-c:a','pcm_s16le',f],check=True)
        L.append(f"file '{f}'")
    open(R+'seg3/list.txt','w').write('\n'.join(L))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',R+'seg3/list.txt','-c:v','copy',
      '-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','256k',B+'assets/facecam.mp4'],check=True)
    print('ok')

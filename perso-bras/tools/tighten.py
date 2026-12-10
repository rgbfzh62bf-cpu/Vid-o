# Coupe les pauses de la voix (énergie) -> work/voix_cut.wav (48k) + work/cutmap.json
import json, subprocess, numpy as np, sys
B='/home/user/Vid-o/perso-bras/'
GAP=float(sys.argv[1]) if len(sys.argv)>1 else 0.14   # pause gardée max (s)
raw=subprocess.run(['ffmpeg','-v','error','-i',B+'raw/voix.m4a','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout
a=np.frombuffer(raw,np.float32); sr=48000; hop=480
e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same')[::hop]); db=20*np.log10(e+1e-9)
th=np.percentile(db,10)+16; sil=db<th
# segments de parole
seg=[];j=0;n=len(sil)
while j<n:
    if not sil[j]:
        k=j
        while k<n and not sil[k]: k+=1
        seg.append([j/100,k/100]); j=k
    else: j+=1
# fusion si trou < 0.06s ; marge 0.03/0.05
m=[seg[0]]
for s in seg[1:]:
    if s[0]-m[-1][1]<0.06: m[-1][1]=s[1]
    else: m.append(s)
m=[s for s in m if s[1]-s[0]>0.05]
EXCL=[(43.3,47.3)]  # 1re prise « Placez vos mains… dos droit » (doublon)
m=[s for s in m if not any(a<=s[0] and s[1]<=b for a,b in EXCL)]
keep=[];
for i,(s0,s1) in enumerate(m):
    s0=max(0,s0-0.03); s1=s1+0.05
    if keep and s0-keep[-1][1]<GAP: keep[-1][1]=s1
    else: keep.append([s0,s1])
# assemble avec pause GAP/2 de silence + fondus 8ms
fade=int(0.008*sr); out=[]; cmap=[]; T=0
for s0,s1 in keep:
    c=a[int(s0*sr):int(s1*sr)].copy(); r=np.linspace(0,1,fade); c[:fade]*=r; c[-fade:]*=r[::-1]
    cmap.append([round(s0,3),round(s1,3),round(T,3)]); out.append(c); T+=len(c)/sr
    out.append(np.zeros(int(GAP/2*sr),np.float32)); T+=GAP/2
y=np.concatenate(out)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-',B+'work/voix_cut.wav'],input=y.tobytes())
json.dump(cmap,open(B+'work/cutmap.json','w'))
print('segments',len(keep),'durée',round(T,2))

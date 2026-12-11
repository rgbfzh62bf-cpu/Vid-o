# retime un clip Wan (1 img = 1 img pilote) sur les vrais instants de la réf, images doublées retirées, puis 96 i/s (minterpolate selon les instants)
# usage: retime_ct.py clip_hd.mp4 content_times.json outprefix   → outprefix_A96.mp4, outprefix_B96.mp4 + outprefix_t0.json
import cv2,json,sys,os,subprocess,tempfile
clip,ctf,pre=sys.argv[1:4]
r=json.load(open(ctf)); keep=[x for x in r if (x[0][0]=='a' and int(x[0][1:4])<=37) or (x[0][0]=='b' and int(x[0][1:4])>=5)]
c=cv2.VideoCapture(clip);F=[]
while 1:
    ok,f=c.read()
    if not ok:break
    F.append(f)
assert len(F)>=len(keep),(len(F),len(keep))
t0={}
for seg,ks in (('A',range(0,37)),('B',range(37,len(keep)))):
    d=tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(pre)) if False else None); L=[];last=None
    for k in ks:
        ct=keep[k][2]
        if last is not None and ct-last<1e-6: continue
        p=f'{d}/{k:04d}.png'; cv2.imwrite(p,F[k]); L.append((p,ct)); last=ct
    with open(d+'/list.txt','w') as fh:
        for (p,ct),nx in zip(L,L[1:]+[None]):
            fh.write(f"file '{p}'\nduration {((nx[1]-ct) if nx else 1/24):.5f}\n")
        fh.write(f"file '{L[-1][0]}'\n")
    t0[seg]=L[0][1]
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',d+'/list.txt','-vf','minterpolate=fps=96:mi_mode=mci:mc_mode=aobmc:vsbmc=1','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',f'{pre}_{seg}96.mp4'],check=True)
    print(seg,len(L),'img uniques, t0',round(L[0][1],4),'t_end',round(L[-1][1],4))
json.dump(t0,open(pre+'_t0.json','w'))

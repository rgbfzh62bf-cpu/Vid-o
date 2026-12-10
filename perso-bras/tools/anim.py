# clips d'animation (vidéos RunComfy) recalés sur la voix : hf/assets/pull_anim.mp4, hf/assets/push_anim.mp4 + ana/anim.json (débuts/durées)
import json,bisect,subprocess,os
PW=json.load(open('ana/warp.json')); RX=[a for a,b in PW]; MX=[b for a,b in PW]
def T(t):
    i=bisect.bisect_right(RX,t)-1
    if i>=len(RX)-1: return MX[-1]+(t-RX[-1])
    a0,a1,b0,b1=RX[i],RX[i+1],MX[i],MX[i+1]; return b0+(t-a0)*(b1-b0)/max(a1-a0,1e-3)
TMP='/tmp/claude-0/s/602360946911/scratchpad/anim'; os.makedirs(TMP,exist_ok=True)
LUT='clip(if(lt(val,204),val,204+(val-204)*51/{w}),0,255)'
def seg(src,a,b,dur,rev,lev,out):
    lut=LUT.format(w=max(1,round(255*lev)-204))
    f=f"trim={a}:{b},setpts=PTS-STARTPTS"+(",reverse" if rev else "")+f",setpts=PTS*{dur/(b-a):.5f},fps=30,scale=1080:1920,format=rgb24,lutrgb=r='{lut}':g='{lut}':b='{lut}',format=yuv420p"
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-vf',f,'-an','-c:v','libx264','-crf','16','-preset','fast',out],check=True)
def cat(parts,out):
    open(TMP+'/l.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',TMP+'/l.txt','-c','copy',out],check=True)
R={}
# tractions : montée (tirez) -> descente (contrôlez) -> 2 répétitions (correctement) ; la vidéo part du dessin hang_low exact
P='vid/pull_up.mp4'; U0,U1=0.0,3.6; L=0.93
t0,t1,t2,t3=T(24.0),T(26.9),T(28.4),T(30.4)
q=(t3-t2)/4; parts=[]
for k,(d,rv) in enumerate([(t1-t0,0),(t2-t1,1),(q,0),(q,1),(q,0),(q,1)]):
    o=f'{TMP}/p{k}.mp4'; seg(P,U0,U1,d,rv,L,o); parts.append(o)
cat(parts,'hf/assets/pull_anim.mp4'); R['pull']=[round(t0,3),round(t3-t0,3)]
# pompes : descente (descendez… frôler) -> montée (remontez) -> suite naturelle
P='vid/push.mp4'; L=0.955
s0,s1,s3=T(38.45),T(40.8),T(42.0)
parts=[]
for k,(a,b,d) in enumerate([(0.25,1.33,s1-s0),(1.33,2.33,s3-s1)]):
    o=f'{TMP}/q{k}.mp4'; seg(P,a,b,d,0,L,o); parts.append(o)
cat(parts,'hf/assets/push_anim.mp4'); R['push']=[round(s0,3),round(s3-s0,3)]
v0,v1=T(42.0),T(45.45)
o=f'{TMP}/v.mp4'; seg(P,2.33,2.33+(v1-v0),v1-v0,0,L,'hf/assets/push_loop.mp4'); R['loop']=[round(v0,3),round(v1-v0,3)]
json.dump(R,open('ana/anim.json','w')); print(R)

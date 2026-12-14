# Accélère seulement les passages trop lents (image + voix ensemble, ton conservé).
# assets/facecam_fast.mp4 -> assets/facecam_fast2.mp4 ; W = [(début, fin, images après)] en temps du montage accéléré.
# remap(t) = nouveau temps -> sert à recaler scènes, zooms, SFX, sous-titres.
import subprocess, json, sys
B='/home/user/Vid-o/proteines/'; FPS=30
W=[(212,310,78),(490,553,50)]   # « 1,6 g de protéines par kilo de poids de corps » ; « 0,8 g par kilo »
def remap(t):
    sh=0
    for a,b,n in W:
        a/=FPS; b/=FPS; nl=n/FPS
        if t<=a: break
        if t<b: return t-sh-(t-a)*(1-nl/(b-a))
        sh+=(b-a)-nl
    return t-sh
if __name__=='__main__':
    src=B+'assets/facecam_fast.mp4'
    D=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout)
    cuts=[]; p=0
    for a,b,n in W: cuts+=[(p/FPS,a/FPS,1),(a/FPS,b/FPS,(b-a)/n)]; p=b
    cuts.append((p/FPS,D,1)); f=[]; L=''
    for k,(a,b,s) in enumerate(cuts):
        f.append(f"[0:v]trim={a:.4f}:{b:.4f},setpts=(PTS-STARTPTS)/{s:.5f}[v{k}];[0:a]atrim={a:.4f}:{b:.4f},asetpts=PTS-STARTPTS,atempo={s:.5f}[a{k}]"); L+=f"[v{k}][a{k}]"
    f.append(f"{L}concat=n={len(cuts)}:v=1:a=1[cv][a];[cv]fps=30,format=yuv420p[v]")
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-filter_complex',';'.join(f),'-map','[v]','-map','[a]',
      '-c:v','libx264','-crf','14','-preset','fast','-g','30','-c:a','aac','-b:a','256k',B+'assets/facecam_fast2.mp4'],check=True)
    print('ok', D, remap(D))

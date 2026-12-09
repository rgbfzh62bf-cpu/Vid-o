# fullcmp.py final.mp4 prefix [delta] : toutes les ancres, réf (haut) / moi (bas), planches de 15
import sys,json,subprocess
mine,pre=sys.argv[1:3]; d=float(sys.argv[3]) if len(sys.argv)>3 else 0.6
a=json.load(open('ana/anchors.json'));r=json.load(open('ana/anchors_ref.json'))
ks=sorted([k for k in a if k in r],key=lambda k:a[k]); T='/tmp/claude-0/s/133654814114/scratchpad'
for b in range(0,len(ks),15):
    g=ks[b:b+15]
    for i,k in enumerate(g):
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(r[k]+4.4+d),'-i','../raw/ref3/ref.mp4','-frames:v','1','-vf',f'crop=888:1760:0:0,scale=200:396,drawtext=text={k}:x=5:y=380:fontsize=14:fontcolor=red',f'{T}/r{i:02d}.png'])
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a[k]+d),'-i',mine,'-frames:v','1','-vf','scale=200:356,pad=200:396:0:20:white',f'{T}/m{i:02d}.png'])
    n=len(g)
    subprocess.run(f"ffmpeg -v error -y -i {T}/r%02d.png -frames:v 1 -vf tile={n}x1 {T}/rt.png && ffmpeg -v error -y -i {T}/m%02d.png -frames:v 1 -vf tile={n}x1 {T}/mt.png && ffmpeg -v error -y -i {T}/rt.png -i {T}/mt.png -filter_complex vstack {pre}{b//15}.jpg && rm {T}/r*.png {T}/m*.png",shell=True)

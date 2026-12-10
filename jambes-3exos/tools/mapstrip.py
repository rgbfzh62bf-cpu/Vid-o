# mapstrip.py final.mp4 out.jpg key dur [fps] : réf (haut) vs moi (bas) alignés sur l'ancre key
import sys,json,subprocess,os
mine,out,k=sys.argv[1:4]; dur=float(sys.argv[4]); fps=float(sys.argv[5]) if len(sys.argv)>5 else 4
a=json.load(open('ana/anchors.json'));r=json.load(open('ana/anchors_ref.json'))
n=int(dur*fps); T='/tmp/claude-0/s/133654814114/scratchpad'
subprocess.run(['ffmpeg','-v','error','-y','-ss',str(r[k]+4.4),'-t',str(dur),'-i','../raw/ref3/ref.mp4','-vf',f'fps={fps},crop=888:1760:0:0,scale=150:297,tile={n}x1','-frames:v','1',f'{T}/a.png'])
subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a[k]),'-t',str(dur),'-i',mine,'-vf',f'fps={fps},scale=150:267,pad=150:297:0:15:white,tile={n}x1','-frames:v','1',f'{T}/b.png'])
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{T}/a.png','-i',f'{T}/b.png','-filter_complex','vstack',out])

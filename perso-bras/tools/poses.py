# crops de poses depuis la réf (temps absolus enregistrement) -> perso/poses/p_<k>.png
import subprocess
from PIL import Image
R='/home/user/Vid-o/raw/ref9/ref.mp4'
P={'back_flex':(1.6,(0,250,800,1530)),'curl':(5.3,(0,500,560,1530)),'biceps_close':(7.8,(0,380,640,1530)),
'side_flex':(13.8,(100,560,720,1530)),'hand_three':(18.8,(150,620,800,1530)),'hang_low':(22.8,(0,700,888,1530)),
'pull_top':(25.3,(100,350,800,1530)),'pushup_top':(42.3,(60,700,830,1250)),'pushup_down':(40.8,(60,700,830,1250)),
'diamond':(36.8,(90,370,500,860)),'dead_hang':(49.0,(0,280,888,1530)),'towel_close':(50.3,(0,450,888,1530)),
'towels_bar':(52.8,(100,350,800,900)),'towel_full':(55.3,(100,300,800,1500)),'pointing':(59.8,(0,780,700,1530)),
'forearms':(62.8,(0,580,800,1530)),'front_hold':(69.3,(0,800,888,1530))}
for k,(t,b) in P.items():
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',R,'-frames:v','1','/tmp/claude-0/s/602360946911/scratchpad/_f.png'])
    Image.open('/tmp/claude-0/s/602360946911/scratchpad/_f.png').crop(b).save(f'perso/poses/p_{k}.png')
print(len(P))

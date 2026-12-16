# Musique de fond (FORMAT stats de la vraie vie, user 16/12) : bed chill très bas sous la voix.
# usage: music.py <track.wav>  -> assets/bgm.wav (durée voix + 0.3 s, -30 LUFS ≈ 16 dB sous la voix, fondu 0.6 s / 1.5 s)
import sys, subprocess, wave
D='/home/user/Vid-o/cardio/'; v=wave.open(D+'assets/voice.wav'); dur=v.getnframes()/v.getframerate()+0.3
subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[1],'-t',f'{dur:.2f}','-af',
  f'loudnorm=I=-30:TP=-9:LRA=7,afade=t=in:d=0.6,afade=t=out:st={dur-1.5:.2f}:d=1.5','-ar','48000','-ac','2',D+'assets/bgm.wav'],check=True)
print('ok',round(dur,2))

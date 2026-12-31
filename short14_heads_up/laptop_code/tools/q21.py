import numpy as np, wave, subprocess
R="SHORT14_FOLDER/"; F=r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\captions_kit\node_modules\@remotion\compositor-win32-x64-msvc"+"\\"; V=r"HOME_FOLDER\Downloads\Egg Hunt review v2.mp4"
print(subprocess.run([F+"ffprobe.exe","-v","error","-show_entries","stream=codec_name,width,height,r_frame_rate,nb_frames,duration","-of","csv=p=0",V],cwd=F,capture_output=True,text=True).stdout)
subprocess.run([F+"ffmpeg.exe","-y","-v","error","-i",V,"-map","0:a","-ar","48000","-c:a","pcm_s16le",R+"look/fin.wav"],cwd=F,check=True)
def rd(p):
    w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels())[:,0].astype(np.float32)/32768
a=rd(R+"look/fin.wav"); b=rd(R+"source/eh_mix.wav"); n=min(len(a),len(b)); print(len(a)/48000,len(b)/48000)
for s in (0,30,60,90,120,150,160):
    i=int(s*48000); x=a[i:i+48000*4]; y=b[i:i+48000*4]; m=min(len(x),len(y)); x=x[:m]; y=y[:m]
    r=np.fft.irfft(np.fft.rfft(x,2*m)*np.conj(np.fft.rfft(y,2*m))); k=int(r.argmax()); k=k-2*m if k>m else k; print(s,"s: shift",k,"samples, match",round(float(np.corrcoef(x[max(0,k):m+min(0,k)],y[max(0,-k):m-max(0,k)])[0,1]),4))
d=20*np.log10(np.sqrt((b**2).mean())); print("level",round(float(d),1),"peak",round(float(20*np.log10(np.abs(b).max())),2))
for f,o in ((1110,"v1"),(3210,"v2"),(4530,"v3")): subprocess.run([F+"ffmpeg.exe","-y","-v","error","-ss",str(f/30+.001),"-i",V,"-frames:v","1","-vf","scale=360:640",R+f"look/{o}.png"],cwd=F,check=True)
from PIL import Image
S=Image.new("RGB",(1080,640)); [S.paste(Image.open(R+f"look/v{k+1}.png"),(k*360,0)) for k in range(3)]; S.save(R+"look/vfin.jpg",quality=92)

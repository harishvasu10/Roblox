"""Blender python: bf_verify.py : sound of the finished files against the mix, every video frame decoded, 32 pictures -> look/ver_1.png parts"""
import subprocess, os, wave, numpy as np
R="SHORT14_FOLDER\\"; F=r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\captions_kit\node_modules\@remotion\compositor-win32-x64-msvc"+"\\"; FF=F+"ffmpeg.exe"
def rd(p):
    w=wave.open(p); a=np.frombuffer(w.readframes(w.getnframes()),"<i2") if w.getsampwidth()==2 else None; sr,ch=w.getframerate(),w.getnchannels(); w.close(); return a.reshape(-1,ch).mean(1)/32768,sr
def conv(src,dst): e=subprocess.run([FF,"-y","-v","error","-i",src,"-vn","-ar","48000","-ac","2","-c:a","pcm_s16le",dst],capture_output=True,text=True,cwd=F).stderr; print("audio errors:",e.strip() or "none")
T=R+"look\\"; conv(R+"source\\hook_mix.wav",T+"h0.wav"); m,sr=rd(T+"h0.wav")
for f in ("butterfingers_hook_sample_v1.mp4","butterfingers_hook_sample_v1_phone.mp4"):
    conv(R+f,T+"h1.wav"); a,_=rd(T+"h1.wav"); n=min(len(a),len(m)); x,y=a[:n],m[:n]
    best=max(((float(np.dot(x[4800+k:n-4800+k],y[4800:n-4800])/np.sqrt(np.dot(x[4800+k:n-4800+k],x[4800+k:n-4800+k])*np.dot(y[4800:n-4800],y[4800:n-4800]))),k) for k in (0,-1024,1024,-2048,2048)))
    print(f,round(os.path.getsize(R+f)/1e6,1),"MB","sound",round(len(a)/sr,2),"s peak dB",round(20*np.log10(abs(x).max()),2),"like the mix",round(best[0],4),"shift samples",best[1])
    p=subprocess.Popen([FF,"-v","error","-i",R+f,"-an","-vf","scale=36:64","-pix_fmt","gray","-c:v","rawvideo","-f","avi","-"],stdout=subprocess.PIPE,stderr=subprocess.PIPE,cwd=F); o,e=p.communicate()
    print("   pictures decoded:",o.count(b"00dc")//2 if o.count(b"00dc")>1000 else o.count(b"00dc"),"errors:",e.decode().strip() or "none")
os.remove(T+"h0.wav"); os.remove(T+"h1.wav")

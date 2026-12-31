import numpy as np, wave, subprocess, os
R="SHORT14_FOLDER/"; F=r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\captions_kit\node_modules\@remotion\compositor-win32-x64-msvc"+"\\"
subprocess.run([F+"ffmpeg.exe","-y","-v","error","-i",r"HOME_FOLDER\Downloads\Egg Hunt sample.mp4","-map","0:a","-ar","48000","-c:a","pcm_s16le",R+"look/fin.wav"],cwd=F,check=True)
def rd(p):
    w=wave.open(p); b=w.getsampwidth(); n=w.readframes(min(w.getnframes(),48000*35)); print(p[-12:],w.getframerate(),w.getnchannels(),b,round(w.getnframes()/w.getframerate(),3)); a=np.frombuffer(n,np.int16).astype(float)/32768 if b==2 else np.frombuffer(n,np.float32).astype(float); return a.reshape(-1,w.getnchannels()).mean(1),w.getframerate()
a,sa=rd(R+"look/fin.wav")
try:
    b,sb=rd(R+"source/eh_mix.wav"); n=min(len(a),len(b)); x=np.fft.rfft(a[:n],2*n); y=np.fft.rfft(b[:n],2*n); c=np.fft.irfft(x*np.conj(y)); k=int(c.argmax()); k=k if k<n else k-2*n; print("shift against the mix",round(k/sa*1000,1),"ms, likeness",round(float(c.max()/np.sqrt((a[:n]**2).sum()*(b[:n]**2).sum())),4))
except Exception as e: print("mix",e)
print("peak dB",round(20*np.log10(abs(a).max()),2)); q=a[:len(a)//48000*48000].reshape(-1,48000); print("loudness per second dB",[round(float(20*np.log10(np.sqrt((s**2).mean())+1e-9)),0) for s in q])
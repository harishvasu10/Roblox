# capmix.py MUSIC NAME UNDER CAP: music at UNDER dB (LUFS) below voice, then never above voice-CAP dB in any 50 ms window while he speaks; speech band dipped 4 dB
import sys,subprocess,numpy as np,wave
from scipy.signal import butter,sosfilt
M,O,U,CAP=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]);SR=48000
def ld(p,ch=2):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float); return x.reshape(-1,ch)
def lufs(p): r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr; return float([l for l in r.splitlines() if l.strip().startswith('I:')][-1].split()[1])
mix=ld('/tmp/a5/mix.wav'); v=ld('/tmp/a5/voice_n.wav',1)[:,0]; N=len(mix)
m=ld(M)[:N]; m=np.pad(m,((0,N-len(m)),(0,0)))
band=sosfilt(butter(2,[300,3500],'band',fs=SR,output='sos'),m,axis=0); m=m-band*(1-10**(-4/20))   # speech-band dip
m*=np.minimum(1,(N/SR-np.arange(N)/SR)/0.5)[:,None]
def ww(p,x):
    y=(np.clip(x,-1,1)*32767).astype(np.int16)
    with wave.open(p,'wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(y.tobytes())
ww('/tmp/cm/_m.wav',m*0.3); g=10**((-14-U-lufs('/tmp/cm/_m.wav'))/20)*0.3; m*=g
hop=int(SR*0.05);nb=N//hop
env=lambda x:20*np.log10(np.sqrt(np.mean(x[:nb*hop].reshape(nb,hop)**2,1))+1e-9)
mix_v=env(v)+2.0  # voice_n is -16 LUFS; final mix is ~-14
need=np.where(mix_v>-40,np.minimum(0,mix_v-CAP-env(m.mean(1))),0)
gd=np.zeros(nb);c=0.0
for i in range(nb): c=need[i] if need[i]<c else c+(need[i]-c)*0.15; gd[i]=c
m*=np.interp(np.arange(N),np.arange(nb)*hop+hop/2,10**(gd/20))[:,None]
out=mix+m; pk=np.abs(out).max(); out*=min(1,0.84/pk) if pk>0.84 else 1
ww(f'/tmp/cm/{O}_mix.wav',out); print(O,'music LUFS',round(lufs('/tmp/cm/_m.wav')+20*np.log10(g/0.3),1),'mix',lufs(f'/tmp/cm/{O}_mix.wav'),'max cap',round(gd.min(),1))

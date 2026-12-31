"""Heads Up sample sound: voice + our effects + song. Usage: python3 mix_sample.py OUT.wav [END_SECONDS]
Each cue: second of the HIT, file, level (dB under the voice), [where in the file the hit sits], [max length].
If the animation moves a hit, change only the second here. Voice is never touched."""
import sys,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H); R=48000
A=P+'/../short14/sfx/'; B=P+'/../short12/sfx/'
def load(f):
    x,r=sf.read(f if '/' in f else f'{H}/{f}.wav',always_2d=True); x=np.repeat(x,2,1) if x.shape[1]==1 else x[:,:2]
    return x if r==R else resample_poly(x,R,r,axis=0)
def tick():
    t=np.arange(int(.09*R))/R; n=np.random.default_rng(4).normal(0,1,len(t))*np.exp(-t*900)
    x=(np.sin(2*np.pi*640*t)+.5*np.sin(2*np.pi*1510*t))*np.exp(-t*70)+.4*n; return np.c_[x,x]
CUES=[ # second, sound, dB under the voice
(0.42,'arm_whoosh_1',7),(0.20,'desk_creak_2',16),(0.86,'rustle_1',18),
(1.47,'TICK',13),(1.85,'TICK',13),(2.13,'TICK',12),(3.36,'press_1',7),(3.55,'desk_creak_1',16),
(4.35,'pencil_1',12),(5.9,'murmur_1',20),(6.55,'desk_lift_1',13),(8.0,'chair_2',11),(9.0,'mitt_2',16),(9.9,'pencil_2',13),
(11.05,'chair_1',11),(12.1,'chalk_1',15),(13.5,'board_1',14),(14.55,B+'pop.wav',16),(15.5,'clack_2',19),
(17.2,'CLACK',7),(17.55,'CLACK',13),(17.9,'CLACK',17),(18.45,'rustle_2',14),(19.3,'TICK',20),(19.5,'TICK',21),
(20.9,'hinge_2',15),(21.12,'hand_step_2',10),(21.5,'desk_creak_1',17),(22.5,'stuck_1',11),(24.3,B+'neck_cracks.wav',16),
(25.2,'desk_creak_2',14),(26.6,'hand_step_1',12),(26.9,'hand_step_3',13),(27.2,'hand_step_4',12),(27.5,'hand_step_2',14),
(28.0,'mitt_1',14),(29.05,'hand_step_3',17),(29.35,'hand_step_3',18),(30.1,'press_1',7),
(30.8,'HEART',22),(31.27,'HEART',22),(31.74,'HEART',22),(32.2,'press_1',8),(33.6,A+'wet_breath.wav',22)]
def sound(k):
    if k=='TICK': return tick()
    if k=='CLACK': return load('clack_1')
    if k=='HEART': return load(A+'heartbeat_loop.wav')[:int(.8*R)]
    return load(k)
C={ # openings to choose from: replace the cues before 4.05 s
'C':[(0.10,'hand_step_1',9),(0.24,'desk_creak_1',14),(0.33,'hand_step_2',8),(0.50,'hand_step_4',7),(0.55,'arm_whoosh_1',9),(0.66,'hand_step_1',6),(0.82,'hand_step_2',5),(0.98,'stuck_2',8),(1.12,'press_2',8),(1.3,'rustle_1',15),(1.47,'TICK',15),(1.85,'TICK',15),(2.2,'desk_creak_2',13),(2.75,A+'wet_breath.wav',14),(3.36,'press_1',5),(3.6,'desk_creak_1',14)],
'A':[(0.10,'desk_creak_1',10),(0.42,'arm_whoosh_1',5),(0.62,'press_2',4),(0.64,'stuck_2',7),(0.68,'hand_step_2',6),(0.95,'rustle_1',12),(1.15,'desk_creak_2',13),(1.47,'TICK',15),(1.85,'TICK',15),(2.4,A+'wet_breath.wav',14),(3.36,'press_1',5),(3.6,'desk_creak_1',14)],
'B':[(0.05,'desk_lift_2',7),(0.45,'arm_whoosh_1',7),(0.75,'pencil_1',9),(0.95,'chair_2',9),(1.1,'desk_creak_2',11),(1.47,'desk_creak_1',14),(1.85,'desk_creak_1',14),(2.2,A+'wet_breath.wav',14),(2.75,'chair_1',8),(2.95,'hand_step_3',13),(3.36,'press_1',5),(3.6,'desk_creak_1',14)]}
def main(out,end=34.2,opening=None):
    N=int(end*R); v=load(P+'/voice/heads_up_voice_adam_1.35x_v2.wav')[:N]; fx=np.zeros((N+4*R,2)); V=-17.0; rep=[]
    hp=butter(2,45,'hp',fs=R,output='sos')
    for t,k,under in (C[opening]+[c for c in CUES if c[0]>=4.05] if opening else CUES):
        x=sosfilt(hp,sound(k),axis=0); m=np.abs(x.mean(1)); w=int(.05*R); e=np.sqrt(np.convolve(m*m,np.ones(w)/w,'same')+1e-12); h=int(m.argmax())
        g=10**((V-under-20*np.log10(e.max()))/20); g=min(g,.6/np.abs(x).max()); x=x*g
        f=int(.008*R); x[:f]*=np.linspace(0,1,f)[:,None]; f=min(int(.06*R),len(x)//3); x[-f:]*=np.linspace(1,0,f)[:,None]
        s=int(t*R)-h; a=max(0,-s); s=max(0,s); x=x[a:]
        if s<N: fx[s:s+len(x)]+=x[:len(fx)-s]; rep.append((t,k.split('/')[-1],round(20*np.log10(e.max()*g),1)))
    # dark room tone from the lights going out, off for the school-bell cut
    rt=load('room_tone_1'); q=np.sqrt((rt**2).mean()); rt=np.tile(rt*10**((V-26)/20)/q,(3,1)); s=int(17.2*R); L=N-s
    if L>R:
        r=rt[:L].copy(); f=R//2; r[:f]*=np.linspace(0,1,f)[:,None]; fx[s:s+len(r)]+=r
    fx=fx[:N]; song=load(P+'/../music/old_ballroom/final/horror piano BG music.mp3')[:N]*10**(-15/20)
    # silence of dark sounds on the hard stop at 4.05, then a day scene
    # effects + song duck for a few ms where the sum would pass 0.84; the voice stays untouched
    from scipy.ndimage import maximum_filter1d,minimum_filter1d,uniform_filter1d
    b=fx+song; w=int(.012*R)|1; need=np.clip((.84-maximum_filter1d(np.abs(v).max(1),w))/(maximum_filter1d(np.abs(b).max(1),w)+1e-9),0,1)
    b*=uniform_filter1d(minimum_filter1d(need,w),w)[:,None]; mix=v+b; print('peak',round(np.abs(mix).max(),3))
    f=int(.02*R); mix[-f:]*=np.linspace(1,0,f)[:,None]; sf.write(out,mix,R,subtype='PCM_24'); sf.write(out[:-4]+'_effects_only.wav',fx,R,subtype='PCM_24')
    for r in rep: print(*r)
if __name__=='__main__': main(sys.argv[1],float(sys.argv[2]) if len(sys.argv)>2 else 34.2,sys.argv[3] if len(sys.argv)>3 else None)

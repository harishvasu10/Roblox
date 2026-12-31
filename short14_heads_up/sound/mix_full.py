"""Heads Up FULL FILM sound (opening A): voice + our effects + song. Usage: python3 mix_full.py OUT.wav [END_SECONDS]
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

FULL=[ # clips 34-150. '>' before the name = the second is the START of the sound, not its loudest point
(34.28,'>gate_1',17),(35.92,'>boots_1',19),(38.60,'chair_1',19),(40.45,'>gift_1',13),(41.60,'>snore_1',15),
(44.45,'>laugh_class',9),(46.45,'>laugh_penny',7),(47.94,'chair_2',20),(48.9,'TICK',18),(49.25,'TICK',18),(49.6,'TICK',18),(50.35,'>hangers_1',14),
(52.6,'sleeve_1',20),(53.55,'>drips_1',12),(57.2,'>key_1',10),(58.75,'desk_creak_1',19),
(61.18,'CLACK',6),(61.5,'CLACK',13),(61.8,'CLACK',17),(63.35,B+'pop.wav',15),(64.55,A+'wet_breath.wav',12),(67.4,'desk_creak_2',13),(68.4,A+'many_blinks.wav',14),
(71.3,A+'wet_breath.wav',11),(71.5,'rustle_1',17),(73.5,'TICK',14),(73.75,'TICK',15),(75.55,'CLACK',6),
(77.9,'>playground_1',17),(81.0,'>night_1',17),(85.5,'>RAIN',19),(86.93,'>doorbell_1',6),(88.2,'>mailslot_1',12),(89.6,'>drips_1',14),(94.45,'drips_1',9),
(97.8,'CLACK',5),(98.1,'CLACK',9),(98.4,'CLACK',11),(98.7,'CLACK',12),(99.35,'>boots_1',9),(102.6,'>buttons_1',10),(106.2,'sleeve_1',18),(108.2,'desk_creak_1',12),
(110.9,'tap_1',12),(111.2,'tap_1',11),(112.15,'tap_1',10),(112.62,'tap_1',10),(113.1,'tap_1',10),(112.17,'HEART',13),(112.64,'HEART',12),(113.12,'HEART',11),(115.2,'HEART',9),(115.75,'HEART',9),
(117.1,'sleeve_1',17),(119.9,'rustle_1',18),(120.7,'TICK',16),(122.75,'TICK',12),(124.0,'>sleeve_1',9),(126.4,'>hangers_1',18),(128.95,B+'pop.wav',14),(129.55,'clack_3',19),
(131.65,'crash_2',2),(132.45,'arm_whoosh_2',10),(133.6,'desk_creak_2',13),(134.55,'press_1',5),(137.1,'drips_1',13),(138.0,A+'many_blinks.wav',16),
(139.9,'>shake_1',9),(141.0,'land_1',9),(141.85,'land_1',9),(143.6,'land_1',12),(144.0,'>cassette_1',12),(145.5,'>gate_1',21),(147.0,'chalk_2',17),
(148.5,'button',16),(149.9,'sleeve_1',17),(151.1,'>fold_1',11),(152.7,'>gulp_1',9),(153.5,'>gate_1',19),(153.6,'>murmur_2',17),
(158.1,'CLACK',5),(158.35,'CLACK',13),(160.4,'desk_creak_2',14),(161.2,'hand_step_2',14),(163.1,'hand_step_1',10),(163.4,'hand_step_3',11),(163.7,'hand_step_4',11),(164.0,'hand_step_2',10),
(164.7,'TICK',14),(164.95,'TICK',15),(166.75,'chair_1',18),(167.25,'chair_1',18),(168.45,B+'pop.wav',15),(170.25,'press_1',4)]

def sound(k):
    k=k.lstrip('>')
    if k=='button': return load('buttons_1')[:int(.6*R)]
    if k=='RAIN': # 85.5 to 153.4 s: two rain takes laid over each other without a seam
        x=load('rain_1'); f=R*2; a=np.linspace(0,1,f)[:,None]; body=x[:-f].copy(); body[:f]=x[:f]*np.sqrt(a)+x[-f:]*np.sqrt(1-a)
        L=int((153.4-85.5)*R); y=np.tile(body,(L//len(body)+1,1))[:L].copy(); t=np.arange(L)/R+85.5; g=np.ones(L)
        for p,q,d in ((95.7,97.7,.0),(114.55,116.0,.0),(145.4,147.8,.0),(93.9,95.6,.45),(135.6,137.6,.35)): # other places are silent, the held breath is quieter
            m=(t>=p)&(t<q); g[m]=d
        from scipy.ndimage import uniform_filter1d
        return y*uniform_filter1d(g,int(.06*R))[:,None]
    if k=='TICK': return tick()
    if k=='CLACK': return load('clack_1')
    if k=='HEART': return load(A+'heartbeat_loop.wav')[:int(.8*R)]
    return load(k)
C={ # openings to choose from: replace the cues before 4.05 s
'C':[(0.10,'hand_step_1',9),(0.24,'desk_creak_1',14),(0.33,'hand_step_2',8),(0.50,'hand_step_4',7),(0.55,'arm_whoosh_1',9),(0.66,'hand_step_1',6),(0.82,'hand_step_2',5),(0.98,'stuck_2',8),(1.12,'press_2',8),(1.3,'rustle_1',15),(1.47,'TICK',15),(1.85,'TICK',15),(2.2,'desk_creak_2',13),(2.75,A+'wet_breath.wav',14),(3.36,'press_1',5),(3.6,'desk_creak_1',14)],
'A':[(0.10,'desk_creak_1',10),(0.42,'arm_whoosh_1',5),(0.62,'press_2',4),(0.64,'stuck_2',7),(0.68,'hand_step_2',6),(0.95,'rustle_1',12),(1.15,'desk_creak_2',13),(1.47,'TICK',15),(1.85,'TICK',15),(2.4,A+'wet_breath.wav',14),(3.36,'press_1',5),(3.6,'desk_creak_1',14)],
'B':[(0.05,'desk_lift_2',7),(0.45,'arm_whoosh_1',7),(0.75,'pencil_1',9),(0.95,'chair_2',9),(1.1,'desk_creak_2',11),(1.47,'desk_creak_1',14),(1.85,'desk_creak_1',14),(2.2,A+'wet_breath.wav',14),(2.75,'chair_1',8),(2.95,'hand_step_3',13),(3.36,'press_1',5),(3.6,'desk_creak_1',14)]}
def main(out,end=34.2,opening=None):
    N=int(end*R); v=load(P+'/voice/heads_up_voice_adam_1.35x_v2.wav')[:N]; v=np.pad(v,((0,max(0,N-len(v))),(0,0))); fx=np.zeros((N+70*R,2)); V=-17.0; rep=[]
    hp=butter(2,45,'hp',fs=R,output='sos')
    for t,k,under in sorted([c for c in C[opening or 'A']+[c for c in CUES if c[0]>=4.05]+FULL if c[0]<end]):
        x=sosfilt(hp,sound(k),axis=0); m=np.abs(x.mean(1)); w=int(.05*R); e=np.sqrt(np.convolve(m*m,np.ones(w)/w,'same')+1e-12); h=0 if k[0]=='>' else int(m.argmax())
        g=10**((V-under-20*np.log10(e.max()))/20); g=min(g,.6/np.abs(x).max()); x=x*g
        f=int(.008*R); x[:f]*=np.linspace(0,1,f)[:,None]; f=min(int(.06*R),len(x)//3); x[-f:]*=np.linspace(1,0,f)[:,None]
        s=int(t*R)-h; a=max(0,-s); s=max(0,s); x=x[a:]
        if s<N: fx[s:s+len(x)]+=x[:len(fx)-s]; rep.append((t,k.split('/')[-1],round(20*np.log10(e.max()*g),1)))
    # dark room tone from the lights going out, off for the school-bell cut
    rt=load('room_tone_1'); q=np.sqrt((rt**2).mean()); rt=np.tile(rt*10**((V-26)/20)/q,(3,1)); s=int(17.2*R); L=min(N,int(34.2*R))-s
    if L>R:
        r=rt[:L].copy(); f=R//2; r[:f]*=np.linspace(0,1,f)[:,None]; fx[s:s+len(r)]+=r
    for a0,b0 in ((61.2,75.5),(158.1,170.8)): # dark class again
        if N>b0*R-1:
            n=int((b0-a0)*R); r=np.tile(rt,(2,1))[:n].copy(); f=R//3; r[:f]*=np.linspace(0,1,f)[:,None]; r[-f:]*=np.linspace(1,0,f)[:,None]; fx[int(a0*R):int(a0*R)+n]+=r
    fx=fx[:N]; song=load(P+'/../music/old_ballroom/final/horror piano BG music.mp3'); song=np.tile(song,(int(np.ceil(N/len(song))),1))[:N]*10**(-15/20)
    # silence of dark sounds on the hard stop at 4.05, then a day scene
    # effects + song duck for a few ms where the sum would pass 0.84; the voice stays untouched
    from scipy.ndimage import maximum_filter1d,minimum_filter1d,uniform_filter1d
    b=fx+song; w=int(.012*R)|1; need=np.clip((.84-maximum_filter1d(np.abs(v).max(1),w))/(maximum_filter1d(np.abs(b).max(1),w)+1e-9),0,1)
    b*=uniform_filter1d(minimum_filter1d(need,w),w)[:,None]; mix=v+b; print('peak',round(np.abs(mix).max(),3))
    f=int(.02*R); mix[-f:]*=np.linspace(1,0,f)[:,None]; sf.write(out,mix,R,subtype='PCM_24'); sf.write(out[:-4]+'_effects_only.wav',fx,R,subtype='PCM_24')
    for r in rep: print(*r)
if __name__=='__main__': main(sys.argv[1],float(sys.argv[2]) if len(sys.argv)>2 else 170.8,sys.argv[3] if len(sys.argv)>3 else None)

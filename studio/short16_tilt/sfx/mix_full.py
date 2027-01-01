"""Tilt FULL FILM sound: voice + our effects + own warm song. Usage: python3 mix_full.py OUT.wav [END or 0] [HOOK 1|2|3]
Each cue: second of the HIT, file, level (dB under the voice), max length. '>' = the second is the START of the sound.
If the animation moves a hit, change only the second here. The voice is never touched. Hook 1 = sofa ride, 2 = town tips, 3 = the mouth."""
import sys,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
from scipy.ndimage import maximum_filter1d,minimum_filter1d,uniform_filter1d
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H); R=48000
A=P+'/../short14/sfx/'; B=P+'/../short12/sfx/'; C=P+'/../short17/sfx/'; D=P+'/../short18/sfx/'
def load(f):
    x,r=sf.read(f if '/' in f else f'{H}/{f}.wav',always_2d=True); x=np.repeat(x,2,1) if x.shape[1]==1 else x[:,:2]
    return x if r==R else resample_poly(x,R,r,axis=0)
HOOK={
1:[(0.0,'>sofa',8,1.7),(1.74,'>bins',11,1.0),(2.70,'snap',4),(3.0,'>'+C+'gulp_1.wav',12)],
2:[(0.0,'>groan',7,1.6),(0.9,'>bins',11,1.2),(1.6,'>sofa',14,1.0),(2.70,'snap',4),(3.0,'>'+C+'gulp_1.wav',12)],
3:[(0.0,'>breath',9,1.3),(0.9,'>sofa',12,1.2),(1.9,'>slurp',11,.8),(2.70,'snap',4),(3.0,'>'+C+'gulp_1.wav',12)]}
M=B+'pop.wav'; K=C+'tap_1.wav'
CUES=[(4.0,'>breath',13,1.1),(4.1,'>groan',18,1.0),*[(5.16+i*.13,K,17+i%2) for i in range(4)],(5.78,'>slurp',11,1.0),
(7.60,'click',5),(8.6,'>'+C+'snore_1.wav',14,1.1),(11.12,'click',12),(13.55,A+'door_bang.wav',15),(13.68,'>'+C+'arm_whoosh_1.wav',12),(13.95,'>'+C+'arm_whoosh_2.wav',13),
(16.02,'>'+C+'chair_1.wav',13,.9),(17.48,'>'+A+'wet_step.wav',10),(19.0,'>'+C+'rustle_1.wav',14,.8),(19.95,D+'creak.wav',15),(21.72,K,11),(22.0,K,13),
(24.02,'>crack',17,.6),(26.04,'>'+B+'breath.wav',18,.5),(27.62,C+'hinge_1.wav',13),(31.32,B+'clink_1.wav',12),
(32.26,'pop',7),(32.55,C+'land_1.wav',13),(32.75,C+'land_1.wav',15),(33.32,'>'+C+'stuck_1.wav',12,.6),(34.50,'pop',7),(34.56,'lamp',13),
(35.38,'pop',7),(35.5,A+'door_bang.wav',15),(35.8,A+'squeak_bubble.wav',15),(36.68,'pop',8),(36.9,'meow',9),(38.24,'>'+C+'rustle_2.wav',15,1.0),
(41.44,'>'+C+'laugh_class.wav',17,1.0),(45.96,'pop',11),(46.05,'click',14),(48.62,C+'stuck_2.wav',14),
(54.34,'bell',2),(54.42,D+'bell.wav',9),(57.32,K,11),(57.55,K,14),(58.30,'>'+C+'sleeve_1.wav',10,1.2),(59.9,'>sofa',15,.9),
(62.92,'>'+C+'stuck_1.wav',11,.5),(63.05,A+'squeak_bubble.wav',18),(64.16,'>'+D+'boots.wav',11,1.5),(67.02,'>siren',9,1.0),(67.05,'>groan',16,.8),(68.30,'strap',8),
(69.03,'>'+C+'cassette_1.wav',13,1.3),(71.0,'>'+D+'creak.wav',11,.6),(71.68,A+'door_bang.wav',9),(73.90,'pop',5),(73.97,'click',9),(74.70,'>'+C+'sleeve_1.wav',10,.9),
(78.32,'lamp',5),(79.62,'lamp',7),(80.02,K,6),(80.75,'>'+C+'rustle_1.wav',14,.5),(81.6,'>'+C+'arm_whoosh_1.wav',13),(83.02,'lamp',4),(84.72,'>'+C+'hinge_2.wav',8,1.2),
(87.50,'>groan',4,2.0),(89.06,'strap',5),(89.32,'strap',6),(89.55,'strap',5),(90.5,C+'mitt_1.wav',12),(91.3,C+'mitt_2.wav',13),(92.64,'>'+D+'rattle.wav',18,.9),
(96.60,'>crack',10,.5),*[(96.62+i*.09,K,8) for i in range(8)],(98.46,'>groan',9,.9),(99.46,'>breath',3,2.2),(102.02,'>bins',8,.5),(102.4,'>bins',9,.5),
(106.94,'crack',5),(107.0,'lamp',8),(107.9,'>bins',14,.8),(109.16,C+'press_1.wav',7),(110.24,'pop',5),(110.3,'crack',11),(111.2,'pop',7),(111.7,'pop',8),(112.2,'pop',8),(112.3,'crack',14),
(113.18,'>groan',7,1.0),(114.34,'bigpop',2),(114.34,M,7),(114.5,'>scream',9,1.3),(117.28,'bigpop',4),(117.62,'bigpop',4),(118.24,'crack',6),(119.6,'>groan',14,1.0),
(121.06,'bigpop',4),(121.34,'bigpop',4),(121.84,'>slurp',6),(123.45,'>groan',11,.6),(124.34,'>'+C+'sleeve_1.wav',10,.7),(125.7,'>breath',14,1.3),
(129.19,C+'stuck_2.wav',10),(130.28,'bigpop',-2),(130.28,M,1),(130.33,A+'balloon_pop.wav',9),(131.36,'boom',-4),(131.38,A+'wall_crack.wav',8),(131.40,C+'land_1.wav',4),(131.7,'>'+C+'crash_2.wav',15,1.0),
(133.9,C+'land_1.wav',10),(136.26,'>'+C+'pencil_1.wav',14,.5),(136.55,'>'+D+'cheer.wav',11,1.6),(139.50,B+'clink_2.wav',10),(142.58,'>'+C+'rustle_2.wav',18,.9),(144.80,'>'+C+'chalk_1.wav',18,.6),
(145.70,'click',5),(148.56,'>'+C+'sleeve_1.wav',20,.7),(150.56,'>'+D+'cheer.wav',18,1.6),(154.14,C+'stuck_2.wav',13)]
W=C+'../../short14/sfx/kids_birds_garden.wav'
BEDS=[('wind',25,((0,6.8),(57.0,87.0),(87.0,102.7),(104.4,131.0))),('wind',19,((102.75,104.4),)),(C+'night_1.wav',30,((6.9,13.5),(43.5,54.3),(124.0,125.0),(142.4,149.2))),(W,29,((18.8,21.6),(32.1,43.4),(133.4,142.3),(149.3,155.4)))]
SILENT=((54.28,57.0),(96.55,99.4),(102.7,104.6)) # song out: the bell, the squeeze, "That's when it hit me"
def main(out,end=None,hook=1):
    v=load(P+'/voice/tilt_voice_adam_1.35x.wav'); T=4680/30; N=int((end or T)*R); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))); fx=np.zeros((N+10*R,2)); V=-17.0
    hp=butter(2,45,'hp',fs=R,output='sos'); cache={}; rep=[]
    for c in sorted(HOOK[hook]+CUES,key=lambda c:c[0]):
        t,k,under=c[:3]; start=k[0]=='>'; n=k.lstrip('>')
        if t>=N/R: continue
        if n not in cache:
            y=sosfilt(hp,load(n),axis=0)
            if n=='boom': y=np.tanh(y/np.abs(y).max()*2.5) # overtones, so a phone plays the low hit too
            cache[n]=y
        x=cache[n].copy(); w=int(.05*R); e=np.sqrt(np.convolve((x.mean(1))**2,np.ones(w)/w,'same')+1e-12); on=int(np.argmax(e>e.max()*.05)); x=x[on:]; e=e[on:]
        h=0 if start else int(np.abs(x.mean(1)).argmax())
        if not start and h>.12*R: x=x[h-int(.12*R):]; h=int(.12*R) # keep only the run-in of the hit
        if len(c)>3: x=x[:int(c[3]*R)+h]
        g=10**((V-under)/20)/e.max(); g=min(g,.7/np.abs(x).max()); x=x*g
        f=int(.008*R); x[:f]*=np.linspace(0,1,f)[:,None]; f=min(int(.12*R),len(x)//3); x[-f:]*=np.linspace(1,0,f)[:,None]
        s=int(t*R)-h; a=max(0,-s); s=max(0,s); x=x[a:]; L=min(len(x),len(fx)-s); fx[s:s+L]+=x[:L]; rep.append(t)
    fx=fx[:N]
    for n,u,P2 in BEDS:
        b=load(n); f=R//2; body=b[:-f].copy(); a=np.linspace(0,1,f)[:,None]; body[:f]=b[:f]*np.sqrt(a)+b[-f:]*np.sqrt(1-a); body*=10**((V-u)/20)/np.sqrt((body**2).mean())
        for p,q in P2:
            s,e=int(p*R),min(N,int(q*R)); L=e-s
            if L<R//2: continue
            r=np.tile(body,(L//len(body)+1,1))[:L].copy(); f=R//5
            if p>0: r[:f]*=np.linspace(0,1,f)[:,None]
            r[-f:]*=np.linspace(1,0,f)[:,None]; fx[s:e]+=r
    s0,lo=load('song_warm_pads_start'),load('song_warm_pads_loop'); song=np.concatenate([s0]+[lo]*2)[:N]
    rv=np.sqrt((v**2).mean()); song*=rv*10**(-15/20)/np.sqrt((song**2).mean()) # 15 dB under the voice, no ducking
    g=np.ones(N)
    for p,q in SILENT: g[int(p*R):min(N,int(q*R))]=0
    if not end: k=int(154.9*R); g[k:]=np.linspace(1,0,N-k)
    g=uniform_filter1d(g,int(.06*R))[:,None]; song*=g; b=fx+song
    w=int(.012*R)|1; need=np.clip((.84-maximum_filter1d(np.abs(v).max(1),w))/(maximum_filter1d(np.abs(b).max(1),w)+1e-9),0,1)
    b*=uniform_filter1d(minimum_filter1d(need,w),w)[:,None]; mix=v+b
    f=int(.02*R); mix[-f:]*=np.linspace(1,0,f)[:,None]; sf.write(out,mix,R,subtype='PCM_24'); print('peak',round(np.abs(mix).max(),3),'sec',N/R,'cues',len(rep),'voice untouched',np.allclose((mix-b)[:-f],v[:-f]))
    q=R//2 # warn where effects cover the voice
    for i in range(0,N-q,q):
        a=np.sqrt((v[i:i+q]**2).mean()); c=np.sqrt((b[i:i+q]**2).mean())
        if a>.03 and c>a*.6: print('loud against voice at',i/R,round(20*np.log10(c/a),1),'dB')
if __name__=='__main__': main(sys.argv[1],float(sys.argv[2]) if len(sys.argv)>2 and sys.argv[2]!='0' else None,int(sys.argv[3]) if len(sys.argv)>3 else 1)

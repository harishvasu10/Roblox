"""The Hook FULL FILM sound: voice + our effects + our horror song. Usage: python3 mix_full.py OUT.wav [END or 0] [HOOK 1|2|3]
Each cue: second of the HIT, file, level (dB under the voice), max length. '>' = the second is the START of the sound.
If the animation moves a hit, change only the second here. The voice is never touched. Hook 1 = the race, 2 = the hand over the street, 3 = the rope."""
import sys,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
from scipy.ndimage import maximum_filter1d,minimum_filter1d,uniform_filter1d
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H); R=48000
A=P+'/../short14/sfx/'; B=P+'/../short12/sfx/'; C=P+'/../short17/sfx/'; D=P+'/../short18/sfx/'
def load(f):
    x,r=sf.read(f if '/' in f else f'{H}/{f}.wav',always_2d=True); x=np.repeat(x,2,1) if x.shape[1]==1 else x[:,:2]
    return x if r==R else resample_poly(x,R,r,axis=0)
E=P+'/../short19/sfx/'
HOOK={
1:[(0.0,'>hull',12,1.6),(1.3,'>rope_hum',14,1.1),(2.2,'>scream1',7,1.2),(3.62,'sail_open',5)],
2:[(0.0,'>hull',10,1.4),(1.0,E+'boom.wav',11),(2.38,'>scream1',7,1.1),(3.84,'sail_open',5)],
3:[(0.0,'>rope_hum',8,1.9),(2.38,'>scream1',7,1.1),(3.84,'sail_open',5)]}
K=C+'tap_1.wav'
CUES=[(5.68,'>'+C+'stuck_1.wav',12,.6),(5.90,'squeak',9),(9.64,'>'+E+'breath.wav',13,1.1),(10.82,'sail_open',11),(12.46,'>rope_hum',13,1.0),(14.58,K,13),(16.02,'>'+C+'chalk_1.wav',13,.8),
(17.32,'>scream3',8,1.0),(18.90,'>'+B+'splash.wav',15,.7),(20.0,'>'+E+'wind.wav',10,1.8),(20.3,'>hats',13,1.0),(21.15,'>scream2',8,1.0),(22.64,'>'+C+'press_1.wav',16,.6),(24.5,'>hats',15,.9),
*[(26.38+i*.12,K,15+i%2) for i in range(6)],(27.54,'sail_open',9),(29.72,'>'+C+'buttons_1.wav',12,.6),(32.06,C+'switch_1.wav',11),(33.42,'>hats',9,1.0),(34.66,C+'land_1.wav',12),
(35.74,'>cast',10,1.1),(38.02,'>scream2',8,.9),(38.98,'>cast',11,.8),(39.88,E+'pop.wav',7),(40.98,'sail_fall',8),(42.86,'>hull',8,1.6),*[(43.92+i*.17,A+'door_bang.wav',12+i%2) for i in range(6)],
(46.28,'>'+C+'rustle_1.wav',17,.7),(47.6,'>scream3',11,1.0),(48.5,'>cast',10,.7),(49.24,E+'strap.wav',6),(50.68,'squeak',7),(54.48,B+'clink_1.wav',11),
(57.15,'>'+E+'wind.wav',10,1.8),(59.84,'>'+C+'sleeve_1.wav',15,.8),(60.3,'>rope_hum',14,.6),(60.78,'>scream1',3,1.4),(61.95,E+'bell.wav',11),(62.6,E+'bell.wav',13),(66.34,'sail_open',2),(69.13,C+'land_1.wav',7),(69.45,'>scream2',7,.8),(69.9,'squeak',5),
(74.96,'>'+C+'desk_lift_1.wav',12,1.0),(80.0,'>'+E+'wind.wav',12,1.8),(81.9,'>scream1',5,1.8),(84.35,'ladder',2),(87.28,'>'+C+'boots_1.wav',14,.9),
(91.5,'>rope_hum',5,1.6),(93.25,'>scream1',5,1.2),(94.33,'squeak',5),(97.98,'squeak',7),(104.28,'>bigbreath',12,1.6),(107.96,'iron',9),(111.86,'>hull',7,1.8),(116.04,'>rope_hum',11,1.5),(118.0,'squeak',9),
(122.10,'>cast',6,1.2),(123.33,E+'strap.wav',4),(125.2,'sail_fall',6),(125.6,'>hull',6,2.6),(128.10,'>hats',17,1.2),(130.2,'>bigbreath',6,2.6),(136.64,B+'clink_2.wav',13),(138.76,'>rope_hum',13,1.0),(139.95,'iron',5),
(141.7,'>bigbreath',5,3.0),(143.9,'>hats',7,1.5),*[(145.76+i*.2,C+'land_1.wav',15) for i in range(4)],(148.08,'squeak',12),(154.56,E+'strap.wav',9),(157.02,'>'+E+'breath.wav',14,1.1),(158.55,'>bigbreath',12,.8)]
W=C+'../../short14/sfx/kids_birds_garden.wav'
BEDS=[('wind',24,((0,6.8),(9.4,57.4),(125.9,159.0))),('wind',20,((57.4,125.3),)),(W,27,((6.9,9.4),(148.8,158.0)))]
SILENT=((84.3,86.6),(125.6,128.2),(157.9,158.5)) # song out: the ladder breaks, the town stops, the last Hook
def main(out,end=None,hook=1):
    v=load(P+'/voice/hook_voice_adam_1.35x.wav'); T=4801/30; N=int((end or T)*R); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))); fx=np.zeros((N+10*R,2)); V=-17.0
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
    song=load(P+'/../music/old_ballroom/final/locker_man_song_full_2m50.wav')[:N] # our horror song (Harish 1 Jan 2027), every Short
    rv=np.sqrt((v**2).mean()); song*=rv*10**(-15/20)/np.sqrt((song**2).mean()) # 15 dB under the voice, no ducking
    g=np.ones(N)
    for p,q in SILENT: g[int(p*R):min(N,int(q*R))]=0
    if not end: k=int(159.0*R); g[k:]=np.linspace(1,0,N-k)
    g=uniform_filter1d(g,int(.06*R))[:,None]; song*=g; b=fx+(0 if os.environ.get('NOSONG') else song)
    w=int(.012*R)|1; need=np.clip((.84-maximum_filter1d(np.abs(v).max(1),w))/(maximum_filter1d(np.abs(b).max(1),w)+1e-9),0,1)
    b*=uniform_filter1d(minimum_filter1d(need,w),w)[:,None]; mix=v+b
    f=int(.02*R); mix[-f:]*=np.linspace(1,0,f)[:,None]; sf.write(out,mix,R,subtype='PCM_24'); print('peak',round(np.abs(mix).max(),3),'sec',N/R,'cues',len(rep),'voice untouched',np.allclose((mix-b)[:-f],v[:-f]))
    q=R//2 # warn where effects cover the voice
    for i in range(0,N-q,q):
        a=np.sqrt((v[i:i+q]**2).mean()); c=np.sqrt((b[i:i+q]**2).mean())
        if a>.03 and c>a*.6: print('loud against voice at',i/R,round(20*np.log10(c/a),1),'dB')
if __name__=='__main__': main(sys.argv[1],float(sys.argv[2]) if len(sys.argv)>2 and sys.argv[2]!='0' else None,int(sys.argv[3]) if len(sys.argv)>3 else 1)

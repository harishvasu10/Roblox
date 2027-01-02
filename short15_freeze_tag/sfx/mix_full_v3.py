"""Freeze Tag FULL FILM sound v3 (4K film, new acting): voice + our effects + song. Usage: python3 mix_full.py OUT.wav [END] [HOOK 1|2|3]
Each cue: second of the HIT, file, level (dB under the voice), max length. '>' = the second is the START of the sound.
If the animation moves a hit, change only the second here. The voice is never touched."""
import sys,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
from scipy.ndimage import maximum_filter1d,minimum_filter1d,uniform_filter1d
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H); R=48000
A=P+'/../short14/sfx/'; B=P+'/../short12/sfx/'
def load(f):
    x,r=sf.read(f if '/' in f else f'{H}/{f}.wav',always_2d=True); x=np.repeat(x,2,1) if x.shape[1]==1 else x[:,:2]
    return x if r==R else resample_poly(x,R,r,axis=0)
HOOK={
1:[(0.0,'>boots',9,1.9),(0.3,'>rattle',16,1.2),(1.30,'iron_hand',7),(2.04,'clack',5),(2.7,'>hiss',16)],
2:[(0.0,'>frost',14),(0.3,'creak',14),(1.45,'>rattle',12,1.0),(2.04,'clack',5),(2.7,'>hiss',16)],
3:[(0.0,'>boots',13,1.4),(0.9,'creak',10),(1.55,'coals',17,.8),(1.95,'iron_hand',8),(2.10,'clack',5),(2.7,'>hiss',16)]}
def cl(t,n,step,k='clack',u=8): return [(t+i*step,k,u+abs((i*7)%5-2)*.8) for i in range(n)]
CUES=[(3.8,'tick',18),(4.3,'iron_hand',12),(4.7,'>stream',11,1.5),(6.34,'clack',9),(8.42,'>rattle',7,1.0),(9.48,'>can',11,1.2),
(10.7,'>boots',19,1.4),(12.55,'peas',20,.6),(13.02,'>scissors',10,.9),(14.0,'>reel',12,1.2),(16.3,'creak',19),(18.2,'>freezer',13,1.4),
(20.68,'peas',10),(23.1,'peas',8),(24.45,'gloves',20,.4),(25.7,'>stream',9,1.5),(27.04,'clack',9),(27.6,'>freezer',17,1.0),
(30.2,'>egg',9),(32.88,B+'pop.wav',12),(34.38,'clack',18),*[(36.95+i*.07,'peas',16+i%3) for i in range(11)],
(38.72,'>frost',14,1.0),(41.86,'>hiss',7),(42.5,B+'pop.wav',15),(43.25,'gloves',17,.4),(45.9,'>night',18,.85),(46.9,'>rattle',12,.9),(47.95,'stove_door',16),(48.18,'iron_hand',6),
(50.63,'>stream',13,.9),(51.74,'creak',9),(53.16,'toast',9),(53.4,'>kettle',21,.9),(54.75,'>joints',8,1.2),(56.8,'>frost',11,1.0),(58.9,'tick',13),(60.3,'stove_door',14),
(62.76,'tick',8),(64.30,'iron_hand',14),(64.70,'lock',6),(65.4,'>cheer',11,2.3),(67.9,'>can',21,.5),(69.4,'>scissors',11,1.0),(70.6,'gloves',21,.4),
(73.5,A+'wet_breath.wav',17),(76.46,'frost',11,.8),(80.5,'>rattle',14,.7),(81.60,'tick',12),(82.6,'>frost',8,1.2),(84.2,'gloves',21,.4),
(87.34,'iron_hand',7),(88.07,'>stream',10,.7),(88.80,'clack',5),(89.72,'>handtruck',10,1.2),(91.0,'>freezer',12,.9),(92.2,'tick',17),(92.75,'tick',15),
(94.40,'tick',13),(94.9,'tick',14),(95.0,'>truck',10,1.6),(97.0,'>musicbox',10,1.4),(98.0,'>boots',13,1.0),(99.52,'gloves',8),(100.0,'>boots',15,1.2),(101.60,'iron_hand',5),
*cl(102.7,11,.13),(103.45,'>rattle',11,.85),(105.3,'>hiss',8),(105.9,'creak',12),(106.78,'coals',7),(107.78,'bell',9,1.6),(108.75,'tick',7),(111.28,'clack',17),(112.30,'tick',9),(112.70,'tick',9),
(114.0,'>frost',10,1.2),(116.6,'>stream',14,.9),(116.9,'stove_door',8),(118.8,'creak',12),(119.67,'>skirt_run',8,1.5),(121.15,'>bell',15,.7),(121.95,'>door_stuck',8,1.7),
(123.35,'bell',15,.7),(126.3,'>kettle',9,1.3),(127.7,'iron_hand',9),(128.45,'tick',11),(129.5,'>creak',9,1.4),(131.2,'creak',11),(133.42,'lock',6),(134.05,'>stream_big',3,2.1),
(136.2,'>teeth_end',6,2.0),(137.5,'tick',12),(138.07,'>sandals',10,1.6),(138.2,'tick',14),(138.5,'tick',14),(138.8,'tick',13),(139.1,'tick',13),(140.45,'>dawn',19,.8),(141.6,'>ice_crack',8,1.3),
*[(142.7+i*.11,'ice_crack',11+i%3,.35) for i in range(11)],(143.97,'>sandals',12,1.0),(145.1,'>freezer',12,1.0),(145.4,'>cheer',13,1.6),(146.45,'peas',8),(148.4,'>cheer',16,1.6),
(150.76,'gloves',17,.5),(151.2,'creak',12),(152.0,A+'wet_breath.wav',22),(154.92,'>hiss',7),(155.7,B+'pop.wav',15),(156.35,'gloves',17,.4),(157.4,'gloves',22,.5)]
BEDS=[('night',30,((3.4,10.7),(43.5,46.6),(54.1,69.0),(72.4,74.3),(79.5,82.6))),('dawn',29,((93.4,104.0),(107.7,113.4),(116.5,140.4)))]
SILENT=((104.36,105.05),(140.5,141.1)) # song and beds out: the horror pause, and the "Nothing."
def main(out,end=None,hook=1):
    v=load(P+'/voice/freeze_tag_voice_adam_1.35x.wav'); N=int((end or 4773/30)*R); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))); fx=np.zeros((N+10*R,2)); V=-17.0
    hp=butter(2,45,'hp',fs=R,output='sos'); cache={}; rep=[]
    for c in sorted(HOOK[hook]+CUES,key=lambda c:c[0]):
        t,k,under=c[:3]; start=k[0]=='>'; n=k.lstrip('>')
        if t>=N/R: continue
        if n not in cache: cache[n]=sosfilt(hp,load(n),axis=0)
        x=cache[n].copy(); w=int(.05*R); e=np.sqrt(np.convolve((x.mean(1))**2,np.ones(w)/w,'same')+1e-12); on=int(np.argmax(e>e.max()*.05)); x=x[on:]; e=e[on:]
        h=0 if start else int(np.abs(x.mean(1)).argmax())
        if not start and h>.12*R: x=x[h-int(.12*R):]; h=int(.12*R) # keep only the run-in of the hit
        if len(c)>3: x=x[:int(c[3]*R)+h]
        g=10**((V-under)/20)/e.max(); g=min(g,.6/np.abs(x).max()); x=x*g
        f=int(.008*R); x[:f]*=np.linspace(0,1,f)[:,None]; f=min(int(.12*R),len(x)//3); x[-f:]*=np.linspace(1,0,f)[:,None]
        s=int(t*R)-h; a=max(0,-s); s=max(0,s); x=x[a:]; L=min(len(x),len(fx)-s); fx[s:s+L]+=x[:L]; rep.append((round(t,2),n.split('/')[-1],round(V-under,1)))
    fx=fx[:N]
    for n,u,P2 in BEDS:
        b=load(n); f=R//2; body=b[:-f].copy(); a=np.linspace(0,1,f)[:,None]; body[:f]=b[:f]*np.sqrt(a)+b[-f:]*np.sqrt(1-a); body*=10**((V-u+17-17)/20)/np.sqrt((body**2).mean())
        for p,q in P2:
            s,e=int(p*R),min(N,int(q*R)); L=e-s
            if L<R//2: continue
            r=np.tile(body,(L//len(body)+1,1))[:L].copy(); f=R//5; r[:f]*=np.linspace(0,1,f)[:,None]; r[-f:]*=np.linspace(1,0,f)[:,None]; fx[s:e]+=r
    song=load(P+'/../music/old_ballroom/final/horror piano BG music.mp3'); song=np.tile(song,(N//len(song)+1,1))[:N]*10**(-15/20)
    g=np.ones(N)
    for p,q in SILENT: g[int(p*R):min(N,int(q*R))]=0
    g=uniform_filter1d(g,int(.06*R))[:,None]; song*=g; b=fx+song
    w=int(.012*R)|1; need=np.clip((.84-maximum_filter1d(np.abs(v).max(1),w))/(maximum_filter1d(np.abs(b).max(1),w)+1e-9),0,1)
    b*=uniform_filter1d(minimum_filter1d(need,w),w)[:,None]; mix=v+b
    f=int(.02*R); mix[-f:]*=np.linspace(1,0,f)[:,None]; sf.write(out,mix,R,subtype='PCM_24'); print('peak',round(np.abs(mix).max(),3),'sec',N/R,'cues',len(rep),'voice untouched',np.allclose((mix-b)[:-f],v[:-f]))
    # voice level against everything else, second by second: warn where effects cover the voice
    q=R//2
    for i in range(0,N-q,q):
        a=np.sqrt((v[i:i+q]**2).mean()); c=np.sqrt((b[i:i+q]**2).mean())
        if a>.03 and c>a*.6: print('loud against voice at',i/R,round(20*np.log10(c/a),1),'dB')
if __name__=='__main__': main(sys.argv[1],float(sys.argv[2]) if len(sys.argv)>2 and sys.argv[2]!='0' else None,int(sys.argv[3]) if len(sys.argv)>3 else 1)

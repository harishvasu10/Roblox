# compare each q_ piece with the review film (same picture numbers) + odd single pictures + repeats
import sys,re,subprocess,numpy as np,glob,os
W,H=180,320
def rd(p,ss=0,n=None):
    c=['ffmpeg','-v','error']+(['-ss',f'{ss:.4f}'] if ss else [])+['-i',p]+(['-frames:v',str(n)] if n else [])+['-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-']
    return np.frombuffer(subprocess.check_output(c),np.uint8).reshape(-1,H,W,3).astype(np.int16)
for p in sys.argv[1:]:
    a=int(re.search(r'q_(\d+)',p)[1]); q=rd(p); n=len(q); r=rd('/tmp/review3.mp4',max(0,a/30-.01),n)
    q=q[:,30:200];r=r[:,30:200]; r[:,:10,:35]=q[:,:10,:35][:len(r)]
    m=min(len(q),len(r)); d=np.abs(q[:m]-r[:m]).mean((1,2,3)); s=np.abs(np.diff(q,axis=0)).mean((1,2,3))
    odd=[]
    for i in range(1,n-1):
        t=np.abs(q[i-1]-q[i+1]).mean(); 
        if min(s[i-1],s[i])>1.6*t+1.0: odd.append((a+i,round(float(min(s[i-1],s[i])),1),round(float(t),1)))
    med=np.median(d); far=[a+i for i in range(m) if d[i]>max(med*2.2,med+5)]
    print(os.path.basename(p),n,'med',round(float(med),1),'bright',round(float((q[:m].mean()-r[:m].mean())),1),'odd',odd,'far',far[:40],'same',[a+i+1 for i in range(n-1) if s[i]<.05][:15],flush=True)

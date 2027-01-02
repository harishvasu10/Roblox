# film_parts2 (n2_ < n3_ < n4_ < n5_.., newer covers older picture by picture) -> film_join/p_<first>.mp4 ; prints holes. --go writes.
import glob,re,subprocess,sys,os,shutil
D=os.path.dirname(os.path.abspath(__file__));S=D+'/../film_parts2';O=D+'/../film_join'
BAD={'n2_1087','n2_1239','n2_1575','n2_2229','n2_4667'}|set(a for a in sys.argv[1:] if a[0]=='n')
def n(p): return int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',p]).decode().strip().strip(','))
F=[]
for p in glob.glob(S+'/n?_*.mp4'):
    b=os.path.basename(p)[:-4];m=re.fullmatch(r'n(\d)_(\d+)',b)
    if m and b not in BAD: F.append((int(m[1]),int(m[2]),n(p),p))
own=[None]*4773
for g,a,k,p in sorted(F):
    for i in range(a,min(a+k,4773)): own[i]=(p,a)
runs=[];i=0
while i<4773:
    j=i
    while j<4773 and own[j]==own[i]: j+=1
    runs.append((i,j,own[i])); i=j
for a,b,o in runs: print(a,b-1,os.path.basename(o[0]) if o else 'MISSING')
if '--go' in sys.argv:
    assert all(o for *_,o in runs),'holes'
    shutil.rmtree(O,ignore_errors=True);os.makedirs(O)
    for a,b,(p,s) in runs:
        q=f'{O}/p_{a:04d}.mp4'
        if a==s and b-a==n(p): shutil.copy(p,q)
        else: subprocess.check_call(['ffmpeg','-v','error','-y','-i',p,'-vf',f'trim=start_frame={a-s}:end_frame={b-s},setpts=PTS-STARTPTS','-r','30','-c:v','libx264','-crf','10','-preset','fast','-pix_fmt','yuv420p',q])
        assert n(q)==b-a,(q,n(q),b-a)

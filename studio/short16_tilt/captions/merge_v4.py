# python3 merge_repairs.py : film_parts_v3/p_*.mp4 (first recording) + film_parts_v3/r/r_*.mp4 (repaired clips) -> film_parts_v2/p_*.mp4 ; only pieces that changed are made again
import glob,re,os,subprocess,shutil,json,sys
from concurrent.futures import ThreadPoolExecutor
D=os.path.dirname(os.path.abspath(__file__))+'/../'; P=D+'film_parts_v3/'; O=D+'film_parts_v4/'; T='/tmp/merge/'; os.makedirs(O,exist_ok=True); os.makedirs(T,exist_ok=True)
W,H=1080,1920; B=W*H*3//2
nf=lambda f:int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(','))
NEW=(0,2983,3925,4367)  # recorded last: win over the other repairs
R=sorted((int(re.search(r'r\d*_(\d+)',f)[1]),f) for f in glob.glob(P+'r/r*_*.mp4')); G=lambda f:int(re.search(r'r(\d*)_',os.path.basename(f))[1] or 1)
# r2_ wins over r_, r3_ over r2_
R=sorted([(a,nf(f),f) for a,f in R if a<4680],key=lambda r:(G(r[2]),r[0] in NEW and G(r[2])==1,r[0]))
dec=lambda f:subprocess.run(['ffmpeg','-v','error','-i',f,'-f','rawvideo','-pix_fmt','yuv420p','-'],capture_output=True).stdout
st=O+'state.json'; S=json.load(open(st)) if os.path.exists(st) else {}
def one(f):
    a=int(re.search(r'p_(\d+)',f)[1]); n=nf(f); rs=[r for r in R if r[0]<a+n and r[0]+r[1]>a]; key=[[r[0],r[1],os.path.getsize(r[2])] for r in rs]; o=O+os.path.basename(f)
    if S.get(str(a))==key and os.path.exists(o): return
    if not rs: shutil.copy(f,o)
    else:
        x=bytearray(dec(f)); assert len(x)==n*B,(f,len(x)/B)
        for s,m,g in rs:
            y=dec(g); assert len(y)==m*B
            i=max(s,a); j=min(s+m,a+n); x[(i-a)*B:(j-a)*B]=y[(i-s)*B:(j-s)*B]
        t=T+os.path.basename(f); subprocess.run(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',t],input=bytes(x),check=True); assert nf(t)==n; shutil.copy(t,o)
    S[str(a)]=key; print(os.path.basename(f),[r[0] for r in rs])
fs=[f for f in sorted(glob.glob(P+'p_*.mp4')) if int(re.search(r'p_(\d+)',f)[1])<4680]
with ThreadPoolExecutor(3) as e: list(e.map(one,fs))
json.dump(S,open(st,'w'))

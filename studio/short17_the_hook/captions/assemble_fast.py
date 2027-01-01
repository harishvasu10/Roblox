# python3 assemble_fast.py out.mp4 [--num]: same result as assemble.py, but burns every piece at the same time (4 together) and keeps finished pieces in /tmp/asmf17, so only changed pieces are made again. Needs all pictures 0-4800.
import glob,re,subprocess,sys,os,hashlib
from concurrent.futures import ThreadPoolExecutor
D=os.path.dirname(os.path.abspath(__file__));P=os.environ.get('PARTS') or D+'/../film_parts';A=D+'/../sfx/full_mix_v3_horror.wav';T='/tmp/asmf17';os.makedirs(T,exist_ok=True)
num='--num' in sys.argv
def n(p): return int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',p]).decode().strip().strip(','))
L=sorted((int(re.search(r'p_(\d+)',p)[1]),p) for p in glob.glob(P+'/p_*.mp4'));pre=open(D+'/burn.py','rb').read()+open(D+'/captions.json','rb').read()+bytes(num)
def go(x):
    a,p=x;h=hashlib.md5(pre+open(p,'rb').read()).hexdigest()[:10];o=f'{T}/{a:05d}_{h}.mp4'
    if not os.path.exists(o):
        subprocess.check_call(['python3',D+'/burn.py',p,o+'.t.mp4',str(a),'--crf','16']+(['--num'] if num else []),stdout=subprocess.DEVNULL); os.rename(o+'.t.mp4',o)
    k=n(p);assert n(o)==k,(p,k,n(o));return a,k,o
R=list(ThreadPoolExecutor(4).map(go,L));e=0
for a,k,o in R:
    assert a==e,('hole or overlap at',a,e);e=a+k
assert e==4801,e
open(T+'/l.txt','w').write(''.join(f"file '{o}'\n" for _,_,o in R))
subprocess.check_call(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',T+'/l.txt','-i',A,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-t',str(e/30),'-movflags','+faststart',sys.argv[1]])
print(n(sys.argv[1]),'pictures')

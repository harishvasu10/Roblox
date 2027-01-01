# join4k.py FOLDER_WITH_k_PIECES OUT.mp4 : 4K pieces + captions strip.mov + tilt_sound.m4a -> the final film
import glob,re,subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
D=os.path.dirname(os.path.abspath(__file__)); src,out=sys.argv[1],sys.argv[2]; T=os.path.join(src,'cap'); os.makedirs(T,exist_ok=True)
def n(p): return int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',p]).decode().strip().strip(',\r\n'))
L=sorted((int(re.search(r'k_(\d+)',os.path.basename(p))[1]),p) for p in glob.glob(os.path.join(src,'k_*.mp4'))); e=0; R=[]
for a,p in L:
    k=n(p); assert a==e or '--part' in sys.argv,('hole or overlap at picture',e,'next piece',a); e=a+k; R.append((a,k,p))
def go(x):
    a,k,p=x; o=os.path.join(T,f'c_{a:04d}_{os.path.getsize(p)}.mp4')
    if not os.path.exists(o):
        subprocess.check_call(['ffmpeg','-v','error','-y','-i',p,'-ss',f'{a/30:.5f}','-i',os.path.join(D,'strip.mov'),'-filter_complex',f'[1:v]setpts=PTS-STARTPTS[s];[0:v]setpts=PTS-STARTPTS[v];[v][s]overlay=0:2496:shortest=0:eof_action=pass,format=yuv420p[o]','-map','[o]','-frames:v',str(k),'-r','30','-c:v','libx264','-preset','veryfast','-profile:v','high','-b:v','48M','-maxrate','60M','-bufsize','96M','-g','15','-keyint_min','15','-sc_threshold','0','-bf','2','-x264-params','open-gop=0','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-an',o+'.t.mp4']); os.replace(o+'.t.mp4',o)
    assert n(o)==k,(o,n(o),k); print('ok',a,k,flush=True); return o
O=[go(x) for x in R]
if '--part' in sys.argv: sys.exit()
assert e==4680,e
l=os.path.join(T,'l.txt'); open(l,'w').write(''.join("file '%s'\n"%o.replace('\\','/') for o in O))
subprocess.check_call(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',l,'-i',os.path.join(D,'tilt_sound.m4a'),'-map','0:v','-map','1:a','-c','copy','-t','156','-use_editlist','0','-movflags','+faststart',out]); print(n(out),'pictures',os.path.getsize(out))

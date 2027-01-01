# join4k.py FOLDER_WITH_clip4k_NNN.mp4 OUT.mp4 : 4K pieces + captions strip.mov + hook_sound.m4a -> the final film
import json,subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
D=os.path.dirname(os.path.abspath(__file__)); src,out=sys.argv[1],sys.argv[2]; T=os.path.join(src,'cap'); os.makedirs(T,exist_ok=True)
def n(p): return int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',p]).decode().strip().strip(',\r\n'))
CL=json.load(open(os.path.join(D,'clips.json'))); R=[]
for c in CL:
    p=os.path.join(src,'clip4k_%03d.mp4'%c['n']); k=c['b']-c['a']
    if not os.path.exists(p):
        assert '--part' in sys.argv,('missing',p); continue
    assert n(p)==k,(p,n(p),k); R.append((c['a'],k,p))
e=sum(r[1] for r in R)
def go(x):
    a,k,p=x; o=os.path.join(T,f'c_{a:04d}_{os.path.getsize(p)}.mp4')
    if not os.path.exists(o):
        subprocess.check_call(['ffmpeg','-v','error','-y','-i',p,'-ss',f'{a/30:.5f}','-i',os.path.join(D,'strip.mov'),'-filter_complex',f'[1:v]setpts=PTS-STARTPTS[s];[0:v]setpts=PTS-STARTPTS[v];[v][s]overlay=0:2496:shortest=0:eof_action=pass,format=yuv420p[o]','-map','[o]','-frames:v',str(k),'-r','30','-c:v','libx264','-preset','veryfast','-profile:v','high','-b:v','48M','-maxrate','60M','-bufsize','96M','-g','15','-keyint_min','15','-sc_threshold','0','-bf','2','-x264-params','open-gop=0','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-an',o+'.t.mp4']); os.replace(o+'.t.mp4',o)
    assert n(o)==k,(o,n(o),k); print('ok',a,k,flush=True); return o
O=[go(x) for x in R]
if '--part' in sys.argv: sys.exit()
assert e==4801,e
l=os.path.join(T,'l.txt'); open(l,'w').write(''.join("file '%s'\n"%o.replace('\\','/') for o in O))
subprocess.check_call(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',l,'-i',os.path.join(D,'hook_sound.m4a'),'-map','0:v','-map','1:a','-c','copy','-t',str(4801/30),'-use_editlist','0','-movflags','+faststart',out]); print(n(out),'pictures',os.path.getsize(out))

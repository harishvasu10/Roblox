"""beside the filming: compares every 4K picture with the checked review picture, then makes final4k/clips/clip4k_NNN.mp4 (H.264 High, crf 12, no captions, no sound) and a small copy 480 wide.  python tools/enc4k.py
A clip with a picture that differs is not made: BAD line, numbers in data/bad4k.json. Keeps the laptop awake."""
import sys,os,json,glob,time,subprocess,ctypes; sys.path[:0]=['tools']; import guard,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageFilter
ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)
ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x4000)
FD='FFMPEG_FOLDER/'; O='final4k/clips'; S='final4k/small'
for d in (O,S): os.makedirs(d,exist_ok=True)
V=json.load(open('data/clips.json')); BAD={}
def small(p): return Image.open(p).convert('RGB').resize((240,135),Image.BOX)
def one(a):
    p,r=a; x=small(p); m=float(np.asarray(x).mean()); g=lambda i: np.asarray(i.filter(ImageFilter.GaussianBlur(1)),np.int16)
    d=np.abs(g(x)-g(small(r))).max(2); return float((d>22).mean()),(0 if m<4 else 99)+1000*float((d>85).mean()>.0008)
def room(n):
    while guard.mem()[0]<n: time.sleep(5)
def count(p): return int(subprocess.check_output([FD+'ffprobe.exe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',p],text=True).strip().strip(','))
OK={c:.004 for c in range(20,25)}      # bride in her gown: the review pictures lack the cut at the hips, 4K is right; only a spot this small is allowed
while True:
    todo=0
    for c,(a,b) in enumerate(V,1):
        D=f'frames/k4/clip_{c:03d}'; j=D+'/done.json'; o=f'{O}/clip4k_{c:03d}.mp4'
        if os.path.exists(o) and os.path.exists(j) and os.path.getmtime(o)>os.path.getmtime(j): continue
        todo+=1
        if not os.path.exists(j) or BAD.get(c)==os.path.getmtime(j): continue
        L=sorted(glob.glob(D+'/*.png')); t=time.time()
        if len(L)!=b-a: print('BAD',c,'pictures',len(L),'of',b-a,flush=True); BAD[c]=os.path.getmtime(j); continue
        room(700)
        with ThreadPoolExecutor(2) as P: R=list(P.map(one,[(p,f'frames/r2/clip_{c:03d}/'+os.path.basename(p)) for p in L]))
        w=sorted(((round(d,4),i) for i,(d,m) in enumerate(R)),reverse=True); bad=[i for i,(d,m) in enumerate(R) if d>.05 or m<4 or m%1000<50 or (m>=1000 and not d<OK.get(c,0))]; soft=[i for i,(d,m) in enumerate(R) if d>.006 or m>=1000]
        if bad:
            print(time.strftime('%H:%M'),'BAD',c,bad,'worst',w[:4],flush=True); BAD[c]=os.path.getmtime(j); q=json.load(open('data/bad4k.json')) if os.path.exists('data/bad4k.json') else {}; q[str(c)]=bad; json.dump(q,open('data/bad4k.json','w')); continue
        room(850); v='crop=3840:2160,transpose=2,scale=2160:3840:in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p'; col=['-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv']
        r=subprocess.run([FD+'ffmpeg.exe','-y','-loglevel','error','-framerate','30','-i',D+'/%05d.png','-vf',v,'-frames:v',str(b-a),'-an','-c:v','libx264','-preset','veryfast','-profile:v','high','-crf','12','-rc-lookahead','12','-bf','2','-g','15','-flags','+cgop','-threads','2',*col,'-movflags','+faststart',o+'.part.mp4','-vf','crop=3840:2160,transpose=2,scale=480:854:in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p','-frames:v',str(b-a),'-an','-c:v','libx264','-preset','veryfast','-crf','24','-g','15','-threads','1',*col,f'{S}/s_{c:03d}.mp4'],capture_output=True,text=True,creationflags=0x4000)
        if r.returncode or count(o+'.part.mp4')!=b-a: print('FAILED',c,r.stderr[-300:],flush=True); BAD[c]=os.path.getmtime(j); continue
        os.replace(o+'.part.mp4',o); print(time.strftime('%H:%M'),f'clip4k_{c:03d}.mp4 {b-a} pictures {os.path.getsize(o)/1e6:.0f} MB, worst {w[:2]},{' LOOK '+str(soft) if soft else ''} {time.time()-t:.0f} s,',guard.line(),flush=True)
    if not todo: print('ALL CLIPS MADE'); break
    # nothing to check just now: put the captions on ONE finished clip, then look again
    import cap4k
    os.makedirs(cap4k.C,exist_ok=True); q=None if os.path.exists('data/no_captions_now') else next((x for x in cap4k.CL if os.path.exists(f"{O}/clip4k_{x['n']:03d}.mp4") and not (os.path.exists(f"{cap4k.C}c_{x['n']:03d}.mp4") and os.path.getmtime(f"{cap4k.C}c_{x['n']:03d}.mp4")>os.path.getmtime(f"frames/k4/clip_{x['n']:03d}/done.json"))),None)
    if q and guard.mem()[0]>1500:
        try: cap4k.one((q['n'],q['a'],q['b']-q['a']))
        except Exception as e: print('FAILED captions',q['n'],repr(e)[:200],flush=True); time.sleep(60)
    else: time.sleep(8)

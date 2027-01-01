"""final film from the lossless 4K pictures: same captions (strip.py) and same numbers (join4k.py) as the kit page, but the captions are laid on with Python, because this ffmpeg has no overlay.
python tools/cap4k.py part [n]   captioned piece of every clip that is checked (clip4k_NNN.mp4 is there); n programs at once
python tools/cap4k.py join OUT   all pieces and the sound"""
import sys,os,json,glob,subprocess,time; from multiprocessing import Pool; from PIL import Image,ImageDraw,ImageFont,ImageFilter
K='final4k/'; FD='FFMPEG_FOLDER/'; C=K+'cap/'; W,H,Y0=2160,300,2496
CAP=json.load(open(K+'captions.json',encoding='utf-8')); CL=json.load(open(K+'clips.json')); memo={}
def pic(t,col):
    f=ImageFont.truetype(K+'GneefFallback-Bold.ttf',180); w=f.getlength(t)
    if w>1560: f=ImageFont.truetype(K+'GneefFallback-Bold.ttf',int(180*1560/w))
    x,y=1079,2670-Y0; sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).text((x+8,y+10),t,font=f,fill=(0,0,0,166),stroke_width=14,stroke_fill=(0,0,0,166),anchor='ms'); sh=sh.filter(ImageFilter.GaussianBlur(5)); ImageDraw.Draw(sh).text((x,y),t,font=f,fill=col,stroke_width=14,stroke_fill='#000000',anchor='ms'); return sh
def cap(f):
    c=next((c for c in reversed(CAP) if round(c['start']*30)<=f<round(c['end']*30)),None)
    if c is None: return None
    k=(c['text'],c['color'])
    if k not in memo: memo[k]=pic(*k)
    return memo[k]
def count(p): return int(subprocess.check_output([FD+'ffprobe.exe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',p],text=True).strip().strip(','))
def frame(c,i,f):
    im=Image.open(f'frames/k4/clip_{c:03d}/{i:05d}.png').convert('RGB').crop((0,0,3840,2160)).transpose(Image.ROTATE_90); s=cap(f)
    if s is not None: im.paste(s,(0,Y0),s)
    return im
def one(x):
    memo.clear(); c,a,k=x; o=f'{C}c_{c:03d}.mp4'; t=time.time()
    p=subprocess.Popen([FD+'ffmpeg.exe','-y','-loglevel','error','-f','image2pipe','-c:v','rawvideo','-pixel_format','rgb24','-video_size','2160x3840','-frame_size','24883200','-framerate','30','-i','-','-vf','scale=2160:3840:in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','veryfast','-profile:v','high','-b:v','43M','-maxrate','60M','-bufsize','96M','-g','15','-keyint_min','15','-sc_threshold','0','-bf','2','-x264-params','open-gop=0:rc-lookahead=15','-threads','3','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-an',o+'.part.mp4'],stdin=subprocess.PIPE,creationflags=0x4000)
    for i in range(k): p.stdin.write(frame(c,i,a+i).tobytes())
    p.stdin.close(); assert p.wait()==0,c; assert count(o+'.part.mp4')==k,(c,k); os.replace(o+'.part.mp4',o); print(time.strftime('%H:%M'),'captions on clip',c,k,'pictures',round(os.path.getsize(o)/1e6),'MB',round((time.time()-t)/k,2),'s each',flush=True)
if __name__=='__main__':
    os.makedirs(C,exist_ok=True); L=[(c['n'],c['a'],c['b']-c['a']) for c in CL]
    if sys.argv[1]=='look': frame(int(sys.argv[2]),int(sys.argv[3]),next(a for n,a,_ in L if n==int(sys.argv[2]))+int(sys.argv[3])).save(sys.argv[4],quality=93)
    if sys.argv[1]=='part':
        new=lambda n: os.path.exists(f'{C}c_{n:03d}.mp4') and os.path.getmtime(f'{C}c_{n:03d}.mp4')>os.path.getmtime(f'frames/k4/clip_{n:03d}/done.json'); T=[x for x in L if os.path.exists(f'{K}clips/clip4k_{x[0]:03d}.mp4') and not new(x[0])]
        with Pool(int(sys.argv[2]) if len(sys.argv)>2 else 1) as P: list(P.imap(one,T,chunksize=1))
        print('captioned',sum(os.path.exists(f'{C}c_{n:03d}.mp4') for n,_,_ in L),'of',len(L))
    if sys.argv[1]=='join':
        O=[]
        for n,a,k in L: p=f'{C}c_{n:03d}.mp4'; assert os.path.getmtime(p)>os.path.getmtime(f'frames/k4/clip_{n:03d}/done.json'),n; assert count(p)==k,n; O.append(p)
        assert sum(x[2] for x in L)==4801 and not os.path.exists(sys.argv[2]); open(C+'l.txt','w').write(''.join(f"file '{os.path.basename(p)}'\n" for p in O))
        subprocess.check_call([FD+'ffmpeg.exe','-n','-loglevel','error','-f','concat','-safe','0','-i',C+'l.txt','-i',K+'hook_sound.m4a','-map','0:v','-map','1:a','-c','copy','-t',str(4801/30),'-use_editlist','0','-movflags','+faststart',sys.argv[2]]); print(count(sys.argv[2]),'pictures',os.path.getsize(sys.argv[2])//10**6,'MB')

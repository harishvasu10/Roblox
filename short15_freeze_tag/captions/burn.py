# python3 burn.py film.mp4 out.mp4 first_frame [audio.wav] [--num] [--crf 20]: burns captions (and clip numbers) on a 1080x1920 30 fps film that starts at picture first_frame
import sys,json,subprocess,os,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D=os.path.dirname(os.path.abspath(__file__)); a=[x for x in sys.argv[1:] if not x.startswith('--')]; NUM='--num' in sys.argv
if '--crf' in sys.argv: crf=sys.argv[sys.argv.index('--crf')+1]; a.remove(crf)
else: crf='20'
src,dst,f0=a[0],a[1],int(a[2]); audio=a[3] if len(a)>3 else None; W,H=1080,1920
CAP=json.load(open(D+'/captions.json')); CL=json.load(open(D+'/../studio_brief/freeze_tag_full_clips.json')); FT=D+'/GneefFallback-Bold.ttf'
def layer(t,col,x,y,size,ow,anchor):
    f=ImageFont.truetype(FT,size); w=f.getlength(t)
    if anchor=='ms' and w>780: f=ImageFont.truetype(FT,int(size*780/w))
    sh=Image.new('RGBA',(W,H)); ImageDraw.Draw(sh).text((x+4,y+5),t,font=f,fill=(0,0,0,166),stroke_width=ow,stroke_fill=(0,0,0,166),anchor=anchor); sh=sh.filter(ImageFilter.GaussianBlur(2.5))
    ImageDraw.Draw(sh).text((x,y),t,font=f,fill=col,stroke_width=ow,stroke_fill='#000000',anchor=anchor); b=sh.getbbox(); s=np.asarray(sh.crop(b)).astype('f4'); return b,s[...,:3]*(s[...,3:]/255),1-s[...,3:]/255
memo={}
YS={} # all captions at y 1335 since the new framing (31 Dec)
def get(k):
    if k not in memo: memo[k]=layer(*k)
    return memo[k]
r=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-vf',f'scale={W}:{H}:flags=lanczos,fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-']
if audio: cmd+=['-ss',str(f0/30),'-i',audio,'-c:a','aac','-b:a','256k','-ar','48000','-shortest']
cmd+=['-c:v','libx264','-preset','fast','-crf',crf,'-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv','-movflags','+faststart',dst]
w=subprocess.Popen(cmd,stdin=subprocess.PIPE); n=0
while True:
    b=r.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    im=np.frombuffer(b,'u1').reshape(H,W,3).copy(); f=f0+n; L=[]
    for c in CAP:
        if round(c['start']*30)<=f<round(c['end']*30): cur=c
    cur=next((c for c in reversed(CAP) if round(c['start']*30)<=f<round(c['end']*30)),None)
    k=next((c['n'] for c in CL if c['startFrame']<=f<c['endFrame']),None)
    if cur: L.append(get((cur['text'],cur['color'],539.5,YS.get(k,1335),90,7,'ms')))
    if NUM:
        if k: L.append(get((str(k),'#ffffff',44,150,58,5,'ls')))
    for (x0,y0,x1,y1),col,al in L: im[y0:y1,x0:x1]=np.clip(im[y0:y1,x0:x1]*al+col,0,255).astype('u1')
    w.stdin.write(im.tobytes()); n+=1
w.stdin.close(); w.wait(); print(n,'pictures',dst)

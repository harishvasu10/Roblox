"""python tools/final4k.py FILM [PICTURES]: every picture of the finished film against the checked review picture WITH its caption, plus numbers, times and sound"""
import sys,os,json,subprocess; sys.path[:0]=['tools']; import numpy as np, cap4k as c; from PIL import Image,ImageFilter; from concurrent.futures import ThreadPoolExecutor
f=sys.argv[1]; N=int(sys.argv[2]) if len(sys.argv)>2 else 4801; P=lambda *a: subprocess.check_output([c.FD+'ffprobe.exe','-v','error',*a,f],text=True).strip()
print(P('-show_entries','stream=codec_name,profile,width,height,pix_fmt,r_frame_rate,has_b_frames,start_time,duration,nb_frames,bit_rate,sample_rate,channels','-of','compact=nk=0')); print(P('-show_entries','format=duration,bit_rate,size','-of','compact'))
L=[l.strip(',').split(',') for l in P('-select_streams','v','-show_entries','packet=pts_time,flags','-of','csv=p=0').splitlines()]; T=sorted(float(x[0]) for x in L); K=[i for i,x in enumerate(L) if 'K' in x[1]]; d=np.diff(T)
print('pictures',len(L),'even steps',bool(abs(d-1/30).max()<.0015),'key pictures',len(K),'longest gap',max(np.diff(K+[len(L)])))
m=lambda p: [l.split(chr(44))[0] for l in subprocess.check_output([c.FD+'ffprobe.exe','-v','error','-select_streams','a','-show_packets','-show_data_hash','md5','-show_entries','packet=data_hash','-of','csv=p=0',p],text=True).split() if 'MD5:' in l]; A,B=m(f),m(c.K+'hook_sound.m4a'); print('sound the same as the kit file',len(A)>300 and A==B[:len(A)],[i for i,(x,y) in enumerate(zip(A,B)) if x!=y][:5],len(A),'of',len(B),'sound pieces','| layout',[x for x in ('ftyp','moov','mdat','elst') if x.encode() in open(f,'rb').read(3_000_000)], 'moov first',open(f,'rb').read(3_000_000).find(b'moov')<open(f,'rb').read(3_000_000).find(b'mdat'))
w,h=180,320; small={}; one={}
for F in range(N):
    q=next((x for x in reversed(c.CAP) if round(x['start']*30)<=F<round(x['end']*30)),None); k=q and (q['text'],q['color'])
    if k and k not in one: one[k]=c.pic(*k).resize((w,25),Image.BOX)
    small[F]=one[k] if k else None
def want(F):
    x=next(x for x in c.CL if x['a']<=F<x['b']); im=Image.open(f"frames/r2/clip_{x['n']:03d}/{F-x['a']:05d}.png").convert('RGB').crop((0,0,1920,1080)).resize((h,w),Image.BOX).transpose(Image.ROTATE_90); s=small[F]
    if s is not None: im.paste(s,(0,c.Y0//12),s)
    return x['n'],im
g=lambda i: np.asarray(i.filter(ImageFilter.GaussianBlur(1)),np.int16)
def cmp(a):
    F,b=a; n,e=want(F); d=np.abs(g(Image.frombytes('RGB',(w,h),b))-g(e)).max(2); return F,n,float((d>24).mean()),float((d[208:233]>40).mean()),float(d.mean())
p=subprocess.Popen([c.FD+'ffmpeg.exe','-v','error','-threads','4','-i',f,'-map','0:v','-fps_mode','passthrough','-vf',f'scale={w}:{h}:flags=area:in_range=tv:out_range=pc:in_color_matrix=bt709,format=rgb24','-c:v','rawvideo','-f','image2pipe','-'],stdout=subprocess.PIPE); R=[]
with ThreadPoolExecutor(3) as E:
    F=0
    while True:
        B=[]
        for _ in range(60):
            b=p.stdout.read(w*h*3)
            if len(b)<w*h*3: break
            B.append((F,b)); F+=1
        if not B: break
        R+=E.map(cmp,B)
p.wait(); bad=[(F,n,round(s,3),round(t,3)) for F,n,s,t,_ in R if s>.02 or t>.02]; print('decoded',len(R),'decoder fault',p.returncode,'| worst whole',max((round(r[2],4),r[0],r[1]) for r in R),'| worst caption band',max((round(r[3],4),r[0],r[1]) for r in R),'| mean',round(float(np.mean([r[4] for r in R])),2)); print('BAD',len(bad),bad[:30])
print('RESULT','GOOD' if not bad and len(L)==len(R)==N and p.returncode==0 else 'LOOK')

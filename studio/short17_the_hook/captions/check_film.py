# check_film.py DIR first last out_prefix : contact sheets (3 pictures per clip) + flicker / jump test on the pieces p_<first>.mp4 in DIR
import sys,glob,re,subprocess,json,os,numpy as np
from PIL import Image,ImageDraw
D,a,b,o=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
CL=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/../studio_brief/hook_full_clips.json')); W,H=216,384; P={}
for p in sorted(glob.glob(D+'/p_*.mp4')):
    f0=int(re.search(r'p_(\d+)',p)[1])
    if f0<a or f0>=b: continue
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',f'scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    x=np.frombuffer(r,'u1').reshape(-1,H,W,3)
    for i in range(len(x)): P[f0+i]=x[i]
print(len(P),'pictures, missing',[f for f in range(a,min(b,4801)) if f not in P][:10])
cl=[c for c in CL if c['startFrame'] in P and c['endFrame']-1 in P]; T=[]
for c in cl:
    s,e=c['startFrame'],c['endFrame']; fr=range(s,e); G=np.array([P[f].astype('f4').mean(2) for f in fr])
    # flicker: a block of 8x8 jumps away and comes back at once
    B=G.reshape(len(G),H//8,8,W//8,8).mean((2,4)); d=np.minimum(abs(B[1:-1]-B[:-2]),abs(B[1:-1]-B[2:]))-abs(B[2:]-B[:-2])
    k=(d>14).sum((1,2)); bad=[(s+1+i,int(v)) for i,v in enumerate(k) if v>=12 and v>2.5*max(3,np.median(k[max(0,i-3):i+4]))]
    if bad: print('flicker? clip',c['n'],bad[:8])
    br=np.array([(P[f].min(2)>248).mean() for f in fr]).max()
    if br>.03: print('white clip',c['n'],round(float(br),3))
    for f in (s+1,(s+e)//2,e-2): T.append((c['n'],f))
n=30
for i in range(0,len(T),n):
    q=T[i:i+n]; S=Image.new('RGB',(W*10,H*3))
    for j,(c,f) in enumerate(q):
        m=Image.fromarray(P[f]); d=ImageDraw.Draw(m); d.rectangle([0,0,62,12],fill=0); d.text((2,1),f'{c} {f}',fill=(255,255,255)); S.paste(m,(j%10*W,j//10*H))
    S.save(f'{o}_{i//n+1}.jpg',quality=88)

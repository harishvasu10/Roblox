# fs3.py first last : sheets of the v3 pieces, first and last picture of each clip with template lines
import re,subprocess,sys,glob
from PIL import Image,ImageDraw
F=[int(x) for x in re.search(r'E\.F = \{([\d,]+)\}',open('/tmp/pv/new/TiltStage.luau.txt').read()).group(1).split(',')];F.append(4680)
a0,b0=map(int,sys.argv[1:3]);W,H=216,384;im={}
want=[(c,n) for c in range(1,135) for n in (F[c-1]+1,(F[c-1]+F[c])//2,F[c]-2) if a0<=n<b0]
for p in sorted(glob.glob('/mnt/project-files/short19/film_parts_v3/p_*.mp4')):
    s=int(p[-8:-4]);w=sorted({n-s for _,n in want if s<=n<s+150})
    if s>4650 or not w: continue
    e='+'.join(f'eq(n\\,{n})' for n in w);r=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',f"select='{e}',scale={W}:{H}:flags=lanczos",'-vsync','0','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    for i,n in enumerate(w): im[s+n]=Image.frombytes('RGB',(W,H),r[i*W*H*3:(i+1)*W*H*3])
K=9*3
for s in range(0,len(want),K*1):
    o=Image.new('RGB',(9*W,3*H))
    for i,(c,n) in enumerate(want[s:s+K]):
        a=im[n].copy();d=ImageDraw.Draw(a)
        for y,q in((.25,(255,255,0)),(.5,(255,255,0)),(.64,(0,255,255)),(.72,(0,255,255))):d.line([0,H*y,W,H*y],fill=q)
        d.rectangle([2,2,66,16],fill=0);d.text((5,3),f'{c} {n}',fill=(255,255,255));o.paste(a,(i%9*W,i//9*H))
    o.save(f'/tmp/fs/v{a0}_{s//K}.jpg',quality=85);print(f'/tmp/fs/v{a0}_{s//K}.jpg')

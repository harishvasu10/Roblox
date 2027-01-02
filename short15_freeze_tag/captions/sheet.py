# python3 sheet.py out_prefix clip clip-clip ... : 4 pictures of every clip with its line, from the pieces in /tmp/f
import sys,glob,json,subprocess,re,io,textwrap
from PIL import Image,ImageDraw,ImageFont
C=json.load(open('/mnt/project-files/short18/studio_brief/freeze_tag_full_clips.json'));C=C if isinstance(C,list) else C['clips'];C={c['n']:c for c in C}
P=[]
for p in glob.glob('/tmp/f/p_*.mp4'):
    a=int(re.search(r'p_(\d+)',p)[1]);n=int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',p]).decode().strip().strip(','));P.append((a,a+n,p))
want=[]
for a in sys.argv[2:]:
    x=a.split('-');want+=range(int(x[0]),int(x[-1])+1)
W,H=240,427
need={}
for n in want:
    s,e=C[n]['startFrame'],C[n]['endFrame'];k=e-s
    need[n]=[s+min(k-1,int(k*q)) for q in (.05,.35,.68,.97)]
pics={}
for a,b,p in P:
    f=sorted({x-a for v in need.values() for x in v if a<=x<b})
    if not f: continue
    ex='+'.join(f'eq(n,{x})' for x in f)
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',f"select='{ex}',scale={W}:{H}",'-vsync','0','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE).stdout
    for i,x in enumerate(f): pics[a+x]=Image.frombytes('RGB',(W,H),raw[i*W*H*3:(i+1)*W*H*3])
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17)
per=6
for pg in range(0,len(want),per):
    o=Image.new('RGB',(W*8+12,3*(H+30)),'#222');d=ImageDraw.Draw(o)
    for i,n in enumerate(want[pg:pg+per]):
        x0=(i%2)*(W*4+12);y0=(i//2)*(H+30)
        d.text((x0+4,y0+4),f"{n}: {C[n]['text']}"[:88],font=F,fill='white')
        for j,f in enumerate(need[n]):
            if f in pics:o.paste(pics[f],(x0+j*W,y0+28)); d.line((x0,y0+28+int(H*.655),x0+W*4,y0+28+int(H*.655)),fill='#ff0',width=1)
    o.save(f'{sys.argv[1]}{pg//per+1}.jpg',quality=88)
print(len(want))

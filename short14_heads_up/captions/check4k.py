# python3 check4k.py p4_00123.mp4 ... : for each 4K copy: sheet of 3 pictures per clip with the framing lines + flicker check -> /tmp/f4/<name>/
import sys,json,re,os,subprocess
from PIL import Image,ImageDraw,ImageFont
B='/mnt/project-files/short17/';C=json.load(open(B+'studio_brief/heads_up_full_clips.json'));C=C if isinstance(C,list) else C['clips']
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15);W,H=270,480
for p in sys.argv[1:]:
    a=int(re.search(r'p4?_(\d+)',p)[1]);n=int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','default=nw=1:nk=1',p]).decode())
    out='/tmp/f4/'+os.path.basename(p)[:-4];os.makedirs(out,exist_ok=True)
    cl=[c for c in C if c['startFrame']<a+n and c['endFrame']>a];pic=[]
    for c in cl:
        s,e=max(a,c['startFrame']),min(a+n,c['endFrame']);pic+=[(c,min(e-1,s+int((e-s)*q))) for q in (.05,.5,.95)]
    fs=sorted({f-a for _,f in pic});raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',"select='"+'+'.join(f'eq(n,{x})' for x in fs)+f"',scale={W}:{H}",'-vsync','0','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE).stdout
    im={a+x:Image.frombytes('RGB',(W,H),raw[i*W*H*3:(i+1)*W*H*3]) for i,x in enumerate(fs)}
    per=18
    for g in range(0,len(pic),per):
        o=Image.new('RGB',(W*6,(H+24)*3),'#222');d=ImageDraw.Draw(o)
        for k,(c,f) in enumerate(pic[g:g+per]):
            x,y=k%6*W,k//6*(H+24);o.paste(im[f],(x,y+24))
            for q,col in ((.25,'#f44'),(.64,'#ff0'),(.72,'#ff0')):d.line((x,y+24+int(H*q),x+W,y+24+int(H*q)),fill=col)
            d.line((x+W//2-8,y+24+H//2,x+W//2+8,y+24+H//2),fill='#0f0')
            d.text((x+3,y+3),f"{c['n']} ({f}) "+(c['text'] if k%3==0 else ''),font=F,fill='white')
        o.save(f'{out}/clips_{g//per+1}.jpg',quality=88)
    print(os.path.basename(p),a,a+n,'clips',cl[0]['n'],'-',cl[-1]['n'],flush=True)
    subprocess.run([sys.executable,'/mnt/project-files/tools/flicker_check.py',p,out,'--places',os.environ.get('PL','36')])

# python final4k.py FOLDER_OR_LIST out.mp4 : FOLDER holds the 4K film pieces p_<first picture>.mp4 (2160x3840, 30 fps, no captions). Adds captions (NO clip numbers) + sound in one ffmpeg run.
import sys,json,subprocess,os,glob,re
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D=os.path.dirname(os.path.abspath(__file__));src,dst=sys.argv[1:3];T=os.path.join(D,'cap_png');os.makedirs(T,exist_ok=True)
CAP=json.load(open(D+'/captions.json',encoding='utf8'));CL=json.load(open(D+'/heads_up_full_clips.json',encoding='utf8'));FT=D+'/GneefFallback-Bold.ttf'
YS={}   # all captions at one height, baseline 1335 (order of 31 Dec 2026)
END=int(os.environ.get('END','5124'));Y0=2400;BH=700   # caption band of the 4K picture: y 2400-3100
def png(key):
    if key is None: k='empty'
    else: k='c%03d'%keys.setdefault(key,len(keys))
    p=f'{T}/{k}.png'
    if k not in done:
        im=Image.new('RGBA',(2160,BH))
        if key:
            t,col,y=key;f=ImageFont.truetype(FT,180);w=f.getlength(t)
            if w>1560:f=ImageFont.truetype(FT,int(180*1560/w))
            x=1079;yy=y*2-Y0
            ImageDraw.Draw(im).text((x+8,yy+10),t,font=f,fill=(0,0,0,166),stroke_width=14,stroke_fill=(0,0,0,166),anchor='ms');im=im.filter(ImageFilter.GaussianBlur(5))
            ImageDraw.Draw(im).text((x,yy),t,font=f,fill=col,stroke_width=14,stroke_fill='#000000',anchor='ms')
        im.save(p);done.add(k)
    return k+'.png'
keys={};done=set();run=[];clip={}
for c in CL:
    for f in range(c['startFrame'],c['endFrame']):clip[f]=c['n']
for f in range(END):
    cur=next((c for c in reversed(CAP) if round(c['start']*30)<=f<round(c['end']*30)),None)
    k=(cur['text'],cur['color'],YS.get(clip.get(f),1335)) if cur else None
    if run and run[-1][0]==k: run[-1][1]+=1
    else: run.append([k,1])
with open(T+'/list.txt','w') as o:
    o.write('ffconcat version 1.0\n')
    for k,n in run:o.write(f'file {png(k)}\nduration {n/30:.6f}\n')
    o.write(f'file {png(run[-1][0])}\n')
L=sorted(glob.glob(src+'/p_*.mp4'));e=0
for p in L:
    a=int(re.search(r'p_(\d+)',p)[1]);n=int(re.sub(r'\D','',subprocess.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',p]).decode()))
    assert a==e,('hole or overlap at',a,e);e=a+n
assert e==END,e
open(T+'/film.txt','w').write(''.join("file '%s'\n"%os.path.abspath(p).replace('\\','/') for p in L))
# HP version: the ffmpeg with libx264 has no fps/overlay filter, CapCut's ffmpeg has them but no libx264: one lays the captions on, the other makes the file
CC='HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe';LOW=subprocess.BELOW_NORMAL_PRIORITY_CLASS
A=subprocess.Popen([CC,'-v','error','-f','concat','-safe','0','-i',T+'/film.txt','-f','concat','-safe','0','-i',T+'/list.txt','-filter_complex',
 f'[1:v]fps=30,scale=out_color_matrix=bt709:out_range=tv,format=yuva420p[c];[0:v]setpts=N/30/TB,format=yuv420p[v];[v][c]overlay=0:{Y0}:eof_action=repeat,format=yuv420p[o]','-map','[o]','-frames:v',str(END),'-r','30','-c:v','rawvideo','-pix_fmt','yuv420p','-f','matroska','-'],stdout=subprocess.PIPE,creationflags=LOW)
B=subprocess.Popen(['ffmpeg','-v','error','-stats','-y','-f','matroska','-i','-','-i',D+'/mix.m4a','-map','0:v','-map','1:a','-frames:v',str(END),'-t',str(END/30),
 '-r','30','-pix_fmt','yuv420p','-c:v','libx264','-preset',os.environ.get('PRESET','veryfast'),'-profile:v','high','-b:v','47M','-maxrate','55M','-bufsize','94M','-g','15','-keyint_min','15','-sc_threshold','0','-bf','2','-flags','+cgop',
 '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','copy','-use_editlist','0','-movflags','+faststart+negative_cts_offsets',dst],stdin=A.stdout,creationflags=LOW)
A.stdout.close();b=B.wait();a=A.wait();assert a==0 and b==0,('ffmpeg',a,b)
print('done',dst)

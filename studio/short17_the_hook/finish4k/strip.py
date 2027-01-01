# captions as one see-through strip film for the 4K (2160 x 300, top at y 2496), same look as burn.py times two
import json,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import os; D=os.path.dirname(os.path.abspath(__file__))+'/'; CAP=json.load(open(D+'captions.json')); FT=D+'GneefFallback-Bold.ttf'; W,H,Y0=2160,300,2496
def pic(t,col):
    f=ImageFont.truetype(FT,180); w=f.getlength(t)
    if w>1560: f=ImageFont.truetype(FT,int(180*1560/w))
    x,y=1079,2670-Y0; sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).text((x+8,y+10),t,font=f,fill=(0,0,0,166),stroke_width=14,stroke_fill=(0,0,0,166),anchor='ms'); sh=sh.filter(ImageFilter.GaussianBlur(5))
    ImageDraw.Draw(sh).text((x,y),t,font=f,fill=col,stroke_width=14,stroke_fill='#000000',anchor='ms'); return sh.tobytes()
E=bytes(W*H*4); memo={}
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','-','-c:v','qtrle','-pix_fmt','argb','-g','150',D+'strip.mov'],stdin=subprocess.PIPE)
for f in range(4801):
    c=next((c for c in reversed(CAP) if round(c['start']*30)<=f<round(c['end']*30)),None)
    if c is None: p.stdin.write(E); continue
    k=(c['text'],c['color'])
    if k not in memo: memo[k]=pic(*k)
    p.stdin.write(memo[k])
p.stdin.close(); p.wait()

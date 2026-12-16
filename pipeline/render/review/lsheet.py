import sys,glob,os
from PIL import Image,ImageDraw
d=sys.argv[1]; out=sys.argv[2]; per=int(sys.argv[3]) if len(sys.argv)>3 else 12; sc=float(sys.argv[4]) if len(sys.argv)>4 else 0.6
fs=sorted(glob.glob(d+'/s_*.png'))
for si in range(0,len(fs),per):
    chunk=fs[si:si+per]; ims=[Image.open(f).convert('RGB') for f in chunk]
    w,h=ims[0].size; w,h=int(w*sc),int(h*sc); cols=6; rows=(len(ims)+cols-1)//cols
    c=Image.new('RGB',(w*cols,h*rows))
    for i,(f,im) in enumerate(zip(chunk,ims)):
        im=im.resize((w,h)); dr=ImageDraw.Draw(im); n=os.path.basename(f)[2:6]; dr.rectangle([0,0,60,18],fill=(0,0,0)); dr.text((3,3),'F'+str(int(n)),fill=(255,255,0)); c.paste(im,((i%cols)*w,(i//cols)*h))
    c.save(f'{out}_{si//per}.jpg',quality=82); print(f'{out}_{si//per}.jpg')

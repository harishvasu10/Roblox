from PIL import Image, ImageDraw, ImageFont
import sys
pairs=[l.split('|') for l in open(sys.argv[1]).read().strip().split('\n')]
W,H=360,640
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18)
cols=4; rows=(len(pairs)+1)//2
img=Image.new('RGB',(cols*W,rows*(H+30)),'black'); d=ImageDraw.Draw(img)
for i,(a,la,b,lb) in enumerate(pairs):
  r,c=i//2,(i%2)*2
  for j,(p,l) in enumerate(((a,la),(b,lb))):
    im=Image.open(p).convert('RGB'); s=max(W/im.width,H/im.height); im=im.resize((int(im.width*s),int(im.height*s)))
    x0=(im.width-W)//2;y0=(im.height-H)//2; im=im.crop((x0,y0,x0+W,y0+H))
    img.paste(im,((c+j)*W,r*(H+30)+30)); d.text(((c+j)*W+6,r*(H+30)+5),l,fill='yellow' if j==0 else 'cyan',font=font)
img.save(sys.argv[2],quality=88)

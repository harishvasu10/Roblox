import sys
from PIL import Image
fs=sys.argv[2:]; W,H=288,512
im=Image.new('RGB',(W*len(fs),H))
for i,f in enumerate(fs): im.paste(Image.open(f).resize((W,H)),(i*W,0))
im.save(sys.argv[1],quality=88)

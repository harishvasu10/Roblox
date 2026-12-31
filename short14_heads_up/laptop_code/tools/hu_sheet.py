import sys
from PIL import Image
L=[int(x) for x in sys.argv[2].split(",")]; n=min(6,len(L)); r=(len(L)+n-1)//n; w=1944//n; h=w*16//9; s=Image.new("RGB",(n*w,r*h))
for i,f in enumerate(L): s.paste(Image.open(f"../film/{sys.argv[1]}/{f:05d}.jpg").resize((w,h),1),(i%n*w,i//n*h))
s.save(sys.argv[3],quality=88)

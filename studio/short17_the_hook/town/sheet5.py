from PIL import Image
for p in range(1,6):
    a=Image.open(f'/tmp/wm/p{p}.jpg'); b=Image.open(f'/tmp/wm/q{p}.jpg'); S=Image.new('RGB',(1200,2000),'white'); S.paste(a,(0,0)); S.paste(b,(0,1300)); S.save(f'/tmp/wm/look{p}.jpg',quality=91)
S=Image.new('RGB',(3040,1010),'white')
for p in range(1,6): S.paste(Image.open(f'/tmp/wm/look{p}.jpg').resize((600,1000)),((p-1)*610,5))
S.save('/tmp/wm/all5.jpg',quality=90)

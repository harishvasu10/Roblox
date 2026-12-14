from PIL import Image, ImageDraw, ImageFont
import textwrap
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; R='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
fT=ImageFont.truetype(B,26); fL=ImageFont.truetype(B,20); fN=ImageFont.truetype(R,19)
P=[('h_0048','0:05','n_s3_13','#3 0:13','1. Opening world shot','His: dusk city skyline, ruined towers, a long line of zombies marching to the tower. The whole world and the rule in ONE frame. Ours: a quiet snowy street, no sense of scale.'),
('h_0618','1:02','n_s3_139','#3 2:19','2. Crowd shot','His: thousands of zombies filling the street to the horizon, buildings framing it. Ours: our snowman army is good, but sparse, flat white and empty sky.'),
('h_0213','0:21','n_s3_25','#3 0:25','3. Home base / interior','His: real-looking textures (concrete, rusty steel door, string lights), two characters doing something. Ours: plain walls and one character standing still, facing camera.'),
('h_0513','0:51','n_s3_143','#3 2:23','4. Hero inside the danger','His: low camera, hero small in the middle, scary faces right beside him, huge overgrown towers above. Ours: Dad seen from behind, eye level, neat repeated rows of snowmen, no tall shapes above.'),
('h_0153','0:15','n_s3_73','#3 1:13','5. Extreme angle','His: worm\'s-eye straight up the tower into the sky. Very strong, used often. Ours: mostly eye level or slightly low, never really extreme.'),
('h_0378','0:38','n_s3_77','#3 1:17','6. POV shot','His: periscope POV with a scope ring, the clue (orange jacket) dead centre. Ours: over-the-shoulder at the window, but we rarely show what the hero sees through a device (scope, binoculars, camera).'),
('h_0933','1:33','n_s2_13','#2 0:13','7. Note / clue insert','His: hand-written note on a torn page, but his caption covers the words (his mistake). Ours: clean readable note with strikes. Keep ours.'),
('h_1098','1:50','n_s3_153','#3 2:33','8. Emotional payoff','His: waist-up Dad, prop in hand (the lost slipper), crowd + sunset skyline behind. Ours: the head is too big in frame and the background is dark and plain.'),
('h_0408','0:41','n_s3_53','#3 0:53','9. Set dressing','His: huge lived-in bunker, stove, kettle, laundry lines, bunting, deep space. Ours: cosy but small and simple.')]
W=1000
def pair(p):
    h=Image.open(f'/tmp/s4/his/{p[0]}.png'); o=Image.open(f'/tmp/s4/cmp/{p[2]}.png')
    lines=textwrap.wrap(p[5],78)
    H=50+30+600+20+len(lines)*25+20
    im=Image.new('RGB',(W,H),'#141414'); d=ImageDraw.Draw(im)
    d.text((20,12),p[4],font=fT,fill='#ffd23c')
    x1=40; x2=x1+450+60
    d.text((x1,52),'SensBlox  '+p[1],font=fL,fill='#ffffff'); d.text((x2,52),'Ours (Short '+p[3]+')',font=fL,fill='#8fd3ff')
    im.paste(h,(x1,82)); im.paste(o,(x2,82))
    y=82+600+18
    for l in lines: d.text((20,y),l,font=fN,fill='#dddddd'); y+=25
    return im
ims=[pair(p) for p in P]
for k in range(3):
    g=ims[k*3:k*3+3]; S=Image.new('RGB',(W,sum(i.height for i in g)+8*2),'#000'); y=0
    for i in g: S.paste(i,(0,y)); y+=i.height+8
    S.save(f'/mnt/project-files/short04/comparison/sensblox_vs_ours_{k+1}.jpg',quality=90)
print('ok')

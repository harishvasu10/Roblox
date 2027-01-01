import io,zipfile,base64,glob,os,re
from PIL import Image
T='/tmp/pv/tex/'; O='/tmp/kit/'
F=[os.path.basename(x) for x in glob.glob(T+'ti_*.png')+glob.glob(T+'sr_*.png') if not re.search('ti_floork|ti_toys|sr_dig|sr_gift|sr_star|sr_stripe',x)]
F+=[f'sh_{a}_{b}.png' for a in ('cloth','plaster','white','wood') for b in 'cnr']+['s12_q1_flowers.png']
F+=[n+'.png' for n in "annoyed side_eye innocent embarrassed crying one_eye_open determined straining looking_up speechless eyes_shut_smile laughing surprised proud_grin calm happy big_smile nervous_grin panic_yell eyes_shut talking angry".split()]
b=io.BytesIO(); z=zipfile.ZipFile(b,'w',zipfile.ZIP_DEFLATED)
for f in sorted(set(F)):
    im=Image.open(T+f)
    if re.search('_[nr].png$',f) and im.size[0]>512: q=io.BytesIO(); im.resize((512,512),Image.LANCZOS).save(q,'PNG'); z.writestr(f,q.getvalue())
    else: z.write(T+f,f)
z.close(); raw=b.getvalue(); print(len(F),len(raw)); open(O+'tilt_pictures.b64.txt','w').write(base64.b64encode(raw).decode())
b=io.BytesIO(); z=zipfile.ZipFile(b,'w',zipfile.ZIP_DEFLATED)
for d in 'day morning'.split(): pass
for f in glob.glob('/tmp/sk/sunset_*.png'): z.write(f,os.path.basename(f))
z.close(); open(O+'sunset_v3.b64.txt','w').write(base64.b64encode(b.getvalue()).decode())
b=io.BytesIO(); z=zipfile.ZipFile(b,'w',zipfile.ZIP_DEFLATED)
for n in "TiltFilm TiltRM TiltStage TiltTownProps TiltTown TiltClipsA TiltClipsB TiltClipsC TiltHooks TiltAct TiltCam TiltCast TiltData TiltFrames TiltProps TiltRooms TiltThings SamCast Street14 StreetProps".split(): z.write(f'/tmp/pv/new/{n}.luau.txt',n+'.luau.txt')
for n in "Base Kit12 People Cast14 HUHair HURoom HWRoom EHProps S12Props S5Props S5Props2".split():
    if os.path.exists(f'/tmp/src/{n}.txt'): z.write(f'/tmp/src/{n}.txt','short14_copy/'+n+'.luau.txt')
z.close(); open(O+'tilt_code.b64.txt','w').write(base64.b64encode(b.getvalue()).decode())
for f in os.listdir(O): print(f,os.path.getsize(O+f))

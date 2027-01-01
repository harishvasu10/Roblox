# puts the newest /tmp/pv/new code into the kit zip (keeps short14_copy and the zip's own Data16X)
import zipfile,io,base64,hashlib,os
f='/mnt/project-files/short19/studio_kit/film/tilt_code.b64.txt'
o=zipfile.ZipFile(io.BytesIO(base64.b64decode(open(f).read()))); b=io.BytesIO(); z=zipfile.ZipFile(b,'w',zipfile.ZIP_DEFLATED)
for i in o.namelist():
    q=o.read(i); p='/tmp/pv/new/'+os.path.basename(i)
    if 'short14_copy' not in i and 'Data16X' not in i and os.path.exists(p):
        r=open(p,'rb').read()
        if r!=q: print('changed',i); q=r
    z.writestr(i,q)
have={os.path.basename(i) for i in o.namelist()}; d=os.path.dirname(next(i for i in o.namelist() if i.endswith('TiltStage.luau.txt') and 'short14_copy' not in i))
for n in ('TiltGlide.luau.txt',):
    if n not in have: z.writestr((d+'/' if d else '')+n,open('/tmp/pv/new/'+n,'rb').read()); print('added',n)
z.close(); open(f,'w').write(base64.b64encode(b.getvalue()).decode()); print(hashlib.sha256(b.getvalue()).hexdigest()[:8])

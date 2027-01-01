# python3 take17.py OUTDIR : newest downloaded blobs in /tmp/claude-tool-results -> OUTDIR/clip_NNN.mp4 by the checksum list clips_sha.json (also a downloaded blob). Prints new clips + wrong picture counts
import glob,hashlib,json,os,shutil,subprocess,sys
O=sys.argv[1]; os.makedirs(O,exist_ok=True); F=glob.glob('/tmp/claude-tool-results/*/*'); M={}
for p in sorted(F,key=os.path.getmtime):
    if p.endswith('.json'):
        try: j=json.load(open(p))
        except Exception: continue
        if isinstance(j,dict) and any(k.startswith(('clip_','hook')) for k in j): M=j
import base64,io,zipfile,re
PK='/tmp/s/packs'; os.makedirs(PK,exist_ok=True)
for p in F:
    if p.endswith('.txt') and os.path.getsize(p)>200000:
        m=PK+'/'+os.path.basename(p)[:-4]
        if os.path.exists(m): continue
        try: Z=zipfile.ZipFile(io.BytesIO(base64.b64decode(open(p).read())))
        except Exception: continue
        os.makedirs(m)
        for n in Z.namelist():
            if re.fullmatch(r'[a-z0-9_]+\.mp4',n): open(m+'/'+n,'wb').write(Z.read(n))
F+=glob.glob(PK+'/*/*.mp4')
S={hashlib.sha256(open(p,'rb').read()).hexdigest():p for p in F if p.endswith('.mp4')}; new=[]
for n,v in M.items():
    if not n.endswith('.mp4') or v['sha256'] not in S: continue
    d=O+'/'+n
    if os.path.exists(d) and hashlib.sha256(open(d,'rb').read()).hexdigest()==v['sha256']: continue
    shutil.copy(S[v['sha256']],d); new.append(n)
print('new',new); print('not fetched yet',[n for n,v in M.items() if v['sha256'] not in S and not (os.path.exists(O+'/'+n) and hashlib.sha256(open(O+'/'+n,'rb').read()).hexdigest()==v['sha256'])])

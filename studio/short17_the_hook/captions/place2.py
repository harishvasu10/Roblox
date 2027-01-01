# place2.py INDIR PARTSDIR : clip_NNN[_a.._z].mp4 (Dell, review 2) -> PARTSDIR/p_<first picture>.mp4, counts checked
import json,glob,re,subprocess,sys,os
D=os.path.dirname(os.path.abspath(__file__)); I,O=sys.argv[1:3]; os.makedirs(O,exist_ok=True); os.makedirs('/tmp/s',exist_ok=True); G={}
CL=json.load(open(D+'/../studio_brief/hook_full_clips.json'))
for p in sorted(glob.glob(I+'/clip_*.mp4')):
    m=re.search(r'clip_(\d+)(_[a-z])?\.mp4$',p); G.setdefault(int(m[1]),[]).append(p)
for c in CL:
    if c['n'] not in G: continue
    o=f"{O}/p_{c['startFrame']:04d}.mp4"; P=G[c['n']]
    if os.path.exists(o) and os.path.getmtime(o)>max(map(os.path.getmtime,P)): continue
    whole=[p for p in P if re.search(r'clip_\d+\.mp4$',p)]; P=[max(whole+P,key=os.path.getmtime)] if whole and os.path.getmtime(whole[0])>=max(map(os.path.getmtime,P)) else [p for p in P if p not in whole]
    l='/tmp/s/pl.txt'; open(l,'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in P)); subprocess.check_call(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',l,'-c','copy','-an','/tmp/s/pl.mp4'])
    k=int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0','/tmp/s/pl.mp4']).decode().strip().strip(','))
    if k!=c['endFrame']-c['startFrame']: print('WRONG COUNT',c['n'],k,c['endFrame']-c['startFrame'],P); continue
    subprocess.check_call(['cp','/tmp/s/pl.mp4',o])
print('missing',[c['n'] for c in CL if not os.path.exists(f"{O}/p_{c['startFrame']:04d}.mp4")])

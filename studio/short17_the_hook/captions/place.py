# python3 place.py DIR: Dell's clip_NNN[a|b].mp4 in DIR -> ../film_parts/p_<first picture>.mp4 (halves joined), checks the picture count of each clip; lists what is missing
import json,glob,re,subprocess,sys,os
D=os.path.dirname(os.path.abspath(__file__)); O=D+'/../film_parts'; os.makedirs(O,exist_ok=True); os.makedirs('/tmp/s',exist_ok=True)
CL=json.load(open(D+'/../studio_brief/hook_full_clips.json')); G={}
for p in sorted(glob.glob(sys.argv[1]+'/clip_*.mp4')):
    m=re.search(r'clip_(\d+)([a-z]?)\.mp4$',p)
    if m: G.setdefault(int(m[1]),[]).append(p)
for c in CL:
    if c['n'] not in G: continue
    l=f"/tmp/s/pl{c['n']}.txt"; o=f"/tmp/s/pl{c['n']}.mp4"; open(l,'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in G[c['n']]))
    subprocess.check_call(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',l,'-c','copy','-an',o])
    k=int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',o]).decode().strip().strip(','))
    if k!=c['endFrame']-c['startFrame']: print('WRONG COUNT clip',c['n'],k,'not',c['endFrame']-c['startFrame']); continue
    subprocess.check_call(['cp',o,f"{O}/p_{c['startFrame']:04d}.mp4"])
print('missing',[c['n'] for c in CL if not os.path.exists(f"{O}/p_{c['startFrame']:04d}.mp4")])

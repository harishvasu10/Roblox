import glob,json,subprocess,re
C=json.load(open('/mnt/project-files/short18/studio_brief/freeze_tag_full_clips.json'));C=C if isinstance(C,list) else C['clips']
have=set()
for p in sorted(glob.glob('/tmp/f/p_*.mp4')):
    a=int(re.search(r'p_(\d+)',p)[1]); n=int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets,width,height,r_frame_rate','-of','csv=p=0',p]).decode().strip().split(',')[-1]); have|=set(range(a,a+n)); print(a,a+n)
E=max(c['endFrame'] for c in C)
print('full:',[c['n'] for c in C if set(range(c['startFrame'],c['endFrame']))<=have]); print('part:',[c['n'] for c in C if 0<len(set(range(c['startFrame'],c['endFrame']))&have)<c['endFrame']-c['startFrame']]); print(len(have),'of',E)

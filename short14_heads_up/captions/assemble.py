# python3 assemble.py out.mp4 [--num]: all pieces in short17/film_parts in order with captions, numbers, sound; places not filmed yet are skipped. Newer pieces replace older ones with the same name.
import glob,re,subprocess,sys,os
P='/mnt/project-files/short17/film_parts';D=os.path.dirname(os.path.abspath(__file__));A=D+'/../sfx/full_mix_v1.wav';T='/tmp/asm';os.makedirs(T,exist_ok=True)
def n(p): return int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',p]).decode().strip().strip(','))
L=sorted((int(re.search(r'p_(\d+)',p)[1]),p) for p in glob.glob(P+'/p_*.mp4'));G=[]
for a,p in L:
    k=n(p)
    if G and G[-1][1]>a: print('OVERLAP',p,a,G[-1][1]); sys.exit(1)
    if G and G[-1][1]==a: G[-1][1]=a+k;G[-1][2].append(p)
    else: G.append([a,a+k,[p]])
outs=[]
for a,b,ps in G:
    open(T+'/l.txt','w').write(''.join(f"file '{p}'\n" for p in ps))
    j=f'{T}/j{a}.mp4';o=f'{T}/o{a}.mp4'
    subprocess.check_call(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',T+'/l.txt','-c:v','libx264','-crf','12','-preset','veryfast','-r','30',j]); assert n(j)==b-a,(a,b,n(j))
    subprocess.check_call(['python3',D+'/burn.py',j,o,str(a),'--crf','14']+(['--num'] if '--num' in sys.argv else [])); outs.append((a,b,o)); print(a,b)
f=''.join(f'[1:a]atrim={a/30}:{b/30},asetpts=N/SR/TB,afade=t=in:d=0.01,afade=t=out:st={(b-a)/30-.01}:d=0.01[a{i}];' for i,(a,b,_) in enumerate(outs))+''.join(f'[a{i}]' for i in range(len(outs)))+f'concat=n={len(outs)}:v=0:a=1[a]'
f=f.replace('[1:a]atrim','[S#]atrim');k=len(outs)
for i in range(k): f=f.replace('[S#]',f'[s{i}]',1)
f=(f'[1:a]asplit={k}'+''.join(f'[s{i}]' for i in range(k))+';'+f) if k>1 else f.replace('[s0]','[1:a]')
open(T+'/o.txt','w').write(''.join(f"file '{o}'\n" for _,_,o in outs))
subprocess.check_call(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',T+'/o.txt','-i',A,'-filter_complex',f,'-map','0:v','-map','[a]','-c:v','libx264','-crf','18','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart',sys.argv[1]])
print(n(sys.argv[1]),'pictures, expected',sum(b-a for a,b,_ in outs))

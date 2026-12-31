# python3 join.py out.mp4 A.mp4:first_picture B.mp4:first_picture ... : puts the filmed parts in order, checks that no picture is missing, no sound
import sys,subprocess
def n(p): return int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',p]).decode().strip().strip(','))
L=sorted(((p.rsplit(':',1)[0],int(p.rsplit(':',1)[1])) for p in sys.argv[2:]),key=lambda x:x[1]); at=L[0][1]
for p,a in L:
    k=n(p); print(p,a,a+k,'' if a==at else f'GAP/OVERLAP, expected {at}'); assert a==at; at=a+k
open('/tmp/list.txt','w').write(''.join(f"file '{p}'\n" for p,_ in L))
subprocess.check_call(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','/tmp/list.txt','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p','-r','30',sys.argv[1]]); print(n(sys.argv[1]),'pictures')

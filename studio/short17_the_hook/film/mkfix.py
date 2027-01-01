# python3 mkfix.py N "clips" : kit/fix_N.txt (one line per picture) for the Dell + all.txt updated + jump check
import sys,json,subprocess
n,c=sys.argv[1:]; print(subprocess.run(['python3','sample.py',c],capture_output=True,text=True).stdout[-1500:])
o=json.load(open('/tmp/f17/full.json')); L=open('/tmp/f17/all.txt').readlines(); ks=sorted(json.loads(L[0])); ix={json.loads(l)['f']:i for i,l in enumerate(L)}
out=[json.dumps({k:x[k] for k in ks},separators=(',',':')) for x in o]; open(f'/home/user/kit17/kit/fix_{n}.txt','w').write('\n'.join(out)+'\n')
for x,s in zip(o,out): L[ix[x['f']]]=s+'\n'
open('/tmp/f17/all.txt','w').write(''.join(L)); print(len(out),'pictures',sum(map(len,out))//1000,'KB')

import numpy as np,json,collections,subprocess,sys,os
# python3 hit16.py STEP [clips...]: legs, torso and head of everybody against every mesh of the real street, flower and things
step=int(sys.argv[1]); only=sys.argv[2:]; pre=f'STEP={step} ONLY='+('{'+','.join(f'[{c}]=true' for c in only)+'}' if only else 'nil')+'\n'
open('hit_run.luau','w').write(open('head16.luau').read()+pre+open('hitall.luau').read()); env=dict(os.environ,REAL='1'); r=subprocess.run(['python3','run.py','hit_run.luau','16'],capture_output=True,text=True,env=env); print(r.stdout[-300:] if r.returncode else '',r.stderr[-300:])

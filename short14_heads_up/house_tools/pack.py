import json,glob
o=['-- written by hall.py / coat.py. {size, centre, surface, file}','local V = Vector3.new','return {']
for f in ('hall.json','coat.json'):
    try: d=json.load(open(f))
    except FileNotFoundError: continue
    for n,(s,c,t) in d.items(): o.append(f'\t{n} = {{V({",".join("%.4f"%v for v in s)}), V({",".join("%.4f"%v for v in c)}), "{t}", "{n}"}},')
try:
    o.append('\t_frames = {')
    for s,m,w,h,p in json.load(open('frames.json')):
        r=[m[0][3],m[1][3],m[2][3],*m[0][:3],*m[1][:3],*m[2][:3]]; o.append(f'\t\t{{"{s}", CFrame.new({",".join("%.4f"%v for v in r)}), {w}, {h}, "{p}"}},')
    o.append('\t},')
except FileNotFoundError: pass
o.append('}'); open('/tmp/pv/new/SamProps.luau.txt','w').write('\n'.join(o)+'\n')

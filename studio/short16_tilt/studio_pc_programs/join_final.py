# joins the finished 4K pieces (captions already inside) with the sound, without encoding again. "check" only lists what is missing
import os, sys, subprocess, json, hashlib
R = r'C:\Users\HP\Downloads\roblox_studio_short16'; K = R + r'\tilt_4k'; FF = R + r'\ffmpeg\bin\ffmpeg.exe'; FP = R + r'\ffmpeg\bin\ffprobe.exe'
P = [tuple(int(x) for x in w.split('-')) for w in open(K + r'\pieces.txt', encoding='utf-8-sig').read().split()]
assert P[0][0] == 0 and P[-1][1] == 4679 and all(a[1] + 1 == b[0] for a, b in zip(P, P[1:])), 'pieces do not cover the film'
def info(f, count=False):
    c = [FP, '-v', 'error', '-select_streams', 'v:0'] + (['-count_packets'] if count else []) + ['-show_entries', 'stream=width,height,r_frame_rate,codec_name,profile,pix_fmt,nb_read_packets,nb_frames,color_space', '-of', 'json', f]
    return json.loads(subprocess.run(c, stdout=subprocess.PIPE).stdout)['streams'][0]
miss, bad, sig = [], [], set()
for a, b in P:
    f = K + rf'\cap\c_{a:04d}.mp4'
    if not os.path.exists(f): miss.append(a); continue
    i = info(f, True); sig.add((i['width'], i['height'], i['r_frame_rate'], i['codec_name'], i['profile'], i['pix_fmt'], i.get('color_space')))
    if int(i['nb_read_packets']) != b - a + 1: bad.append((a, i['nb_read_packets'], b - a + 1))
    pics = [os.path.getmtime(p) for p in (R + rf'\rec\film4k\{n:04d}.jpg' for n in range(a, b + 1)) if os.path.exists(p)]
    if pics and max(pics) > os.path.getmtime(f): bad.append((a, 'pictures newer than the piece'))
print(len(P), 'pieces, missing', miss, 'wrong', bad, 'formats', sig)
snd = K + r'\finish\tilt_sound.m4a'; print('sound there', os.path.exists(snd))
if 'check' in sys.argv: sys.exit()
assert not miss and not bad and len(sig) == 1
l = K + r'\join_list.txt'; open(l, 'w', encoding='utf8').write(''.join("file '" + (K + rf'\cap\c_{a:04d}.mp4').replace('\\', '/') + "'\n" for a, b in P))
out = K + r'\tilt_final.mp4'; assert not os.path.exists(out), 'tilt_final.mp4 is already there, move it aside first'
subprocess.run([FF, '-v', 'error', '-f', 'concat', '-safe', '0', '-i', l, '-i', snd, '-map', '0:v', '-map', '1:a', '-c', 'copy', '-t', '156', '-use_editlist', '0', '-movflags', '+faststart', out], check=True)
i = info(out, True); print(i); assert int(i['nb_read_packets']) == 4680
h = hashlib.sha256()
with open(out, 'rb') as f:
    for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
print('sha256', h.hexdigest().upper(), 'bytes', os.path.getsize(out))

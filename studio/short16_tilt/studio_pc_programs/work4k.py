# work4k.py : runs beside the filming, below normal priority. Unpacks every new take of rec\film4k and encodes every piece of tilt_4k\pieces.txt (one "first-last" a line) as soon as all its pictures are there: captions in, final format, tilt_4k\cap\c_<first>.mp4. Ends when tilt_4k\stop.txt exists and nothing is left
import sys, os, glob, subprocess, time
S = r'C:\Users\HP\Downloads\roblox_studio_short16'; T = S + r'\tilt_4k'; D = S + r'\rec\film4k'; FF = S + r'\ffmpeg\bin\ffmpeg.exe'; low = 0x4000; sys.argv = ['', D]
src = open(S + r'\tools\rec_out4k.py', encoding='utf8').read().split('\nwhile True:\n    F =')[0].replace("low = 0x4000 if LOOP else 0", "low = 0x4000").replace("for i, k in enumerate(keys): os.replace(", "for i, k in enumerate(keys): os.path.exists(D + rf'\\{k:04d}.jpg') or os.replace("); exec(src)


def encode(a, b):
    o = T + rf'\cap\c_{a:04d}.mp4'; t = time.time(); k = b - a + 1
    subprocess.run([FF, '-v', 'error', '-y', '-framerate', '30', '-start_number', str(a), '-i', D + r'\%04d.jpg', '-ss', f'{a / 30:.5f}', '-i', T + r'\finish\strip.mov', '-filter_complex',
                    '[0:v]scale=in_range=pc:in_color_matrix=bt601:out_range=tv:out_color_matrix=bt709,format=yuv420p,setpts=PTS-STARTPTS[v];[1:v]scale=out_range=tv:out_color_matrix=bt709,format=yuva420p,setpts=PTS-STARTPTS[s];[v][s]overlay=0:2496:shortest=0:eof_action=pass,format=yuv420p[o]',
                    '-map', '[o]', '-frames:v', str(k), '-r', '30', '-c:v', 'libx264', '-preset', 'veryfast', '-profile:v', 'high', '-b:v', '48M', '-maxrate', '60M', '-bufsize', '96M', '-g', '15', '-keyint_min', '15', '-sc_threshold', '0', '-bf', '2', '-x264-params', 'open-gop=0',
                    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-an', o + '.t.mp4'], check=True, creationflags=low)
    os.replace(o + '.t.mp4', o); log(f'PIECE c_{a:04d} {k} pictures {os.path.getsize(o) / 1e6:.1f} MB {time.time() - t:.1f} s')


while True:
    did = False
    F = [f for f in sorted(glob.glob(D + r'\r_*.mp4'), key=os.path.getmtime) if not os.path.exists(f + '.done')]
    if F: one(F[0]); did = True
    elif os.path.exists(T + r'\pieces.txt') and os.path.getsize(T + r'\finish\strip.mov') > 1e6:
        for l in open(T + r'\pieces.txt'):
            if '-' not in l: continue
            a, b = map(int, l.split('-')); o = T + rf'\cap\c_{a:04d}.mp4'
            if os.path.exists(o): continue
            if all(os.path.exists(D + rf'\{n:04d}.jpg') for n in range(a, b + 1)): encode(a, b); did = True; break
    if not did:
        if os.path.exists(T + r'\stop.txt'): break
        time.sleep(2)

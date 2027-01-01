# rec_out4k.py <folder> [loop] : takes the clean fourth drawing of every film picture out of r_*.mp4 (3840 x 2160), turned upright, as NNNN.jpg (2160 x 3840, colours as recorded: bt601, full range in the jpg). loop = goes on until <folder>\stop.txt exists
import sys, os, glob, subprocess, time
import numpy as np
D = sys.argv[1]; LOOP = len(sys.argv) > 2; W, H = 3840, 2160; FF = r'C:\Users\HP\Downloads\roblox_studio_short16\ffmpeg\bin\ffmpeg.exe'; N = W * H * 3 // 2; low = 0x4000 if LOOP else 0  # below normal priority


def log(t):
    print(t, flush=True); open(D + r'\out.log', 'a').write(time.strftime('%H:%M:%S ') + t + '\n')


def one(f):
    t = time.time(); T = D + rf'\tmp{os.getpid()}'; os.makedirs(T, exist_ok=True)
    p = subprocess.Popen([FF, '-v', 'error', '-i', f, '-map', '0:v', '-fps_mode', 'passthrough', '-pix_fmt', 'yuv420p', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE, creationflags=low); e = None; keys, run, n, prev = [], {}, 0, None
    while True:
        b = p.stdout.read(N)
        if len(b) < N: break
        if n == 0:
            e = subprocess.Popen([FF, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', f'{H}x{W}', '-r', '30', '-i', '-', '-vf', 'scale=in_range=tv:out_range=pc:in_color_matrix=bt601:out_color_matrix=bt601,format=yuvj420p', '-q:v', '2', '-start_number', '0', T + r'\%05d.jpg'], stdin=subprocess.PIPE, creationflags=low)
        n += 1; a = np.frombuffer(b, np.uint8); y = a[:W * H].reshape(H, W); s = y[H - 4]; v = [int(s[int((i + .5) * W / 16) - 20:][:40].mean()) for i in range(16)]
        strip = v[13] > 200 and v[14] < 40 and v[15] > 200 and all(x < 50 or x > 200 for x in v)
        if strip:
            k = sum(1 << i for i in range(13) if v[i] > 127); prev = k if k != 8191 else None
            if prev is not None: run[k] = run.get(k, 0) + 1
        elif prev is not None:  # the first drawing without the strip after picture prev
            if run[prev] >= 2:
                c = a[W * H:].reshape(2, H // 2, W // 2); e.stdin.write(np.ascontiguousarray(np.rot90(y)).tobytes() + b''.join(np.ascontiguousarray(np.rot90(q)).tobytes() for q in c)); keys.append(prev)
            prev = None
    p.wait()
    if e: e.stdin.close(); e.wait()
    for i, k in enumerate(keys): os.replace(T + rf'\{i:05d}.jpg', D + rf'\{k:04d}.jpg')
    lost = [k for k in run if k not in keys]; open(f + '.done', 'w').write(str(run)); log(f'{os.path.basename(f)} {n} drawings {len(keys)} pictures {time.time() - t:.1f} s' + (f' NOT CLEAN {lost}' if lost else ''))


while True:
    F = [f for f in sorted(glob.glob(D + r'\r_*.mp4'), key=os.path.getmtime) if not os.path.exists(f + '.done')]
    for f in F: one(f)
    if not LOOP: break
    if not F:
        if os.path.exists(D + r'\stop.txt'): break
        time.sleep(3)

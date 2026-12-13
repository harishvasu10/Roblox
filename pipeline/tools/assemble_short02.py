"""Assemble Short #2's final MP4: picture frames (a base render, with re-rendered frames from patch dirs on top),
the caption layer (rendered with --query overlayonly=1) composited over them, and the mixed audio.

Usage: python3 tools/assemble_short02.py <out_frames_dir> <base_frames> [<patch_frames> ...] --caps <caption_frames> --audio <mix.wav> --out <final.mp4>
The merged frame dir is built with hard links (no extra disk), so the base render is never modified.
"""
import os, shutil, subprocess, sys
from pathlib import Path

args = sys.argv[1:]
def take(k):
    i = args.index(k); v = args[i + 1]; del args[i:i + 2]; return v
caps, audio, out = take('--caps'), take('--audio'), take('--out')
merged, base, *patches = map(Path, args)
if merged.exists(): shutil.rmtree(merged)
merged.mkdir(parents=True)
for f in sorted(base.iterdir()): os.link(f, merged / f.name)
for p in patches:
    for f in sorted(p.iterdir()):
        (merged / f.name).unlink(missing_ok=True); os.link(f, merged / f.name)
n = len(list(merged.iterdir()))
print('frames', n)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', str(merged / 'f_%04d.png'), '-framerate', '30', '-i', f'{caps}/f_%04d.png',
                '-i', audio, '-filter_complex', '[1:v]scale=1080:1920[c];[0:v]scale=1080:1920:flags=lanczos[b];[b][c]overlay=0:0:format=auto,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]',
                # YouTube's recommended upload settings: H.264 High, 4:2:0, BT.709, constant 30 fps, closed GOP of half the
                # frame rate, 2 B-frames, progressive, AAC-LC 48 kHz stereo 384 kb/s, moov atom first (faststart)
                '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-preset', 'slow', '-profile:v', 'high', '-level', '4.2',
                '-crf', '18', '-maxrate', '16M', '-bufsize', '32M', '-g', '15', '-bf', '2', '-flags', '+cgop',
                '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
                '-r', '30', '-fps_mode', 'cfr', '-c:a', 'aac', '-b:a', '384k', '-ar', '48000', '-ac', '2',
                '-t', f'{n / 30:.3f}', '-movflags', '+faststart', out], check=True)
print('wrote', out)

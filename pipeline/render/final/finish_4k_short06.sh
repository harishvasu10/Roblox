#!/bin/bash
# wait for the scale-1 workers, re-render opening (v12) + any bad frames, then 4K encode
cd /home/user/roblox/pipeline
while pgrep -f "render.mjs web/short06.html /tmp/k4 --scale 1 --list /tmp/k4_l" >/dev/null; do sleep 30; done
echo "main render done $(date -u +%T) frames=$(ls /tmp/k4/frames | wc -l)"
mk() { : > /tmp/fx_all; for i in $(seq 0 150); do echo $i >> /tmp/fx_all; done
  for i in $(seq 0 3941); do f=$(printf /tmp/k4/frames/f_%04d.png $i); if [ ! -s $f ] || [ $(stat -c %s $f) -lt 300000 ]; then echo $i >> /tmp/fx_all; fi; done
  sort -n -u /tmp/fx_all -o /tmp/fx_all; }
run3() { for w in 0 1 2; do awk -v w=$w 'NR%3==w' $1 > /tmp/fx_l$w; done
  for w in 0 1 2; do node render/render.mjs web/short06.html /tmp/k4 --scale 1 --list /tmp/fx_l$w > /tmp/fx_w$w.log 2>&1 & done; wait; }
mk; echo "re-render $(wc -l < /tmp/fx_all) frames"; run3 /tmp/fx_all
# second pass: only bad frames
: > /tmp/fx_bad; for i in $(seq 0 3941); do f=$(printf /tmp/k4/frames/f_%04d.png $i); if [ ! -s $f ] || [ $(stat -c %s $f) -lt 300000 ]; then echo $i >> /tmp/fx_bad; fi; done
if [ -s /tmp/fx_bad ]; then echo "bad again: $(wc -l < /tmp/fx_bad)"; run3 /tmp/fx_bad; fi
echo "frames ok $(date -u +%T)"
ffmpeg -y -loglevel error -stats -framerate 30 -i /tmp/k4/frames/f_%04d.png -i /tmp/s6mix_final.wav \
  -vf "scale=2160:3840:flags=lanczos,unsharp=5:5:0.45:5:5:0" -c:v libx264 -preset medium -crf 15 -maxrate 80M -bufsize 160M \
  -pix_fmt yuv420p -profile:v high -level 5.2 -r 30 -c:a aac -b:a 320k -shortest -movflags +faststart /tmp/short06_4k.mp4
echo "encode done $(date -u +%T)"; ls -la /tmp/short06_4k.mp4

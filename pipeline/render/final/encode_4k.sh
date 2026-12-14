#!/bin/bash
# 1080x1920 PNG frames (captions burned in by the page) + mix.wav -> 4K upload file (~620 MB for 2:20).
# Usage: render/final/encode_4k.sh FRAMES_DIR MIX.wav "OUT.mp4"   (~13 min on 4 cores)
ffmpeg -hide_banner -loglevel warning -y -framerate 30 -i "$1/f_%04d.png" -i "$2" \
  -vf "scale=2160:3840:flags=lanczos,unsharp=5:5:0.6:5:5:0.0,format=yuv420p" \
  -c:v libx264 -preset fast -crf 17 -maxrate 35M -bufsize 70M -profile:v high -level 5.2 \
  -x264-params keyint=60:min-keyint=30 -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  -c:a aac -b:a 320k -ar 48000 -shortest -movflags +faststart "$3"

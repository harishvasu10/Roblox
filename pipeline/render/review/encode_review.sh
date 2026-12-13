#!/bin/bash
# Encode a review video with the burned-in frame number Harish quotes in his notes ("F2570").
# Frame N in his notes = still k = N-1 = time (N-1)/30 s.
# usage: render/review/encode_review.sh <frames_dir> <audio.wav> <total_frames> <out.mp4>
set -e
F=$1; A=$2; T=$3; OUT=$4
FONT=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
cd "$F" && ffmpeg -y -loglevel error -framerate 30 -start_number 0 -i f_%04d.png -i "$A" \
  -vf "scale=1080:1920:flags=lanczos,drawtext=fontfile=$FONT:text='frame %{frame_num} / $T':start_number=1:x=24:y=24:fontsize=44:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=10" \
  -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT"
ls -la "$OUT"

#!/usr/bin/env bash
# True 4K (2160x3840) render of a Short, in chunks so the disk never holds more than a few hundred 4K PNGs:
# each worker renders a chunk of frames at --scale 2 (no captions), composites the 4K caption layer over it,
# encodes the chunk to a high-quality H.264 segment, then deletes the PNGs. Segments are joined at the end.
# Usage: tools/render4k.sh <page.html> <caps4k_dir> <work_dir> <total_frames> [workers=4] [chunk=120]
#   e.g. tools/render4k.sh web/short02.html out/remcap4k out/k4 4362 4 120
set -uo pipefail
PAGE=$1; CAPS=$2; WORK=$3; TOTAL=$4; WORKERS=${5:-4}; CHUNK=${6:-120}
mkdir -p "$WORK/seg" "$WORK/log"

encode_chunk() {   # $1 worker dir, $2 start, $3 end (exclusive)
  local D=$1 S=$2 E=$3 N=$(( $3 - $2 ))
  ffmpeg -y -loglevel error -framerate 30 -start_number "$S" -i "$D/frames/f_%04d.png" \
    -framerate 30 -start_number "$S" -i "$CAPS/f_%04d.png" \
    -filter_complex "[1:v]scale=2160:3840[c];[0:v][c]overlay=0:0:format=auto,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]" \
    -map "[v]" -frames:v "$N" -c:v libx264 -preset medium -crf 12 -profile:v high -level 5.2 \
    -colorspace bt709 -color_primaries bt709 -color_trc bt709 -g 15 -bf 2 -flags +cgop -r 30 \
    "$WORK/seg/seg_$(printf %05d "$S").mp4"
}

worker() {   # worker k takes chunks k, k+W, k+2W, ...
  local k=$1 D="$WORK/w$1"
  for (( S = k * CHUNK; S < TOTAL; S += WORKERS * CHUNK )); do
    local E=$(( S + CHUNK < TOTAL ? S + CHUNK : TOTAL ))
    local SEG="$WORK/seg/seg_$(printf %05d "$S").mp4"
    [ -s "$SEG" ] && continue                       # resumable: chunk already done
    rm -rf "$D/frames"; mkdir -p "$D"
    seq "$S" $(( E - 1 )) > "$D/list.txt"
    for try in 1 2; do
      node render/render.mjs "$PAGE" "$D" --scale 2 --start "$S" --list "$D/list.txt" --query nocap=1 \
        > "$WORK/log/w${k}_$S.log" 2>&1
      [ "$(ls "$D/frames" 2>/dev/null | wc -l)" -ge $(( E - S )) ] && break
    done
    encode_chunk "$D" "$S" "$E" && rm -rf "$D/frames"
    echo "$(date +%H:%M:%S) chunk $S-$E done (worker $k)" >> "$WORK/progress.log"
  done
}

for (( k = 0; k < WORKERS; k++ )); do worker "$k" & done
wait
for f in "$WORK"/seg/seg_*.mp4; do echo "file '$(realpath "$f")'"; done > "$WORK/concat.txt"
ffmpeg -y -loglevel error -f concat -safe 0 -i "$WORK/concat.txt" -c copy "$WORK/picture_4k.mp4"
echo "ALL DONE $(date +%H:%M:%S)" >> "$WORK/progress.log"

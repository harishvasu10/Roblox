#!/bin/bash
# Review render of a whole film page: 4 parallel workers, scale 0.4 (average quality; 4K only for the final).
# usage: render/review/render_review.sh web/short04.html <seconds> <outdir>
#   e.g. render/review/render_review.sh web/short04.html 139.62 /tmp/r4   -> <outdir>/out/frames/f_NNNN.png
# Run it with nohup in the background and keep the turn alive (sleep loops) until it finishes:
# background renders die when the Claude turn ends. ~80-100 frames/min on 4 cores.
set -e
cd "$(dirname "$0")/../.."
PAGE=$1; SECS=$2; O=$3
N=$(python3 -c "print(round($SECS*30))")
rm -rf "$O" && mkdir -p "$O"
for w in 0 1 2 3; do python3 -c "print('\n'.join(str(i) for i in range($w,$N,4)))" > "$O/list$w"; done
for w in 0 1 2 3; do node render/render.mjs "$PAGE" "$O/out" --scale 0.4 --list "$O/list$w" > "$O/log$w" 2>&1 & done
wait
ls "$O/out/frames" | wc -l

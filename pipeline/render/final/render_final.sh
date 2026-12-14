#!/bin/bash
# Final render at scale 1 with 3 workers + swap + a watchdog that restarts a worker after a lost WebGL context.
# Usage: render/final/render_final.sh web/short04.html 4189 /tmp/fin      (run from pipeline/, stay in the turn)
PAGE=$1; N=$2; OUT=$3; W=3; mkdir -p $OUT
[ "$(swapon --show | wc -l)" -gt 0 ] || { fallocate -l 8G /swapfile_r && chmod 600 /swapfile_r && mkswap /swapfile_r >/dev/null && swapon /swapfile_r; }
for w in $(seq 0 $((W-1))); do seq $w $W $((N-1)) > $OUT/L$w; done
start() { SKIP_EXISTING=1 setsid nohup node render/render.mjs $PAGE $OUT/out --scale 1 --list $OUT/L$1 > $OUT/log_$(date +%s)_$1 2>&1 & }
for w in $(seq 0 $((W-1))); do start $w; done
while [ "$(ls $OUT/out/frames 2>/dev/null | wc -l)" -lt $N ]; do
  sleep 60
  for w in $(seq 0 $((W-1))); do
    log=$(ls -t $OUT/log_*_$w | head -1)
    if grep -q "Context Lost" "$log" || ! pgrep -f "list $OUT/L$w" >/dev/null; then
      pkill -f "list $OUT/L$w"; sleep 2; find $OUT/out/frames -type f -size -300k -delete; start $w; echo "restarted worker $w $(date -u +%T)"
    fi
  done
  echo "$(ls $OUT/out/frames | wc -l)/$N $(date -u +%T)"
done

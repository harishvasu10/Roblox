#!/bin/bash
# run.sh name scale json frame [land]
out=/tmp/thr/out_$1; mkdir -p $out
enc=$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$3")
x="th=$enc"; [ -n "$5" ] && x="$x&land=1"
node "$(dirname "$0")"/thumb_grab.mjs web/short03_thumb.html $2 $out "${4:-83:0.5}" "$x" | grep -v '^ok'

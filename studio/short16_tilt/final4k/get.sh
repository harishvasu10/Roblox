# name the downloaded q_ files by sha256: get.sh < lines "name sha"
while read n s; do for f in $(ls -t /tmp/claude-tool-results/*/*.mp4 | head -60); do [ "$(sha256sum $f|cut -c1-8)" = "$s" ] && cp $f /tmp/q/$n.mp4 && break; done; done

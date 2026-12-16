cd /home/user/roblox/pipeline
for n in "$@"; do node render/clip05.mjs $n /tmp/rv/c$(printf %02d $n) --scale 0.4 2>&1 | tail -1; done

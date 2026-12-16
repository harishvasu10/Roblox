cd /home/user/roblox/pipeline
for n in "$@"; do d=/tmp/rv/c$(printf %02d $n); rm -rf $d; node render/clip05.mjs $n $d --scale 0.5 2>&1 | tail -1; done

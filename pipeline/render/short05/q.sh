cd /home/user/roblox/pipeline
for n in 13 14 15 16 17 18 19 101 2 3 4 5 1 6 7 8 9 10 11 12 37 25 28 27 30 29 24 26 31 34 20 21 22 23 32 322 33 332 35 36; do
  mkdir /tmp/rv/lock_$n 2>/dev/null || continue
  node render/clip05.mjs $n /tmp/rv/c$(printf %02d $n) --scale 0.5 2>&1 | tail -1
done

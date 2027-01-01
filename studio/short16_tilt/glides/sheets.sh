W=$1; shift; i=${IB:-0}
for part in "$@"; do i=$((i+1)); d=/tmp/pvp$i; mkdir -p $d/out; for f in /tmp/pv/*; do b=$(basename $f); case $b in out|t.luau|tt.luau|scene.txt|spd.txt) ;; *) ln -sfn $f $d/$b;; esac; done; for x in t.luau tt.luau scene.txt; do [ -L $d/$x ] && rm $d/$x; done
 (cd $d; REAL=1 PORT=$((8130+i)) python3 ${PY:-s16p.py} $W $part > log 2>&1; cp out/sheet.jpg /tmp/sh$i.jpg) & done; wait

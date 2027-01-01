# look17.sh DIR OUT.jpg n n n ... : 5 pictures of each clip in a row (a+b halves joined), with the framing lines 25/50/64/72 %
D=$1; O=$2; shift 2; T=$(mktemp -d); i=0
for n in "$@"; do i=$((i+1)); N=$(printf %03d $n); j=$(printf %02d $i); (ls $D/clip_$N*.mp4 | sed "s#.*#file '&'#" > $T/$j.txt; ffmpeg -v error -y -f concat -safe 0 -i $T/$j.txt -c copy $T/$j.mp4; K=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $T/$j.mp4 | tr -d ,); S=$(( (K-1)/4 )); [ $S -lt 1 ] && S=1
ffmpeg -v error -y -i $T/$j.mp4 -vf "select='not(mod(n,$S))',scale=216:384,drawbox=y=96:h=1:color=yellow:t=fill,drawbox=y=246:h=1:color=orange:t=fill,drawbox=y=276:h=1:color=orange:t=fill,drawbox=x=108:w=1:color=cyan@0.6:t=fill,drawtext=text='$n':x=6:y=6:fontsize=26:fontcolor=white:borderw=2,tile=5x1" -frames:v 1 $T/$j.png) & [ $((i%4)) = 0 ] && wait; done; wait
python3 - $T $O <<'P'
import sys,glob; from PIL import Image
f=[Image.open(p).convert('RGB') for p in sorted(glob.glob(sys.argv[1]+'/*.png'))]; h=(len(f)+1)//2; S=Image.new('RGB',(2170,h*386))
for i,m in enumerate(f): S.paste(m,((i//h)*1090,(i%h)*386))
S.save(sys.argv[2],quality=85)
P
rm -rf $T

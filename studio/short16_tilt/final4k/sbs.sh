# sbs.sh OUT f1 f2 ... : top row 4K copy, bottom review
o=$1; shift; i=0; rm -f s_*.png
for f in "$@"; do p=$(for q in q_*.mp4; do a=$((10#$(echo $q|tr -dc 0-9|cut -c1-4))); n=$(ffprobe -v error -show_entries stream=nb_frames -of csv=p=0 $q|head -1); [ $f -ge $a ] && [ $f -lt $((a+n)) ] && echo $q $((f-a)); done|head -1); set -- $p
ffmpeg -v error -y -ss $(python3 -c "print(max(0,$2/30-.005))") -i $1 -frames:v 1 -vf scale=230:-2 a_.png; ffmpeg -v error -y -ss $(python3 -c "print(max(0,$f/30-.005))") -i /tmp/review3.mp4 -frames:v 1 -vf scale=230:-2 b_.png; ffmpeg -v error -y -i a_.png -i b_.png -filter_complex vstack s_$(printf %02d $i).png; i=$((i+1)); done
ffmpeg -v error -y -i s_%02d.png -vf tile=${i}x1 -frames:v 1 $o

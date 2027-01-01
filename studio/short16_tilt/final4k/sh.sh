# sh.sh PIECE STEP OUT : contact sheet, 8 per row
ffmpeg -v error -y -i $1 -vf "select='not(mod(n,$2))',scale=200:-2,tile=8x4" -fps_mode vfr -frames:v 1 $3

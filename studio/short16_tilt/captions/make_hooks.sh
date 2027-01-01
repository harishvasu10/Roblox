# make.sh FILM : builds A, B, C 12 s opening videos
F=$1; cd /tmp/hk; O=/mnt/project-files/short19; R=$O/film_parts_v3/hooks
for x in "B 5200 hook2" "C 5400 hook3"; do set -- $x; python3 $O/captions/burn.py $R/n_$2.mp4 $1.mp4 0 $O/sfx/$3_12s.wav > $1.log 2>&1
ffmpeg -v error -y -i $1.mp4 -i $F -i $O/sfx/$3_12s.wav -filter_complex "[0:v]setpts=N/30/TB,fps=30,format=yuv420p,setsar=1[a];[1:v]trim=start_frame=105:end_frame=360,setpts=N/30/TB,fps=30,format=yuv420p,setsar=1[b];[a][b]concat=n=2:v=1[v]" -map "[v]" -map 2:a -t 12 -c:v libx264 -crf 17 -preset fast -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart "out_$1.mp4" & done
ffmpeg -v error -y -i $F -t 12 -c:v libx264 -crf 17 -preset fast -c:a aac -b:a 256k -movflags +faststart out_A.mp4 & wait
for k in A B C; do ffprobe -v error -count_packets -show_entries stream=codec_name,duration,nb_read_packets -of csv=p=0 out_$k.mp4 | tr '\n' ' '; echo; done

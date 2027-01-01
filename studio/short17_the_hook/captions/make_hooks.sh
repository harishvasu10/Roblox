# make_hooks.sh FILM(with captions, no clip numbers): 12 s openings A (the race), B (hand over the street), C (the rope) into short20/review/; needs film_parts/hook2.mp4 + hook3.mp4
F=$1; mkdir -p /tmp/hk17 && cd /tmp/hk17; O=/mnt/project-files/short20; mkdir -p $O/review
for x in "B hook2" "C hook3"; do set -- $x; (python3 $O/captions/burn.py $O/film_parts/$2.mp4 $1.mp4 0 $O/sfx/$2_mix_12s.wav > $1.log 2>&1
K=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $1.mp4 | tr -d ,)
ffmpeg -v error -y -i $1.mp4 -i $F -i $O/sfx/$2_mix_12s.wav -filter_complex "[0:v]setpts=N/30/TB,fps=30,format=yuv420p,setsar=1[a];[1:v]trim=start_frame=$K:end_frame=360,setpts=N/30/TB,fps=30,format=yuv420p,setsar=1[b];[a][b]concat=n=2:v=1[v]" -map "[v]" -map 2:a -t 12 -c:v libx264 -crf 17 -preset fast -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart "$O/review/opening_$1.mp4") & done
ffmpeg -v error -y -i $F -t 12 -c:v libx264 -crf 17 -preset fast -c:a aac -b:a 256k -movflags +faststart $O/review/opening_A.mp4 & wait
for k in A B C; do ffprobe -v error -count_packets -show_entries stream=codec_name,duration,nb_read_packets -of csv=p=0 $O/review/opening_$k.mp4 | tr '\n' ' '; echo; done

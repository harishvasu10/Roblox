set -e
cd /tmp/rv
F=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
declare -A SH=([1]="1a" [101]="1b" [2]="2" [3]="3" [4]="4" [5]="5" [6]="6-7" [7]="8" [8]="9" [9]="10a" [10]="10b" [11]="11" [12]="12" [23]="23" [24]="24" [32]="32a" [322]="32b" [33]="33a" [332]="33b")
ORDER="1 101 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 322 33 332 34 35 36 37"
> list.txt
for n in $ORDER; do d=c$(printf %02d $n); s=${SH[$n]:-$n}
  ffmpeg -y -loglevel error -framerate 30 -i $d/f_%04d.jpg -vf "scale=540:960,drawtext=fontfile=$F:text='CLIP $n  (shot $s)':x=14:y=14:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.6:boxborderw=6,drawtext=fontfile=$F:text='f %{frame_num}':x=14:y=48:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=5" -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p $d.mp4
  echo "file '$d.mp4'" >> list.txt; done
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy video0.mp4
ffmpeg -y -loglevel error -i video0.mp4 -vf "drawtext=fontfile=$F:text='%{pts\\:hms}':x=w-tw-14:y=14:fontsize=20:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=5" -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p video.mp4
ffmpeg -y -loglevel error -i video.mp4 -i /mnt/project-files/short05/voice/short05_voice_v3_scary_takeA.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest reel_full.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 reel_full.mp4

set -e
cd /tmp/rv
F=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
SH=("" "1" "2" "3" "4" "5" "6-7" "8" "9" "10a" "10b" "11" "12")
> list.txt
for n in $(seq 1 12); do d=c$(printf %02d $n)
  ffmpeg -y -loglevel error -framerate 30 -i $d/f_%04d.jpg -vf "scale=432:768,drawtext=fontfile=$F:text='CLIP $n  (shot ${SH[$n]})':x=14:y=14:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.6:boxborderw=6,drawtext=fontfile=$F:text='f %{frame_num}':x=14:y=48:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=5" -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p $d.mp4
  echo "file '$d.mp4'" >> list.txt; done
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy video.mp4
ffmpeg -y -loglevel error -i video.mp4 -ss 0 -t 43.8 -i /mnt/project-files/short05/voice/short05_voice_v3_scary_takeA.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest reel.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 reel.mp4

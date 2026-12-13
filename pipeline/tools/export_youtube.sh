#!/usr/bin/env bash
# Final YouTube export (approved for Short #2, 2026-12-11).
#   1) two-pass loudnorm of the raw mix to -14 LUFS / -1.5 dBTP (linear, 48 kHz)
#   2) remux onto the finished picture (video stream copied, AAC 48 kHz stereo 384k, faststart)
#   3) a ~10 Mbps "download" copy (crf 20, maxrate 10M: same look on YouTube, ~175 MB for 2:25)
#   4) 22 MB parts + join_video.bat, because copies to Harish's PC are limited to 25 MB per file
# Usage: tools/export_youtube.sh <picture.mp4> <mix_raw.wav> <out_dir> <name>
#   e.g. tools/export_youtube.sh /mnt/project-files/short02/final_youtube/short02_final_youtube.mp4 /tmp/aud15/mix_raw.wav /tmp/exp short02_FINAL_youtube_v15
set -euo pipefail
PIC=$1; RAW=$2; OUT=$3; NAME=$4
mkdir -p "$OUT/parts"

# 1) loudness, pass 1 measures, pass 2 applies linearly
J=$(ffmpeg -hide_banner -i "$RAW" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
read I TP LRA TH OFF <<< "$(echo "$J" | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['input_i'],d['input_tp'],d['input_lra'],d['input_thresh'],d['target_offset'])")"
ffmpeg -y -hide_banner -loglevel error -i "$RAW" \
  -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$I:measured_TP=$TP:measured_LRA=$LRA:measured_thresh=$TH:offset=$OFF:linear=true,aresample=48000" \
  -ar 48000 -c:a pcm_s16le "$OUT/${NAME}_audio.wav"

# 2) master file (picture untouched)
ffmpeg -y -hide_banner -loglevel error -i "$PIC" -i "$OUT/${NAME}_audio.wav" -map 0:v:0 -map 1:a:0 -c:v copy \
  -c:a aac -b:a 384k -ar 48000 -ac 2 -shortest -movflags +faststart "$OUT/${NAME}.mp4"

# 3) download copy, still YouTube quality (1080x1920, 30 fps, ~10 Mbps > YouTube's 8 Mbps recommendation)
ffmpeg -y -hide_banner -loglevel error -i "$OUT/${NAME}.mp4" -map 0:v:0 -map 0:a:0 -c:v libx264 -preset slow -crf 20 \
  -maxrate 10M -bufsize 20M -profile:v high -level 4.2 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 \
  -color_trc bt709 -g 30 -bf 2 -r 30 -c:a copy -movflags +faststart "$OUT/${NAME}_small.mp4"

# 4) parts for the PC copy + a double-click joiner
( cd "$OUT/parts" && rm -f ${NAME}.part* && split -b 22000000 -d -a 2 "../${NAME}_small.mp4" "${NAME}.part" )
P=$(cd "$OUT/parts" && ls ${NAME}.part* | paste -sd+)
printf '@echo off\r\ncd /d "%%~dp0"\r\ncopy /b %s "..\\%s.mp4"\r\necho Done: %s.mp4 is in the folder above.\r\npause\r\n' "$P" "$NAME" "$NAME" > "$OUT/parts/join_video.bat"

# checks: loudness + stream hashes (compare stream hashes, not file MD5: shared folders add a metadata stamp)
ffmpeg -hide_banner -i "$OUT/${NAME}.mp4" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT/${NAME}.mp4"
ffmpeg -hide_banner -loglevel error -i "$OUT/${NAME}_small.mp4" -map 0 -c copy -f streamhash -hash md5 -
ls -la "$OUT" "$OUT/parts"

#!/bin/bash
# add a music bed under the Short #6 mix: music LUFS = voice LUFS - 15 (Harish: 15 dB under), gentle voice-keyed duck, then -14 LUFS.
# usage: add_music_short06.sh MUSIC.mp3 PRE_MIX.wav(voice+sfx, before loudnorm) VOICE.wav OUT.wav
set -e
M=$1; MIX=$2; V=$3; OUT=$4
vi=$(ffmpeg -hide_banner -i "$V" -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}')
mi=$(ffmpeg -hide_banner -i "$M" -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}')
g=$(python3 -c "print(round(($vi) - 15 - ($mi), 2))")
echo "voice $vi LUFS, music $mi LUFS, gain $g dB"
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$MIX")
ffmpeg -y -v error -i "$MIX" -i "$M" -i "$V" -filter_complex \
 "[1:a]aresample=48000,aformat=channel_layouts=stereo,volume=${g}dB,afade=t=out:st=$(python3 -c "print($dur-1.2)"):d=1.2[m];[2:a]aresample=48000,aformat=channel_layouts=stereo,volume=6dB[k];[m][k]sidechaincompress=threshold=0.1:ratio=1.6:attack=60:release=500[md];[0:a]aresample=48000,aformat=channel_layouts=stereo[x];[x][md]amix=inputs=2:duration=first:normalize=0[pre]" \
 -map "[pre]" -t $dur -c:a pcm_f32le /tmp/_am_pre.wav
J=$(ffmpeg -hide_banner -i /tmp/_am_pre.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
LN=$(python3 -c "import json,sys; j=json.loads(sys.argv[1]); print(f\"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true\")" "$J")
ffmpeg -y -v error -i /tmp/_am_pre.wav -af "$LN,aresample=48000" -c:a pcm_s16le "$OUT"
ffmpeg -hide_banner -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2

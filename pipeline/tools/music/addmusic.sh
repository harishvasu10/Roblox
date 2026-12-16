#!/bin/bash
# Music mixer (Short #5). Superseded by capmix.py: plain sidechain here ducked too hard (Harish: "can't hear anything").
# addmusic.sh MUSIC OUTNAME [UNDER_DB]  -> music very low under voice+SFX mix, ducked further while he speaks
M=$1; O=$2; U=${3:-22}; cd /tmp/cm
ffmpeg -v error -y -i "$M" -ac 2 -ar 48000 -t 141.1 -af "afade=t=out:st=140.6:d=0.5" m_raw.wav
L=$(ffmpeg -hide_banner -nostats -i m_raw.wav -af ebur128 -f null - 2>&1 | grep -E '^\s+I:' | tail -1 | awk '{print $2}')
G=$(python3 -c "print(round(-14-$U-($L),2))")
ffmpeg -v error -y -i m_raw.wav -i /tmp/a5/voice_n.wav -filter_complex "[0:a]volume=${G}dB[m];[1:a]aformat=channel_layouts=stereo,aresample=48000[v];[m][v]sidechaincompress=threshold=0.1:ratio=1.6:attack=60:release=500[md]" -map "[md]" m_duck.wav
ffmpeg -v error -y -i /tmp/a5/mix.wav -i m_duck.wav -filter_complex "[0:a][1:a]amix=inputs=2:normalize=0,alimiter=limit=0.84:level=false" -ar 48000 ${O}_mix.wav
ffmpeg -v error -y -i /tmp/rv/final_v4_captions_10m.mp4 -i ${O}_mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart ${O}_preview.mp4
echo "$O music LUFS $L gain $G -> $(ffmpeg -hide_banner -nostats -i ${O}_mix.wav -af ebur128 -f null - 2>&1 | grep -E '^\s+I:' | tail -1)"

#!/bin/bash
# zip -0 the MP4 (the project mount alters raw byte-split MP4 parts), split into 24 MB parts, write a JOIN .bat.
# Usage: render/final/split_for_pc.sh "IN.mp4" /mnt/project-files/<short>/final/4k_parts prefix
IN=$1; D=$2; P=$3; mkdir -p "$D"; rm -f "$D"/*; T=$(mktemp -d)
(cd "$(dirname "$IN")" && zip -0 -q "$T/$P.zip" "$(basename "$IN")"); split -b 24M -d -a 2 "$T/$P.zip" "$D/$P.zip.part"
L=$(ls "$D" | grep part | tr '\n' '+' | sed 's/+$//')
printf '@echo off\r\ncd /d "%%~dp0"\r\ncopy /b %s %s.zip >nul\r\ntar -xf %s.zip\r\ndel %s.zip\r\necho Done\r\npause\r\n' "$L" $P $P $P > "$D/JOIN_$P.bat"
[ "$(cat "$D"/$P.zip.part* | md5sum | cut -c1-32)" = "$(md5sum < "$T/$P.zip" | cut -c1-32)" ] && echo "parts OK: $(ls "$D" | wc -l) files" || echo "PARTS MISMATCH"
rm -rf "$T"

#!/bin/bash
# Pack a final MP4 for Harish's PC: zip -0 (the project-files mount ALTERS raw MP4 parts), split into 24 MB parts,
# write JOIN_4K.bat (copy /b -> zip -> tar -xf -> move to Downloads). Then device_commit_files ~13 parts per call
# (more hits the wall-clock timeout; run 4 calls in parallel), check sizes with device_list_dir, join via Remote Control.
# usage: zip_parts_for_pc.sh "/tmp/Final Name 4K.mp4" OUTDIR
set -e
SRC=$1; OUT=$2; NAME=$(basename "$SRC"); W=$(mktemp -d)
ln "$SRC" "$W/$NAME" 2>/dev/null || cp "$SRC" "$W/$NAME"
(cd "$W" && zip -0 -q final.zip "$NAME" && rm "$NAME" && split -b 24M -d -a 2 final.zip final.zip.part && md5sum final.zip > md5.txt && rm final.zip)
mkdir -p "$OUT"; rm -f "$OUT"/final.zip.part*; cp "$W"/final.zip.part* "$OUT"/
parts=$(cd "$OUT" && ls final.zip.part* | sort | paste -sd+)
printf '@echo off\r\ncd /d "%%~dp0"\r\ncopy /b %s final.zip >nul\r\ntar -xf final.zip\r\ndel final.zip\r\nmove /y "%s" "..\\%s"\r\necho Done: Downloads\\%s\r\npause\r\n' "$parts" "$NAME" "$NAME" "$NAME" > "$OUT/JOIN_4K.bat"
sleep 10; echo "local $(cat $W/md5.txt)"; echo "mount $(cat $(ls "$OUT"/final.zip.part* | sort) | md5sum)"; rm -rf "$W"

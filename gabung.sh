#!/usr/bin/env bash
# frames/ (3840) + campuran.wav + subtitles.ass -> mp4. Pakai: bash gabung.sh "Chavaru Part 3.mp4"
set -e; S="${SUARA:-campuran.wav}"; F="${FRAMES:-frames}"; O="${1:-chavaru-part3.mp4}"; [ -f "$S" ] || node buat-suara.mjs
N=$(ls "$F"/f*.jpg | wc -l); [ "$N" = 3840 ] || { echo "frame kurang: $N dari 3840"; exit 1; }
ffmpeg -v error -y -framerate 30 -pattern_type glob -i "$F/f*.jpg" -i "$S" -map 0:v -map 1:a -vf "subtitles=subtitles.ass:fontsdir=fonts,format=yuv420p" -c:v libx264 -preset slow -crf 17 -c:a aac -b:a 192k -t 128 -movflags +faststart "$O"; ffprobe -v error -show_entries format=duration -of csv=p=0 "$O"

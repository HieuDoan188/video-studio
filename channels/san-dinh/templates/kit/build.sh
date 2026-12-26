#!/bin/bash
# bash build.sh <ten>  → <ten>.mp4 (bản gốc) và <ten>_gui.mp4 (khoảng 18 MB mỗi phút, để gửi)
set -e
python3 music.py; N=$(python3 -c "import film;print(film.N)");H=$((N/2))
python3 film.py r p0.mp4 0 $H & P=$!; python3 film.py r p1.mp4 $H $N; wait $P
printf "file 'p0.mp4'\nfile 'p1.mp4'\n">l.txt
ffmpeg -y -v error -f concat -safe 0 -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $1.mp4
ffmpeg -y -v error -i $1.mp4 -c:v libx264 -preset faster -b:v 2250k -maxrate 4500k -bufsize 9000k -pix_fmt yuv420p -c:a copy -movflags +faststart $1_gui.mp4
ffmpeg -hide_banner -i $1.mp4 -af ebur128=framelog=quiet -f null - 2>&1 | grep -E "I:|LRA:"; ls -la $1.mp4 $1_gui.mp4

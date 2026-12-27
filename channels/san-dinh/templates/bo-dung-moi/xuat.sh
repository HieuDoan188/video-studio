N=$(python3 -c "import film;print(film.N)"); echo N=$N; date
for i in 0 1 2 3; do python3 film.py r p$i.mp4 $((N*i/4)) $((N*(i+1)/4)) & done; wait
for i in 0 1 2 3; do echo "file 'p$i.mp4'"; done > l.txt
T=${1:-KeChuyenSanDinh_Tap2_TriKhonCuaTaDay}
ffmpeg -y -v error -f concat -safe 0 -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart goc.mp4
ffmpeg -y -v error -i goc.mp4 -c:v libx264 -preset faster -b:v 2250k -maxrate 4500k -bufsize 9000k -pix_fmt yuv420p -c:a copy -movflags +faststart $T.mp4
date; ls -la *.mp4; echo HET

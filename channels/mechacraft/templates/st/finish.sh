set -e
cd $EP; mkdir -p out
export PYTHONPATH=/tmp/st
for i in $(seq -f %02g 0 $(python3 -c "import ep,lib;print((lib.NF-1)//300)")); do { [ -f seg/$i.ok ] && [ -s seg/$i.mp4 ]; } || { echo THIEU $i >&2; exit 1; }; echo "file 'seg/$i.mp4'"; done > list.txt
A=mix.wav; [ -f list2.txt ] && { cp list2.txt list.txt; A=mix2.wav; }
O=out/$1.mp4
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i $A -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $O
ffprobe -v error -count_packets -show_entries stream=codec_name,width,height,r_frame_rate,nb_read_packets,duration,pix_fmt:format=duration,size -of compact $O
(ffmpeg -nostdin -v error -xerror -i $O -map 0:v -vf blackdetect=d=0.7:pix_th=0.05 -loglevel info -f null - 2>&1 | grep -iE 'black_start|error' > v.txt || true) &
(ffmpeg -nostdin -i $O -map 0:a -af silencedetect=n=-45dB:d=2.5,ebur128=peak=true -f null - 2>&1 | grep -E 'silence_|I:|Peak:|rror' | tail -20 > a.txt || true) &
wait; echo V; cat v.txt; echo A; cat a.txt

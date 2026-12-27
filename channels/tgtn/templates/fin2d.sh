# bash fin2.sh ep nhac vol ten : dựng theo khúc 8 giây, chạy lại thì nối tiếp
cd "${WORK:-$PWD}"; e=$1; D=$(python3 -c "import json;print(json.load(open('$e/tts/timing.json'))['duration']+.85)")
mkdir -p $e/k; cp gl2/e2.js $e/engine.used.js
python3 - $e $D > $e/k/list <<'P'
import sys
D=float(sys.argv[2]);t=0;i=0
while t<D-.05:
    n=t+8
    if D-n<4: n=None
    print(f"{i:02d} {t} {n if n else 'end'}")
    if not n: break
    t=n;i+=1
P
one(){ e=$1;i=$2;a=$3;b=$4; [ -s $e/k/$i.mp4 ] && exit 0; for r in 1 2; do node gl/run2.mjs $e video $a $b $e/k/t$i.mp4 30 > $e/k/$i.log 2>&1 && ffprobe -v error $e/k/t$i.mp4 && mv $e/k/t$i.mp4 $e/k/$i.mp4 && break; done; }
export -f one; xargs -P${PAR:-2} -L1 bash -c 'one '$e' $0 $1 $2' < $e/k/list
n=$(wc -l < $e/k/list); [ $(ls $e/k/[0-9]*.mp4 | wc -l) = $n ] || { echo LOI $4 >> done.log; exit 1; }
python3 mix.py $e $2 $3; ls $e/k/[0-9]*.mp4 | sed "s|$e/|file |" > $e/l.txt
ffmpeg -y -v error -f concat -safe 0 -i $e/l.txt -i $e/mix.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $4.mp4
rm -rf $e/ck; mkdir $e/ck; for i in $(seq 0 11); do t=$(python3 -c "print(.6+$i*($D-1.4)/11)"); ffmpeg -y -v error -ss $t -i $4.mp4 -frames:v 1 -vf scale=360:-1 $e/ck/$(printf %02d $i).jpg; done; ffmpeg -y -v error -framerate 1 -i $e/ck/%02d.jpg -vf tile=6x2 -frames:v 1 $e/check.jpg
ffmpeg -hide_banner -nostats -i $4.mp4 -af ebur128=peak=true:framelog=quiet -vn -f null - 2>&1 | grep -E "^ +(I|Peak):" > $e/am.log
nb=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 $4.mp4)
ffmpeg -y -v error -i $4.mp4 -frames:v 1 bia_$(echo $4|cut -d_ -f1).png
echo XONG $4 $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 $4.mp4) khung=$nb can=$(python3 -c "print(round($D*30))") >> done.log

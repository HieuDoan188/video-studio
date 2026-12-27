#!/bin/bash
# Tập dựng bằng bộ 3D của skill MechaCraft (templates/st: moderngl + EGL, 1920x1080, đổ bóng, SSAO, bloom).
# bash render.sh voice | draft | final
#   voice: VieNeu "Phạm Tuyên" thu 4 lượt mỗi câu (tts.py), faster-whisper nghe lại, chấm điểm (qa.py),
#          lib.py chọn lượt khớp chữ nhất và lấy mốc từng chữ từ đó. Báo cáo câu đọc sai bằng st.py.
#   draft: lưới 10 khung ở các mốc quan trọng -> $OUT/luoi.jpg
#   final: hiệu ứng âm + trộn giọng (audio.py), dựng từng khúc 300 khung song song (runseg.sh),
#          nối và soát đen, im lặng, độ to (finish.sh) -> $OUT/long.mp4, $OUT/phu-de.srt, $OUT/thumbnail.jpg
# Biến: OUT (thư mục ra), WORK (thư mục làm việc giữ take/ và seg/ giữa các lần), VN (python của venv VieNeu).
set -e
H=$(cd "$(dirname "$0")" && pwd); T=$H/../../templates
OUT=${OUT:-$H/out}; W=${WORK:-$H/.w}; mkdir -p "$OUT" "$W/take"
rm -rf /tmp/st; ln -s "$T/st" /tmp/st
cp "$H"/ma-dung/*.py "$W"/; cp "$T/robot-hinh-nguoi/robot.py" "$W"/
export EP=$W PYTHONPATH=/tmp/st:$W LP_NUM_THREADS=1
NAME=$(python3 -c "import yaml;print(yaml.safe_load(open('$H/episode.yaml')).get('name') or 'MechaCraft_tap')")
case "$1" in
  voice)
    VN=${VN:?thiếu VN: python của venv VieNeu}
    ( "$VN" /tmp/st/tts.py 0 0 4 & "$VN" /tmp/st/tts.py 1 0 4 & wait )
    "${VQ:-python3}" /tmp/st/qa.py
    python3 /tmp/st/st.py | tee "$OUT/soat-giong.txt"
    ;;
  draft)
    cd "$W" && python3 ep.py strip "$OUT/luoi.jpg" 5 33 60 100 140 175 210 250 285 315
    ;;
  final)
    cd "$W"
    python3 /tmp/st/audio.py
    bash /tmp/st/runseg.sh
    bash /tmp/st/finish.sh "$NAME"
    cp "out/$NAME.mp4" "$OUT/long.mp4"
    python3 /tmp/st/srt.py "$OUT/phu-de.srt" > /dev/null
    ffmpeg -y -loglevel error -ss 8 -i "$OUT/long.mp4" -frames:v 1 -vf scale=1280:720 "$OUT/thumbnail.jpg"
    ;;
  *) echo "dùng: bash render.sh voice|draft|final"; exit 1;;
esac

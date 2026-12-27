# Bộ dựng 3D của skill MechaCraft (chép từ project Mechanic, series robot hình người rb-01, 26/12/2026)

Tập dùng bộ này có thư mục `ma-dung/` (ep.py, lines.py, mdl.py) và `render.sh` (voice | draft | final).
`render.sh` gắn thư mục này vào `/tmp/st` (đường dẫn mà mã của skill dùng sẵn), chép mã của tập và
`templates/robot-hinh-nguoi/robot.py` vào thư mục làm việc, rồi chạy.

- `gl5.py`, `gl3base.py`: dựng hình moderngl qua EGL (không cần màn hình): đổ bóng 2048, MSAA 4, SSAO, bloom, ACES.
- `lib.py`: lời đọc -> mốc thời gian (lượt thu khớp chữ nhất), cue máy quay lò xo, nhãn, khung cuối. `core.py` chia phụ đề.
- `g2.py` chữ và hình 2D cairo, `geo.py` khối hình (lược phần hộp số, tua bin, xe đạp của series cũ).
- `tts.py` VieNeu "Phạm Tuyên", `qa.py` faster-whisper chấm lượt thu, `st.py` báo câu đọc sai.
- `audio.py` hiệu ứng âm tự tổng hợp + trộn giọng -16 LUFS, `runseg.sh` dựng khúc 300 khung song song, `finish.sh` nối và soát.

Chưa chép: bộ Short dọc (`ma-dung-short/`), bộ thumbnail series, khung cuối có ảnh. Thumbnail tạm lấy một khung của video.
Cần: libegl1, libegl-mesa0, libgl1-mesa-dri, phông Inter; pip moderngl mapbox-earcut pycairo pillow.

# Bộ dựng mới nhất (tập 2 Trí khôn của ta đây, 26/12/2026)

Chép nguyên từ nguồn dựng tập 2 của skill bản 2 (kênh kể-chuyện-sân-đình-optimize). Đây là bộ cho ra bản đẹp nhất hiện có,
khác bộ cũ trong `../kit` và `episodes/01`:

- `thu.py`: mỗi câu thu tới 5 lượt bằng VieNeu, máy nghe lại (sherpa-onnx tiếng Việt) và chấm ngữ điệu, giữ lượt tốt nhất.
- `ghep.py`: mốc từng chữ lấy từ máy nghe (phụ đề chạy khớp miệng), chỉnh tốc độ trần theo từng vai, nén tiếng.
- `canh.py` + `film.py`: cảnh 1920x1080, giấy dó, khán giả sân đình, phụ đề tô chữ đang đọc.
- `music.py`: nhạc ngũ cung theo `kich-ban.yaml`, hạ nhạc khi có lời, chuẩn âm lượng.
- `xuat.sh`, `thumb.py`, `srt.py`, `ngan.sh`: bản đầy đủ, ảnh bìa, phụ đề .srt, video ngắn dọc.
- `giong.py`: tạo giọng riêng còn thiếu (em bé E, lợn con C, bà cụ B, lợn mẹ L).
- `kit.py` dùng phông tĩnh `Bitter800.ttf`; `acts.py`, `teu.py` giống `../kit`.

Không để trong repo: `ref/*.wav` (giọng riêng như em bé, `giong.py` tạo lại bằng đúng công thức của skill), mô hình sherpa-onnx (tải lúc chạy).
Chạy: xem `GHI-CHU.md`.

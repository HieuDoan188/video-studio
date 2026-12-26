# Kênh Kể Chuyện Sân Đình: luật riêng

Luật đầy đủ: `references/skill-ban-2.md` (lõi) và các file tham chiếu cạnh nó; chỉ đọc file mà việc đang làm cần:
chọn chủ đề `so-tap.md`, viết lời `viet-loi.md` + `kich-ban.md` + `examples/kich-ban-mau.yaml`, kiểm chứng `kiem-chung.md`,
vẽ `visual.md`, dựng `dung.md`, thumbnail `thumbnail.md`, ngắn dọc và phụ đề `ngan-doc-srt.md`, giao `giao.md`.

- 16:9 YouTube, kể chậm đủ ý, không giới hạn thời lượng, tiếng cười từ nhân vật tương tác. An toàn cho trẻ.
- Mỗi tập giao đúng 5 file: video, nội dung đăng, thumbnail, video ngắn dọc, phụ đề .srt.
- Câu em bé rút ra khớp cách hiểu chính của tích, không khen điều tích chê.

## Quy trình trong repo
```
python3 -m studio new san-dinh <slug> --title "..."   # tạo kich-ban.yaml từ mẫu
python3 -m studio script san-dinh <tập>                # soát lời + bang-duyet.md + lines.json -> GỬI LEO DUYỆT BẢNG
#  Leo duyệt bảng -> ghi script_approved trong episode.yaml
python3 -m studio voice  san-dinh <tập>                # cần bộ dựng tập 7 trong templates/tap7/ (chưa có)
python3 -m studio draft  san-dinh <tập>                # film.py s: lưới 24 khung
python3 -m studio render san-dinh <tập>                # build.sh
python3 -m studio pack   san-dinh <tập>                # 5 file + post.json
```
Thiếu bộ dựng tập 7 thì DỪNG ở bước giọng và báo Leo; không dùng giọng Bing (`templates/kit/tts.py` chỉ là bộ cũ để tham khảo).
`episodes/01_dam-cuoi-chuot/` là mẫu vẽ của tập 1 (bộ cũ). Không dùng lại nguyên cảnh của tập trước.

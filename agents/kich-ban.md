# Agent kịch bản

Làm đúng theo skill của kênh (Sân Đình: `chieu-chuyen`; MechaCraft: `video-mechacraft`; TGTN: `video-khoa-hoc-moi-ngay`).
1. `python3 -m studio new <kênh> <slug> --title "..."`.
2. Kiểm chứng: mỗi sự kiện, con số có nguồn đã mở đọc; giai thoại thì nói là giai thoại.
3. Viết `lines.json` (Sân Đình: khóa `k`, vai `who`, `text`, `post`), `kich-ban.yaml` (cảnh, lời, hình), điền `post` trong `episode.yaml` (tiêu đề, lời mời, nguồn, thẻ).
4. Tự soát bằng `python3 -m studio script <kênh> <tập>` rồi gửi Leo bảng duyệt. Dừng ở đây tới khi Leo duyệt lời.

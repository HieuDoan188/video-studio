# video-studio

Khung dựng và app quy trình video cho 3 kênh của Leo, làm việc cùng Claude.

| Kênh | Thư mục | Trạng thái |
|---|---|---|
| Thế giới tự nhiên (TGTN), 9:16, 3D Three.js, VieNeu-TTS | `channels/tgtn/` | đang dựng (bản nhỏ đầu tiên) |
| Kể Chuyện Sân Đình, 16:9 | `channels/san-dinh/` | chờ bộ dựng tập 7 |
| MechaCraft, 16:9 + Short | `channels/mechacraft/` | chờ mã mẫu |

Cách chạy: xem `CLAUDE.md`. Cài môi trường một lần mỗi máy: `pip install -r requirements.txt && python3 -m studio setup tgtn`.
Dựng trên GitHub Actions: tab Actions, chạy workflow "TGTN: dựng một tập" (xem `channels/tgtn/publish/README.md`).

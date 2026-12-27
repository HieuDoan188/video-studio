# Đội agent của Video Studio

Mỗi tập đi qua 8 trạm. Agent làm, máy tự soát, Leo duyệt. Không trạm nào tự đăng.

| Trạm | Agent | Chạy ở đâu | Đầu vào | Đầu ra | Tự soát |
|---|---|---|---|---|---|
| 1 | Săn trend (`trend.md`) | GitHub Actions lấy số liệu (`trend.yml`), Claude chấm | `agents/trend/<ngày>.json`, kế hoạch chủ đề của kênh | `agents/de-xuat/<kênh>.md`: 3–5 đề xuất có điểm | trùng tập đã làm, nguồn kiểm chứng |
| 2 | Kịch bản (`kich-ban.md`) | Claude (phiên tác vụ) theo skill của kênh | đề xuất đã chọn | `lines.json`, `kich-ban.yaml`, `post` trong `episode.yaml` | `python3 -m studio script`: số chữ, thời lượng, mục bắt buộc |
| 3 | **Leo duyệt lời** | người | bảng duyệt | `script_approved` | |
| 4 | Giọng | GitHub Actions | `lines.json` | `tts/timing.json`, giọng đã chấm | máy nghe lại từng câu, báo câu lệch |
| 5 | Hình và dựng (`hinh.md`) | Claude viết cảnh, Actions dựng | `timing.json` | video 1080p, lưới khung | lưới 24 khung, đen, im lặng, độ to |
| 6 | Thumbnail (`thumbnail.md`) | Claude + máy | khung đẹp nhất | `thumbnail.jpg` | `studio check`: cỡ, dung lượng, đọc được ở 168×94 |
| 7 | SEO (`seo.md`) | Claude + máy | lời, nguồn | tiêu đề, mô tả, chương, thẻ | `studio check`: giới hạn từng nền tảng |
| 8 | **Leo duyệt đăng** | người | gói đăng | `studio approve` | |

Điều phối (`dieu-phoi.md`) là một lịch chạy trong Claude Duet: mỗi sáng đọc `python3 -m studio status`,
đẩy mỗi tập lên một trạm, dừng ở hai cổng duyệt, báo Leo những gì đang chờ.

Khóa: chỉ `YOUTUBE_API_KEY` (secret của repo, chỉ đọc số liệu công khai). Không có khóa nào trong mã hay trong trang web.

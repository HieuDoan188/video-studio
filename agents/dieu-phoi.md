# Agent điều phối (lịch chạy trong Claude Duet)

Lịch: 6:00 sáng giờ Việt Nam mỗi ngày.
1. `git pull`; `python3 -m studio status`.
2. Tập ở `idea` có đề xuất đã được Leo chọn: chạy agent kịch bản, rồi dừng chờ Leo duyệt lời.
3. Tập đã duyệt lời mà chưa có giọng hoặc hình: gọi GitHub Actions (`studio-run.yml`) tới bước kế; tập thiếu cảnh: chạy agent hình.
4. Tập `rendered`: chạy agent thumbnail và SEO, đóng gói, `studio check`.
5. Báo Leo một tin: tập nào đang ở trạm nào, việc gì chờ Leo (duyệt lời, duyệt đăng, chọn mục trẻ em), lỗi nào cần người.
Không bao giờ chạy `studio approve`, không đăng, không đổi lịch của kênh.

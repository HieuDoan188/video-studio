# video-studio

Khung dựng và app quy trình video cho 3 kênh của Leo, làm việc cùng Claude. Mỗi kênh tách bạch hoàn toàn
(template, giọng, nhạc, khổ xuất, nội dung đăng) trong `channels/<kênh>/`; `studio/` chỉ là app điều phối và tiện ích kỹ thuật.

| Kênh | Thư mục | Đã chạy được | Còn thiếu |
|---|---|---|---|
| Thế giới tự nhiên (TGTN), 9:16, 3D Three.js, VieNeu | `channels/tgtn/` | đủ 10 bước, tập mẫu quả ổi | luồng Zap đăng bài |
| Kể Chuyện Sân Đình, 16:9 | `channels/san-dinh/` | kịch bản, bảng duyệt, dựng mẫu tập 1 bằng giọng tạm | bộ dựng tập 7, bộ thumbnail, bộ ngắn dọc |
| MechaCraft, 16:9 + Short | `channels/mechacraft/` | đủ bước với tập mẫu bánh răng | mã mẫu thumbnail, Short, cảnh Blender/Manim |

## App
- **Dòng lệnh:** `python3 -m studio --help` (xem `CLAUDE.md`).
- **GitHub Actions** (tab Actions, không cần gõ lệnh): "Dựng một tập", "Duyệt một tập", "Đăng một tập (qua Zapier)", "Bảng điều khiển".
- **App web** (`studio/webapp.py`): xem trạng thái từng tập, video xem trước, và các nút Chạy, Duyệt, Đăng, Tạo tập.
  Mỗi nút mở trang "New issue" của GitHub đã điền sẵn lệnh; chủ repo bấm Submit là workflow "Lệnh từ app" chạy
  (người khác mở issue thì bị bỏ qua). Trang không chứa khoá hay webhook. Chạy trên GitHub Pages khi Leo bật Pages.

## Đăng bài
Xem `PUBLISH.md`. Không bài nào được đăng khi chưa có duyệt của Leo; tải lên YouTube mặc định riêng tư.

## Repo công khai
Leo chọn để công khai (26/12/2026). Ai cũng đọc được mã, lời tập, gói đăng và số liệu kênh trong file tham khảo.
Không đưa vào repo: mật khẩu, khoá, link webhook (để ở Secrets), giọng nhân bản Voice Lu -01.

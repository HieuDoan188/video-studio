# Đăng bài TGTN

Chỉ chạy khi `episode.yaml` có `approved` (Leo viết "duyệt" cho đúng tập đó). Mỗi nền tảng một lần gọi, theo `studio payload`.

| Nền tảng | Cách đăng | Ghi chú |
|---|---|---|
| YouTube Shorts | Zapier: YouTube, Upload Video | `privacy_status: private`; Leo tự chuyển công khai hoặc hẹn giờ |
| Facebook | Zapier: Facebook Pages, Create Page Video | Thao tác này đăng công khai ngay lên Fanpage |
| TikTok | Zapier: Buffer, Add to Queue (kênh TikTok trong Buffer) | Vào hàng đợi Buffer, Buffer đăng theo lịch |

Tài khoản đích (chờ Leo xác nhận kênh nào thuộc TGTN):
- YouTube: kênh đã nối trong Zapier.
- Facebook Page có trong Zapier: "Hiên Bookstore", "Trà Hoa An Thần - Mành tea".
- Buffer: "hien.book.store TikTok Account".

File video: Zapier cần một đường dẫn tải được. Hướng chọn: tải gói `out/pack/` lên một thư mục Google Drive riêng của TGTN,
ghi link vào `episode.yaml` mục `files`, rồi dùng link đó khi gọi Zapier.

## Dựng trên GitHub Actions
Máy chủ của Claude có thể không có Chromium hoặc không ra được huggingface.co. Khi đó dùng workflow
`.github/workflows/tgtn-render.yml` (tab Actions, "Run workflow", nhập mã tập). Workflow cài môi trường, chạy giọng,
nháp, dựng, đóng gói, đẩy `episode.yaml` và `tts/timing.json` về repo, và để gói `out/` ở mục Artifacts của lần chạy.
Mỗi lần chạy tốn phút Actions của tài khoản (repo riêng tư gói Free có 2.000 phút mỗi tháng; một tập 75 giây ở GS=1
khoảng 60–70 phút cả cài đặt trên máy 2 CPU).

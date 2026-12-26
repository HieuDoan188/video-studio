# Đăng bài: từ gói đăng tới YouTube, Facebook, TikTok

1. `pack` tạo `out/pack/` (video, thumbnail/ảnh bìa, .srt, `post.json`, bản đọc duyệt `.md`). Lỗi gói thì chưa duyệt được.
2. Leo xem rồi viết "duyệt" cho đúng tập (Claude chạy `studio approve`), hoặc tự bấm workflow "Duyệt một tập".
3. Workflow "Đăng một tập (qua Zapier)": lấy gói từ lần dựng gần nhất, chạy `studio payload` (từ chối tập chưa duyệt),
   đưa file lên một Release để có đường dẫn tải, rồi gửi JSON sang Zap của kênh qua secret `ZAPIER_HOOK_<KÊNH>`.

## Zap cần dựng cho mỗi kênh (chưa dựng, chờ Leo chọn tài khoản đích)
Kích hoạt: Webhooks by Zapier, Catch Hook. Rẽ nhánh theo trường `platform`:
- `youtube` / `youtube_short`: YouTube, Upload Video. video = `file_url`, title, description, tags, `privacy_status: private`,
  made_for_kids theo payload; thumbnail = `thumbnail_url` nếu có.
- `facebook`: Facebook Pages, Create Page Video. source = `file_url` (thao tác này đăng công khai ngay).
- `tiktok`: Buffer, Add to Queue, kênh TikTok, nội dung = `caption`, video = `file_url`.

Tài khoản đang thấy trong Zapier (26/12/2026): Facebook Page "Hiên Bookstore", "Trà Hoa An Thần - Mành tea";
Buffer "hien.book.store TikTok Account". Leo cần chỉ kênh nào của TGTN, Sân Đình, MechaCraft.
Sau khi có Zap: dán link Catch Hook vào Settings > Secrets and variables > Actions của repo, tên `ZAPIER_HOOK_TGTN`,
`ZAPIER_HOOK_SANDINH`, `ZAPIER_HOOK_MECHACRAFT`. Link webhook không được ghi vào repo vì repo công khai.

## Lưu ý
- Release của repo công khai: ai có link đều tải được file. Workflow chỉ đưa file lên sau khi tập đã duyệt.
- YouTube tải lên riêng tư; Leo tự chuyển công khai hoặc hẹn giờ trong YouTube Studio.

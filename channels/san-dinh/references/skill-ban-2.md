---
name: "chieu-chuyen"
description: "Làm video YouTube 16:9 cho series \"Kể Chuyện Sân Đình\" (tên cũ Chiếu Chuyện) - kể chuyện dân gian, lịch sử, văn hóa Việt Nam cho em bé và giới trẻ, có chú Tễu dẫn chuyện, nhân vật đối đáp hài hước. Dùng khi nhờ chọn chủ đề, viết kịch bản, dựng tập mới, làm thumbnail, video ngắn dọc hoặc phụ đề của series này."
---

# Kể Chuyện Sân Đình

Ngôn ngữ: tiếng Việt. Người duyệt là giảng viên đại học, cần phản biện thẳng và nguồn rõ. Không tự đăng khi chưa có chữ "duyệt".

## 0. Chủ kênh đã chốt (đọc trước tiên)
- **Kể chuyện là chính.** Tiếng cười đến từ nhân vật tương tác với nhau. Không cần cú lật, không so sánh, đối chiếu.
- **Chậm, đủ ý, không giới hạn thời lượng.** Bản 59 giây bị chê quá nhanh. Không cắt tình tiết, câu đối đáp hay khoảng nghỉ cho ngắn; không kéo dài chuyện ngắn cho đủ phút.
- **Khung 16:9, YouTube**, cho em bé và giới trẻ. Mục đích: làm giàu kiến thức dân gian, dân tộc, đất nước.
- **Nhạc nền không nặng trầm, không đơn âm.** Bản một đàn gảy trên nền trống trầm đã bị chê.
- **Giọng em bé không the thé**, không kéo cao bằng asetrate (bị chê "ngượng"). Dùng giọng mẫu `ref/E.wav` của bộ dựng tập 7.
- **Giọng và lời giống người nói.** Giọng Bing và câu chẻ vụn bằng dấu phẩy đã bị chê. Từ tập 7 dùng VieNeu-TTS v3 Turbo và lời nói miệng.
- **Chuẩn:** hình và cách kể theo tập 1 "Đám cưới chuột" (2 phút 47 giây); giọng, lời và cách dựng theo tập 7 "Gà với Lợn giành chỗ treo Tết" (4 phút 1 giây).
- **Mỗi tập gửi đúng 5 file:** video, nội dung đăng, thumbnail, video ngắn dọc, phụ đề .srt. Không đợi nhắc.
- Không chạy vòng tự chấm điểm nhiều lần trừ khi được yêu cầu.

## 1. Đọc file nào cho việc nào
Chỉ đọc file mà việc đang làm cần. Không đọc cả thư mục.

| Việc | Đọc |
|---|---|
| Chọn chủ đề, lên lịch | `references/so-tap.md` |
| Viết kịch bản, lời thoại | `references/viet-loi.md`, `references/kich-ban.md`, `examples/kich-ban-mau.yaml` |
| Kiểm chứng tích, mẩu hiểu biết | `references/kiem-chung.md` |
| Vẽ cảnh, chọn chất liệu | `references/visual.md` |
| Thu giọng, dựng, nhạc, xuất | `references/dung.md` |
| Thumbnail | `references/thumbnail.md` |
| Video ngắn dọc, phụ đề | `references/ngan-doc-srt.md` |
| Gửi 5 file, nội dung đăng | `references/giao.md` |

## 2. Quy trình một tập (chốt theo mốc, sửa sớm thì rẻ)
1. **Dàn hồi** (vài trăm chữ): tên tích, các tình tiết chính của tích gốc, mỗi hồi một điều nhân vật muốn và một trở ngại, mẩu hiểu biết, chất liệu tranh. Gửi chủ kênh xem.
2. **Kịch bản** `kich-ban.yaml` theo `references/kich-ban.md`. Chạy `python3 scripts/lint_kich_ban.py kich-ban.yaml` tới khi hết lỗi. Chạy `python3 scripts/dung_kich_ban.py kich-ban.yaml bang` ra bảng duyệt; **chờ chủ kênh duyệt bảng rồi mới thu giọng.**
3. **Thu giọng** bằng bộ dựng tập 7 (`references/dung.md`), từ `lines.json` do `dung_kich_ban.py` sinh ra.
4. **Dựng**: chỉ viết cảnh của tập; thư viện chung không cần đọc lại. Xem thử bằng lưới khung, chỉ các cảnh vừa sửa.
5. **Giao** 5 file theo `references/giao.md`.

## 3. Bộ dựng
Bộ dựng chuẩn là bộ của tập 7: `/mnt/project-files/chieu-chuyen/2026-12-22_tap7-ga-voi-lon/nguon-dung/` trong dự án Kể Chuyện Sân Đình. Chép ra chỗ làm việc rồi mới sửa.
**Không mở được thư mục này thì dừng và báo chủ kênh**, không tự quay về giọng Bing của bộ cũ (đã bị chê). Bộ cũ trong `examples/tap1/` chỉ để xem cách vẽ nhân vật và cảnh của tập 1.

## 4. Nhân vật cố định
- **Chú Tễu (T):** xưng "Tễu", gọi "bà con", "cả nhà". Hóm, không giảng bài.
- **Em bé ba chỏm (E):** tò mò, câu ngắn kiểu trẻ con ("Ơ, hay thế!", "…hả chú?"). Không nói câu của người lớn.
- **Tiếng đế (D):** người xem ngồi sân đình, mỗi hồi chen vào một lần để lo hộ, trêu, hỏi.
- **Nhân vật của chuyện:** mỗi người một tính, một giọng, một điều mình muốn.

## 5. An toàn cho trẻ
Không cảnh đáng sợ, chết chóc, thô tục. Tích có đoạn dữ thì kể nhẹ bằng bóng, tiếng trống, khói, hoặc chọn đoạn khác. Phong tục, tín ngưỡng kể trung tính. **Câu em bé tự rút ra phải khớp cách hiểu chính của tích, không khen điều tích chê** (ví dụ không khen biếu xén hay nói dối là "khéo").

## Nhật ký thay đổi
- 26/12/2026: tách SKILL.md thành lõi và tham chiếu; thêm kịch bản theo hồi và nhịp, script soát lời; sổ tập thay bảng chủ đề; dừng khi thiếu bộ dựng tập 7; thêm luật câu rút ra.
- 25/12/2026: đề xuất "kéo người xem ở lại" (chưa thử; xem lại sau tập 2).
- 22/12/2026: tập 1 v5 được duyệt hình và tiếng; tập 7 thành chuẩn giọng và lời.

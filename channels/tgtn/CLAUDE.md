# Kênh TGTN (Thế giới tự nhiên): luật riêng

Luật nội dung đầy đủ nằm trong skill video-khoa-hoc-moi-ngay (bản 10, 27/12/2026; không chép vào repo công khai). Bản 9 cũ ở `references/skill-ban-9-goc.md`.
**Bản 10:** dựng 2D bằng canvas (`templates/gl2/e2.js`, `gl/run2.mjs`, `fin2d.sh`). Chọn phong cách theo chủ đề: cắt giấy nhiều lớp là chính (`episodes/mau_cat_giay`), Đông Hồ cho cổ tích và Tết (`episodes/mau_dong_ho`), bản vẽ kỹ thuật cho công trình (`episodes/mau_ban_ve`). Pipeline tự chọn bộ dựng 2D khi `scene.js` import `/e2.js`.
Chỉ đọc mục cần cho bước đang làm. Tóm tắt phải nhớ:

- 9:16, 1080x1920, 30 hình/giây, phong cách theo bản 10 (2D; 3D bản 9 chỉ khi chủ kênh yêu cầu). Máy quay: toàn cảnh có hành động ngay khung đầu,
  tiến sát chi tiết quan trọng, vòng ra góc khác. Có nhân vật đang làm một việc. Mỗi tập một bối cảnh, bảng màu riêng.
- Giây 5–20 không nhắc lại câu hỏi: có bằng chứng nhìn thấy và một phần câu trả lời trước giây 12.
  Câu hỏi bình luận và câu Follow gộp không quá 8 giây.
- Giọng: VieNeu-TTS, người dẫn Phạm Tuyên, 1–2 nhân vật chen lời 3–9 chữ (`voices/voices.yaml`). Lời nói miệng, 4 chữ/giây.
- Mọi con số có 2 nguồn đã mở đọc; phép tính tự làm ghi "phép tính" trên hình và trong gói đăng.
- Bốn nhóm VN, KL, CT, TS; hai tập liền nhau khác nhóm. Hàng đợi chủ đề: nhật ký trong bộ nhớ Project.

## Viết một tập
- `lines.json`: quy ước ở đầu `scripts/vieneu_common.py` (`//G` đổi người nói, `[cười]`, `say` cho cách đọc).
- `scene.js`: xuất `setup()`, `frame(t)`, `over(t)`. Neo chuyển động vào lời bằng `T.L(i)`, `T.E(i)`, `T.W(i,'chữ')`
  (xem `episodes/00_qua-oi/scene.js`). Đồ dùng chung phong cách bản 9 ở `templates/gl/lib3.js`
  (mẫu: `episodes/mau_my_chau/`, `episodes/mau_trai_cay/`).
- `episode.yaml` mục `post`: tiêu đề, mô tả, nguồn, đã kiểm chứng, ước tính, kiểu kêu gọi bình luận. Thiếu thì `pack` báo lỗi
  và `approve` từ chối.

## Chạy
- Thời gian dựng đo 26/12/2026: khoảng 1,4 giây mỗi khung ở GS=1 trên 2 CPU (khoảng 50 phút cho tập 75 giây).
  Sát giờ thì `--gs 0.7`, cả tập dùng cùng một GS. Không chạy giọng cùng lúc với dựng (hết bộ nhớ).
- `fin2.sh` dựng từng khúc 8 giây nên chạy lại thì nối tiếp. Lỗi đã gặp: tiêu đề tràn mép (bề rộng ≤ 4,1),
  chữ đỏ chìm vào cây, vật rơi ra sau máy quay, đồi giấy lộ đầu cắt.
- Máy cần: Chromium (biến `CHROME`), mạng tới huggingface.co và us.aws.cdn.hf.co. Thiếu thì chạy trên GitHub Actions.

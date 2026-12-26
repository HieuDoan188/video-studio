# Thumbnail (làm cho mỗi tập, sau khi hình của phim đã ổn)
Bộ dựng: `/mnt/project-files/chieu-chuyen/thumbnail/nguon-dung/`, đọc `GHI-CHU.md` trước. Chép ra chỗ làm việc rồi mới sửa. Ảnh 20 tập đầu nằm ở thư mục `thumbnail/`, xem `xem-nhanh-20-tap.jpg` để giữ cùng một kiểu. Không mở được bộ dựng thì vẽ theo mô tả dưới đây.

1. **Vẽ cảnh riêng**, không chụp khung phim: viết `sc/s<số>.py` dùng nhân vật và chất liệu của chính tập đó, chép bộ dựng của tập vào `t<số>`, chạy `bash run.sh <số>`. Một hoặc hai nhân vật mặt to, cảm xúc rõ, kèm một đồ vật chính, đứng ở nửa phải; nửa trái để trống cho chữ.
2. **Thêm chữ:** khai báo tập mới trong `TEN` (tên ngắn, 2–3 dòng, dấu `|` để xuống dòng), `CL` (chất liệu) và nếu cần thì `RONG` (bề rộng chữ) của `nhan.py`, rồi chạy `python3 nhan.py <số>`.
   - Góc trên trái: ô đỏ "TẬP <số>" và tên series. Giữa bên trái: tên tập chữ to, dòng cuối màu vàng.
   - **Góc dưới trái: dải vàng "VẼ THEO PHONG CÁCH" và tên chất liệu của tập** (ví dụ TRANH ĐÔNG HỒ, RỐI NƯỚC, GỐM HOA LAM). Ghi "phong cách" vì hình vẽ bằng máy. Góc dưới phải để trống cho nhãn thời lượng của YouTube.
3. **Khổ 1280×720, JPG dưới 2 MB.** Xem cả cỡ thật lẫn cỡ 168×94: đọc được tên tập, chữ không đè mặt nhân vật, dấu tiếng Việt đủ, đầu và đạo cụ không bị cắt.
4. Mượn hình của tập khác thì soát chi tiết riêng của truyện đó. Ví dụ con voi tập 20 có chín ngà, dùng cho chuyện khác phải vẽ lại hai ngà.
5. Chép ảnh vào thư mục `thumbnail/`; chép `sc/s<số>.py`, `nhan.py` vào `thumbnail/nguon-dung/` và thêm dòng chép bộ dựng của tập mới vào `GHI-CHU.md`.

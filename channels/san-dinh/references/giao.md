# Giao file
Mặc định mỗi tập gửi **2 file: video và nội dung đăng YouTube** (Leo chốt). Thumbnail vẫn làm và để trong gói. Video ngắn dọc và .srt chỉ làm khi Leo gọi (Leo, 25/12/2026). Khi gọi đủ bộ thì gửi 5 file dưới đây. Khi sửa video thì gửi lại cả 5: phụ đề luôn tạo lại theo mốc mới, video ngắn làm lại nếu đoạn trích đổi hình hoặc tiếng, thumbnail chỉ vẽ lại nếu tên tập, nhân vật hoặc chất liệu đổi:

1. **Video** `KeChuyenSanDinh_Tap<số>_<tên>.mp4`: bản `_gui` từ `build.sh`, đổi tên trước khi gửi. Bản sửa thì thêm `_v2`, `_v3` và nói rõ bản nào là mới nhất. Phim dài thì file nặng hơn là bình thường, không cắt chuyện để giảm dung lượng; nếu gửi không được thì hạ `-b:v`.
2. **Nội dung đăng** `KeChuyenSanDinh_Tap<số>_noi-dung-dang.md`: chép dán được ngay, theo thứ tự:
   - **Tiêu đề:** 3 câu, dưới 100 ký tự, câu nên dùng đứng đầu. Đặt tên tích mà người ta hay gõ tìm lên đầu, rồi tới điều vui của tập. Ví dụ: "Đám cưới chuột: rước dâu mà phải biếu mèo".
   - **Mô tả** để nguyên khối: 2–3 câu mời xem; mốc thời gian (bắt đầu 0:00, ít nhất 3 mốc, mỗi mốc từ 10 giây, lấy từ `timing.json` của đúng bản gửi); nguồn tham khảo (ý, tên bài, tác giả nếu có, nơi đăng, ngày, đường dẫn); ghi chú truyện vui phỏng theo tích hoặc tranh, lời thoại hư cấu, hình vẽ lại, giọng tổng hợp, nhạc tự soạn; câu giới thiệu series; 3 hashtag.
   - **Thẻ:** cách nhau bằng dấu phẩy, tổng dưới 500 ký tự.
   - **Cài đặt tải lên:** danh mục Giáo dục, tiếng Việt, tên file thumbnail để tải lên làm hình thu nhỏ, tên file .srt để tải lên mục Phụ đề, nhắc khai mục "dành cho trẻ em" (chọn có thì mất bình luận, màn hình kết thúc và quảng cáo cá nhân hóa; vì vậy không soạn bình luận ghim).
   - **Video ngắn:** một tiêu đề dưới 100 ký tự và một câu mô tả mời xem cả tập, chép dán được.
   - **Kiểm chứng:** bảng ý, mức chắc, nguồn. Phần này để chủ kênh đọc, không dán lên YouTube.

3. **Thumbnail** `KeChuyenSanDinh_Tap<số>_thumbnail.jpg`, số tập viết hai chữ số: làm theo phần Thumbnail ở mục 3. Bản sửa thì thêm `_v2`, `_v3`.
4. **Video ngắn dọc** `KeChuyenSanDinh_Tap<số>_ngan-doc.mp4`: làm theo phần Video ngắn dọc và phụ đề ở mục 3.
5. **Phụ đề** `KeChuyenSanDinh_Tap<số>_phu-de.srt`: tiếng Việt, khớp đúng bản video gửi.

Chỉ ghi nguồn đã mở đọc và đúng là có nói ý đó. Video đổi độ dài thì tính lại mốc thời gian trong nội dung đăng.

Phụ đề tiếng nước ngoài, âm thanh mẫu chỉ gửi khi được yêu cầu. Không tự đặt thumbnail lên YouTube. Trong tin nhắn, dán luôn tiêu đề và mô tả vào khối mã để chép trên điện thoại. Chờ chữ "duyệt" rồi mới đăng.

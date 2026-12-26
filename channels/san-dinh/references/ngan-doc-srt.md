# Video ngắn dọc và phụ đề (làm cho mỗi tập, sau khi video chính đã xuất xong)
Công cụ: `/mnt/project-files/chieu-chuyen/cong-cu/`, đọc `GHI-CHU.md` trước, chép ra chỗ làm việc rồi mới chạy. Bản mẫu của tập 7 ở `/mnt/project-files/chieu-chuyen/kenh/`.

**Video ngắn dọc** 1080×1920, 30–45 giây, để người lạ biết tới series:
1. Chọn đoạn đối đáp vui nhất, thường ở hồi một. Vào thẳng câu nói đầu tiên, **dừng ngay trước câu đáp**, rồi 2–3 giây mời lên kênh nghe tiếp kèm thumbnail của tập. Không lộ kết chuyện. Ví dụ tập 7: Gà với Lợn cãi nhau, dừng sau câu "Hay là ngủ dậy chưa chải đầu?".
2. Viết file cấu hình theo `vi-du-doc-tap7.json` (giây bắt đầu, giây kết thúc, tên 2 dòng, tâm khung cắt, tên nhân vật), xem thử vài mốc bằng `doc.py`, rồi xuất. Hình lấy lại từ bộ dựng nên không dính phụ đề của bản ngang; tiếng lấy từ video chính.
3. Soát: người đang nói phải nằm trong khung (nhân vật đứng lệch thì chỉnh `cx`), phụ đề không quá 2 dòng, câu cuối không bị cắt tiếng.

**Phụ đề .srt** tiếng Việt: `python3 srt.py <timing.json> <ra>.srt`, dùng `timing.json` của đúng bản video gửi. Mỗi mục tối đa 2 dòng, 42 chữ cái một dòng, các mục không chồng nhau. Mở file đọc lướt: chữ khớp lời kể, mục cuối không vượt quá độ dài phim.

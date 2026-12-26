# Thu giọng, dựng, nhạc, xuất
**Bộ dựng chuẩn (từ tập 7):** `/mnt/project-files/chieu-chuyen/2026-12-22_tap7-ga-voi-lon/nguon-dung/` trong dự án Kể Chuyện Sân Đình. Đọc `HUONG-DAN-GIONG.md` ở đó trước. Chép cả thư mục ra chỗ làm việc rồi mới sửa, không sửa bản gốc. Nếu không mở được thư mục này thì dừng và báo chủ kênh; không dùng giọng Bing của bộ cũ.

Cần: `pip install --break-system-packages cairocffi opencv-python-headless scipy pyworld soundfile sherpa-onnx vieneu==3.9.0 'tokenizers==0.22.2'` (tokenizers 1.0 làm hỏng vieneu; bộ cũ thì thêm `edge-tts`), ffmpeg, phông Bitter và Noto Serif TC trong `~/w/fonts`. Mạng cần huggingface.co và us.aws.cdn.hf.co.

0. Viết `kich-ban.yaml` trước (`references/kich-ban.md`); `dung_kich_ban.py` sinh `lines.json`, khung `TL`/`SUB`/`LAUGH` và lệnh nhạc.
1. Chép bộ dựng chuẩn vào thư mục làm việc, rồi viết lại các file của tập: `viet.py` (lời), `canh.py` (các cảnh, `TL`, `SUB`, `TAG`, `LAUGH`), `music.py`, và file nhân vật mới (như `acts7.py`). `film.py` là khung chung, tự nạp `canh.py`.
2. **`lines.json`**: `[{"k":"mo","who":"T","text":"…","post":0.6}]`. `k` là tên câu, `post` là giây nghỉ sau câu.
3. **Thu giọng:** `python3 viet.py && python3 thu.py && python3 ghep.py` ra `lines.json`, `take/`, `timing.json`, `nar.raw`.
   - Vai cố định: T Hải Đăng, D Ngọc Huyền, E giọng mẫu `ref/E.wav`. Nhân vật khác chọn giọng miền Bắc có sẵn (tập 7: gà mẹ Trúc Ly) hoặc giọng mẫu `ref/` (C lợn con, B bà cụ, L lợn mẹ); khai báo vai trong `V` của `thu.py` và tốc độ trần trong `TOC` của `ghep.py`.
   - Cần giọng mới thì thêm vào `G` của `giong.py`: đổi cao độ và âm sắc một giọng có sẵn thành giọng mẫu rồi cho máy học lại. Không nhái giọng người thật.
   - `thu.py` thu mỗi câu 2–5 lượt, máy chép lại lời và giữ lượt đúng chữ nhất. Câu nào vẫn sai thì đổi chữ khó đọc trong lời rồi thu lại câu đó.
   - Thu khoảng 5–8 phút cho 54 câu, chạy ở nền; câu đã thu không thu lại.
4. **`film.py`**: thế giới vẽ có mặt đất y = `G` (1340), thấy được x từ −690 đến 1770, y từ 237. 
   - Giữ: `caps`, `khan_gia`, `frame`, `dinh`, `lang`, `cong`, `bg`, `teuF`, `em`, `c_de`, `bdia`, `goi`, `pill`, phần dòng lệnh.
   - Viết mới cho từng tập: các hàm `c_…`, bảng `TL`, `SUB`, `TAG` (nhãn người nói), `LAUGH` (lúc khán giả cười). Không dùng lại nguyên cảnh của tập trước.
   - Mọi chuyển động neo vào lời: `S('k')` đầu câu, `E_('k')` cuối câu, `Wd('k','chữ')` lúc đọc tới chữ đó.
   - Có sẵn trong `acts.py`: `mouse` (đổi áo, mũ, đạo cụ, nét mặt), `cat2`, `bride`, `horse2`, `dove`, `carp`. Con vật mới vẽ bằng `sh`, `ell`, `ln`, `limb` trong `kit.py`.
   - Bố cục ngang: thấy cả nhóm, người nghe phải có phản ứng khi người khác nói. Chuyển cảnh mờ 0,4 giây, không rung, không giật.
5. **Xem thử**: `python3 film.py s luoi.jpg 1.5 8 13.5 …` khoảng 25 mốc; `python3 film.py f anh.png 27.4` xem một khung cỡ thật. Sửa xong mới xuất.
6. **`music.py`**: gọi `doan(t0, t1, nhịp, giai_điệu, nhạc_cụ, …)` cho từng cảnh.
   - Nhạc cụ: `sao`, `tranh`, `bau`, `ca` (sáo và tranh). Giai điệu `R` vui, `N` nhẹ, `T` tò mò, `L` lo lắng. Mỗi tập viết lại ít nhất hai giai điệu và đổi theo cảnh.
   - Giữ: cắt trầm dưới 95 Hz, giảm dải dưới 210 Hz, stereo, vang nhẹ, tự hạ khi có lời. Script in ra lời hơn nhạc khoảng 20 dB; tổng −15 LUFS.
7. **`bash build.sh <tên>`** xuất cả video, khoảng 6–8 phút cho gần 3 phút phim, phim dài hơn thì lâu hơn theo tỉ lệ. Với bộ dựng chuẩn thì dùng `bash xuat.sh` (sửa tên file trong đó): chia 4 phần chạy song song ở nền, khoảng 7 phút cho 4 phút phim. Một lệnh chạy trước mặt chỉ được tối đa 10 phút. Chỉ đổi âm thanh thì ghép lại với `-c:v copy`; chỉ đổi một đoạn thì `python3 film.py r doan.mp4 <khung đầu> <khung cuối>`.
8. Trích khoảng 15–20 khung từ file mp4 thật để soát lần cuối. Cho máy chép lại lời từ `mix.wav` (hàm `nghe` trong `asr.py`, `canh` trong `thu.py`) để biết lời có bị nhạc che không. Không nghe được âm thanh thì nói rõ là mới đo, nhờ chủ kênh nghe.

## Lỗi đã gặp, soát trước khi xuất
- Phụ đề tràn khung hoặc cắt giữa từ ghép ("hiền | lành").
- Chữ tiêu đề đè biển đình, che mặt Tễu; nhãn đè mắt nhân vật.
- Nhân vật cận cảnh bị sân che mất tay, đạo cụ che mõm.
- Tiếng đế và em bé quá nhỏ, để trống nửa khung trên.
- Câu của em bé dài thêm sau khi sửa: tính lại toàn bộ mốc, đừng ép giọng cho vừa.
- Ý chỉ có 1 nguồn mà lời kể không nêu tên nguồn: thêm tên nguồn vào lời hoặc lên hình, hoặc đổi ý khác.

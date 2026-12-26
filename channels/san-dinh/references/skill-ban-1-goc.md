---
name: "chieu-chuyen"
description: "Làm video YouTube 16:9 cho series \"Kể Chuyện Sân Đình\" (tên cũ Chiếu Chuyện) - kể chuyện dân gian, lịch sử, văn hóa Việt Nam cho em bé và giới trẻ, có chú Tễu dẫn chuyện, nhân vật đối đáp hài hước. Dùng khi nhờ chọn chủ đề, viết kịch bản, dựng tập mới, làm thumbnail, video ngắn dọc hoặc phụ đề của series này."
---

# Kể Chuyện Sân Đình

Ngôn ngữ: tiếng Việt. Người duyệt là giảng viên đại học, cần phản biện thẳng và nguồn rõ. Không tự đăng khi chưa có chữ "duyệt".

## 0. Chủ kênh đã chốt (đọc trước tiên)
- **Kể chuyện là chính.** Điểm nhấn là tiếng cười từ nhân vật tương tác với nhau. Không cần cú lật, không so sánh, đối chiếu.
- **Chậm, đủ ý.** Bản 59 giây bị chê quá nhanh.
- **Không giới hạn thời lượng.** Ưu tiên kể đầy đủ và hấp dẫn; độ dài không phải thứ để tối ưu. Chuyện dài thì làm video dài. Không cắt tình tiết, câu đối đáp hay khoảng nghỉ để cho ngắn, cũng không kéo dài chuyện ngắn cho đủ phút.
- **Khung 16:9, YouTube**, cho em bé và giới trẻ. Mục đích: làm giàu kiến thức dân gian, dân tộc, đất nước.
- **Nhạc nền không được nặng trầm, không đơn âm.** Bản một đàn gảy trên nền trống trầm đã bị chê.
- **Giọng em bé không được the thé.** Kéo cao bằng asetrate đã bị chê "ngượng". Dùng giọng mẫu `ref/E.wav` của bộ dựng tập 7 (mục 3).
- **Giọng và lời phải giống người nói.** Giọng Bing và câu chẻ vụn bằng dấu phẩy đã bị chê "chưa mượt mà kể cả câu từ, từ nối và âm". Từ tập 7 dùng giọng VieNeu-TTS v3 Turbo và lời nói miệng.
- Bản được duyệt để làm chuẩn: tập 1 "Đám cưới chuột", 2 phút 47 giây (`examples/tap1/`). Chuẩn về giọng, lời và cách dựng mới: tập 7 "Gà với Lợn giành chỗ treo Tết", 4 phút 1 giây.
- Không chạy vòng tự chấm điểm nhiều lần trừ khi được yêu cầu.
- **Mỗi tập gửi đúng 5 file: video, nội dung đăng, ảnh thumbnail, video ngắn dọc và phụ đề .srt** (mục 5), không đợi nhắc.

## 1. Cấu trúc một tập
Độ dài do câu chuyện quyết định. Trước khi viết lời, liệt kê đủ các tình tiết chính của tích gốc; tình tiết nào bỏ thì phải có lý do (không hợp trẻ, trùng ý), không phải vì sợ dài.

| Phần | Việc |
|---|---|
| Mở sân đình | 8–15 giây cảnh vui đang dở của chính câu chuyện, rồi chú Tễu gọi bà con, tên tập to giữa khung |
| Chuyện (phần chính, dài nhất) | Mở, diễn biến, kết trọn vẹn. Bao nhiêu tình huống đối đáp là tùy tích, mỗi tình huống diễn hết rồi mới sang ý khác |
| Ý nghĩa | Tễu nói ngắn, ấm. Cách hiểu chưa thống nhất thì nói "nhiều người hiểu rằng" |
| Mẩu hiểu biết | Một chủ đề, em bé hỏi, Tễu trả lời đủ để hiểu, có vật thật để nhìn và gọi tên |
| Kết | Em bé tự rút ra một câu, Tễu chào cả nhà, tên series |

**Giữ hấp dẫn khi chuyện dài:** chia thành các hồi, mỗi hồi có một điều nhân vật muốn và một trở ngại mới. Đầu mỗi hồi đổi bối cảnh, màu nền hoặc giai điệu. Tiếng đế, em bé chen vào giữa các hồi để nhắc lại chuyện đang tới đâu. Đoạn nào chỉ lặp lại ý cũ mà không thêm tiếng cười hay diễn biến thì viết lại cho hay.

**Kéo người xem ở lại (đề xuất 25/12/2026, chưa thử trên series này; vẫn kể chậm, không thêm cú lật):**
- **Vào chuyện trước, chào sau.** Mở bằng đoạn đối đáp vui nhất của hồi một, dừng ngay trước câu đáp, rồi Tễu mới gọi bà con. Tới đúng chỗ đó trong chuyện thì diễn trọn, không cắt.
- **Câu cửa miệng.** Nhân vật chính có một câu riêng, nói khoảng 3 lần trong tập, lần cuối rơi vào tình huống khác nên thành buồn cười. Ví dụ: chú chuột nhát lúc nào cũng "Tôi có sợ đâu!", lần cuối nói khi đang nấp sau lưng vợ.
- **Để em bé ngoài màn hình đáp theo.** Tục ngữ, câu vè, câu đối thì Tễu đọc nửa đầu, nghỉ khoảng 1,5 giây, rồi cả sân đình đáp nửa sau.
- **Hỏi trước khi sang hồi.** Cuối mỗi hồi, em bé hoặc tiếng đế hỏi một câu đoán ("Liệu mèo có cho qua không hả chú?"), nghỉ 1 giây rồi mới kể tiếp.
- **Mỗi hồi một màn diễn không lời** 3–5 giây: rình, trượt chân, bưng mâm nghiêng. Chỉ có nhạc và tiếng động.
- **Kết gọn.** Từ câu rút ra của em bé tới hết phim khoảng 15–20 giây. Đã biết tập sau thì Tễu hé một câu về nhân vật tập sau. Lý do: ở hai video Shorts đọc số liệu của kênh Thế giới tự nhiên, người xem rời nhiều ở 5–20 giây đầu và ở đoạn kêu gọi cuối. Đó là Shorts của kênh khác, nên khi series này có số liệu riêng thì theo số liệu đó.

**Tiếng cười đến từ:** hỏi vặn, chống chế, lỡ lời, dỗi rồi dỗ, sợ mà giả vờ không sợ. Sau câu đùa để nghỉ 0,6–1 giây; hành động (ăn, nhai, rón rén) để 2–5 giây không lời.

**Nhân vật cố định**
- Chú Tễu (T): xưng "Tễu", gọi "bà con", "cả nhà". Hóm, không giảng bài.
- Em bé ba chỏm (E): tò mò, câu ngắn kiểu trẻ con: "Ơ, hay thế!", "…hả chú?". Không cho em bé nói câu của người lớn.
- Tiếng đế (D): người xem ngồi sân đình, chen vào 2–3 lần (chuyện dài thì mỗi hồi một lần) để lo hộ, trêu, hỏi.
- Nhân vật của chuyện: mỗi người một tính, một giọng, một điều mình muốn.

**Lời:** từ dễ hiểu; từ cổ thì cho em bé hỏi. Trên hình chỉ có phụ đề và rất ít chữ.
- Viết như nói miệng, mỗi hơi khoảng 15 chữ trở lại. Nối câu bằng "thế là", "nhưng mà", "còn", "thì", "mà", "cơ mà", "đấy", "nhé", "chứ".
- Dấu phẩy chỉ đặt ở chỗ người thật lấy hơi. Không viết "Phải có chút quà, mới được yên thân"; viết "Phải có chút quà thì mới được yên thân".
- Nhân vật nói theo tính của mình. Ví dụ: "Dạ, tại đỗ xanh nó tự bay vào mồm cháu đấy ạ!"
- Viết xong đọc thầm cả đoạn: chỗ nào hụt hơi hoặc nghe như văn viết thì sửa trước khi thu.

**An toàn cho trẻ:** không cảnh đáng sợ, chết chóc, thô tục. Tích gốc có đoạn dữ thì kể nhẹ bằng bóng, tiếng trống, khói, hoặc chọn đoạn khác. Phong tục, tín ngưỡng kể trung tính.

## 2. Kiểm chứng
- Tích truyện, xuất xứ, mẩu hiểu biết: ít nhất 2 nguồn độc lập, mở trang đọc chứ không dựa đoạn trích tìm kiếm. Chỉ có 1 nguồn thì đổi mẩu khác hoặc nói rõ.
- Phân biệt chính sử, truyền thuyết, giai thoại, cách hiểu phổ biến; nói đúng mức đó trong lời kể.
- Truyện vui tự viết: ghi trong mô tả là phỏng theo tích hoặc tranh, lời thoại hư cấu.
- Trang phục, kiến trúc đúng thời. Chữ Hán, Nôm phải đối chiếu nguồn. Không chép tranh hay lời bài hát còn bản quyền.
- Chọn chủ đề: `references/chu-de.md` (kế hoạch tập 2–11, dự phòng, điểm còn phải kiểm).

## 3. Dựng
**Bộ dựng chuẩn (từ tập 7):** `/mnt/project-files/chieu-chuyen/2026-12-22_tap7-ga-voi-lon/nguon-dung/` trong dự án Kể Chuyện Sân Đình. Đọc `HUONG-DAN-GIONG.md` ở đó trước. Chép cả thư mục ra chỗ làm việc rồi mới sửa, không sửa bản gốc. Nếu không mở được thư mục này thì dùng bộ cũ kèm skill (`scripts/`, `examples/tap1/`, giọng Bing qua `tts.py`) và nói rõ với chủ kênh là giọng cũ.

Cần: `pip install --break-system-packages cairocffi opencv-python-headless scipy pyworld soundfile sherpa-onnx vieneu==3.9.0 'tokenizers==0.22.2'` (tokenizers 1.0 làm hỏng vieneu; bộ cũ thì thêm `edge-tts`), ffmpeg, phông Bitter và Noto Serif TC trong `~/w/fonts`. Mạng cần huggingface.co và us.aws.cdn.hf.co.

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

### Thumbnail (làm cho mỗi tập, sau khi hình của phim đã ổn)
Bộ dựng: `/mnt/project-files/chieu-chuyen/thumbnail/nguon-dung/`, đọc `GHI-CHU.md` trước. Chép ra chỗ làm việc rồi mới sửa. Ảnh 20 tập đầu nằm ở thư mục `thumbnail/`, xem `xem-nhanh-20-tap.jpg` để giữ cùng một kiểu. Không mở được bộ dựng thì vẽ theo mô tả dưới đây.

1. **Vẽ cảnh riêng**, không chụp khung phim: viết `sc/s<số>.py` dùng nhân vật và chất liệu của chính tập đó, chép bộ dựng của tập vào `t<số>`, chạy `bash run.sh <số>`. Một hoặc hai nhân vật mặt to, cảm xúc rõ, kèm một đồ vật chính, đứng ở nửa phải; nửa trái để trống cho chữ.
2. **Thêm chữ:** khai báo tập mới trong `TEN` (tên ngắn, 2–3 dòng, dấu `|` để xuống dòng), `CL` (chất liệu) và nếu cần thì `RONG` (bề rộng chữ) của `nhan.py`, rồi chạy `python3 nhan.py <số>`.
   - Góc trên trái: ô đỏ "TẬP <số>" và tên series. Giữa bên trái: tên tập chữ to, dòng cuối màu vàng.
   - **Góc dưới trái: dải vàng "VẼ THEO PHONG CÁCH" và tên chất liệu của tập** (ví dụ TRANH ĐÔNG HỒ, RỐI NƯỚC, GỐM HOA LAM). Ghi "phong cách" vì hình vẽ bằng máy. Góc dưới phải để trống cho nhãn thời lượng của YouTube.
3. **Khổ 1280×720, JPG dưới 2 MB.** Xem cả cỡ thật lẫn cỡ 168×94: đọc được tên tập, chữ không đè mặt nhân vật, dấu tiếng Việt đủ, đầu và đạo cụ không bị cắt.
4. Mượn hình của tập khác thì soát chi tiết riêng của truyện đó. Ví dụ con voi tập 20 có chín ngà, dùng cho chuyện khác phải vẽ lại hai ngà.
5. Chép ảnh vào thư mục `thumbnail/`; chép `sc/s<số>.py`, `nhan.py` vào `thumbnail/nguon-dung/` và thêm dòng chép bộ dựng của tập mới vào `GHI-CHU.md`.

### Video ngắn dọc và phụ đề (làm cho mỗi tập, sau khi video chính đã xuất xong)
Công cụ: `/mnt/project-files/chieu-chuyen/cong-cu/`, đọc `GHI-CHU.md` trước, chép ra chỗ làm việc rồi mới chạy. Bản mẫu của tập 7 ở `/mnt/project-files/chieu-chuyen/kenh/`.

**Video ngắn dọc** 1080×1920, 30–45 giây, để người lạ biết tới series:
1. Chọn đoạn đối đáp vui nhất, thường ở hồi một. Vào thẳng câu nói đầu tiên, **dừng ngay trước câu đáp**, rồi 2–3 giây mời lên kênh nghe tiếp kèm thumbnail của tập. Không lộ kết chuyện. Ví dụ tập 7: Gà với Lợn cãi nhau, dừng sau câu "Hay là ngủ dậy chưa chải đầu?".
2. Viết file cấu hình theo `vi-du-doc-tap7.json` (giây bắt đầu, giây kết thúc, tên 2 dòng, tâm khung cắt, tên nhân vật), xem thử vài mốc bằng `doc.py`, rồi xuất. Hình lấy lại từ bộ dựng nên không dính phụ đề của bản ngang; tiếng lấy từ video chính.
3. Soát: người đang nói phải nằm trong khung (nhân vật đứng lệch thì chỉnh `cx`), phụ đề không quá 2 dòng, câu cuối không bị cắt tiếng.

**Phụ đề .srt** tiếng Việt: `python3 srt.py <timing.json> <ra>.srt`, dùng `timing.json` của đúng bản video gửi. Mỗi mục tối đa 2 dòng, 42 chữ cái một dòng, các mục không chồng nhau. Mở file đọc lướt: chữ khớp lời kể, mục cuối không vượt quá độ dài phim.

## 4. Lỗi đã gặp, soát trước khi xuất
- Phụ đề tràn khung hoặc cắt giữa từ ghép ("hiền | lành").
- Chữ tiêu đề đè biển đình, che mặt Tễu; nhãn đè mắt nhân vật.
- Nhân vật cận cảnh bị sân che mất tay, đạo cụ che mõm.
- Tiếng đế và em bé quá nhỏ, để trống nửa khung trên.
- Câu của em bé dài thêm sau khi sửa: tính lại toàn bộ mốc, đừng ép giọng cho vừa.
- Ý chỉ có 1 nguồn mà lời kể không nêu tên nguồn: thêm tên nguồn vào lời hoặc lên hình, hoặc đổi ý khác.

## 5. Giao
Mỗi tập mới, gửi cùng lúc **đúng 5 file**. Khi sửa video thì gửi lại cả 5: phụ đề luôn tạo lại theo mốc mới, video ngắn làm lại nếu đoạn trích đổi hình hoặc tiếng, thumbnail chỉ vẽ lại nếu tên tập, nhân vật hoặc chất liệu đổi:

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
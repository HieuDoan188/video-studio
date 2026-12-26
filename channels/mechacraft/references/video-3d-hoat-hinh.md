---
name: "video-3d-hoat-hinh"
description: "Làm video 3D/hoạt hình chất lượng cao bằng code, tận dụng repo GitHub: Blender bpy, Remotion + React Three Fiber, Manim/ManimGX; lồng tiếng Việt bằng VieNeu-TTS. Dùng khi nhờ làm video 3D, hoạt hình, explainer."
---

# Skill: Video 3D / hoạt hình chất lượng cao từ code + repo GitHub

Ngôn ngữ trả lời: tiếng Việt.

## 0. Nguyên tắc trung thực (đọc trước)
- Claude viết code dựng cảnh, KHÔNG phải hoạ sĩ hoạt hình. Làm tốt: motion graphics 3D, video giải thích, quảng cáo sản phẩm, cảnh low-poly/stylized, camera fly-through, biểu đồ/khái niệm khoa học 3D. Làm kém: nhân vật diễn xuất tinh tế kiểu Pixar, mặt nói chuyện, đám đông phức tạp. Nói rõ giới hạn này với người dùng ngay từ đầu nếu yêu cầu vượt khả năng.
- Môi trường sandbox thường chỉ cho mạng tới npm, pip, GitHub. Không giả định tải được asset từ site khác. Nếu cần asset ngoài, nhờ người dùng đính kèm.
- Không dùng nhân vật/IP có bản quyền (Disney, Pixar, anime có thật...). Tạo nhân vật gốc.

## 1. Chọn engine theo loại video
| Nhu cầu | Engine | Repo/gói GitHub |
|---|---|---|
| Cảnh 3D điện ảnh, vật liệu/ánh sáng đẹp, hoạt hình nhân vật/rig, mô phỏng | **Blender headless** (Cycles/EEVEE) | pip `bpy` (Blender as Python module; mỗi bản bpy chỉ hợp một phiên bản Python, kiểm tra trước khi cài); `blenderless` (render headless đơn giản) |
| Motion graphics 3D, quảng cáo sản phẩm, chữ 3D, mockup điện thoại/màn hình, video có chữ + UI | **Remotion + React Three Fiber** | `remotion-dev/remotion`, `remotion-dev/template-three` (khởi đầu: `npx create-video@latest --three`), `remotion-dev/glb-example` (nạp model .glb) |
| Video giải thích toán/khoa học, đồ thị, công thức, có cảnh 3D | **Manim** | `ManimCommunity/manim` (ổn định, nhiều tài liệu), `3b1b/manim` (ManimGL, GPU), `3b1b/videos` (kho ví dụ thực chiến), `adithya-s-k/manim_skill` (mẫu và best practice), `manimgx` trên PyPI (engine Rust/wgpu nhanh, API giống Manim CE, cần Python 3.13+, còn mới nên kiểm tra) |

Quy tắc chọn nhanh: có chữ/UI/sản phẩm → Remotion; có công thức/đồ thị/khái niệm → Manim; cần nhìn "như phim" hoặc nhân vật → Blender.
Mặc định nếu người dùng không nói rõ: hỏi 1 câu về mục đích + thời lượng + tỉ lệ khung hình, rồi tự chọn.

## 2. Quy trình chung (làm theo thứ tự)
1. **Brief ngắn**: mục tiêu, đối tượng xem, thời lượng (15–60 giây cho bản đầu), tỉ lệ (16:9 hoặc 9:16), phong cách (low-poly, clay, flat-3D, kỹ thuật, khoa học).
2. **Storyboard dạng bảng**: mỗi cảnh = ý chính + camera + chuyển động chính + chữ trên màn hình + thời lượng. Gửi cho người dùng xem nếu việc lớn.
3. **Thiết lập engine** (mục 3), chạy thử cảnh mẫu của repo trước khi viết cảnh riêng.
4. **Dựng khung (block-out)**: hình khối + camera + timing, render 480p để duyệt chuyển động trước khi làm đẹp.
5. **Làm đẹp**: vật liệu, ánh sáng, bóng, màu, easing, chữ.
6. **Render cuối** 1080p (30 hoặc 60 fps), thêm âm thanh nếu có (ffmpeg).
7. **Kiểm tra**: xem lại các frame đại diện (ffmpeg trích frame ở đầu/giữa/cuối mỗi cảnh) và đọc lại bằng mắt: chữ có bị cắt, vật thể có xuyên nhau, camera có giật, màu có bệt không.
8. Gửi file bằng SendUserFile kèm 1–2 câu. Gửi bản nháp 480p sớm để người dùng chỉnh hướng.

## 3. Thiết lập và quy tắc từng engine
### 3a. Blender (bpy)
- Cài: `pip install bpy --break-system-packages` (nếu lỗi phiên bản Python, dùng bản bpy khớp hoặc tải bản cũ từ download.blender.org/pypi/). Nếu không cài được, báo người dùng và chuyển sang Remotion/Manim.
- Máy chủ không có GPU: dùng EEVEE hoặc Cycles CPU với samples thấp (32–64) + denoise; render ảnh PNG từng frame rồi ghép bằng ffmpeg.
- Chất lượng: ánh sáng 3 điểm hoặc HDRI, dùng Principled BSDF, bật Filmic/AgX, Depth of Field nhẹ, bevel cạnh vật thể, camera có chuyển động chậm (không đứng im).
- Hoạt hình: dùng keyframe + F-curve easing (không dùng linear); nhân vật thì dùng model .glb/.fbx sẵn có + action có sẵn, không tự rig từ đầu.
- Nên viết 1 file `scene.py` tham số hoá được (màu, văn bản, thời lượng).

### 3b. Remotion + React Three Fiber
- Khởi tạo từ template: `npx create-video@latest --three` hoặc clone `remotion-dev/template-three`.
- BẮT BUỘC bọc 3D trong `<ThreeCanvas width height>` (từ `@remotion/three`) và có đèn.
- MỌI chuyển động phải lái bằng `useCurrentFrame()` (+ `interpolate`, `spring`). CẤM `useFrame()` của R3F vì gây nhấp nháy khi render.
- Nạp model: tham khảo `remotion-dev/glb-example`. Dùng `staticFile()` cho asset.
- Render: `npx remotion render <CompId> out.mp4`; thử `--frames=0-60` trước. Dùng renderer OpenGL `angle` nếu cấu hình mặc định lỗi WebGL.
- Có thể dùng `Sequence`, `TransitionSeries` để nối cảnh.
- Giấy phép: Remotion có điều khoản riêng cho công ty; nhắc người dùng kiểm tra nếu dùng thương mại.

### 3c. Manim
- Chọn Manim Community (`pip install manim`) làm mặc định; cần ffmpeg và LaTeX nếu dùng công thức (cài thiếu thì dùng `Text` thay `MathTex`).
- 3D: kế thừa `ThreeDScene`, đặt `set_camera_orientation(phi, theta)`, `begin_ambient_camera_rotation`; vật 3D: Sphere, Surface, Cube, Arrow3D.
- Render nháp `manim -ql`, cuối `manim -qh` hoặc `-qk`.
- Muốn nhanh/đẹp hơn thử `manimgx` nhưng phải kiểm tra cài được, nếu không quay về Manim CE.
- Tham khảo cách dựng của `3b1b/videos` và mẫu trong `adithya-s-k/manim_skill` thay vì tự bịa API.
- Nếu `pip install manim` lỗi (thiếu pangocairo, không có apt, Python 3.13 chưa có wheel manimpango) thì KHÔNG mất thời gian sửa. Dùng bộ dựng dự phòng: `pip install cairocffi opencv-python-headless numpy`, vẽ từng frame bằng cairo (font DejaVu Sans có đủ dấu tiếng Việt, chữ phải chuẩn hoá NFC), đẩy bgra qua pipe vào ffmpeg, chia 8 đoạn cho Pool(2) rồi nối bằng concat. 99 giây 1080p chỉ mất khoảng 1,5 phút. Lưu ý: `ctx.scale(0,0)` gây lỗi cairo INVALID_MATRIX và làm Pool treo, nên luôn kẹp scale tối thiểu 0.001 và quét thử mọi frame (bước 3 frame) ở độ phân giải thấp trước khi render thật.

## 4. Checklist chất lượng "hoạt hình tốt"
- Easing mượt (ease-in-out, spring nhẹ), tránh chuyển động tuyến tính.
- Có anticipation và overshoot nhỏ cho chuyển động chính.
- Bố cục: 1 điểm nhìn chính mỗi cảnh; chữ tối đa 2 dòng, đủ lớn để đọc trên điện thoại.
- Bảng màu 3–5 màu nhất quán; tương phản chữ/nền đạt chuẩn đọc.
- Camera luôn có chuyển động chậm có chủ đích; cắt cảnh theo nhịp.
- Nhịp độ: không cảnh nào dài quá 6–8 giây nếu không có thay đổi mới.
- Thêm nhạc nền/âm thanh hiệu ứng nhẹ qua ffmpeg nếu người dùng muốn.

## 4b. Giọng đọc và nhạc nền (làm sau khi hình đã duyệt)
### Giọng đọc mặc định: VieNeu-TTS v3 Turbo (miễn phí, chạy trên CPU)
Giọng Bing chỉ có 1 nam, 1 nữ nên các nhân vật nghe gượng. Từ 23/12/2026 dùng VieNeu-TTS (github.com/pnnbao97/VieNeu-TTS, mã nguồn Apache-2.0).
- Cài (đã chạy thử trong sandbox): `pip install --break-system-packages "vieneu==3.9.0" "tokenizers==0.22.2" "onnxruntime==1.22.1"`.
  - tokenizers 1.0 làm hỏng vieneu.
  - onnxruntime 1.29 báo lỗi "External data path escapes model directory" khi nạp mô hình từ bộ nhớ đệm Hugging Face, nên phải ghim 1.22.1.
  - Mạng cần huggingface.co và us.aws.cdn.hf.co để tải mô hình lần đầu.
- Tốc độ đo được: nạp mô hình khoảng 7 giây, tạo giọng gần bằng thời lượng câu trên 2 nhân CPU, âm thanh 48 kHz.
- Mã mẫu:
```python
from vieneu import Vieneu
tts = Vieneu()                      # mặc định v3 Turbo
print(tts.list_preset_voices())    # (nhãn, tên) của 25 giọng
v = tts.get_preset_voice('Thiện Minh')
audio = tts.infer(text='Ngày xửa ngày xưa, ở một làng nhỏ ven sông…', voice=v)
tts.save(audio, 'take/c01_a.wav')
```
- 25 giọng có sẵn (tên · giới · vùng · phong cách):
  - Bắc, kể chuyện / đọc truyện: Thiện Minh (nam), Thiền Tâm Đức (nam), Thanh Bình (nam), Ngọc Linh (nữ), Quỳnh Anh (nữ, đọc truyện).
  - Bắc, tự nhiên: Hải Đăng (nam), Adam bựa (nam, hợp vai hài), Phạm Tuyên (nam), Xuân Vĩnh (nam), Quốc Tuấn (nam), Trúc Ly (nữ), Đoan Trang (nữ), Ngọc Huyền (nữ).
  - Bắc, tin tức: Mai Anh (nữ), Minh Đức (nam).
  - Trung: Quang Sơn (nam), Ngọc Trân (nữ).
  - Nam: Thái Sơn (nam, kể chuyện), Thục Đoan (nữ, kể chuyện), Mỹ Duyên, Kim Thanh (nữ, đọc truyện), Đức Trí (nam, đọc truyện), Adam (nam), Minh Triết (nam, tin tức), Thùy Dung (nữ, tin tức).
- Phân vai:
  - Người dẫn chuyện dùng giọng "kể chuyện" (mặc định Thiện Minh, giọng nữ thì Ngọc Linh).
  - Mỗi nhân vật một giọng khác hẳn nhau về giới, vùng hoặc phong cách. Hai nhân vật cùng cảnh không dùng chung giọng.
  - Lập bảng vai (nhân vật, giọng, lý do) ở đầu dự án và giữ cố định qua các tập. Series đã có bảng vai thì theo bảng đó (ví dụ HẾT CỨU!: Minh, Lan, Sếp Tuấn).
  - Mặc định dùng giọng miền Bắc, trừ khi người dùng muốn khác.
- Tiếng cười và âm không lời: chèn thẻ `[cười]`, `[thở dài]`, `[hắng giọng]` ngay trong câu, ví dụ `"Anh nói thế ai mà tin [cười]. Thôi, để em kể tiếp nhé."`.
  - Đây là tính năng thử nghiệm. Đã thử `[cười]` ra tiếng cười khẽ kiểu "ha".
  - Dùng tiết chế: tối đa một thẻ mỗi câu, chỉ đặt ở chỗ người thật sẽ cười hoặc thở dài. Chuyện cười phải đến từ lời thoại, không trông vào thẻ.
- Kiểm tra chất lượng:
  - Mỗi câu thu 2–3 lượt.
  - Cho faster-whisper `large-v3-turbo` (`language='vi'`) chép lại từng lượt và giữ lượt khớp chữ nhất với kịch bản.
  - Chữ đầu câu đôi khi bị nuốt (thử nghiệm: "Ngày xửa" nghe thành "Hành xửa"). Gặp lỗi này thì thu lại, hoặc thêm từ đệm tự nhiên như "À," hoặc "Thế là" ở đầu câu.
  - Chữ hay đọc sai thì viết lại (đổi từ đồng nghĩa) hoặc dùng `text_overrides`.
- Phụ đề từng chữ: VieNeu không trả mốc từng chữ như Bing WordBoundary.
  - Lấy mốc bằng `word_timestamps=True` của faster-whisper trên từng câu (hạ mẫu về 16 kHz trước).
  - Chữ hiển thị lấy từ kịch bản, không lấy chữ máy nghe được.
- An toàn:
  - Không nhái giọng người thật. `add_voice`/`ref_audio` chỉ dùng với giọng của chính người dùng khi họ yêu cầu.
  - Giữ `apply_watermark=True` (dấu ẩn mặc định) và khai báo "giọng tổng hợp" khi đăng.
- Dự phòng: nếu VieNeu không cài hoặc không tải được mô hình thì mới dùng Bing (`edge-tts`, `vi-VN-NamMinhNeural`/`vi-VN-HoaiMyNeural`; đặt `certifi.where = lambda: '/root/.ccr/ca-bundle.crt'` trước khi import; tạo từng câu tuần tự, nghỉ 0,6 giây). Phải nói rõ với người dùng là đang dùng giọng cũ.

### Khi người dùng tự ghi âm
- Làm sạch: `highpass=f=80, afftdn, acompressor` nhẹ, rồi `loudnorm=I=-16`.
- Cắt câu theo mốc từ faster-whisper. Sửa chữ máy nghe nhầm trước khi làm phụ đề.
- Lời dài hơn khung thì kéo dài cảnh (dựng lại theo mốc mới), không tăng tốc giọng thật.

### Căn thời gian
- Giọng VieNeu khoảng 5 âm tiết mỗi giây (đo trên giọng Thiện Minh).
- Đo độ dài từng câu, đặt vào mốc bắt đầu của cảnh bằng `adelay`, cho phép tràn sang khoảng trống trước câu kế tiếp.
- Tăng tốc bằng `atempo` tối đa 1,1–1,15. Nhanh hơn nữa thì viết ngắn lại hoặc kéo dài cảnh. Trộn bằng `amix=normalize=0`.
- Nhạc nền: ưu tiên nhạc CC0 (OpenGameArt, ví dụ Cynic Project "Calm Ambient 1"), nhưng cần người dùng cho phép mạng tới opengameart.org; nếu bị chặn (403) thì đừng thử lòng vòng, báo người dùng hoặc nhờ họ đính kèm file. Phương án dự phòng: tự tổng hợp nhạc nền êm (pad sine theo hợp âm Cmaj7, Am7, Fmaj7, G) bằng numpy, không dính bản quyền.
- Ghép nhạc và giọng với `sidechaincompress` để nhạc tự nhỏ khi có người nói, nhạc khoảng 0,55 âm lượng, rồi `volume=0.8` cuối để đỉnh dưới -1,5 dB. Mux bằng `-c:v copy -c:a aac -b:a 192k`. Luôn báo nguồn và giấy phép nhạc.

## 4c. Viết lời kể theo lối nói miệng
Viết như đang kể cho một người ngồi trước mặt, không phải đọc văn bản.
- Câu trọn ý, có chủ ngữ và vị ngữ, nối với nhau bằng từ nối như "thế là", "rồi", "nhưng mà", "vì thế", "đến lúc". Không chẻ câu vụn bằng dấu phẩy. Câu vụn nghe cụt và máy đọc ngắt quãng.
- Có từ đệm và từ tình thái vừa phải: "đấy", "nhỉ", "cơ", "à", "nhé", "ơi". Không nhồi vào mọi câu.
- Câu ngắn và vừa xen nhau. Mỗi câu khoảng 10–25 âm tiết (VieNeu cắt câu dài quá 256 ký tự).
- Lời nhân vật:
  - Ngắn, đúng tính cách, xưng hô đúng quan hệ (bác–cháu, anh–em, sếp–nhân viên).
  - Người nghe phải có phản ứng: hỏi lại, ngạc nhiên, cười.
  - Chuyện cười đến từ tình huống và câu đáp, không từ giải thích.
- Viết cho tai nghe:
  - Số viết bằng chữ, ký hiệu đổi thành lời: "CO₂" thành "khí cacbonic", "5–10 ngày" thành "năm đến mười ngày".
  - Có từ thuần Việt dễ hiểu thì không dùng thuật ngữ khó. Thuật ngữ cần giữ thì giải thích ngay một vế.
- Ví dụ:
  - Cứng: "Sau thụ phấn, tế bào, phân chia, mạnh, trong tuần đầu."
  - Nói miệng: "Thụ phấn xong là tế bào trong quả bắt đầu chia ra liên tục, chừng năm đến mười ngày đầu đấy."
- Trước khi tạo giọng, đọc thầm cả kịch bản một lượt. Chỗ nào vấp, cụt hoặc nhảy ý thì sửa lời trước, không sửa bằng cách ép tốc độ.

## 5. Kết thúc
Báo: file đã gửi, engine đã dùng và vì sao, giọng đã dùng cho từng vai, giới hạn còn lại (nếu có), 1 gợi ý chỉnh tiếp. Ghi nguồn repo đã dùng (kể cả VieNeu-TTS).
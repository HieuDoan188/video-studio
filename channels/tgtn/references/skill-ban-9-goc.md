---
name: "video-khoa-hoc-moi-ngay"
description: "Làm video ngắn 9:16 \"sự thật ngược đời\" cho kênh \"Thế giới tự nhiên\": chọn chủ đề xen kẽ nhóm, kiểm chứng, kịch bản, dựng 3D Three.js, giọng VieNeu-TTS, gói đăng. Dùng khi làm tập mới và cho tác vụ định kỳ 2 lượt mỗi ngày, mỗi lượt 2 tập."
---

# Video khoa học mỗi ngày: "Thế giới tự nhiên" (bản 9, 26/12/2026)

Ngôn ngữ: tiếng Việt. Người duyệt là tiến sĩ nông nghiệp, giảng viên đại học: kiểm chứng nghiêm ngặt, thẳng thắn, không tâng bốc.

## 0a. Bản 7, 8 và 9: đọc trước, ưu tiên hơn các mục cũ nếu khác nhau

**Bản 9 (chủ kênh chốt tối 26/12/2026): giữ phong cách "mô hình giấy 3D" và chạy mỗi ngày 2 lượt, khung 4 giờ sáng và 7 giờ tối**
- Chủ kênh xem hai mẫu 5 giây (trái cây trên bàn gỗ; Mỵ Châu bứt lông ngỗng) và chốt giữ hình như vậy. Đây là phong cách mặc định cho mọi tập mới, thay kiểu hình của tập 46–61.
- **Đặc điểm phải giữ:** vật và nhân vật 3D tròn trịa như đồ chơi, chất giấy mờ; đồi, mây, mặt trời là lớp giấy cắt có độ dày; chữ tiêu đề là chữ nổi 3D (dòng 1 nâu đen, dòng 2 đỏ); nắng ấm từ trên trái, bóng đổ rõ; cảnh phủ kín khung.
- **Máy quay kể chuyện như mẫu Mỵ Châu:** toàn cảnh có hành động ngay khung đầu → tiến sát vào đúng chi tiết quan trọng, thời gian chậm lại → vòng ra góc khác để thấy kết quả. Không đứng yên quá 2 giây.
- **Có nhân vật đang làm một việc**, không chỉ bày vật ra. Chủ đề kỹ thuật, kỷ lục thì cho người hoặc nhân vật dẫn đứng cạnh để thấy tỉ lệ.
- **Nét mặt khớp tình huống.** Mẫu Mỵ Châu có lỗi cười suốt khi chạy giặc; tập thật dùng `'lo'`. Nhân vật có thoại thì nhép miệng bằng `face.talk(mouth(t,i))`, chỉ gần đúng theo từng chữ.
- **Mỗi tập một bối cảnh, bảng màu riêng.** Không lấy mặt bàn gỗ làm nền cho mọi tập: chỉ hợp tập so sánh đúng/sai. Cảnh hoành tráng (thủy điện, hang động, vũ trụ) vẫn dùng chất giấy này nhưng dựng thành sa bàn lớn.
- Nhân vật dẫn riêng của kênh: hạt mầm đội nón lá (`hatMam`). Dùng khi hợp, không bắt buộc. Không dùng nhân vật của kênh khác.
- Trang phục, công cụ xưa phải đối chiếu tư liệu; phần phỏng theo thì ghi trong gói đăng. Trang phục trong mẫu Mỵ Châu và câu chữ trong mẫu trái cây **chưa kiểm chứng**, đừng coi là nguồn.

**Thư viện `three_template/gl/lib3.js`** (gọi `await kit3()` đầu `setup()`, rồi `stage({...})`)
- Nhân vật: `horse` + `gallop(h, quãng_đường)`, `king`, `mychau(par,'lo')` (`.reach(V(x,y,z))` đưa tay, `.wind(pha)` tóc bay), `hatMam(par,'vui')`. Bộ phận cử động nằm trong `g.o`.
- Nét mặt: `face(b,{y,z,k,mood})`, mood là vui, lo, buon, ngac; `.set()`, `.blink(t)`, `.talk(0..1)`. Nhân vật mới: thân dùng `robe`, đầu dùng `sph`, tay dùng `limb` hoặc `setL`, mặt dùng `face`.
- Cảnh: `hills`, `cloud`, `paperSun`, `palm`, `roundTree`, `tuft`, `slab` (thẻ giấy), `stamp` (con dấu), `leaf`, `feather`, `strawberry`, `banana`.
- Chữ: `title3([[chữ,cỡ,màu],...],y,rộng,nhãn)` gắn trước máy quay, bật tắt bằng `show(g,t,a,b)`; `txt` để gắn chữ lên vật. Chữ tự co theo bề rộng. Phụ đề vẫn do `engine.js` vẽ.
- Mẫu chạy được ngay: `ep_mau_my_chau/` (hành động, máy quay, lông rơi) và `ep_mau_trai_cay/` (so sánh, con dấu). Xem thử: `node gl/run.mjs ep_mau_my_chau stills 0,2,4.8`. Hai mẫu này không có lời; cách neo vào lời xem `ep_mau/`.
- Lỗi đã gặp: tiêu đề tràn mép (giữ bề rộng ≤ 4,1); chữ đỏ chìm vào cây (nâng lên phần trời); vật rơi đi ra sau máy quay nên không thấy vệt; đồi giấy lộ đầu cắt.
- **Thời gian xuất (đo 26/12/2026, 2 CPU):** khoảng 1,4 giây mỗi khung ở độ nét đầy đủ, tức khoảng 50 phút cho tập 75 giây (30 hình/giây), hai tập gần 2 giờ. Mặc định giữ độ nét đầy đủ. Sát hạn thì `export GS=0.7` trước khi chạy `jobs.sh` (nhanh hơn khoảng một phần ba, hơi mềm nét), và dùng cùng một GS cho cả tập. Các số 8–15 phút ở dưới là của kiểu hình cũ.

**Bản 8 (chủ kênh chốt 26/12/2026): làm xen kẽ chủ đề, mỗi lượt 2 tập** (số lượt mỗi ngày theo bản 9)
- Bốn nhóm: **VN** (kỳ tích Việt Nam), **KL** (kỷ lục thế giới, trang P3), **CT** (nghịch lý cổ tích), **TS** (tưởng đúng mà sai).
- Hai tập trong một lượt luôn khác nhóm, và không để hai tập liền nhau cùng nhóm.
- Thứ tự làm nằm ở dòng "HÀNG ĐỢI" trong nhật ký chủ đề `the-gioi-tu-nhien-nhat-ky-2.md`. Lấy hai mục đầu chưa có dấu [ĐÃ LÀM].
- Hết hàng đợi: tự chọn tiếp từ bảng theo vòng VN → KL → CT → TS, mỗi nhóm lấy mục chưa làm có STT nhỏ nhất. Nhóm nào hết thì bỏ qua; P1 và P3 đều hết thì sang P2.
- Nhật ký quyết định tập nào đã làm; bảng có thể chưa kịp cập nhật.
- Chủ kênh đổi thứ tự hoặc chọn chủ đề khác thì theo chủ kênh.

**Chủ kênh chốt**
- Kế hoạch chủ đề nằm trong bảng https://claude.ai/artifact/CfhGfCLCTsNb5ih4hLu338 (đọc bằng công cụ Claude Docs): **P1** là nghịch lý cổ tích, điều hay nghe mà sai, kỳ tích Việt Nam; **P2** là chủ đề cũ chưa làm; **P3** là kỷ lục thế giới. Thứ tự làm theo quy tắc xen kẽ của bản 8 ở trên. Kỷ lục P3 có thể đổi, phải tra lại ngay trước khi làm.
- Dựng 3D cho mọi tập, theo phong cách bản 9.

**Số liệu thật của kênh YouTube (đọc 25/12/2026, mẫu nhỏ, coi là gợi ý)**
- Gần như toàn bộ lượt xem đến từ bảng tin Shorts, trung bình xem 52% video.
- Đường giữ chân tập đám mây (1 phút 26 giây): 106% ở giây 4, còn 55% ở giây 21. Tức là mất một nửa trước khi câu trả lời đầu tiên xuất hiện. **Việc phải làm:** giây 5–20 không được là đoạn nhắc lại câu hỏi; phải có một bằng chứng nhìn thấy được và một phần câu trả lời trước giây 12.
- Cùng tập đó, từ 86% tới 96% thời lượng (khoảng 9 giây, đoạn kêu gọi) người xem giảm từ 23% còn 9%. **Việc phải làm:** câu hỏi bình luận và câu Follow gộp lại không quá 8 giây, hình vẫn chuyển động và lộ thêm một chi tiết nhỏ.
- Giữ chân cao nhất: "Hà Nội cùng vĩ độ Sahara, sao không thành sa mạc?" (104%, 79 giây) và "Tại sao cây có thể bơm nước lên hàng trăm mét?" (98%, 99 giây). Chủ đề Noel, tuần lộc và bông tuyết chỉ được 30–60%. Chủ đề có tên một nơi hay vật Việt Nam nên được ưu tiên.
- Đọc lại số liệu mỗi tuần nếu Zapier có YouTube: `youtubeanalytics.googleapis.com/v2/reports`, chiều `video`, chỉ số `views,averageViewPercentage`; và chiều `elapsedVideoTimeRatio`, chỉ số `audienceWatchRatio`, lọc từng video. Chỉ đọc, không đăng, không sửa.

**Dựng 3D bằng Three.js (đường chính, thay mục 4)**
1. `bash three_template/setup.sh <thư mục> <thư mục skill>` rồi làm theo mục 0c để cài giọng. Nhạc CC0 đặt vào `music/`.
2. Mỗi tập một thư mục `epNN/`: `lines.json`, `scene.js`, `tts/`. Đọc `three_template/ep_mau/` (tập quả ổi) trước khi viết.
3. `scene.js` xuất ba hàm: `setup()` dựng vật, `frame(t)` đặt máy quay và chuyển động, `over(t)` vẽ chữ. Mọi chuyển động neo vào lời bằng `T.L(i)`, `T.E(i)`, `T.W(i,'chữ')`. Vật dùng chung có trong `lib3.js` (phong cách bản 9, dùng trước), `lib.js` và `lib2.js`; mỗi tập vẽ bối cảnh riêng.
4. Xem thử: `node gl/run.mjs epNN stills auto 24`, ghép lưới rồi xem. Hay lỗi: máy quay chui vào thân cây, vật che mặt nhân vật, cảnh đêm quá tối, cảnh sáng quá nhạt làm chữ mất.
5. Xuất: ghi `epNN music/bai.mp3 0.45 tapNN_ten_9x16` vào `jobs.txt`, chạy `bash jobs.sh` ở nền. `fin2.sh` dựng từng khúc 8 giây nên máy khởi động lại thì chạy tiếp được. Đo ngày 25/12/2026 với kiểu hình cũ: khoảng 8–15 phút một tập; kiểu bản 9 khoảng 50 phút. Môi trường đám mây có thể ngừng khi không có lệnh ở tiền cảnh, nên phải giữ một lệnh chờ.
6. Không chạy dò mốc giọng cùng lúc với xuất hình: đã từng hết bộ nhớ.
7. Remotion ở mục 4 chỉ còn là dự phòng.

## 0. Bài học từ chủ kênh (đọc trước tiên)
- Bản cũ bị chê: **"ngôn từ và bố cục rời rạc, thiếu mạch lạc và diễn giải, không trả lời vấn đề chung một cách nhất quán"**. Mỗi tập phải là **một chuỗi nhân quả 4 bước**, bước sau mọc ra từ bước trước, trả lời đúng câu hỏi tiêu đề, lời kể như người thật nói chuyện.
- **Giữ phụ đề** lời đọc. Chữ minh họa trên hình chỉ là từ khóa.
- Nhạc nền phải **dễ nghe**, CC0. Nhạc pad tự tổng hợp kiểu cũ bị chê "như phim kinh dị".
- Khung đầu có **tiêu đề tập to giữa khung** làm ảnh bìa (bản 3: tiêu đề đè lên cảnh đang chuyển động, không phải khung đứng yên).
- Nhãn chủ đề góc trên **đổi theo từng tập** (ví dụ "VẬT LÝ · ÁNH SÁNG & ÂM THANH"), không cố định "THẾ GIỚI TỰ NHIÊN".
- Chủ đề phải **hấp dẫn, mới lạ** (chủ kênh chê quả cầu gương, trạng nguyên, Noel 7/1; khen kiểu "ông già Noel và Coca-Cola"). Không bó trong dịp lễ hay một lĩnh vực.

## 0b. Bản 3 thêm gì (lấy từ các skill cộng đồng, đã chọn lọc)
Nguồn: vyralcontent/content-skills (viral-hooks, viral-short-form, viral-youtube-shorts, viral-short-form-ideas), remotion-dev/skills (bố cục, phụ đề), mvanhorn/last30days-skill (tìm xu hướng), coreyhaines31/marketingskills (social). Đây là **kinh nghiệm thực hành, không phải số liệu đã kiểm chứng**: các ngưỡng (30–45 giây, 70% VVSA…) là gợi ý của tác giả skill; kênh phải tự đo.
1. **Chỉ làm khổ 9:16 (mặc định, chủ kênh chốt 19/12/2026).** Khổ 16:9 chỉ làm khi chủ kênh yêu cầu thêm cho tập đó. Shorts phải dọc; 16:9 có viền đen bị xếp là video dài.
2. **Hook 3 lớp xong trong 3 giây**: hình (khung đầu như đang bị "tạm dừng" giữa hành động), lời (câu đầu hứa một điều cụ thể), chữ trên hình 3–7 từ, hiểu được khi tắt tiếng. Không chào hỏi, không logo, không "hôm nay chúng ta sẽ…".
3. **Phụ đề từng chữ** (chữ đang đọc đổi màu), lấy mốc từ edge-tts WordBoundary, không cần Whisper.
4. **Đổi hình mỗi 2–3 giây**; câu nối giữa các nhịp là "nhưng / vì vậy", không phải "và rồi".
5. **Kết vòng**: câu và hình cuối dẫn ngược về khung đầu để video tự lặp (bản Short).
6. **Phần thưởng mang về** trước CTA: một mẹo/phép thử người xem dùng được (lý do để lưu, chia sẻ).
7. Dựng bằng **Remotion** (React, chuyển động lò xo, phụ đề động); bộ cairo cũ giữ làm dự phòng.
8. Âm lượng chuẩn hoá **−14 LUFS**; có hiệu ứng âm thanh tự tổng hợp (bùm, pop, whoosh, tick).

## 0c. Bản 6: giọng và lối nói (chủ kênh chốt 22/12/2026, ưu tiên hơn mọi mục cũ nói khác)
Chủ kênh yêu cầu: bỏ giọng Bing (chỉ 1 nam 1 nữ, nhân vật nghe gượng), dùng **VieNeu-TTS**; lời viết lại **theo lối nói miệng, vui vẻ, tạo wow, có twist**.

**Giọng**
- Người dẫn: **Phạm Tuyên** (nam Bắc). Lý do: trong 13 giọng thử ngày 22/12/2026, máy nhận dạng nghe đúng trọn câu thử, kể cả cặp "tai/tay". Chủ kênh đổi giọng thì ghi lại ở đây.
- Mỗi tập **1–2 nhân vật chen lời** (con vật, cái cây, dòng sông, người xưa…) bằng giọng khác hẳn người dẫn. Đã dùng: Adam bựa (con vật, đồ vật lém lỉnh), Trúc Ly (nữ, nhí nhảnh), Thanh Bình (người xưa, nghiêm mà hài), Quốc Tuấn, Đoan Trang.
- Lời nhân vật ngắn (3–9 chữ), 2–3 lần mỗi tập, là **phản ứng gây cười**, không mang số liệu hay sự kiện mới. Không đặt lời vào miệng người có thật. Gói đăng ghi rõ thoại là hư cấu.
- `[cười]` tối đa 2–3 lần mỗi tập, đặt sau câu đùa. `[thở dài]`, `[hắng giọng]` có nhưng chưa thử.
- Giấy phép Apache 2.0, trang mô hình ghi được dùng cho nội dung kiếm tiền: https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo. Không nhân bản giọng người thật. Vẫn khai báo giọng tổng hợp khi đăng.

**Lối nói miệng**
- Viết như đang kể cho bạn thân nghe: câu ngắn, có "á, nhé, đấy, cơ, luôn, ơ, ủa, khoan"; hỏi rồi tự đáp ("Ai xây mà nhanh thế? Núi lửa chứ ai!"); lặp có chủ ý ("Gặm một tí, lại gặm một tí"). Dùng từ miền Bắc cho khớp giọng.
- Mỗi tập có **một cú bẻ lái** ở khoảng 60–75% thời lượng, báo trước bằng một câu ("Nhưng bẻ lái nằm ở đây"). Đổi cách báo giữa các tập, đừng lặp một câu.
- Câu cuối là một câu đùa hoặc lời nhân vật, dẫn về khung đầu.
- **Vui nhưng không đổi sự thật:** giữ nguyên "khoảng, phần lớn, rất có thể, nhiều khả năng, ước tính"; phép so sánh tự thêm phải tính lại và ghi trong gói đăng.
- Tránh: từ lóng thô, tiếng Anh chêm (máy đọc "Comment" bị méo, dùng "Bình luận đi"), chữ dễ nghe thành từ tục (đã gặp: "đẽo thêm tí nữa", đổi thành "gọt thêm tí nữa").
- Nhịp đọc khoảng 4 chữ mỗi giây: 240–295 chữ ra 63–77 giây.

**Cách chạy** (thay `tts_words.py` ở mục 4; giọng Bing chỉ còn là dự phòng, nếu phải dùng thì báo rõ)
1. `bash scripts/vieneu_setup.sh <thư mục>` (tạo `vn` để đọc, `vq` để dò mốc).
2. Viết `lines.json` theo khuôn `examples/lines_ga_trong_vieneu.json` (quy ước ghi ở đầu `scripts/vieneu_common.py`).
3. `vn/bin/python scripts/vieneu_tts.py lines.json tts` (khoảng bằng thời gian thật trên 2 CPU).
4. `vq/bin/python scripts/vieneu_align.py lines.json tts` ra `narration.wav`, `timing.json` và **danh sách đoạn máy nghe chưa khớp**. Đoạn nghe sai nghĩa thì đọc lại (`--redo 3_0,5_1`) hoặc đổi chữ; mỗi đoạn thử tối đa 3 lần rồi đổi chữ. Lỗi vặt của máy nghe (nhé/nha, số viết liền đơn vị) bỏ qua.
5. Chạy tuần tự, không chạy cùng lúc với render (2 CPU, sẽ chậm gấp đôi).
- `kit.tsx` đã tự chia phụ đề không rớt chữ lẻ và hiện nhãn hồng tên nhân vật dưới phụ đề (vùng y 1465–1510 phải trống).

## 1. Nguyên tắc chung
- Mỗi tập: 1 câu hỏi, **một video 9:16 dài 60–80 giây, trần 85 giây** (bản 5; các tập 97–103 giây bị chê). Đo thời lượng ngay sau khi tạo giọng; quá 85 giây thì cắt câu rồi tạo lại câu đã sửa, không tăng tốc giọng.
- Không dùng nhân vật hay IP có bản quyền, ảnh người thật. Tránh y khoa, thời sự, chính trị. Tôn giáo chỉ nêu trung lập khi chủ đề là cách tính lịch.
- KHÔNG tự đăng YouTube/TikTok, không gửi email nếu chưa có chữ "duyệt" trong chat. Phiên định kỳ chỉ làm tới gói đăng và thông báo đẩy.
- Mọi sự kiện, con số phải qua WebSearch/WebFetch, có nguồn gốc. Số chỉ có một nguồn thì tìm nguồn thứ hai. Phép tính tự làm phải ghi "phép tính" trên hình và trong gói đăng.
- Đừng nói quá: "phần lớn" thay vì "toàn bộ" nếu chưa chắc; giả thuyết nói "các nhà khoa học cho rằng".
- YouTube hạn chế kiếm tiền với nội dung lặp lại hàng loạt: mỗi tập phải có hình, bố cục, ví von riêng; không tái dùng nguyên cảnh của tập trước.

## 2. Chọn chủ đề — ĐỌC `references/chu-de.md` TRƯỚC (bản 4)
Định vị: **"Sự thật ngược đời / điều sách giáo khoa không kể"**: kiến thức tưởng đời thường nhưng ít ai tò mò hỏi; hoặc ai cũng tưởng biết mà thường hiểu sai, hiểu chưa tới. Không còn là "giải thích hiện tượng".
1. Đọc nhật ký chủ đề và **thước đo gu chủ kênh** (mục 1 của `references/chu-de.md`: các tập được khen và bị loại, kèm lý do).
2. Gom 8–10 ứng viên từ nguồn ở mục 4, trải trên **bánh xe 14 lĩnh vực** (mục 3), không mặc định chọn sinh học.
3. Cho từng ứng viên qua **7 bộ lọc** (mục 5), đặc biệt: người xem tự trả lời được trong 1 giây thì loại; góc kể đã nhàm trên mạng tiếng Việt thì loại; phải thuộc ít nhất một trong **6 kiểu wow** (mục 2).
4. Chấm 5 tiêu chí (mục 6), **Bất ngờ dưới 7 thì loại**.
5. **Cổng chủ kênh** (mục 7): trình 5–6 đề xuất thuộc ít nhất 4 lĩnh vực, chủ kênh chọn rồi mới dựng. Phiên định kỳ không có người chọn thì dựng đề xuất điểm cao nhất, gửi kèm các đề xuất còn lại.
6. Chuỗi nhân quả 3–4 bước vẫn cần, nhưng là **xương sống để giải thích**, không phải lý do chọn chủ đề.
7. **Năm bộ lọc bản 5** (thêm sau khi tập Gemini 6 và tuần lộc Rudolph bị chê "không đủ hấp dẫn": một là chuyện vặt lịch sử Mỹ, một là ghép hai nửa chủ đề; cả hai dài 97–103 giây):
   - **Một bất ngờ duy nhất**, tóm được thành một câu "Bạn tưởng X, thật ra Y, vì Z". Không ghép hai nửa chủ đề.
   - **Gần người Việt:** vật hay hiện tượng người xem Việt Nam từng thấy, từng cầm hoặc từng tin (bầu trời sao, muỗi, ruộng lúa, bếp…). Tránh chuyện văn hóa đại chúng Mỹ; tối đa một tên người nước ngoài mỗi tập.
   - **Wow là cơ chế có nhiều nguồn mạnh.** Nghiên cứu mẫu nhỏ chỉ làm trụ khi nói rõ giới hạn trên hình (dấu "MẪU CÒN NHỎ").
   - **Hook là một niềm tin phổ biến bị lật lại** ("máu ngọt", "sao đã chết từ lâu") hoặc một phép thử người xem tự kiểm được.
   - **Thời lượng 60–80 giây, trần 85 giây.**
   Chủ kênh chọn ngày 20/12/2026 trong 6 đề xuất: "sao chưa chết" và "muỗi chọn người". Còn lại để dùng sau: giọt ứ đầu lá lúa không phải sương, muối không làm nước sôi nhanh, tia sét sáng chạy từ đất lên, kính cửa sổ không chảy.

## 2a. Dịp lễ (18/12/2026 – 10/2/2027) — bối cảnh, không bắt buộc
- Noel: đã xong (tập 7–13).
- Tết Dương lịch (đăng 25–31/12): đã làm tập 14 "Vì sao có Tết Dương lịch?", tập 15 "Vì sao thấy pháo hoa trước khi nghe tiếng nổ?" (bản thử Remotion). Còn: pháo hoa nhiều màu, năm nhuận, nơi đón năm mới sớm hơn Việt Nam, bọt khí nước có ga.
- Tết Nguyên Đán Đinh Mùi (đăng 1/1–10/2/2027; mùng 1 = 6/2/2027): mở đầu "Vì sao có Tết Nguyên Đán?", rồi Tết mỗi năm một ngày dương lịch khác, giao thừa không trăng, tuốt lá mai (hỏi chủ kênh trước), đèn ruộng cúc, nếp dẻo, kiệu muối, ruột dưa hấu đỏ, nồm ẩm, lá dong.
- Quy tắc: không tín ngưỡng, tử vi, con giáp, phong thủy; món Tết chỉ nói hóa/sinh, không nói công dụng sức khỏe; pháo hoa chỉ nói màu và tiếng, không nêu thành phần pha chế.

## 3. Kịch bản
**Bước 0, trước khi viết câu nào, ghi ra:**
1. Câu trả lời 1–2 câu mà người 12 tuổi hiểu.
2. **Chuỗi nhân quả 4 bước** (mỗi bước 2–4 chữ) = thanh 4 bước trên màn hình.
3. **5 hook thuộc ít nhất 3 kiểu**, mỗi hook gồm lời + phác khung đầu + chữ trên hình 3–7 từ; chọn 1, ghi lý do:
   - *Ngược đời*: "Ai cũng nghĩ X. Thật ra…" (trần cao nhất nhưng phần sau phải chứng minh được).
   - *Thám tử*: "Có một điều lạ trong [cảnh quen thuộc]…" (ổn định, ít trượt).
   - *Ảo thuật*: hình gây bất ngờ dẫn dắt, lời chỉ trỏ ("Nhìn này…").
   - *Con số*: con số cụ thể, lẻ ("gần 3 giây", "7,5 vòng").
   - *Người thầy*: "Đếm X, chia Y, bạn biết Z".
   Kiểm hook: có danh từ cụ thể; hứa một kết quả thấy được; xong trước giây 3; tắt tiếng vẫn hiểu; lời hứa khớp với phần giải đáp (không giật tít).
4. Một wow duy nhất trên đường trả lời, quy về thứ cảm nhận được.
5. Một ví von đời thường Việt Nam cho bước khó nhất (xe buýt đông người, ống hút trà sữa, tổ ong…).
6. Một **phần thưởng mang về** (mẹo/phép thử người xem làm được).

**Cấu trúc "thang leo bất ngờ" (mốc giây dưới đây tính cho video ~60 giây; video dài hơn thì giãn theo tỉ lệ, riêng hook vẫn xong trong 3 giây đầu; chủ kênh bỏ quy tắc "câu trả lời ngắn ở giây 8–15" ngày 19/12/2026):**
- 0–2 s: khung hình gây sốc kèm một khẳng định trái với điều người xem tin (mở vòng tò mò A).
- 2–8 s: bằng chứng cho thấy điều đó là thật, nhưng chưa giải thích.
- 8–20 s: hé lớp trả lời đầu tiên, rồi mở ngay vòng B ("nhưng điều kỳ lạ hơn là…").
- 20–45 s: 2–3 lần hé lộ, mỗi lần lớn hơn lần trước. Chuỗi nhân quả nằm ở đây, kể như những phát hiện chứ không như các mục bài giảng. Đổi hình mỗi 2–3 s.
- 45–55 s: đỉnh wow, kèm ý nghĩa với chính người xem, và trả lời trọn câu hỏi ở tiêu đề.
- 55–60 s: **câu kêu gọi bình luận** (mục 3b), rồi câu kêu gọi theo dõi, dùng đúng câu chủ kênh chốt: **"Follow để tìm hiểu thêm nhiều điều kỳ thú hơn nhé!"** (chữ trên hình và nút theo dõi dùng cùng câu), rồi một câu ngắn kết vòng về khung đầu.
- Thanh 4 bước không hiện từ đầu (lộ trước nội dung); chỉ hiện từng bước khi tới, và gom lại ở cảnh tóm tắt.

**Giọng văn:** theo mục 0c; câu ngắn, xưng "bạn", tối đa 3 con số chính, thuật ngữ giải thích ngay hoặc bỏ. Số viết bằng chữ số trong `lines.json` khi muốn phụ đề hiện số (bộ đọc tự chuyển thành chữ).

**Từ nối cho lời đọc mượt (chủ kênh yêu cầu 19/12/2026; từ bản 6 ưu tiên từ nối kiểu nói miệng: "Thế là", "Thế mà", "Tại vì", "Cho nên", "Hóa ra", "Đã thế", thay cho "Sở dĩ… là vì"):** mỗi câu phải nối được với câu trước, đọc lên như người thật đang kể, không thành các mẩu rời.
- Giải thích lý do: "Sở dĩ… là vì…", "…bởi vì…", "Lý do là…". Ví dụ: không viết "Bạn không nghe thấy, vì đó là siêu âm." mà viết "Sở dĩ bạn không nghe thấy là vì đó là siêu âm, cao hơn mức tai người nghe được."
- Kết quả: "Vì vậy…", "Thế nên…", "Nhờ đó…", "Kết quả là…".
- Đối lập, bất ngờ: "Nhưng…", "Thế nhưng…", "Lạ ở chỗ…", "Điều bất ngờ là…".
- Thêm ý, leo thang: "Không chỉ vậy…", "Hơn thế nữa…", "Còn lạ hơn là…".
- Ví dụ, ví von: "Chẳng hạn…", "Giống như…", "Cứ hình dung…".
- Chuyển cảnh: "Vậy chuyện gì xảy ra bên trong?", "Muốn hiểu điều này, ta phải…".
- Tóm lại: "Tóm lại…", "Nói cách khác…".
Cách dùng: câu đầu mỗi cảnh luôn có từ nối với cảnh trước; giữa hai câu trong cùng cảnh, dùng từ nối khi quan hệ là nguyên nhân, kết quả hoặc đối lập. Không lặp một từ nối quá 2 lần trong một tập, không nhồi từ nối vào mọi câu. Từ nối làm câu dài thêm nên tính vào thời lượng (khoảng 65–90 giây). Trước khi tạo giọng, đọc thầm cả kịch bản một lượt: chỗ nào nghe "cụt" hoặc nhảy ý thì thêm từ nối.

## 3b. Câu kêu gọi bình luận (bản 5, chủ kênh chốt 20/12/2026)
**Chỉ 3 kiểu, bỏ kiểu A (đoán xem):**
- **B. Hỏi trải nghiệm thật.** Ví dụ: "Bạn từng bị bản đồ dẫn đi lạc chưa? Kể mình nghe dưới bình luận với!"
- **C. Xin chủ đề.** Ví dụ: "Còn điều gì bạn dùng hằng ngày mà chưa hiểu nó chạy thế nào? Bình luận đi, mình làm tập sau cho."
- **D. Phép thử tại nhà.** Chỉ dùng khi tập có phép thử làm được ngay, an toàn, và đáp án nằm trong video.

**4 quy tắc của chủ kênh (nguyên văn) và danh sách câu cấm dùng:** [CHỜ CHỦ KÊNH GỬI NGUYÊN VĂN — chưa có trong skill; khi nhận được thì chèn đúng nguyên văn vào đây. Trong lúc chờ, áp dụng các mục còn lại của 3b.]

**Vị trí:** câu kêu gọi đặt ngay trước câu Follow. Riêng kiểu D đặt sau phần mẹo/phép thử cho người xem mang về. Trên hình hiện câu hỏi rút gọn 3–7 chữ, không che phụ đề.
**Xoay vòng:** không dùng một kiểu quá 2 tập liền (đọc nhật ký để biết kiểu của 2 tập trước).
**Ghi lại để so sánh:** nhật ký chủ đề và gói đăng có mục "kiểu kêu gọi (B/C/D) + nguyên văn câu", để sau 72 giờ đăng so tỉ lệ bình luận giữa các kiểu.
**Bình luận ghim:** hỏi một câu khác với câu trong video, và cũng theo các quy tắc trên.
**An toàn:** không hỏi điều dẫn người xem chia sẻ thông tin riêng (địa chỉ, sức khỏe); không khuyến khích làm điều nguy hiểm.
**Nguồn ý tưởng:** gợi ý chủ đề người xem gửi qua kiểu C là một nguồn cho bộ máy chọn chủ đề (mục 2), khi chủ kênh chuyển các bình luận đó tới.

**Ba lỗi phải soát (ghi kết quả vào báo cáo):** (1) hook yếu, mất người xem ở giây 1; (2) không leo thang, giữa video đều đều; (3) giải đáp bị chôn quá muộn. Thêm 3 bài test cũ: nghe câu đầu có muốn xem tiếp; người 12 tuổi hiểu; xem xong kể lại được chuỗi 4 bước.

## 4. Dựng bằng Remotion (đường chính, đã chạy thử 19/12/2026)
Chép `remotion_template/` và `scripts/` sang thư mục làm việc.
1. **Lời đọc + mốc từng chữ: làm theo mục 0c (VieNeu-TTS).** Cách cũ bằng Bing, chỉ để dự phòng: viết `lines.json` `[{"scene":0,"text":"...","post":0.3}]` (post = nghỉ thêm; 0.4 cuối cảnh; muốn chèn tiếng bùm/hiệu ứng thì để post 1.0). Chạy
   `python3 scripts/tts_words.py lines.json tts --rate +12%` (giọng `vi-VN-NamMinhNeural`). Chủ kênh chốt ngày 19/12/2026: +20% hơi nhanh, dùng **+12%**; không dùng nhanh hơn +12% nếu chủ kênh chưa yêu cầu. Ra `tts/narration.wav` + `tts/timing.json` (câu, cảnh, từng chữ). Script tự trỏ CA của proxy sandbox; nếu lỗi chứng chỉ thì kiểm tra `/root/.ccr/ca-bundle.crt`.
2. **Hiệu ứng âm thanh**: `python3 scripts/sfx.py sfx` (boom, pop, whoosh, tick; tự tổng hợp, không bản quyền).
3. **Dự án**: `bash remotion_template/setup.sh proj` (đã chép phông và `grain.png`), rồi chép `narration.wav`, `music.mp3`, `sfx/*.wav` vào `proj/public/`, `timing.json` vào `proj/src/data/`.
   - KHÔNG chạy `remotion browser ensure` (remotion.media bị chặn). Dùng Chrome headless có sẵn: `/opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell` (stills.mjs và render.sh tự tìm).
4. **Phong cách hình bản 4 (bắt buộc; bản 3 bị chê "không khác gì bản cũ"):**
   - **Phủ kín khung:** mỗi cảnh là một thế giới đầy khung 1080×1920 (nền nhiều lớp, gradient, ánh sáng), không đặt một "ô hình" nhỏ giữa màn hình. Nội dung quan trọng trong y 300–1250; phụ đề y≈1350; không đặt gì quan trọng dưới y 1440.
   - **Máy quay luôn động:** mỗi cảnh 2–3 chuyển động `Cam` (đẩy vào, lùi ra, lia) neo theo từ đang đọc. Mỗi tập có **một cú máy "điện ảnh"** gắn với wow: lặn từ vật thể xuống thế giới vi mô (zoom ×10 rồi chuyển lớp), hoặc lùi máy ra tầm vũ trụ.
   - **Đổi hình mỗi 2–3 giây:** cứ một ý mới là một sự kiện hình mới (vật xuất hiện, chữ lớn bật, máy chuyển động, tia sáng/tiếng "tách").
   - **Chữ động cỡ lớn** (`Big`, 70–150 px) cho từ khóa và con số; trên nền sáng bật `panel` (nền tối) để đọc được. Không có thanh 4 ô cố định; dùng `Dots` (chấm tiến độ) ở y≈250.
   - **Đồ họa có chiều sâu:** đối tượng vẽ chi tiết (gradient, điểm sáng, bóng đổ, chuyển động lắc nhẹ), lớp xa chuyển động lệch (thị sai), `Finish` (viền tối + hạt phim) ở trên cùng. Không dùng người que, hình khối trơn.
   - **Âm thanh minh họa** khi có thể (tiếng mô phỏng, ghi rõ "âm thanh mô phỏng" trên hình).
   - **Mỗi tập một bảng màu và bối cảnh riêng** (tránh nội dung lặp hàng loạt).
   - **Khung 0 = bìa:** cảnh đang chuyển động + tiêu đề tập cỡ ≥96 px trên nền tối mờ, mờ đi sau ~1,2 giây; 0,35 giây cuối hiện lại để vòng lặp liền mạch. Câu cuối dẫn về đúng bố cục khung đầu.
5. **Viết `src/EpXX.tsx`** theo khuôn `EpMau_CaChua.tsx` (tập 16, chuẩn bản 4), dùng `kit.tsx` + `art.tsx`:
   - `makeT(timing)` cho `L(i)`/`E(i)` (frame đầu/cuối câu i, chỉ số toàn cục), `S(s)` (đầu cảnh), `W(i, "chữ")` (frame lúc đọc tới chữ đó). **Mọi chuyển động neo vào L/W**.
   - `art.tsx`: `Cam` + `camAt` (máy quay theo keyframe [frame, tỉ lệ, tâmX, tâmY], zoom theo log nên lặn sâu vẫn mượt), `Finish`, `Dots`, `Big`, `Greenhouse` (nền nhà kính, có chế độ đêm), `Tomato` (cây có độ héo), `Mic`. Vẽ thêm đối tượng riêng cho từng tập theo cùng chuẩn.
   - `kit.tsx`: `Captions` + `buildPages` (phụ đề từng chữ), `T` (chữ), `pop`/`ease`, `FontFace`, `layout`.
   - Cảnh = lớp `AbsoluteFill` riêng, mờ chéo 6 frame khi chuyển; mỗi lớp có `Cam` riêng.
   - Âm thanh khai báo trong composition: lời đọc lùi `OFFSET` 0,5 giây; nhạc `<Loop>` âm lượng ~0,075; whoosh khi đổi cảnh; hiệu ứng đặt bằng `<Sequence from=…>`.
   - Composition `Short` (1080×1920) là duy nhất mặc định. 16:9 chỉ khi chủ kênh yêu cầu, và phải bố trí lại cảnh cho khung ngang (không kéo giãn bản dọc).
   - Không emoji; không dùng `Math.random()`/thời gian thực (dùng `random(seed)` của Remotion).
6. **Xem thử**: `node stills.mjs Short 0,100,…  outdir` (khoảng 24 frame, một lần bundle, ảnh 1/2 cỡ), ghép lưới rồi Read. Soát: chữ tràn, vật chồng nhau, chữ đè phụ đề hoặc nguồn, chữ sáng trên nền sáng, hình khớp lời, vùng an toàn, có đủ chuyển động máy quay. Sửa rồi xem lại các frame đã sửa trước khi render.
7. **Render**: `bash scripts/render.sh proj <ten_tap> out` → `<ten>_9x16.mp4` (đã chuẩn hoá −14 LUFS) + ảnh bìa. **Mặc định chỉ 9:16.** Chỉ khi chủ kênh yêu cầu mới thêm `--wide` để ra `<ten>_16x9.mp4`. Thời gian thực tế với phong cách bản 4: khoảng 5,5 phút cho 75 giây (2 nhân CPU); file khoảng 10 MB (crf 26).
8. **Kiểm tra**: hình phải khớp nghĩa của lời (đã gặp: lời nói "ống tai khép lại" mà hình còn hở khe); độ to (ebur128: khoảng −14 LUFS, đỉnh dưới −1 dB), trích 8–10 frame từ mp4 thật ở các mốc quan trọng, file dưới 50 MB.

**Dự phòng (cairo, bản 2)**: `plan.py` → `episode_<ten>.py` theo `episode_mau_bong_tuyet.py` → `pipeline.py`. Dùng khi Remotion lỗi; ghi rõ trong báo cáo.

## 5. Nhạc nền (chỉ bài ghi rõ CC0 trên trang)
- "Happy Vibes" (Ruskerdax, CC0, loopable): https://opengameart.org/sites/default/files/ruskerdax_-_happy_vibes.mp3 — tươi, hợp Shorts. Dùng ở tập 15, 16; đổi bài nếu dùng quá 2 tập liền.
- "Cheerful Christmas Time" (Tarush Singhal, CC0): https://opengameart.org/sites/default/files/christmass.mp3 — có chuông, hợp Noel.
- "Calm Piano 1 (Vaporware)" (The Cynic Project, CC0): https://opengameart.org/sites/default/files/003_Vaporware_2.mp3 — trầm, hợp lịch sử.
- "Calm Ambient 1" là CC-BY 4.0: phải ghi công nếu dùng.
- Bị chặn (403) thì không thử vòng: dùng `music.py` (hộp nhạc tổng hợp) và báo rõ.

## 6. Gói đăng
`goi_dang_<ten>.md` (khuôn `scripts/goi_dang.py`): tiêu đề YouTube ≤ 70 ký tự khớp lời hứa của hook; tiêu đề TikTok; mô tả (câu 1 hook, câu 2 trả lời ngắn; Shorts được tìm qua tiêu đề, mô tả, lời đọc, chữ trên hình nên đặt từ khóa tự nhiên); thẻ; hashtag; ngôn ngữ vi; danh mục Giáo dục; khai báo giọng tổng hợp/AI; nguồn có đường dẫn; giấy phép nhạc; mục **"Đã kiểm chứng"** tách khỏi **"Ước tính / phép tính / nguồn khác nhau"**; mục **"Kiểu kêu gọi bình luận"** (B/C/D + nguyên văn câu đọc + chữ trên hình); bình luận ghim (câu hỏi khác câu trong video, theo mục 3b); điểm cần chủ kênh quyết.

## 7. Gửi, thông báo, đăng, đo
- SendUserFile: video 9:16, gói đăng .md, ảnh bìa (16:9 chỉ khi được yêu cầu).
- PushNotification: tên tập, thời lượng, "Chờ duyệt".
- Chỉ đăng khi chủ kênh trả lời "duyệt" và có connector đăng (Zapier hoặc Windsor.ai).
- **Sau 72 giờ đăng** (nếu chủ kênh cung cấp số liệu): ghi vào nhật ký tỉ lệ xem/lướt qua (Viewed vs Swiped Away), % thời lượng xem trung bình, đường giữ chân 3 giây đầu, lượt lưu/chia sẻ. Dùng số này để chỉnh hook và độ dài, không dùng lượt xem thô.

## 8. Kết thúc phiên
Cập nhật nhật ký chủ đề (ngày, tên tập, chuỗi 4 bước, hook đã chọn và kiểu hook, kiểu kêu gọi bình luận + nguyên văn, nguồn chính, nhạc, công cụ dựng, thời lượng, trạng thái). Báo cáo ngắn: tập gì, điểm chấm chủ đề, 5 hook và lý do chọn, kết quả soát 3 lỗi, file đã gửi, điểm cần chủ kênh quyết, giới hạn còn lại, nguồn.

## 9. Phiên định kỳ (mỗi ngày 2 lượt, khung 4 giờ sáng và 7 giờ tối, mỗi lượt 2 tập)
Làm trọn tập thứ nhất (kiểm chứng, dựng, gửi, ghi nhật ký) rồi mới bắt đầu tập thứ hai, để hỏng giữa chừng vẫn còn một tập. Không hạ mức kiểm chứng để kịp hai tập: thiếu nguồn thì đổi sang mục kế tiếp khác nhóm, không kịp thì gửi một tập và nói rõ lý do.
Không có người trả lời, nên không hỏi; ghi cách hiểu đã chọn ở đầu báo cáo.
1. Nạp skill này, đọc `references/chu-de.md` và nhật ký chủ đề trong bộ nhớ Project: `/areas/the-gioi-tu-nhien-nhat-ky-2.md` (từ tập 46, có hàng đợi; ghi tiếp vào đây) và `/areas/the-gioi-tu-nhien-video-series.md` (tập 1–45, chỉ đọc). Trước khi dựng, ghi vào nhật ký dòng "đang làm" kèm mã chủ đề, số tập và giờ, để chat khác không làm trùng.
2. **Chọn chủ đề:** lấy hai mục đầu chưa làm trong HÀNG ĐỢI, theo quy tắc xen kẽ ở mục 0a. Đọc cột "Nguồn và điểm cần kiểm" của mục đó trong bảng trước khi tra. Cả hàng đợi lẫn bảng đều hết thì mới chạy bộ máy chọn chủ đề (mục 2) và gửi kèm 5 đề xuất mới.
3. Kiểm chứng đầy đủ (mỗi con số có nguồn gốc; nguồn ghi khác nhau thì nêu cả hai), viết 5 hook, kịch bản thang leo bất ngờ, soát 3 lỗi.
4. Dựng **chỉ khổ 9:16** bằng Three.js, phong cách mô hình giấy 3D (mục 0a, bản 9), xem 24 frame, sửa, render, kiểm tra. Hai tập trong một lượt phải khác bối cảnh, bảng màu, nhạc và kiểu kêu gọi bình luận.
5. Gói đăng; gửi video 9:16 + gói đăng + ảnh bìa bằng SendUserFile; thông báo đẩy "tên tập · thời lượng · Chờ duyệt". Không đăng, không gửi email.
6. Cập nhật nhật ký (tập, kiểu wow, hook đã chọn, kiểu kêu gọi bình luận + nguyên văn, nguồn chính, thời lượng, trạng thái) và đánh dấu đề xuất đã dùng.
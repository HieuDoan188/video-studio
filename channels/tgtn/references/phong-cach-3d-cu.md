# Phong cách "mô hình giấy 3D" (bản 9, dùng cho tập 62–63)

Chủ kênh nhận xét ngày 27/12/2026: "không đẹp lắm". Từ bản 10 **chỉ dùng khi chủ kênh yêu cầu**. Nội dung dưới đây giữ nguyên từ bản 9 (số lượt mỗi ngày trong đó đã cũ).

Thêm từ tập 62–63: `gl/lib4.js` có `nguoi` (dân làng), `chim`, `sack`, `nuggets`, `board` (bảng chữ gắn trước máy quay; vật ở quá gần che bảng thì gọi `hud().scale.setScalar(.08)`).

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


**Dựng 3D bằng Three.js (đường chính, thay mục 4)**
1. `bash three_template/setup.sh <thư mục> <thư mục skill>` rồi làm theo mục 0c để cài giọng. Nhạc CC0 đặt vào `music/`.
2. Mỗi tập một thư mục `epNN/`: `lines.json`, `scene.js`, `tts/`. Đọc `three_template/ep_mau/` (tập quả ổi) trước khi viết.
3. `scene.js` xuất ba hàm: `setup()` dựng vật, `frame(t)` đặt máy quay và chuyển động, `over(t)` vẽ chữ. Mọi chuyển động neo vào lời bằng `T.L(i)`, `T.E(i)`, `T.W(i,'chữ')`. Vật dùng chung có trong `lib3.js` (phong cách bản 9, dùng trước), `lib.js` và `lib2.js`; mỗi tập vẽ bối cảnh riêng.
4. Xem thử: `node gl/run.mjs epNN stills auto 24`, ghép lưới rồi xem. Hay lỗi: máy quay chui vào thân cây, vật che mặt nhân vật, cảnh đêm quá tối, cảnh sáng quá nhạt làm chữ mất.
5. Xuất: ghi `epNN music/bai.mp3 0.45 tapNN_ten_9x16` vào `jobs.txt`, chạy `bash jobs.sh` ở nền. `fin2.sh` dựng từng khúc 8 giây nên máy khởi động lại thì chạy tiếp được. Đo ngày 25/12/2026 với kiểu hình cũ: khoảng 8–15 phút một tập; kiểu bản 9 khoảng 50 phút. Môi trường đám mây có thể ngừng khi không có lệnh ở tiền cảnh, nên phải giữ một lệnh chờ.
6. Không chạy dò mốc giọng cùng lúc với xuất hình: đã từng hết bộ nhớ.
7. Remotion ở mục 4 chỉ còn là dự phòng.


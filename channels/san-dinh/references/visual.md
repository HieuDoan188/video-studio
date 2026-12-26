# Visual: "Sân đình in tranh"

Ý chính: cả tập trông như một bức tranh dân gian đang được in và diễn trên sân đình. Giữ chất liệu ván khắc gỗ trên giấy dó đã duyệt ở tập 1; thứ thay đổi là dàn cảnh và chuyển động.

## Năm luật hình
1. **In từng ván màu.** Mở tập và đầu mỗi hồi, cảnh hiện theo thứ tự ván đen (K), đỏ (R), xanh (G), vàng (Y), trắng (W) trong khoảng 1,2 giây, kèm tiếng xoa giấy. Dùng `setlay()` có sẵn trong kit.py.
2. **Cỡ cảnh theo nhịp** (trường `cam` trong kịch bản): `toan` khi đổi hồi và đám đông; `trung` khi hai nhân vật đối đáp; `can` mặt người nghe ngay sau câu đùa. Máy di bằng `kf(t,(z,cx,cy))` 0,5–0,8 giây, không rung, không giật.
3. **Nhân vật 12 hình/giây, nền 30 hình/giây.** Làm tròn thời gian của nhân vật xuống bội số 1/12 giây. Cảm giác rối, tranh thủ công.
4. **Ba lớp chiều sâu:** xa (đồi, mây, mái đình) chạy chậm; giữa (nhân vật); gần (lá chuối, cỏ, cột đình) chạy nhanh và che một phần mép khung.
5. **Nhân vật đối đáp cao ít nhất 1/3 khung.** Người nghe luôn có phản ứng: chớp mắt, quay đầu, toát mồ hôi.

## Bảng màu và chất liệu
| Chất liệu | Màu | Nét và bề mặt | Hợp với |
|---|---|---|---|
| Tranh Đông Hồ (mặc định) | Son đỏ, vàng hòe, xanh chàm, đen than tre trên nền giấy điệp | Viền mực dày, tô lệch ván, vảy điệp lấp lánh | Chuyện vui, phong tục, Tết |
| Tranh Hàng Trống | Nhuộm chuyển sắc, nền giấy dó trắng | Nét mảnh in một ván đen, tô tay | Ngũ hổ, chuyện thờ cúng |
| Rối nước | Gỗ sơn son, nước xanh lục | Bóng loáng, khớp tay cứng, thủy đình | Chú Tễu, tích có sông nước |
| Gốm hoa lam | Lam cô ban trên men trắng ngà | Nét bút lông, men rạn | Làng nghề, di sản |

Một tập dùng một chất liệu chính; mẩu hiểu biết có thể đổi sang chất liệu khác nếu nói về chính chất liệu đó. Ghi chất liệu vào `chat_lieu` của kịch bản và vào sổ tập, để dải "VẼ THEO PHONG CÁCH" trên thumbnail khớp.

## Khung 1920×1080
- Dải trên 0–60: tên series nhỏ góc trái.
- Vùng diễn 60–880: nhân vật, cảnh.
- Dải phụ đề quanh y = 926: tối đa một dòng 10 chữ, nhãn người nói bên trái.
- Dải khán giả 980–1080: đầu người xem sân đình, nhô lên khi tiếng đế hoặc em bé nói, rung khi cười.
- Chữ to giữa khung (tên tập, "NGOẠM!") không đè mặt nhân vật; máy soát va chạm trước khi xuất.

## Miệng và mắt
Miệng mở theo độ to của chính câu thoại (đường bao âm lượng 20 mili giây của `nar.raw`), không theo hàm sin. Mắt chớp 3–4 giây một lần, lệch nhau giữa các nhân vật.

Khung hình mẫu: `examples/khung-mau.jpg`, `so-sanh.jpg`, `in-tung-van.jpg`, vẽ bằng `scripts/khung_mau.py`.

**Bài học từ khung mẫu:** muốn in từng ván thì mọi màu phải đi qua `col()` của kit.py. Nền `lang()`, `dinh()` và mắt mèo đang tô màu thẳng nên vẫn hiện ở bước ván đen; khi làm bộ mới, sửa các chỗ này trước.

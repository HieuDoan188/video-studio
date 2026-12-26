# Kênh MechaCraft: luật riêng

Luật đầy đủ: `references/skill-goc.md` (skill video-mechacraft); dựng 3D: `references/video-3d-hoat-hinh.md`.
- Tập dài 16:9 1920x1080 30 fps, không phụ đề in sẵn, không giới hạn độ dài; mỗi tập kèm 1 Short 9:16 35–55 giây,
  lời viết mới, dựng dọc lại từ mô hình (không cắt hai bên bản ngang), khung cuối là thumbnail tập chính.
- Giọng học thuật, chuẩn như bài giảng đại học; thuật ngữ kèm tiếng Anh lần đầu. Số liệu 2 nguồn đáng tin.
- Chuyển động tính từ công thức. Hình mô phỏng ghi "mô phỏng", không giới thiệu là cảnh quay thật.
- Thumbnail: ba lớp chữ (dải chủ đề, con số lớn vàng cam, câu hỏi ≤ 4 từ), nhãn series nếu có, góc dưới phải trống.

## Quy trình trong repo
Mỗi tập là một thư mục `episodes/NN_slug/` gồm `kich-ban.md` (bảng lời | hình), `lines.json` (tập dài),
`lines_short.json` (Short), `render.sh` (dựng: draft ra out/luoi.jpg; final ra out/long.mp4, out/short.mp4, out/thumbnail.jpg)
và `episode.yaml`. Tập mẫu `00_mau` dựng hai bánh răng bằng PIL để chạy thử quy trình; tập thật thay bằng Blender/Manim.
```
python3 -m studio new mechacraft <slug> --title "..."   # chép 00_mau làm khung
python3 -m studio script|voice|draft|render|pack mechacraft <tập>
```
Còn thiếu (xem channel.yaml mục gaps): mã mẫu thumbnail series, mã mẫu Short, mã thumbnail lửa của series tên lửa.

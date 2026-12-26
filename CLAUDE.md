# video-studio: luật chung (đọc trước, giữ ngắn)

Repo của Leo cho 3 kênh video. Mỗi kênh tách bạch hoàn toàn: template, giọng, nhạc, thumbnail, khổ xuất,
nội dung đăng nằm trong `channels/<kênh>/`. Phần chung chỉ có `studio/` (app điều phối) và `studio/lib/`
(ffmpeg, âm lượng, ghép lưới khung, .srt). Không đưa thứ gì mang dấu ấn một kênh vào `studio/`.

- Mỗi phiên chỉ làm một kênh: đọc `channels/<kênh>/CLAUDE.md`, không đọc luật của kênh khác.
- Trả lời Leo bằng tiếng Việt, phản biện thẳng, nguồn rõ.
- **Không đăng gì khi chưa có chữ "duyệt" của Leo cho đúng tập đó.** `studio approve` chỉ chạy sau chữ đó.
  `studio payload` từ chối tập chưa duyệt. Tải lên YouTube mặc định riêng tư.
- Việc nặng (nhiều bước, nhiều token): ước tính token và thời gian, đưa gợi ý, chờ Leo đồng ý rồi mới chạy.
- Sản phẩm dựng (mp4, wav, khung xem thử) không vào git; xem `.gitignore`.

## Quy trình một tập
```
python3 -m studio new <kênh> <slug> --title "..."      # 1. ý tưởng
#  2. kiểm chứng, 3. viết lời + post trong episode.yaml
python3 -m studio script <kênh> <tập>                   # 3. soát lời (Sân Đình: bảng duyệt) -> Leo duyệt lời trước khi thu giọng
python3 -m studio voice  <kênh> <tập>                   # 4. giọng
python3 -m studio draft  <kênh> <tập>                   # 5. ảnh ghép khung xem thử (out/luoi.jpg)
python3 -m studio render <kênh> <tập> [--gs 0.7]        # 6. dựng bản đầy đủ
python3 -m studio pack   <kênh> <tập>                   # 7. gói đăng theo nền tảng (out/pack/)
python3 -m studio approve <kênh> <tập> --by Leo         # 8. CHỈ sau chữ "duyệt"
python3 -m studio payload <kênh> <tập> youtube          # 9. dữ liệu cho luồng đăng
python3 -m studio published <kênh> <tập> youtube <link> # 10. ghi link, rồi đo số liệu
python3 -m studio status                                # bảng các tập
python3 -m studio dashboard                             # bảng điều khiển docs/index.html
```
Mỗi bước ghi giờ bắt đầu, kết thúc, số giây vào `episode.yaml` (mục `log`) để báo cáo tuần biết bước nào chậm.

## Chạy ở đâu
Máy chủ của Claude có thể không có Chromium hoặc không ra được huggingface.co. Khi đó dùng workflow "Dựng một tập"
(`.github/workflows/studio-run.yml`): `gh api -X POST repos/HieuDoan188/video-studio/actions/workflows/studio-run.yml/dispatches
-f ref=main -f 'inputs[channel]=tgtn' -f 'inputs[episode]=<tập>' -f 'inputs[to]=pack'`. Gói đầu ra nằm ở Artifacts của lần chạy.
Đăng bài: `PUBLISH.md`.

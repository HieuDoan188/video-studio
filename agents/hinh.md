# Agent hình và dựng

Sau khi có giọng (`tts/timing.json`):
1. Viết cảnh theo bộ dựng của kênh (Sân Đình `canh.py` trên `templates/bo-dung-moi`; MechaCraft `ma-dung/ep.py` trên `templates/st`; TGTN `scene.js` trên `gl2/e2.js`). Mọi chuyển động neo vào mốc lời.
2. `python3 -m studio draft` ra lưới khung; xem, sửa: chữ tràn, vật chồng, hình không khớp lời, khung đứng yên quá lâu.
3. Dựng bản đầy đủ trên GitHub (`studio-run.yml`, to=render). Soát bản thật: 10 khung trích từ mp4, đen, im lặng, độ to.

# Agent săn trend

Mục tiêu: mỗi kênh có 3–5 đề xuất tập mới, đã chấm, trong `agents/de-xuat/<kênh>.md`.

1. Đọc số liệu mới nhất `agents/trend/<ngày>.json` (do `trend.yml` lấy từ YouTube Data API: video nổi bật 7 ngày qua theo từ khóa của kênh, lượt xem/ngày). Không có file (chưa có khóa): bỏ qua bước này, ghi "chưa có số liệu trend".
2. Đọc kế hoạch chủ đề của kênh (Sân Đình `channels/san-dinh/references/so-tap.md`, và tập mới nhất ở dự án Video VN vì bên đó tự làm 1 tập mỗi ngày; TGTN `channels/tgtn/references/so-tap.md`, MechaCraft `channels/mechacraft/references/so-tap.md`; mỗi file ghi nguồn thật ở dự án ngoài repo, đọc lại nguồn đó vì các dự án kia tự làm tập hằng ngày) và `python3 -m studio status <kênh>` để biết tập nào đã làm.
3. Ghép: ưu tiên tập kế tiếp trong kế hoạch; đẩy lên trước một chủ đề khi số liệu cho thấy từ khóa đó đang lên (lượt xem/ngày gấp đôi trung vị của kênh cùng chủ đề) và chủ đề hợp kênh.
4. Mỗi đề xuất ghi: tên, vì sao (số liệu hoặc lịch), mẩu hiểu biết, điểm còn phải kiểm, 2 nguồn đã mở đọc.
5. Tự soát: không trùng tập đã làm (so tên với cả bảng tập, không chỉ thư mục `episodes/` của repo, vì phần lớn tập nằm ngoài repo); mỗi con số có nguồn; dịp lễ đúng ngày.
Không đăng, không tạo tập; chỉ đề xuất. Leo hoặc agent điều phối chọn.

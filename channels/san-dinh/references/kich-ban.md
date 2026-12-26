# Kịch bản dựng `kich-ban.yaml`

Một tập là một file. Mọi thứ của một câu (lời, diễn, máy, nhạc, tiếng cười) nằm cùng một chỗ. Máy sinh ra các file còn lại, không sửa tay các file sinh ra.

## Cấu trúc
```yaml
tap: 8                      # số tập
ten: Cái trống đòi ăn cơm   # tên tập
chat_lieu: tranh Đông Hồ    # theo references/visual.md
vai:                        # vai ngoài T, E, D: mã -> tên hiện trên nhãn
  L: ÔNG LÝ
hoi:
  - id: mo                  # hồi mở sân đình
    muon: ...               # điều nhân vật muốn (bắt buộc với hồi chuyện)
    tro_ngai: ...           # trở ngại mới của hồi
    boi_canh: {nen: dinh, troi: vang}
    nhac: {giai: R, nhac_cu: ca, nhip: 90}   # giai R vui, N nhẹ, T tò mò, L lo
    nhip_dung:
      - {k: mo, who: T, text: "...", post: 0.6, cam: toan}
      - {k: go, im: 3.0, dien: "Ông lý gõ trống, trống kêu bịch", sfx: [bich], cam: trung}
      - {k: chua, who: D, text: "...", post: 0.8, cuoi: true}
mau_hieu_biet: {chu_de: ..., vat_that: [...], nguon: [..., ...]}
```

## Trường của một nhịp
| Trường | Ý nghĩa |
|---|---|
| `k` | Tên nhịp, duy nhất trong tập. Dùng để neo chuyển động: `S('k')`, `E_('k')`, `Wd('k','chữ')` |
| `who` + `text` | Câu thoại. `who` là T, E, D hoặc mã trong `vai` |
| `im` | Màn diễn không lời, số giây. Không có `who`/`text` |
| `post` | Giây nghỉ sau câu (mặc định 0,5). Sau câu đùa 0,6–1 |
| `dien` | Nhân vật làm gì, nét mặt gì. Cho người dựng đọc |
| `cam` | `toan` cả nhóm, `trung` hai người, `can` mặt người phản ứng |
| `sfx` | Tiếng động, ví dụ `[truot, coc]` |
| `cuoi` | `true` thì khán giả cười sau nhịp này (sinh `LAUGH`) |
| `chu` | Chữ lên hình ngắn, ví dụ `NGOẠM!` |
| `ket` | `true` ở câu em bé tự rút ra (để đo 15–20 giây kết) |

## Lệnh
- `python3 scripts/lint_kich_ban.py kich-ban.yaml`: soát luật viết lời. Lỗi phải sửa; cảnh báo thì cân nhắc.
- `python3 scripts/dung_kich_ban.py kich-ban.yaml bang`: bảng duyệt Markdown (Hồi | Ai | Lời | Diễn | Máy | Âm thanh) để chủ kênh xem trước khi thu.
- `python3 scripts/dung_kich_ban.py kich-ban.yaml lines`: ra `lines.json` cho bước thu. Nhịp `im` được cộng vào `post` của câu trước.
- Sau khi thu có `timing.json`: `python3 scripts/dung_kich_ban.py kich-ban.yaml canh timing.json` ra `canh_auto.py` (gồm `HOI`, `SUB`, `LAUGH`, `CAM`, `CHU`) và `nhac_auto.py` (danh sách lệnh `doan()`); `... chuong timing.json` ra mốc chương cho mô tả YouTube.

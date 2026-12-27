"""Tự soát gói đăng trước khi Leo duyệt: SEO (tiêu đề, mô tả, thẻ, chương) và ảnh thumbnail.

Chạy: python3 -m studio check <kênh> <tập>   -> in kết quả, ghi out/pack/kiem-tra.md và kiem-tra.json.
Mức LỖI chặn duyệt; mức CẢNH BÁO là gợi ý. Các giới hạn lấy theo trang trợ giúp của từng nền tảng
(YouTube: tiêu đề 100 ký tự, mô tả 5000, thẻ 500, quá 15 hashtag thì bỏ hết, không dùng < >;
chương: mốc đầu 00:00, ít nhất 3 mốc, mỗi đoạn từ 10 giây; thumbnail 1280x720, dưới 2 MB, tỉ lệ 16:9).
"""
from __future__ import annotations

import json
import re
from pathlib import Path

LOI, CANH = "LỖI", "CẢNH BÁO"
TS = re.compile(r"^\s*(?:(\d+):)?(\d{1,2}):(\d{2})\s+\S")


def _s(t):
    return t or ""


def chapters(desc: str):
    out = []
    for line in desc.splitlines():
        m = TS.match(line)
        if m:
            h, mi, se = m.groups()
            out.append(int(h or 0) * 3600 + int(mi) * 60 + int(se))
    return out


def _words(t):
    return [w for w in re.findall(r"\w+", t.lower()) if len(w) > 1]


def seo(doc: dict) -> list[tuple[str, str, str]]:
    """(mức, nền tảng, nội dung)"""
    R = []
    T = doc.get("targets") or {}
    dur = (doc.get("video") or {}).get("duration") or 0
    yt = T.get("youtube") or {}
    if yt:
        t, d = _s(yt.get("title")), _s(yt.get("description"))
        if not t:
            R.append((LOI, "youtube", "chưa có tiêu đề"))
        elif len(t) > 100:
            R.append((LOI, "youtube", f"tiêu đề {len(t)} ký tự, YouTube chỉ nhận 100"))
        elif len(t) > 70:
            R.append((CANH, "youtube", f"tiêu đề {len(t)} ký tự, trên điện thoại thường chỉ hiện khoảng 60–70 ký tự đầu"))
        for k, v in (("tiêu đề", t), ("mô tả", d)):
            if "<" in v or ">" in v:
                R.append((LOI, "youtube", f"{k} có dấu < hoặc >, YouTube từ chối"))
        if len(d) > 5000:
            R.append((LOI, "youtube", f"mô tả {len(d)} ký tự, quá 5000"))
        if not d.strip():
            R.append((LOI, "youtube", "chưa có mô tả"))
        else:
            head = d.strip()[:150].lower()
            kw = [w for w in _words(t)[:6] if len(w) > 2]
            if kw and not any(w in head for w in kw):
                R.append((CANH, "youtube", "150 ký tự đầu mô tả không có từ nào của tiêu đề (phần này hiện trong kết quả tìm kiếm)"))
        tags = yt.get("tags") or []
        tl = sum(len(x) for x in tags) + 2 * max(0, len(tags) - 1)
        if tl > 500:
            R.append((LOI, "youtube", f"thẻ dài {tl} ký tự, quá 500"))
        if not tags:
            R.append((CANH, "youtube", "chưa có thẻ"))
        hs = re.findall(r"(?<!\w)#\w+", t + "\n" + d)
        if len(hs) > 15:
            R.append((LOI, "youtube", f"{len(hs)} hashtag: quá 15 thì YouTube bỏ qua tất cả"))
        ch = chapters(d)
        if ch:
            if ch[0] != 0:
                R.append((LOI, "youtube", "mốc chương đầu tiên phải là 00:00"))
            if len(ch) < 3:
                R.append((LOI, "youtube", "cần ít nhất 3 mốc chương thì YouTube mới chia chương"))
            gaps = [b - a for a, b in zip(ch, ch[1:] + ([dur] if dur else []))]
            if any(g < 10 for g in gaps):
                R.append((LOI, "youtube", "có chương ngắn dưới 10 giây"))
            if any(b <= a for a, b in zip(ch, ch[1:])):
                R.append((LOI, "youtube", "mốc chương không tăng dần"))
        elif dur > 180:
            R.append((CANH, "youtube", "video dài trên 3 phút nhưng chưa có mốc chương"))
        if yt.get("made_for_kids") is None and "made_for_kids" in yt:
            R.append((LOI, "youtube", "chưa chọn mục dành cho trẻ em"))
    ys = T.get("youtube_short") or {}
    if ys and ys.get("file"):
        t = _s(ys.get("title"))
        if not t:
            R.append((CANH, "youtube_short", "Short chưa có tiêu đề"))
        elif len(t) > 100:
            R.append((LOI, "youtube_short", f"tiêu đề Short {len(t)} ký tự, quá 100"))
    tk = T.get("tiktok") or {}
    if tk:
        c = _s(tk.get("caption"))
        if len(c) > 2200:
            R.append((LOI, "tiktok", f"chú thích {len(c)} ký tự, quá 2200"))
        if not c.strip():
            R.append((CANH, "tiktok", "chưa có chú thích"))
    fb = T.get("facebook") or {}
    if fb and not _s(fb.get("description")).strip():
        R.append((CANH, "facebook", "chưa có mô tả"))
    return R


def thumbnail(path: Path) -> list[tuple[str, str, str]]:
    R = []
    if not path or not path.exists():
        return [(LOI, "thumbnail", "không có ảnh thumbnail")]
    from PIL import Image, ImageFilter, ImageStat
    im = Image.open(path)
    w, h = im.size
    kb = path.stat().st_size / 1024
    if kb > 2048:
        R.append((LOI, "thumbnail", f"ảnh {kb:.0f} KB, YouTube nhận tối đa 2 MB"))
    if w < 640:
        R.append((LOI, "thumbnail", f"ảnh rộng {w} px, tối thiểu 640"))
    elif (w, h) != (1280, 720) and abs(w / h - 16 / 9) < .01:
        R.append((CANH, "thumbnail", f"ảnh {w}x{h}; khuyến nghị đúng 1280x720"))
    if abs(w / h - 16 / 9) > .01:
        R.append((LOI, "thumbnail", f"tỉ lệ {w}x{h}, cần 16:9"))
    g = im.convert("L")
    st = ImageStat.Stat(g)
    if st.mean[0] < 45:
        R.append((CANH, "thumbnail", "ảnh tối (độ sáng trung bình %.0f/255), lẫn vào nền tối của YouTube" % st.mean[0]))
    if st.stddev[0] < 40:
        R.append((CANH, "thumbnail", "độ tương phản thấp (độ lệch %.0f), khó nổi khi thu nhỏ" % st.stddev[0]))
    # thu về cỡ ô gợi ý trên điện thoại (168x94): còn nét chữ và khối rõ không
    sm = g.resize((168, 94))
    e = ImageStat.Stat(sm.filter(ImageFilter.FIND_EDGES)).mean[0]
    if e < 12:
        R.append((CANH, "thumbnail", "thu nhỏ còn 168x94 thì gần như không thấy nét: chữ hoặc vật chính nên to hơn"))
    elif e > 60:
        R.append((CANH, "thumbnail", "thu nhỏ còn 168x94 thì quá rối: bớt chi tiết hoặc bớt chữ"))
    # góc dưới phải bị YouTube đè thời lượng
    br = g.crop((int(w * .82), int(h * .82), w, h))
    if ImageStat.Stat(br.filter(ImageFilter.FIND_EDGES)).mean[0] > 45:
        R.append((CANH, "thumbnail", "góc dưới bên phải nhiều chi tiết: YouTube đặt nhãn thời lượng ở đây"))
    return R


def run(ep) -> dict:
    pk = ep.out / "pack"
    pj = pk / "post.json"
    if not pj.exists():
        raise SystemExit("Chưa có out/pack/post.json: chạy bước pack trước.")
    doc = json.loads(pj.read_text(encoding="utf-8"))
    R = seo(doc)
    th = None
    for k in ("thumbnail", "cover"):
        f = (doc.get("files") or {}).get(k)
        if f and (pk / f).exists():
            th = pk / f
            break
    if th is None and (ep.out / "thumbnail.jpg").exists():
        th = ep.out / "thumbnail.jpg"
    if th is not None or (doc.get("files") or {}).get("thumbnail"):
        R += thumbnail(th)
    res = {"ok": not any(r[0] == LOI for r in R), "items": [dict(muc=a, noi=b, viec=c) for a, b, c in R]}
    (pk / "kiem-tra.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    md = [f"# Tự soát gói đăng {ep.id}", "", "Kết quả: " + ("**đạt, không có lỗi chặn**" if res["ok"] else "**có lỗi phải sửa trước khi duyệt**"), ""]
    md += [f"- {a} ({b}): {c}" for a, b, c in R] or ["- Không thấy vấn đề."]
    (pk / "kiem-tra.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    return res

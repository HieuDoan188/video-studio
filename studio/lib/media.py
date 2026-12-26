"""Tiện ích kỹ thuật thuần, không mang dấu ấn kênh nào: đo file, đo âm lượng, ghép lưới khung, tạo .srt."""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path


def run(cmd, **kw):
    print("$", " ".join(str(c) for c in cmd), flush=True)
    return subprocess.run([str(c) for c in cmd], check=True, **kw)


def probe(path) -> dict:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate",
         "-of", "json", str(path)], capture_output=True, text=True, check=True).stdout
    j = json.loads(out)
    v = next((s for s in j["streams"] if s["codec_type"] == "video"), {})
    a = next((s for s in j["streams"] if s["codec_type"] == "audio"), {})
    num, den = (v.get("r_frame_rate", "0/1").split("/") + ["1"])[:2]
    return {
        "duration": float(j["format"].get("duration", 0)),
        "size_mb": round(int(j["format"].get("size", 0)) / 1e6, 2),
        "width": v.get("width"), "height": v.get("height"),
        "fps": round(int(num) / max(1, int(den)), 2) if v else None,
        "vcodec": v.get("codec_name"), "acodec": a.get("codec_name"),
    }


def loudness(path) -> dict:
    """Đo âm lượng tích hợp (LUFS) và đỉnh thật (dBTP) theo EBU R128."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af",
                        "ebur128=peak=true:framelog=quiet", "-vn", "-f", "null", "-"],
                       capture_output=True, text=True)
    txt = r.stderr
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", txt)
    p = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", txt)
    return {"lufs": float(i[-1]) if i else None, "true_peak": float(p[-1]) if p else None}


def contact_sheet(frames, out, cols=6, width=360):
    """Ghép các ảnh khung thành một lưới để soát nhanh, thay vì xem từng ảnh."""
    frames = sorted(str(f) for f in frames)
    if not frames:
        raise SystemExit("Không có khung nào để ghép.")
    rows = -(-len(frames) // cols)
    lst = Path(out).with_suffix(".txt")
    lst.write_text("".join(f"file '{Path(f).resolve()}'\nduration 1\n" for f in frames))
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst,
         "-vf", f"scale={width}:-1,tile={cols}x{rows}", "-frames:v", "1", out])
    lst.unlink()
    return out


def _ts(t: float) -> str:
    t = max(0.0, t)
    h, r = divmod(int(round(t * 1000)), 3600_000)
    m, r = divmod(r, 60_000)
    s, ms = divmod(r, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def _wrap(text: str, width: int) -> list[str]:
    words, lines, cur = text.split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        lines.append(cur)
    return lines


def srt_from_cues(cues, out, offset=0.0, width=42, max_lines=2, end_limit=None):
    """cues: [(start, end, text)]. Câu dài được chia thành nhiều mục, mỗi mục tối đa 2 dòng, không chồng nhau."""
    items = []
    for a, b, text in cues:
        n = max(1, -(-len(text) // width))            # số dòng tối thiểu
        n = -(-n // max_lines) * max_lines            # làm tròn lên bội của số dòng mỗi mục
        lines = _wrap(text, max(12, -(-len(text) // n) + 6))  # chia đều để không còn mẩu lẻ cuối câu
        if any(len(l) > width for l in lines):
            lines = _wrap(text, width)
        chunks = [lines[i:i + max_lines] for i in range(0, len(lines), max_lines)] or [[""]]
        total = sum(len(" ".join(c)) for c in chunks) or 1
        t = a
        for c in chunks:
            d = (b - a) * len(" ".join(c)) / total
            items.append((t + offset, t + d + offset, "\n".join(c)))
            t += d
    fixed = []
    for i, (a, b, txt) in enumerate(items):
        if i + 1 < len(items):
            b = min(b, items[i + 1][0] - 0.01)
        if end_limit is not None:
            b = min(b, end_limit)
        if b > a:
            fixed.append((a, b, txt))
    Path(out).write_text("".join(f"{i}\n{_ts(a)} --> {_ts(b)}\n{t}\n\n" for i, (a, b, t) in enumerate(fixed, 1)),
                         encoding="utf-8")
    return out

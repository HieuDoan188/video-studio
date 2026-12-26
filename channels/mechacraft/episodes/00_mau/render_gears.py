"""Mẫu dựng MechaCraft bằng PIL (không cần Blender): hai bánh răng ăn khớp ngoài trên nền bản vẽ kỹ thuật.
Chuyển động tính từ công thức w2 = -w1 * z1 / z2 (không ước lượng bằng mắt). Dùng làm khung cho tập thật.
python3 render_gears.py <draft|long|short|thumb> <ra> [giây]"""
import math, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
BG, GRID, ORANGE, CYAN, WHITE = (10, 27, 48), (28, 58, 92), (255, 140, 40), (60, 220, 240), (235, 240, 245)
Z1, Z2, M = 12, 24, 1.0            # số răng và mô đun (cùng mô đun mới ăn khớp)
W1 = 2 * math.pi * 0.25            # bánh dẫn quay 0,25 vòng mỗi giây
W2 = -W1 * Z1 / Z2                 # ăn khớp ngoài: ngược chiều, chậm gấp Z2/Z1


def gear(d, cx, cy, z, m, ang, col, s):
    r = m * z / 2 * s; ra = r + m * s; rf = r - 1.25 * m * s
    pts = []
    for i in range(z):
        a0 = ang + 2 * math.pi * i / z; t = 2 * math.pi / z
        for f, rr in ((0, rf), (.18, rf), (.30, ra), (.70, ra), (.82, rf), (1, rf)):
            a = a0 + f * t; pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=col)
    d.ellipse([cx - r * .25, cy - r * .25, cx + r * .25, cy + r * .25], fill=BG)
    d.line([cx, cy, cx + r * .9 * math.cos(ang), cy + r * .9 * math.sin(ang)], fill=BG, width=int(4 * s / 20) + 2)


def frame(t, W, H, label=True):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for x in range(0, W, 40): d.line([x, 0, x, H], fill=GRID, width=1)
    for y in range(0, H, 40): d.line([0, y, W, y], fill=GRID, width=1)
    s = min(W, H) / (40 if W > H else 50)   # khổ dọc thu nhỏ để bánh lớn không tràn mép
    r1, r2 = M * Z1 / 2 * s, M * Z2 / 2 * s
    cx1 = W / 2 - (r1 + r2) / 2; cx2 = cx1 + r1 + r2; cy = H * (.55 if H > W else .52)
    gear(d, cx1, cy, Z1, M, W1 * t, ORANGE, s)
    gear(d, cx2, cy, Z2, M, W2 * t + math.pi - math.pi / Z2, CYAN, s)  # rãnh bánh 1 ở góc 0 gặp răng bánh 2 ở góc π
    if label:
        fs = int(min(W, H) / 22); f = ImageFont.truetype(FONT, fs); y0 = H * (.07 if W > H else .28)
        d.text((W * .05, y0), f"z1 = {Z1}   z2 = {Z2}   m = {M:g}", font=f, fill=WHITE)
        d.text((W * .05, y0 + fs * 1.4), f"ω2 = −ω1 · z1 / z2 = −{Z1}/{Z2} · ω1", font=f, fill=ORANGE)
        d.text((W * .05, H * (.9 if W > H else .72)), "MÔ PHỎNG", font=ImageFont.truetype(FONT, int(fs * .7)), fill=(120, 150, 185))
    return im


def norm_audio(src, dst, dur):
    """Chuẩn hoá -14 LUFS, đỉnh -1.5 dBTP theo hai lượt loudnorm (một lượt không tới đích với clip ngắn)."""
    import json, re
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af", "loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(re.findall(r"\{[^{}]+\}", r)[-1])
    f = (f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
         f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-af", f + ",apad", "-t", f"{dur}", "-ar", "48000", "-ac", "2", dst], check=True)
    return dst


def video(out, W, H, dur, fps=30, audio=None):
    if audio:
        audio = norm_audio(audio, out + ".a.wav", dur)
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-"]
    cmd += (["-i", audio] if audio else ["-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo"])
    cmd += ["-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-t", f"{dur}", "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(dur * fps)):
        p.stdin.write(np.asarray(frame(i / fps, W, H)).tobytes())
    p.stdin.close(); p.wait()
    if p.returncode: raise SystemExit("ffmpeg lỗi")
    if audio:
        import os, re; os.remove(audio)
        # chỉnh lần cuối theo số đo của chính file ra (lời có khoảng nghỉ làm loudnorm lệch 1–2 LU)
        r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", out, "-af", "ebur128=peak=true:framelog=quiet",
                            "-vn", "-f", "null", "-"], capture_output=True, text=True).stderr
        i = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]); tp = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1])
        g = min(-14 - i, -1.5 - tp)
        if abs(g) > 0.3:
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", out, "-c:v", "copy", "-af", f"volume={g:.2f}dB",
                            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out + ".tmp.mp4"], check=True)
            os.replace(out + ".tmp.mp4", out)


if __name__ == "__main__":
    mode, out = sys.argv[1], sys.argv[2]
    dur = float(sys.argv[3]) if len(sys.argv) > 3 else 8
    audio = sys.argv[4] if len(sys.argv) > 4 else None
    if mode == "draft":
        tiles = [frame(t, 480, 270) for t in np.linspace(0, dur, 12)]
        sheet = Image.new("RGB", (480 * 4, 270 * 3))
        for i, tl in enumerate(tiles): sheet.paste(tl, ((i % 4) * 480, (i // 4) * 270))
        sheet.save(out, quality=88)
    elif mode == "long": video(out, 1920, 1080, dur, audio=audio)
    elif mode == "short": video(out, 1080, 1920, dur, audio=audio)
    elif mode == "thumb":
        im = frame(1.3, 1920, 1080, label=False); d = ImageDraw.Draw(im)
        d.rectangle([0, 0, 1920, 110], fill=CYAN); d.text((40, 18), "BÁNH RĂNG ĂN KHỚP", font=ImageFont.truetype(FONT, 76), fill=(0, 0, 0))
        d.text((60, 300), "2 : 1", font=ImageFont.truetype(FONT, 330), fill=(255, 200, 40), stroke_width=14, stroke_fill=(0, 0, 0))
        d.text((60, 720), "VÌ SAO NGƯỢC CHIỀU?", font=ImageFont.truetype(FONT, 120), fill=WHITE, stroke_width=11, stroke_fill=(0, 0, 0))
        im.resize((1280, 720), Image.LANCZOS).save(out, quality=90)

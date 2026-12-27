"""Quy trình riêng của kênh MechaCraft: tập dài 16:9 + 1 Short 9:16, mô phỏng cơ khí bằng Blender/Manim/cairo.

Mỗi tập tự mang mã dựng của mình (episodes/<tập>/render.sh), vì mỗi cơ cấu một mô hình khác nhau:
  bash render.sh draft  -> out/luoi.jpg (lưới khung xem thử, độ phân giải thấp)
  bash render.sh final  -> out/long.mp4 (1920x1080, không phụ đề in sẵn), out/short.mp4 (1080x1920 < 60 s),
                           out/thumbnail.jpg (1280x720) và nếu có out/short_thumb_end.png
render.sh nhận biến môi trường: TIMING (tts/timing.json của tập dài), TIMING_SHORT, NARRATION, NARRATION_SHORT.
Chuyển động phải tính từ công thức (w2 = -w1*z1/z2, bộ hành tinh zs*ws + zr*wr = (zs+zr)*wc).
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path

import yaml

from studio import core
from studio.lib import media

HERE = Path(__file__).resolve().parent


class Pipeline:
    def __init__(self, ch):
        self.ch = ch
        self.env = core.env_dir() / ch.name
        self.voices = yaml.safe_load((HERE / "voices/voices.yaml").read_text(encoding="utf-8"))

    def py(self, venv):
        p = self.env / venv / "bin/python"
        if not p.exists():
            raise SystemExit(f"Chưa cài môi trường {venv}. Chạy: python3 -m studio setup {self.ch.name}")
        return str(p)

    def setup(self):
        e = self.env
        e.mkdir(parents=True, exist_ok=True)
        pins = self.ch.cfg["setup"]
        for venv, key in (("vn", "vieneu"), ("vq", "align")):
            if not (e / venv / "bin/python").exists():
                media.run(["python3", "-m", "venv", e / venv])
                media.run([e / venv / "bin/pip", "install", "-q", *pins[key]])
        print("Công cụ dựng hình (bpy, manim, cairocffi) cài theo từng tập, ghi trong requirements.txt của tập.")

    def new(self, slug, title, group=None):
        nums = [int(d.name.split("_")[0]) for d in self.ch.episodes_dir.iterdir() if d.name.split("_")[0].isdigit()]
        n = max(nums, default=0) + 1
        d = self.ch.episodes_dir / f"{n:02d}_{slug}"
        shutil.copytree(self.ch.episodes_dir / "00_mau", d)
        tpl = yaml.safe_load((HERE / "publish/episode_template.yaml").read_text(encoding="utf-8"))
        tpl.update({"id": d.name, "title": title, "status": "idea", "name": f"MechaCraft_{d.name}"})
        (d / "episode.yaml").write_text(yaml.safe_dump(tpl, allow_unicode=True, sort_keys=False, width=110), encoding="utf-8")
        return core.Episode(self.ch, d)

    # 3. kịch bản: bảng hai cột lời / hình theo 9 chương; soát số chữ và các mục bắt buộc
    def script(self, ep, a):
        kb = ep.dir / "kich-ban.md"
        if not kb.exists():
            raise SystemExit("Thiếu kich-ban.md (bảng hai cột: lời thuyết minh | hình ảnh).")
        txt = kb.read_text(encoding="utf-8")
        need = ["Giới thiệu", "Cấu tạo", "Nguyên lý", "Tổng kết"]
        miss = [k for k in need if k.lower() not in txt.lower()]
        for f in ("lines.json", "lines_short.json"):
            if not (ep.dir / f).exists():
                miss.append(f)
        if miss:
            raise SystemExit("Kịch bản thiếu: " + ", ".join(miss))
        for f in ("lines.json", "lines_short.json"):
            d = json.load(open(ep.dir / f, encoding="utf-8"))
            words = sum(len(l["text"].split()) for l in d["lines"])
            print(f"{f}: {len(d['lines'])} câu, {words} chữ, ước {words / 3.6:.0f} giây")
            if f == "lines_short.json" and words / 3.6 > 55:
                raise SystemExit("Lời Short dài quá 55 giây.")
        print("Gửi Leo kich-ban.md duyệt trước khi dựng.")

    # 4. giọng: VieNeu cho tập dài và Short
    def voice(self, ep, a):
        if (ep.dir / "ma-dung").exists():          # tập dựng bằng bộ 3D của skill: render.sh lo cả giọng
            media.run(["bash", "render.sh", "voice"], cwd=ep.dir, env=self._env(ep))
            return
        for f, out in (("lines.json", "tts"), ("lines_short.json", "tts_short")):
            cmd = [self.py("vn"), HERE / "scripts/vieneu_tts.py", ep.dir / f, ep.dir / out]
            if getattr(a, "redo", None) and f == "lines.json":
                cmd += ["--redo", a.redo]
            media.run(cmd)
            r = subprocess.run([self.py("vq"), HERE / "scripts/vieneu_align.py", ep.dir / f, ep.dir / out],
                               capture_output=True, text=True)
            print(r.stdout)
            if r.returncode:
                raise SystemExit(r.stderr[-2000:])
            warn = [l.strip() for l in r.stdout.splitlines() if l.strip().startswith("?")]
            if warn:
                print("ĐOẠN NGHI ĐỌC SAI:", *warn, sep="\n  ")

    def _env(self, ep):
        return {**os.environ, "TIMING": str(ep.dir / "tts/timing.json"), "TIMING_SHORT": str(ep.dir / "tts_short/timing.json"),
                "NARRATION": str(ep.dir / "tts/narration.wav"), "NARRATION_SHORT": str(ep.dir / "tts_short/narration.wav"),
                "OUT": str(ep.out), "WORK": str(core.work_dir(self.ch.name) / ep.id),
                "VN": str(self.env / "vn/bin/python"), "VQ": str(self.env / "vq/bin/python")}

    def draft(self, ep, a):
        ep.out.mkdir(exist_ok=True)
        media.run(["bash", "render.sh", "draft"], cwd=ep.dir, env=self._env(ep))

    def render(self, ep, a):
        ep.out.mkdir(exist_ok=True)
        media.run(["bash", "render.sh", "final"], cwd=ep.dir, env=self._env(ep))
        info = {}
        for k in ("long", "short"):
            p = ep.out / f"{k}.mp4"
            if p.exists():
                i = media.probe(p)
                i.update(media.loudness(p))
                info[k] = i
        ep.data["render"] = info

    def pack(self, ep, a):
        ep.require("rendered")
        P, cfg = self.ch.presets, self.ch.cfg
        post = ep.data.get("post") or {}
        pk = ep.out / "pack"
        shutil.rmtree(pk, ignore_errors=True)
        pk.mkdir(parents=True)
        base = P["naming"].format(id=ep.id)
        issues = []
        for k, (w, h) in (("long", (1920, 1080)), ("short", (1080, 1920))):
            p = ep.out / f"{k}.mp4"
            if not p.exists():
                issues.append(f"thiếu out/{k}.mp4")
                continue
            i = media.probe(p)
            i.update(media.loudness(p))
            if (i["width"], i["height"]) != (w, h):
                issues.append(f"{k}: khổ {i['width']}x{i['height']}, cần {w}x{h}")
            if k == "short" and i["duration"] > P["short"]["max_sec"]:
                issues.append(f"Short dài {i['duration']:.0f}s, tối đa {P['short']['max_sec']}s")
            if i.get("lufs") is not None and abs(i["lufs"] - P["master"]["lufs"]) > P["master"]["lufs_tol"]:
                issues.append(f"{k}: âm lượng {i['lufs']} LUFS, cần {P['master']['lufs']}")
            shutil.copy(p, pk / (f"{base}.mp4" if k == "long" else f"{base}_short.mp4"))
            tm = ep.dir / ("tts/timing.json" if k == "long" else "tts_short/timing.json")
            if tm.exists():
                L = json.load(open(tm))["lines"]
                media.srt_from_cues([(l["start"], l["end"], l["text"]) for l in L],
                                    pk / (f"{base}.srt" if k == "long" else f"{base}_short.srt"), end_limit=i["duration"])
        if (ep.out / "thumbnail.jpg").exists():
            shutil.copy(ep.out / "thumbnail.jpg", pk / f"{base}_thumbnail.jpg")
        else:
            issues.append("thiếu out/thumbnail.jpg (1280x720, ba lớp chữ, nhãn series nếu có)")
        for f in P["required_post_fields"]:
            if not post.get(f):
                issues.append(f"thiếu post.{f} trong episode.yaml")
        titles = post.get("titles") or []
        tags = post.get("hashtags") or cfg["post_common"]["hashtags"]
        desc = "\n\n".join(x for x in [post.get("summary"), post.get("chapters"),
                                       "Tài liệu tham khảo:\n" + "\n".join(f"- {s}" for s in post.get("sources") or []),
                                       cfg["post_common"]["ai_note"], cfg["post_common"]["series_line"], " ".join(tags)] if x)
        targets = {
            "youtube": {"title": titles[0] if titles else None, "titles": titles, "description": desc,
                        "category": "Education", "language": "vi", "privacy": P["targets"]["youtube"]["privacy"],
                        "file": f"{base}.mp4", "thumbnail": f"{base}_thumbnail.jpg", "srt": f"{base}.srt",
                        "pinned_comment": post.get("pinned_comment"), "synthetic_media": True},
            "youtube_short": {"title": (post.get("short_titles") or [None])[0], "titles": post.get("short_titles") or [],
                              "description": f"{post.get('short_desc') or ''}\n\n#Shorts " + " ".join(tags),
                              "file": f"{base}_short.mp4", "srt": f"{base}_short.srt",
                              "privacy": P["targets"]["youtube"]["privacy"], "note": P["targets"]["youtube_short"]["note"]},
            "facebook": {"title": titles[0] if titles else None, "description": desc, "file": f"{base}.mp4"},
            "tiktok": {"caption": f"{(post.get('short_titles') or [''])[0]} " + " ".join(tags), "file": f"{base}_short.mp4"},
        }
        doc = {"episode": ep.id, "channel": self.ch.name, "status": "CHỜ DUYỆT, CHƯA ĐĂNG", "targets": targets, "issues": issues}
        (pk / "post.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2), encoding="utf-8")
        md = [f"# {base}: gói đăng\n", "Trạng thái: **CHỜ DUYỆT, CHƯA ĐĂNG.**\n"]
        if issues:
            md += ["## Cần sửa trước khi duyệt", *[f"- {i}" for i in issues], ""]
        md += ["## 3 tiêu đề", *[f"{i}. {t}" for i, t in enumerate(titles, 1)], "", "## Mô tả", "```text", desc, "```", "",
               f"## Bình luận ghim\n{post.get('pinned_comment')}\n", "## Short",
               *[f"{i}. {t}" for i, t in enumerate(post.get("short_titles") or [], 1)],
               "```text", targets["youtube_short"]["description"], "```", f"\n{P['targets']['youtube_short']['note']}"]
        (pk / "post.md").write_text("\n".join(md) + "\n", encoding="utf-8")
        ep.data["pack"] = {"dir": "out/pack", "issues": issues}
        print("Gói đăng:", pk)
        if issues:
            print("CẦN SỬA TRƯỚC KHI DUYỆT:", *issues, sep="\n  - ")

    def payload(self, ep, platform):
        doc = json.loads((ep.out / "pack/post.json").read_text(encoding="utf-8"))
        if platform not in doc["targets"]:
            raise SystemExit(f"Nền tảng phải là một trong {list(doc['targets'])}")
        t = dict(doc["targets"][platform])
        t.update({"files": ep.data.get("files") or {}, "approved": ep.data["approved"]})
        return t

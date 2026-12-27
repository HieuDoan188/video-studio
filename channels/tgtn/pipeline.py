"""Quy trình riêng của kênh Thế giới tự nhiên (TGTN): 9:16, 3D Three.js kiểu mô hình giấy, giọng VieNeu-TTS.

Mọi thứ của kênh nằm trong thư mục này: templates/ (engine, lib3.js, fin2.sh, mix.py), scripts/ (giọng),
voices/, export/presets.yaml, publish/, music/, episodes/. Lõi studio/ chỉ gọi các hàm dưới đây.
"""
from __future__ import annotations

import glob
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import yaml

from studio import core
from studio.lib import media

HERE = Path(__file__).resolve().parent
OFF = 0.35  # engine.js lệch hình 0,35 giây, mix.py lùi giọng 350 ms: phụ đề .srt cộng đúng số này


class Pipeline:
    def __init__(self, ch):
        self.ch = ch
        self.env = core.env_dir() / ch.name
        self.work = core.work_dir(ch.name)
        self.voices = yaml.safe_load((HERE / "voices" / "voices.yaml").read_text(encoding="utf-8"))

    # ---------- môi trường ----------
    def chrome(self) -> str:
        if os.environ.get("CHROME"):
            return os.environ["CHROME"]
        pats = [os.environ.get("PLAYWRIGHT_BROWSERS_PATH", "/opt/pw-browsers") +
                "/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell",
                str(Path.home() / ".cache/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell"),
                "/usr/bin/google-chrome", "/usr/bin/google-chrome-stable", "/usr/bin/chromium"]
        for p in pats:
            hit = sorted(glob.glob(p))
            if hit:
                return hit[-1]
        raise SystemExit("Không thấy Chromium để dựng hình. Đặt biến CHROME, hoặc chạy trên GitHub Actions (xem publish/README.md).")

    def py(self, venv: str) -> str:
        p = self.env / venv / "bin" / "python"
        if not p.exists():
            raise SystemExit(f"Chưa cài môi trường {venv}. Chạy: python3 -m studio setup {self.ch.name}")
        return str(p)

    def setup(self):
        """Cài một lần mỗi máy: venv giọng (vn), venv dò mốc (vq), node_modules của engine, hiệu ứng âm thanh."""
        e = self.env
        e.mkdir(parents=True, exist_ok=True)
        pins = self.ch.cfg["setup"]
        if not (e / "vn/bin/python").exists():
            media.run(["python3", "-m", "venv", e / "vn"])
            media.run([e / "vn/bin/pip", "install", "-q", *pins["vieneu"]])
        if not (e / "vq/bin/python").exists():
            media.run(["python3", "-m", "venv", e / "vq"])
            media.run([e / "vq/bin/pip", "install", "-q", *pins["align"]])
        gl = e / "gl"
        gl.mkdir(exist_ok=True)
        shutil.copy(HERE / "templates/gl/package.json", gl / "package.json")
        media.run(["npm", "i", "--no-audit", "--no-fund"], cwd=gl)
        # TTFLoader mặc định tải opentype từ CDN: trỏ về bản đã cài
        f = gl / "node_modules/three/examples/jsm/loaders/TTFLoader.js"
        s = f.read_text()
        s2 = re.sub(r"^import opentype from .*$",
                    "import * as OT from '/node_modules/opentype.js/dist/opentype.module.js';const opentype=OT.default||OT;",
                    s, flags=re.M)
        f.write_text(s2)
        media.run(["python3", HERE / "scripts/sfx.py", e / "sfx"])
        print("Xong cài môi trường TGTN ở", e)

    def sync(self):
        """Dựng thư mục làm việc: chép engine, nối node_modules, sfx, nhạc và các tập vào cạnh nhau như engine cần."""
        w = self.work
        (w / "gl").mkdir(parents=True, exist_ok=True)
        for item in (HERE / "templates/gl").iterdir():
            if item.name != "node_modules":
                (shutil.copytree(item, w / "gl" / item.name, dirs_exist_ok=True) if item.is_dir()
                 else shutil.copy(item, w / "gl" / item.name))
        (w / "gl2").mkdir(exist_ok=True)
        for item in (HERE / "templates/gl2").iterdir():
            shutil.copy(item, w / "gl2" / item.name)
        for f in ("fin2.sh", "fin2d.sh", "mix.py", "jobs.sh"):
            shutil.copy(HERE / "templates" / f, w / f)
        links = {w / "gl/node_modules": self.env / "gl/node_modules", w / "sfx": self.env / "sfx", w / "music": HERE / "music"}
        for ep in self.ch.episodes_dir.iterdir():
            if ep.is_dir():
                links[w / ep.name] = ep
        for dst, src in links.items():
            if dst.is_symlink() or dst.exists():
                if dst.is_symlink() and Path(os.readlink(dst)) == src:
                    continue
                dst.unlink() if dst.is_symlink() or dst.is_file() else shutil.rmtree(dst)
            dst.symlink_to(src)
        return w

    @staticmethod
    def is2d(ep) -> bool:
        """Bản 10: cảnh 2D vẽ bằng canvas (scene.js import /e2.js) dựng bằng run2.mjs + fin2d.sh; còn lại là 3D cũ."""
        sc = ep.dir / "scene.js"
        return sc.exists() and "/e2.js" in sc.read_text(encoding="utf-8")

    # ---------- tập mới ----------
    def new(self, slug, title, group=None):
        nums = [int(m.group(1)) for d in self.ch.episodes_dir.iterdir() if (m := re.match(r"(\d+)_", d.name))]
        n = max(nums, default=0) + 1
        d = self.ch.episodes_dir / f"{n:02d}_{slug}"
        d.mkdir()
        tpl = yaml.safe_load((HERE / "publish/episode_template.yaml").read_text(encoding="utf-8"))
        tpl.update({"id": d.name, "title": title, "group": group, "status": "idea", "name": f"tap{n:02d}_{slug}_9x16"})
        (d / "episode.yaml").write_text(yaml.safe_dump(tpl, allow_unicode=True, sort_keys=False, width=110), encoding="utf-8")
        lines = {"narrator": self.voices["narrator_default"], "cast": {}, "say": {},
                 "lines": [{"scene": 0, "text": "Câu mở: hiện tượng và câu hỏi.", "post": 0.2}]}
        (d / "lines.json").write_text(json.dumps(lines, ensure_ascii=False, indent=1), encoding="utf-8")
        style = "mau_dong_ho" if str(group or "").upper() in ("CT", "TET") else "mau_cat_giay"   # bản vẽ kỹ thuật: tự đổi sang mau_ban_ve khi chủ đề là công trình
        shutil.copy(self.ch.episodes_dir / style / "scene.js", d / "scene.js")   # bản 10: cắt giấy là kiểu chính
        return core.Episode(self.ch, d)

    # ---------- giọng ----------
    def voice(self, ep, a):
        tts = ep.dir / "tts"
        cmd = [self.py("vn"), HERE / "scripts/vieneu_tts.py", ep.dir / "lines.json", tts]
        if getattr(a, "redo", None):
            cmd += ["--redo", a.redo]
        media.run(cmd)
        r = subprocess.run([self.py("vq"), HERE / "scripts/vieneu_align.py", ep.dir / "lines.json", tts],
                           capture_output=True, text=True)
        print(r.stdout, r.stderr[-3000:])
        if r.returncode:
            raise SystemExit("Dò mốc giọng lỗi.")
        warn = [l.strip() for l in r.stdout.splitlines() if l.strip().startswith("?")]
        ep.data["voice"] = {"duration": json.load(open(tts / "timing.json"))["duration"], "suspect": warn}
        if warn:
            print("ĐOẠN NGHI ĐỌC SAI (đọc kỹ, cần thì --redo):", *warn, sep="\n  ")

    # ---------- nháp ----------
    def draft(self, ep, a):
        ep.require("voiced", "Cần timing.json từ bước giọng.")
        w = self.sync()
        env = {**os.environ, "CHROME": self.chrome(), "GS": str(getattr(a, "gs", None) or 0.6)}
        st = ep.dir / "st"
        shutil.rmtree(st, ignore_errors=True)
        runner = "gl/run2.mjs" if self.is2d(ep) else "gl/run.mjs"
        media.run(["node", w / runner, ep.id, "stills", "auto", str(getattr(a, "n", 24) or 24)], env=env)
        ep.out.mkdir(exist_ok=True)
        media.contact_sheet(sorted(st.glob("*.jpg")), ep.out / "luoi.jpg")
        print("Ảnh ghép để soát:", ep.out / "luoi.jpg")

    # ---------- render ----------
    def music(self, ep) -> tuple[str, float]:
        m = ep.data.get("music") or {}
        vol = float(m.get("vol", 0.45))
        if m.get("file"):
            p = HERE / m["file"]
            if not p.exists():
                raise SystemExit(f"Thiếu file nhạc {p}")
            return str(p), vol
        # không chọn nhạc: tự soạn nhạc hộp nhạc bằng scripts/music.py (không vướng bản quyền)
        dur = json.load(open(ep.dir / "tts/timing.json"))["duration"] + 3
        p = ep.dir / "tts/music_synth.wav"
        media.run(["python3", HERE / "scripts/music.py", p, f"{dur:.1f}"])
        ep.data["music"] = {**m, "synth": True, "license": "nhạc tự soạn bằng mã, không trích bài nào"}
        return str(p), vol

    def render(self, ep, a):
        ep.require("voiced")
        w = self.sync()
        mus, vol = self.music(ep)
        name = ep.data.get("name") or f"{ep.id}_9x16"
        gs = getattr(a, "gs", None) or ep.data.get("render", {}).get("gs") or 1
        env = {**os.environ, "CHROME": self.chrome(), "GS": str(gs), "WORK": str(w),
               "PAR": os.environ.get("PAR", str(max(2, (os.cpu_count() or 2) - 1)))}
        nar = ep.dir / "tts/narration.wav"
        if not nar.exists() and ep.data.get("reference"):     # tập mẫu phong cách chỉ có mốc lời, không có giọng: lót im lặng
            dur = json.load(open(ep.dir / "tts/timing.json"))["duration"]
            media.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", f"{dur:.2f}", nar])
        for d in ("k",):
            shutil.rmtree(ep.dir / d, ignore_errors=True)
        media.run(["bash", w / ("fin2d.sh" if self.is2d(ep) else "fin2.sh"), ep.id, mus, str(vol), name], cwd=w, env=env)
        log = (w / "done.log").read_text() if (w / "done.log").exists() else ""
        if f"XONG {name} " not in log:
            raise SystemExit("Dựng lỗi, xem " + str(ep.dir / "k"))
        ep.out.mkdir(exist_ok=True)
        shutil.move(str(w / f"{name}.mp4"), ep.out / f"{name}.mp4")
        bia = w / f"bia_{name.split('_')[0]}.png"
        if bia.exists():
            shutil.move(str(bia), ep.out / "cover.png")
        if (ep.dir / "check.jpg").exists():
            shutil.copy(ep.dir / "check.jpg", ep.out / "check.jpg")
        info = media.probe(ep.out / f"{name}.mp4")
        info.update(media.loudness(ep.out / f"{name}.mp4"))
        ep.data["render"] = {"gs": gs, "engine": "2D canvas bản 10" if self.is2d(ep) else "3D Three.js bản 9",
                             "file": f"out/{name}.mp4", **info}
        print("Đã dựng:", ep.out / f"{name}.mp4", info)

    # ---------- đóng gói ----------
    def pack(self, ep, a):
        ep.require("rendered")
        P = self.ch.presets
        name = ep.data.get("name") or f"{ep.id}_9x16"
        video = ep.out / f"{name}.mp4"
        info = media.probe(video)
        info.update(media.loudness(video))
        post = ep.data.get("post") or {}
        issues = self._check(info, post, P)
        pk = ep.out / "pack"
        shutil.rmtree(pk, ignore_errors=True)
        pk.mkdir(parents=True)
        base = P["naming"].format(id=ep.id)
        shutil.copy(video, pk / f"{base}.mp4")
        if (ep.out / "cover.png").exists():
            media.run(["ffmpeg", "-y", "-v", "error", "-i", ep.out / "cover.png", "-q:v", "3", pk / f"{base}_cover.jpg"])
        tm = json.load(open(ep.dir / "tts/timing.json"))
        cues = [(l["start"], l["end"], l["text"]) for l in tm["lines"] if l.get("start") is not None]
        media.srt_from_cues(cues, pk / f"{base}.srt", offset=OFF, end_limit=info["duration"])
        targets = {k: self._target(k, t, post, ep, base, info) for k, t in P["targets"].items()}
        doc = {"episode": ep.id, "channel": self.ch.name, "title": ep.data.get("title"), "status": "CHỜ DUYỆT, CHƯA ĐĂNG",
               "video": info, "files": {"video": f"{base}.mp4", "cover": f"{base}_cover.jpg", "srt": f"{base}.srt"},
               "targets": targets, "issues": issues}
        (pk / "post.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2), encoding="utf-8")
        (pk / "post.md").write_text(self._md(ep, doc, post), encoding="utf-8")
        ep.data["pack"] = {"dir": "out/pack", "issues": issues}
        print("Gói đăng:", pk)
        if issues:
            print("CẦN SỬA TRƯỚC KHI DUYỆT:", *issues, sep="\n  - ")

    def _check(self, info, post, P):
        m, out = P["master"], []
        if (info["width"], info["height"]) != (m["width"], m["height"]):
            out.append(f"khổ {info['width']}x{info['height']}, cần {m['width']}x{m['height']}")
        if info.get("lufs") is not None and abs(info["lufs"] - m["lufs"]) > m["lufs_tol"]:
            out.append(f"âm lượng {info['lufs']} LUFS, cần {m['lufs']}±{m['lufs_tol']}")
        if info.get("true_peak") is not None and info["true_peak"] > m["true_peak_max"]:
            out.append(f"đỉnh {info['true_peak']} dBFS, tối đa {m['true_peak_max']}")
        for k, t in P["targets"].items():
            if info["duration"] > t["max_sec"]:
                out.append(f"{k}: dài {info['duration']:.0f}s, tối đa {t['max_sec']}s")
        for f in P["required_post_fields"]:
            if not post.get(f):
                out.append(f"thiếu post.{f} trong episode.yaml")
        yt = post.get("youtube_title") or ""
        if len(yt) > P["targets"]["youtube"]["title_max"]:
            out.append(f"tiêu đề YouTube {len(yt)} ký tự, tối đa {P['targets']['youtube']['title_max']}")
        return out

    def _target(self, k, t, post, ep, base, info):
        tags = post.get("hashtags") or []
        common = self.ch.cfg["post_common"]
        desc = "\n\n".join(x for x in [post.get("hook"), post.get("answer"), common["series_line"]] if x)
        src = "\n".join(f"- {s.get('title')}: {s.get('url')}" for s in post.get("sources") or [])
        notes = "\n".join([common["ai_note"], (ep.data.get("music") or {}).get("license") or post.get("music_license") or ""])
        if k == "youtube":
            return {"title": post.get("youtube_title"), "description": f"{desc}\n\nNguồn:\n{src}\n\n{notes}\n\n" + " ".join(tags),
                    "tags": post.get("tags") or [], "category": "Education", "language": "vi", "made_for_kids": False,
                    "privacy": t["privacy"], "synthetic_media": True, "file": f"{base}.mp4", "pinned_comment": post.get("pinned_comment")}
        if k == "facebook":
            return {"title": post.get("facebook_title") or post.get("youtube_title"),
                    "description": f"{desc}\n\n" + " ".join(tags), "file": f"{base}.mp4", "publish": t["publish"]}
        if k == "tiktok":
            cap = f"{post.get('tiktok_title') or post.get('youtube_title')} " + " ".join(tags)
            return {"caption": cap[: t["caption_max"]], "file": f"{base}.mp4", "ai_generated": True}
        return {}

    def _md(self, ep, doc, post):
        T, L = doc["targets"], []
        A = L.append
        A(f"# Gói đăng TGTN · {ep.id} · {ep.data.get('title')}\n")
        A("Trạng thái: **CHỜ DUYỆT, CHƯA ĐĂNG.**\n")
        v = doc["video"]
        A(f"Video: {v['duration']:.1f} giây, {v['width']}x{v['height']}, {v.get('lufs')} LUFS, {v['size_mb']} MB\n")
        if doc["issues"]:
            A("## Cần sửa trước khi duyệt")
            A("\n".join(f"- {i}" for i in doc["issues"]) + "\n")
        A("## YouTube Shorts")
        A(f"Tiêu đề ({len(T['youtube']['title'] or '')} ký tự): {T['youtube']['title']}\n")
        A("```text\n" + T["youtube"]["description"] + "\n```\n")
        A("Thẻ: " + ", ".join(T["youtube"]["tags"]) + "\n")
        A(f"Bình luận ghim: {T['youtube'].get('pinned_comment')}\n")
        A("## Facebook Reels")
        A("```text\n" + T["facebook"]["description"] + "\n```\n")
        A("## TikTok")
        A("```text\n" + T["tiktok"]["caption"] + "\n```\n")
        A("## Đã kiểm chứng")
        A("\n".join(f"- {x}" for x in post.get("verified") or ["(chưa ghi)"]) + "\n")
        A("## Ước tính, phép tính, nguồn khác nhau")
        A("\n".join(f"- {x}" for x in post.get("estimates") or ["(không có)"]) + "\n")
        cta = post.get("cta") or {}
        A(f"## Kiểu kêu gọi bình luận\n{cta.get('kind', '-')}: {cta.get('text', '-')}\n")
        A("## Điểm cần chủ kênh quyết")
        A("\n".join(f"- {x}" for x in post.get("decide") or ["(không có)"]) + "\n")
        return "\n".join(L)

    # ---------- dữ liệu đăng cho Zapier ----------
    def payload(self, ep, platform):
        doc = json.loads((ep.out / "pack/post.json").read_text(encoding="utf-8"))
        if platform not in doc["targets"]:
            raise SystemExit(f"Nền tảng phải là một trong {list(doc['targets'])}")
        t = dict(doc["targets"][platform])
        t["video_url"] = (ep.data.get("files") or {}).get("video_url")
        t["cover_url"] = (ep.data.get("files") or {}).get("cover_url")
        t["approved"] = ep.data["approved"]
        return t

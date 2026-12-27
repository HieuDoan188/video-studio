"""Quy trình riêng của kênh Kể Chuyện Sân Đình: 16:9 YouTube, tranh dân gian vẽ bằng cairo, chú Tễu dẫn chuyện.

Kịch bản viết theo hồi trong kich-ban.yaml (skill bản 2). Giọng chuẩn là bộ dựng tập 7 (VieNeu-TTS v3 Turbo):
chưa có trong repo thì bước giọng DỪNG, không quay về giọng Bing của bộ cũ (chủ kênh đã chê).
Mỗi tập giao đúng 5 file: video, nội dung đăng, thumbnail, video ngắn dọc, phụ đề .srt.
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
KIT = HERE / "templates/kit"
TAP7 = HERE / "templates/tap7"          # chỗ cũ của bộ tập 7 (không dùng nữa)
BO = HERE / "templates/bo-dung-moi"     # bộ dựng của skill bản 2 (tập 2, 26/12/2026): thu.py, ghep.py, film.py, xuat.sh, ref/
ASR = "sherpa-onnx-zipformer-vi-int8-2025-04-20"
SC = HERE / "scripts"


class Pipeline:
    def __init__(self, ch):
        self.ch = ch
        self.work = core.work_dir(ch.name)

    def _moi(self, ep) -> bool:
        """Tập dựng bằng bộ của skill bản 2: tập có canh.py riêng."""
        return (ep.dir / "canh.py").exists() or ep.data.get("bo") == "moi"   # tập mới: thu giọng trước, viết canh.py sau

    def _w(self, ep) -> Path:
        """Thư mục làm việc của một tập: bộ dựng chung + file của tập, chép lại mỗi lần (không sửa bản gốc).
        Thư mục take/ (các câu đã thu) giữ lại giữa các lần chạy."""
        w = self.work / ep.id
        w.mkdir(parents=True, exist_ok=True)
        for src in ([*BO.iterdir()] if self._moi(ep) else [*KIT.iterdir(), *(TAP7.iterdir() if TAP7.exists() else [])]):
            (shutil.copytree(src, w / src.name, dirs_exist_ok=True) if src.is_dir() else shutil.copy(src, w / src.name))
        for f in ep.dir.iterdir():
            if f.is_file():
                shutil.copy(f, w / f.name)
        tts = ep.dir / "tts"
        if tts.exists():
            for f in tts.iterdir():
                if f.is_file():
                    shutil.copy(f, w / f.name)
        return w

    def setup(self):
        e = core.env_dir() / self.ch.name
        if not (e / "vn/bin/python").exists():
            media.run(["python3", "-m", "venv", e / "vn"])
        media.run([e / "vn/bin/pip", "install", "-q", *self.ch.cfg["setup"]["vieneu"]])   # đã đủ thì pip bỏ qua nhanh
        asr = Path.home() / "w/dl/asr" / ASR
        if not (asr / "tokens.txt").exists():
            asr.parent.mkdir(parents=True, exist_ok=True)
            media.run(["bash", "-c", f"curl -fsSL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/{ASR}.tar.bz2 | tar xj -C {asr.parent}"])
        print("Sân Đình cần: pip install cairocffi opencv-python-headless scipy pyworld soundfile pillow pyyaml numpy; "
              "phông Bitter và Noto Serif CJK (xem .github/workflows/sandinh-render.yml).")
        if not Path("/usr/share/fonts/truetype/google-fonts/ofl/bitter/Bitter800.ttf").exists():
            print("Thiếu phông Bitter800.ttf (bản tĩnh của Bitter, độ đậm 800): xem workflow studio-run.yml.")

    def new(self, slug, title, group=None):
        nums = [int(d.name.split("_")[0]) for d in self.ch.episodes_dir.iterdir() if d.name.split("_")[0].isdigit()]
        n = max(nums, default=0) + 1
        d = self.ch.episodes_dir / f"{n:02d}_{slug}"
        d.mkdir()
        kb = yaml.safe_load((HERE / "references/examples/kich-ban-mau.yaml").read_text(encoding="utf-8"))
        kb.update({"tap": n, "ten": title})
        (d / "kich-ban.yaml").write_text(yaml.safe_dump(kb, allow_unicode=True, sort_keys=False, width=140), encoding="utf-8")
        tpl = yaml.safe_load((HERE / "publish/episode_template.yaml").read_text(encoding="utf-8"))
        tpl.update({"id": d.name, "title": title, "tap": n, "status": "idea",
                    "name": f"KeChuyenSanDinh_Tap{n:02d}_{slug}"})
        (d / "episode.yaml").write_text(yaml.safe_dump(tpl, allow_unicode=True, sort_keys=False, width=110), encoding="utf-8")
        return core.Episode(self.ch, d)

    # 3. kịch bản: soát lời, ra bảng duyệt và lines.json. Chờ Leo duyệt bảng rồi mới thu giọng.
    def script(self, ep, a):
        kb = ep.dir / "kich-ban.yaml"
        if not kb.exists():
            raise SystemExit("Tập chưa có kich-ban.yaml (theo references/kich-ban.md).")
        r = subprocess.run(["python3", SC / "lint_kich_ban.py", kb], capture_output=True, text=True, cwd=ep.dir)
        print(r.stdout, r.stderr)
        if r.returncode:
            raise SystemExit("Kịch bản còn LỖI, sửa rồi chạy lại.")
        for mode in ("bang", "lines"):
            media.run(["python3", SC / "dung_kich_ban.py", kb, mode], cwd=ep.dir)
        ep.data["script"] = {"lint": r.stdout.strip().splitlines()[-1] if r.stdout.strip() else ""}
        print("Gửi Leo bang-duyet.md. Chưa thu giọng khi Leo chưa duyệt bảng.")

    # 4. giọng: chỉ chạy với bộ dựng tập 7
    def voice(self, ep, a):
        if self._moi(ep):
            return self._voice_moi(ep)
        if not (TAP7 / "thu.py").exists() and ep.data.get("sample_voice"):
            return self._voice_sample(ep)
        if not (TAP7 / "thu.py").exists():
            raise SystemExit("Thiếu bộ dựng tập 7 (templates/tap7/thu.py, ghep.py, giong.py, ref/E.wav). "
                             "Skill bản 2 dặn dừng ở đây, không dùng giọng Bing của bộ cũ. Leo cần gửi thư mục nguon-dung của tập 7.")
        if not ep.data.get("script_approved"):
            raise SystemExit("Leo chưa duyệt bảng kịch bản (episode.yaml: script_approved).")
        w = self._w(ep)
        media.run(["python3", "thu.py"], cwd=w)
        media.run(["python3", "ghep.py"], cwd=w)
        (ep.dir / "tts").mkdir(exist_ok=True)
        for f in ("timing.json", "lines.json"):
            shutil.copy(w / f, ep.dir / "tts" / f)
        kb = ep.dir / "kich-ban.yaml"
        if kb.exists():
            media.run(["python3", SC / "dung_kich_ban.py", kb, "canh", ep.dir / "tts/timing.json"], cwd=ep.dir)

    def _voice_moi(self, ep):
        """Giọng theo skill bản 2: mỗi câu thu tới 5 lượt, máy nghe lại chọn lượt đúng chữ và có ngữ điệu, mốc chữ thật."""
        if not ep.data.get("script_approved"):
            raise SystemExit("Leo chưa duyệt bảng kịch bản (episode.yaml: script_approved).")
        py = core.env_dir() / self.ch.name / "vn/bin/python"
        if not py.exists():
            raise SystemExit("Chưa cài venv giọng: python3 -m studio setup san-dinh")
        w = self._w(ep)
        env = {**os.environ, "HF_HUB_DISABLE_XET": "1"}
        media.run([py, "giong.py"], cwd=w, env=env)      # giọng riêng (em bé...) là giọng tổng hợp, tạo lại, không để trong repo
        media.run([py, "thu.py"], cwd=w, env=env)
        media.run([py, "ghep.py"], cwd=w)          # ghep.py nhập thu.py (cần vieneu, pyworld) nên chạy trong venv giọng
        (ep.dir / "tts").mkdir(exist_ok=True)
        shutil.copy(w / "timing.json", ep.dir / "tts/timing.json")
        T = json.load(open(w / "timing.json"))
        bad = []
        for f in sorted((w / "take").glob("*.json")):
            j = json.load(open(f))
            if j.get("e"):
                bad.append(f"{f.stem}: {j['e']} chữ lệch, máy nghe: {j.get('h', '')}")
        ep.data["voice"] = {"duration": round(T["duration"], 1), "lines": len(T["lines"]), "asr_flags": bad[:20]}

    def _voice_sample(self, ep):
        """Bản mẫu khi chưa có bộ tập 7: giọng VieNeu có sẵn theo voices.yaml (sample_voices). Không để đăng."""
        vmap = yaml.safe_load((HERE / "voices/voices.yaml").read_text(encoding="utf-8"))["sample_voices"]
        py = core.env_dir() / self.ch.name / "vn/bin/python"
        if not py.exists():
            raise SystemExit("Chưa cài venv giọng: python3 -m studio setup san-dinh")
        media.run([py, SC / "vieneu_mau.py", ep.dir / "lines.json", json.dumps(vmap, ensure_ascii=False), ep.dir / "tts"])
        ep.data["voice_note"] = "giọng tạm VieNeu (không phải bộ tập 7, em bé chưa dùng ref/E.wav): chỉ là bản mẫu, không đăng"

    def _timing(self, ep):
        for p in (ep.dir / "tts/timing.json", ep.dir / "timing.json"):
            if p.exists():
                return p
        raise SystemExit("Chưa có timing.json: chạy bước giọng trước.")

    # 5. nháp: lưới 24 khung từ film.py của tập
    def draft(self, ep, a):
        if not self._moi(ep) and not (ep.dir / "film.py").exists():   # tập kiểu mới: film.py nằm trong bộ dựng, cảnh ở canh.py
            raise SystemExit("Tập chưa có film.py (viết cảnh theo references/dung.md).")
        dur = json.load(open(self._timing(ep)))["duration"]
        w = self._w(ep)
        if not (w / "timing.json").exists():
            shutil.copy(self._timing(ep), w / "timing.json")
        n = getattr(a, "n", 24) or 24
        ts = [f"{0.5 + i * (dur - 1) / (n - 1):.1f}" for i in range(n)]
        media.run(["python3", "film.py", "s", "luoi.jpg", *ts], cwd=w)
        ep.out.mkdir(exist_ok=True)
        shutil.copy(w / "luoi.jpg", ep.out / "luoi.jpg")
        print("Ảnh ghép để soát:", ep.out / "luoi.jpg")

    # 6. dựng bản đầy đủ bằng build.sh (nhạc tự soạn music.py, hai nửa chạy song song)
    def render(self, ep, a):
        if self._moi(ep):
            return self._render_moi(ep)
        self._timing(ep)
        name = ep.data.get("name") or ep.id
        w = self._w(ep)
        media.run(["bash", "build.sh", name], cwd=w)
        ep.out.mkdir(exist_ok=True)
        shutil.copy(w / f"{name}_gui.mp4", ep.out / f"{name}.mp4")
        if (w / "mix.wav").exists():
            shutil.copy(w / "mix.wav", ep.out / "mix.wav")
        info = media.probe(ep.out / f"{name}.mp4")
        info.update(media.loudness(ep.out / f"{name}.mp4"))
        ep.data["render"] = {"file": f"out/{name}.mp4", **info}

    def _render_moi(self, ep):
        """Dựng như skill: nhạc ngũ cung, 4 phần song song, rồi ảnh bìa, phụ đề, video ngắn dọc."""
        self._timing(ep)
        w = self._w(ep)
        if not (w / "nar.raw").exists():
            if not (w / "take").exists():
                raise SystemExit("Chưa có các câu đã thu (take/): chạy bước giọng trước.")
            media.run([core.env_dir() / self.ch.name / "vn/bin/python", "ghep.py"], cwd=w)
        name = ep.data.get("name") or ep.id
        media.run(["python3", "music.py"], cwd=w)
        media.run(["bash", "xuat.sh", name], cwd=w)
        ep.out.mkdir(exist_ok=True)
        shutil.copy(w / f"{name}.mp4", ep.out / f"{name}.mp4")
        shutil.copy(w / "mix.wav", ep.out / "mix.wav")
        if (w / "thumb.py").exists():
            media.run(["python3", "thumb.py"], cwd=w)
            th = sorted(w.glob("*thumbnail.jpg"))
            if th:
                shutil.copy(th[0], ep.out / "thumbnail.jpg")
        media.run(["python3", "srt.py", "timing.json", "phu-de.srt"], cwd=w)
        shutil.copy(w / "phu-de.srt", ep.out / "phu-de.srt")
        if (w / "ngan.sh").exists():
            media.run(["bash", "ngan.sh"], cwd=w)
            nd = sorted(w.glob("*ngan-doc.mp4"))
            if nd:
                shutil.copy(nd[0], ep.out / "ngan-doc.mp4")
        info = media.probe(ep.out / f"{name}.mp4")
        info.update(media.loudness(ep.out / f"{name}.mp4"))
        ep.data["render"] = {"file": f"out/{name}.mp4", "engine": "skill bản 2 (bo-dung-moi)", **info}

    # 7. đóng gói 5 file
    def pack(self, ep, a):
        ep.require("rendered")
        P = self.ch.presets
        name = ep.data.get("name") or ep.id
        video = ep.out / f"{name}.mp4"
        info = media.probe(video)
        info.update(media.loudness(video))
        post = ep.data.get("post") or {}
        pk = ep.out / "pack"
        shutil.rmtree(pk, ignore_errors=True)
        pk.mkdir(parents=True)
        tap = ep.data.get("tap", 0)
        base = ep.data.get("name") or P["naming"].format(tap=tap, slug=ep.id.split("_", 1)[-1])
        issues = []
        m = P["master"]
        if (info["width"], info["height"]) != (m["width"], m["height"]):
            issues.append(f"khổ {info['width']}x{info['height']}, cần {m['width']}x{m['height']}")
        if info.get("lufs") is not None and abs(info["lufs"] - m["lufs"]) > m["lufs_tol"]:
            issues.append(f"âm lượng {info['lufs']} LUFS, cần {m['lufs']}±{m['lufs_tol']}")
        shutil.copy(video, pk / f"{base}.mp4")
        tm = self._timing(ep)
        L = json.load(open(tm))["lines"]
        if (ep.out / "phu-de.srt").exists():
            shutil.copy(ep.out / "phu-de.srt", pk / f"{base}_phu-de.srt")
        else:
            media.srt_from_cues([(l["start"], l["end"], l["text"]) for l in L], pk / f"{base}_phu-de.srt",
                                end_limit=info["duration"])
        for f, label in ((f"{base}_thumbnail.jpg", "thumbnail"), (f"{base}_ngan-doc.mp4", "video ngắn dọc")):
            src = ep.out / f.replace(base, "x").replace("x_", "")
            if src.exists():
                shutil.copy(src, pk / f)
            elif label == "thumbnail":   # video ngắn dọc chỉ làm khi Leo gọi (25/12/2026)
                issues.append(f"thiếu {label}: đặt out/{f.replace(base + '_', '')} (bộ thumbnail và bộ ngắn dọc chưa có trong repo)")
        chuong = ""
        if (ep.dir / "kich-ban.yaml").exists():
            subprocess.run(["python3", SC / "dung_kich_ban.py", ep.dir / "kich-ban.yaml", "chuong", tm], cwd=ep.out,
                           capture_output=True)
            if (ep.out / "chuong.txt").exists():
                chuong = (ep.out / "chuong.txt").read_text(encoding="utf-8").strip()
        for f in P["required_post_fields"]:
            if not post.get(f):
                issues.append(f"thiếu post.{f} trong episode.yaml")
        if post.get("made_for_kids") is None:
            issues.append("Leo chưa chọn mục 'dành cho trẻ em' (post.made_for_kids)")
        titles = post.get("titles") or []
        desc = "\n\n".join(x for x in [post.get("invite"), chuong, "Nguồn tham khảo:\n" + "\n".join(
            f"- {s}" for s in post.get("sources") or []), self.ch.cfg["post_common"]["note"],
            self.ch.cfg["post_common"]["series_line"], " ".join(post.get("hashtags") or [])] if x)
        doc = {"episode": ep.id, "channel": self.ch.name, "status": "CHỜ DUYỆT, CHƯA ĐĂNG", "video": info,
               "files": {"video": f"{base}.mp4", "srt": f"{base}_phu-de.srt", "thumbnail": f"{base}_thumbnail.jpg",
                         "short": f"{base}_ngan-doc.mp4"},
               "targets": {
                   "youtube": {"title": titles[0] if titles else None, "description": desc, "tags": post.get("tags") or [],
                               "category": "Education", "language": "vi", "made_for_kids": post.get("made_for_kids"),
                               "privacy": P["targets"]["youtube"]["privacy"], "synthetic_media": True,
                               "file": f"{base}.mp4", "thumbnail": f"{base}_thumbnail.jpg", "srt": f"{base}_phu-de.srt"},
                   "youtube_short": {"title": post.get("short_title"), "description": post.get("short_desc"),
                                     "file": f"{base}_ngan-doc.mp4", "privacy": P["targets"]["youtube"]["privacy"]},
                   "facebook": {"title": titles[0] if titles else None, "description": desc, "file": f"{base}.mp4"},
                   "tiktok": {"caption": f"{post.get('short_title') or ''} " + " ".join(post.get("hashtags") or []),
                              "file": f"{base}_ngan-doc.mp4"}},
               "issues": issues}
        (pk / "post.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2), encoding="utf-8")
        md = [f"# {base}: nội dung đăng\n", "Trạng thái: **CHỜ DUYỆT, CHƯA ĐĂNG.**\n"]
        if issues:
            md += ["## Cần sửa trước khi duyệt", *[f"- {i}" for i in issues], ""]
        md += ["## Tiêu đề", *[f"{i}. {t} ({len(t)} ký tự)" for i, t in enumerate(titles, 1)], "",
               "## Mô tả", "```text", desc, "```", "", "## Thẻ", ", ".join(post.get("tags") or []), "",
               "## Cài đặt tải lên", f"- Danh mục Giáo dục, tiếng Việt, thumbnail {base}_thumbnail.jpg, phụ đề {base}_phu-de.srt",
               f"- Dành cho trẻ em: {post.get('made_for_kids')} (chọn có thì mất bình luận, màn hình kết thúc, quảng cáo cá nhân hóa)",
               *(["", "## Video ngắn", "```text", f"{post.get('short_title')}\n{post.get('short_desc')}", "```"] if post.get("short_title") else []), "",
               "## Kiểm chứng (không dán lên YouTube)", *[(f"- {k.get('y')}: {k.get('muc')} ({k.get('nguon')})" if isinstance(k, dict) else f"- {k}") for k in post.get("verified") or ["(chưa ghi)"]]]
        (pk / f"{base}_noi-dung-dang.md").write_text("\n".join(md) + "\n", encoding="utf-8")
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

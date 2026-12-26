"""Lõi điều phối: tìm kênh, đọc/ghi trạng thái tập, ghi thời gian từng bước.

Không chứa gì riêng của kênh nào. Mỗi kênh tự lo template, giọng, dựng, xuất
trong channels/<kênh>/pipeline.py, theo cùng một giao diện (xem ChannelPipeline).
"""
from __future__ import annotations

import datetime as dt
import importlib.util
import os
import time
from contextlib import contextmanager
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CHANNELS = ROOT / "channels"

# Thứ tự trạng thái của một tập. Mỗi bước chỉ đẩy trạng thái lên, không lùi.
STAGES = ["idea", "script", "voiced", "drafted", "rendered", "packed", "approved", "published"]


def now() -> str:
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=7))).isoformat(timespec="seconds")


def env_dir() -> Path:
    """Nơi cài môi trường chạy (venv, node_modules, trình duyệt). Không nằm trong git."""
    return Path(os.environ.get("STUDIO_ENV", Path.home() / "studio-env")).expanduser()


def work_dir(channel: str) -> Path:
    return Path(os.environ.get("STUDIO_WORK", ROOT / ".work")).expanduser() / channel


class Channel:
    def __init__(self, name: str):
        self.name = name
        self.dir = CHANNELS / name
        if not (self.dir / "channel.yaml").exists():
            raise SystemExit(f"Không có kênh '{name}'. Các kênh: {', '.join(list_channels())}")
        self.cfg = yaml.safe_load((self.dir / "channel.yaml").read_text(encoding="utf-8"))
        self.presets = yaml.safe_load((self.dir / "export" / "presets.yaml").read_text(encoding="utf-8"))
        self.episodes_dir = self.dir / "episodes"
        self._pipe = None

    @property
    def pipeline(self):
        if self._pipe is None:
            p = self.dir / "pipeline.py"
            spec = importlib.util.spec_from_file_location(f"channel_{self.name.replace('-', '_')}", p)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            self._pipe = mod.Pipeline(self)
        return self._pipe

    def episode(self, ep_id: str) -> "Episode":
        d = self.episodes_dir / ep_id
        if not d.is_dir():
            cands = [x.name for x in self.episodes_dir.iterdir() if x.is_dir() and x.name.startswith(ep_id)]
            if len(cands) == 1:
                d = self.episodes_dir / cands[0]
            else:
                raise SystemExit(f"Không thấy tập '{ep_id}' trong kênh {self.name}" + (f" (trùng: {cands})" if cands else ""))
        return Episode(self, d)

    def episodes(self):
        return [Episode(self, d) for d in sorted(self.episodes_dir.iterdir()) if (d / "episode.yaml").exists()]


def list_channels():
    return sorted(d.name for d in CHANNELS.iterdir() if (d / "channel.yaml").exists())


class Episode:
    def __init__(self, channel: Channel, d: Path):
        self.ch = channel
        self.dir = d
        self.id = d.name
        self.file = d / "episode.yaml"
        self.data = yaml.safe_load(self.file.read_text(encoding="utf-8")) if self.file.exists() else {}
        self.out = d / "out"

    def save(self):
        self.file.write_text(yaml.safe_dump(self.data, allow_unicode=True, sort_keys=False, width=110), encoding="utf-8")

    @property
    def status(self) -> str:
        return self.data.get("status", "idea")

    def advance(self, stage: str):
        """Đẩy trạng thái lên `stage` nếu đang thấp hơn."""
        if STAGES.index(stage) > STAGES.index(self.status):
            self.data["status"] = stage

    def require(self, stage: str, why: str = ""):
        if STAGES.index(self.status) < STAGES.index(stage):
            raise SystemExit(f"Tập {self.id} đang ở '{self.status}', cần tới '{stage}' trước. {why}".strip())

    @contextmanager
    def step(self, name: str, **info):
        """Ghi giờ bắt đầu, kết thúc, số giây của một bước vào episode.yaml."""
        rec = {"step": name, "start": now(), **info}
        t0 = time.time()
        ok = False
        try:
            yield rec
            ok = True
        finally:
            rec["sec"] = round(time.time() - t0, 1)
            rec["ok"] = ok
            self.data.setdefault("log", []).append(rec)
            self.save()

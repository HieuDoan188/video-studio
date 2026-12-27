"""Agent săn trend, phần lấy số liệu: video nổi bật 7 ngày qua theo từ khóa của từng kênh.

Chạy: YOUTUBE_API_KEY=... python3 -m studio.agents.trend [số_ngày]
Ra: agents/trend/<ngày>.json. Chỉ đọc số liệu công khai (search.list + videos.list), không đăng gì.
Từ khóa lấy ở channels/<kênh>/channel.yaml, mục trend_keywords. Hạn mức: mỗi từ khóa ~101 đơn vị/10.000 mỗi ngày.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import sys
import urllib.parse
import urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
API = "https://www.googleapis.com/youtube/v3/"


def get(path, **q):
    q["key"] = os.environ["YOUTUBE_API_KEY"]
    with urllib.request.urlopen(API + path + "?" + urllib.parse.urlencode(q), timeout=30) as r:
        return json.load(r)


def run(days=7):
    if not os.environ.get("YOUTUBE_API_KEY"):
        print("Chưa có YOUTUBE_API_KEY: bỏ qua, agent dùng kế hoạch chủ đề của kênh.")
        return None
    now = dt.datetime.now(dt.timezone.utc)
    after = (now - dt.timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")
    out = {"ngay": now.strftime("%Y-%m-%d"), "so_ngay": days, "kenh": {}}
    for yml in sorted(ROOT.glob("channels/*/channel.yaml")):
        cfg = yaml.safe_load(yml.read_text(encoding="utf-8"))
        kws = cfg.get("trend_keywords") or []
        rows = []
        for kw in kws:
            s = get("search", part="snippet", q=kw, type="video", order="viewCount", publishedAfter=after,
                    regionCode="VN", relevanceLanguage="vi", maxResults=10)
            ids = [i["id"]["videoId"] for i in s.get("items", [])]
            if not ids:
                continue
            v = get("videos", part="snippet,statistics,contentDetails", id=",".join(ids))
            for i in v.get("items", []):
                pub = dt.datetime.fromisoformat(i["snippet"]["publishedAt"].replace("Z", "+00:00"))
                age = max((now - pub).total_seconds() / 86400, .5)
                views = int(i["statistics"].get("viewCount", 0))
                rows.append({"tu_khoa": kw, "id": i["id"], "tieu_de": i["snippet"]["title"],
                             "kenh": i["snippet"]["channelTitle"], "luot_xem": views,
                             "xem_moi_ngay": round(views / age), "thoi_luong": i["contentDetails"]["duration"]})
        rows.sort(key=lambda r: -r["xem_moi_ngay"])
        out["kenh"][yml.parent.name] = rows[:30]
    d = ROOT / "agents/trend"
    d.mkdir(parents=True, exist_ok=True)
    p = d / f"{out['ngay']}.json"
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("Đã ghi", p)
    return p


if __name__ == "__main__":
    run(int(sys.argv[1]) if len(sys.argv) > 1 else 7)

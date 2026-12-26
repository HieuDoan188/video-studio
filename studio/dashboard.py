"""Bảng điều khiển tĩnh: mỗi kênh một khối, mỗi tập một dòng đi qua các bước. python3 -m studio dashboard [thư mục ra]

Trang chỉ đọc. Nút "Dựng", "Duyệt", "Đăng" mở trang Run workflow trên GitHub, nơi chỉ người có quyền ghi repo bấm chạy được.
"""
from __future__ import annotations

import html
import os
import statistics
from pathlib import Path

from . import core

STEP_VI = {"idea": "Ý tưởng", "script": "Kịch bản", "voiced": "Giọng", "drafted": "Nháp", "rendered": "Dựng",
           "packed": "Đóng gói", "approved": "Duyệt", "published": "Đăng"}


def _esc(x) -> str:
    return html.escape("" if x is None else str(x))


def build(out_dir: Path):
    repo = os.environ.get("GITHUB_REPOSITORY", "HieuDoan188/video-studio")
    gh = f"https://github.com/{repo}"
    wf = lambda f: f"{gh}/actions/workflows/{f}"
    blocks, stamp = [], core.now()
    for name in core.list_channels():
        ch = core.Channel(name)
        rows, durs = [], {}
        for ep in ch.episodes():
            d = ep.data
            for rec in d.get("log") or []:
                if rec.get("ok"):
                    durs.setdefault(rec["step"], []).append(rec.get("sec", 0))
            idx = core.STAGES.index(ep.status)
            bar = "".join(f'<span class="s {"on" if i <= idx else ""}" title="{STEP_VI[s]}"></span>'
                          for i, s in enumerate(core.STAGES))
            issues = (d.get("pack") or {}).get("issues") or []
            appr = d.get("approved") or {}
            pub = ", ".join(d.get("published") or {}) or "-"
            last = (d.get("log") or [{}])[-1]
            note = d.get("note") or ""
            ref = ' <span class="tag">mẫu</span>' if d.get("reference") else ""
            rows.append(
                f"<tr><td><a href='{gh}/tree/main/channels/{name}/episodes/{ep.id}'>{_esc(ep.id)}</a>{ref}"
                f"<div class='t'>{_esc(d.get('title'))}</div>{f'<div class=n>{_esc(note)}</div>' if note else ''}</td>"
                f"<td><div class='bar'>{bar}</div><div class='st'>{STEP_VI.get(ep.status, ep.status)}</div></td>"
                f"<td>{_esc(last.get('step', '-'))} {('%.0fs' % last['sec']) if last.get('sec') else ''}</td>"
                f"<td class='{'bad' if issues else ''}'>{'<br>'.join(_esc(i) for i in issues) or '-'}</td>"
                f"<td>{_esc(appr.get('by', '-'))}<div class='n'>{_esc(appr.get('at', ''))}</div></td><td>{_esc(pub)}</td></tr>")
        avg = " · ".join(f"{k}: {statistics.mean(v) / 60:.1f} phút" for k, v in durs.items()) or "chưa có số đo"
        gaps = "".join(f"<li>{_esc(g)}</li>" for g in ch.cfg.get("gaps") or [])
        blocks.append(f"""
<section><h2>{_esc(ch.cfg.get('title'))} <small>{_esc(ch.cfg.get('format', {}).get('aspect'))} · {_esc(', '.join(ch.cfg.get('platforms', [])))}</small></h2>
<p class="n">Thời gian trung bình mỗi bước: {_esc(avg)}</p>
{f'<details><summary>Còn thiếu để kênh chạy đủ</summary><ul>{gaps}</ul></details>' if gaps else ''}
<table><thead><tr><th>Tập</th><th>Tiến độ</th><th>Bước cuối</th><th>Lỗi gói đăng</th><th>Duyệt</th><th>Đã gửi đăng</th></tr></thead>
<tbody>{''.join(rows) or '<tr><td colspan=6>Chưa có tập</td></tr>'}</tbody></table></section>""")
    page = f"""<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>video-studio: bảng điều khiển</title>
<meta name="claude:search" content="Bảng điều khiển quy trình video của ba kênh: mỗi tập một dòng với tám bước từ ý tưởng tới đăng, lỗi gói đăng, người duyệt và nơi đã gửi đăng. Có nút mở các workflow dựng, duyệt, đăng trên GitHub. Giao diện bảng sáng tối, giống trang theo dõi tiến độ sản xuất."><style>
:root{{color-scheme:light dark;--fg:#1c2430;--mut:#667085;--bg:#f7f8fa;--card:#fff;--line:#e3e6ea;--on:#1f9d66;--bad:#c2410c}}
@media(prefers-color-scheme:dark){{:root{{--fg:#e6e9ee;--mut:#9aa4b2;--bg:#0f141a;--card:#161d25;--line:#26303b;--on:#34c38f;--bad:#fb923c}}}}
body{{font:15px/1.45 system-ui,sans-serif;margin:0;background:var(--bg);color:var(--fg)}}
header{{padding:20px 24px;border-bottom:1px solid var(--line)}}h1{{font-size:20px;margin:0 0 6px}}
.btn{{display:inline-block;margin:6px 8px 0 0;padding:7px 12px;border:1px solid var(--line);border-radius:8px;color:inherit;text-decoration:none;background:var(--card)}}
main{{padding:8px 24px 40px;max-width:1200px}}section{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px;margin:18px 0}}
h2{{font-size:17px;margin:4px 0}}h2 small{{color:var(--mut);font-weight:400}}table{{width:100%;border-collapse:collapse;margin-top:8px}}
th,td{{text-align:left;padding:8px 6px;border-top:1px solid var(--line);vertical-align:top}}th{{font-size:12px;color:var(--mut);font-weight:600}}
.t{{font-weight:600}}.n{{color:var(--mut);font-size:12.5px}}.bad{{color:var(--bad);font-size:13px}}a{{color:inherit}}
.bar{{display:flex;gap:3px}}.s{{width:16px;height:8px;border-radius:3px;background:var(--line)}}.s.on{{background:var(--on)}}.st{{font-size:12.5px;margin-top:3px}}
.tag{{font-size:11px;border:1px solid var(--line);border-radius:6px;padding:0 5px;color:var(--mut)}}details{{margin:6px 0;color:var(--mut);font-size:13.5px}}
</style></head><body><header><h1>video-studio · bảng điều khiển</h1>
<div class="n">Cập nhật {stamp}. Tám bước: {' → '.join(STEP_VI.values())}. Không bài nào được đăng khi chưa có duyệt của Leo.</div>
<a class="btn" href="{wf('studio-run.yml')}">Dựng một tập</a><a class="btn" href="{wf('approve.yml')}">Duyệt một tập</a>
<a class="btn" href="{wf('publish.yml')}">Đăng một tập</a><a class="btn" href="{gh}/actions">Các lần chạy và tệp đầu ra</a></header>
<main>{''.join(blocks)}</main></body></html>"""
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "index.html").write_text(page, encoding="utf-8")
    return out_dir / "index.html"

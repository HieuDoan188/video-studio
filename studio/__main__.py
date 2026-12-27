"""studio: app điều phối quy trình video, từ ý tưởng tới xuất bản.

  python3 -m studio channels                      các kênh có trong repo
  python3 -m studio status [kênh]                 bảng các tập và bước đang tới
  python3 -m studio new <kênh> <slug> --title "..." [--group TS]
  python3 -m studio setup <kênh>                  cài môi trường chạy của kênh (một lần mỗi máy)
  python3 -m studio script|voice|draft|render|pack <kênh> <tập> [tuỳ chọn]
  python3 -m studio run <kênh> <tập> --to pack    chạy nối các bước còn thiếu
  python3 -m studio check <kênh> <tập>            tự soát SEO và thumbnail của gói đăng (out/pack/kiem-tra.md)
  python3 -m studio approve <kênh> <tập> --by "Leo" --note "..."   CHỈ khi Leo viết "duyệt" cho đúng tập đó
  python3 -m studio approve-script <kênh> <tập> --by Leo         CHỈ khi Leo duyệt lời của đúng tập đó
  python3 -m studio fix-line <kênh> <tập> <mã câu> --text "..."   sửa một câu lời, bỏ dấu duyệt lời
  python3 -m studio payload <kênh> <tập> <nền tảng>               JSON cho luồng đăng Zapier (cần đã duyệt)
  python3 -m studio published <kênh> <tập> <nền tảng> <link>      ghi lại link bài đã đăng
  python3 -m studio dashboard [docs]              tạo bảng điều khiển docs/index.html
  python3 -m studio webapp [site]                 tạo app web (index.html + data.json)
"""
from __future__ import annotations

import argparse
import json
import sys

from . import core

STEP_ORDER = ["script", "voice", "draft", "render", "pack"]
STEP_STATUS = {"script": "script", "voice": "voiced", "draft": "drafted", "render": "rendered", "pack": "packed"}


def cmd_channels(a):
    for c in core.list_channels():
        ch = core.Channel(c)
        print(f"{c:12} {ch.cfg.get('title', '')}  ({len(ch.episodes())} tập)")


def cmd_status(a):
    for c in ([a.channel] if a.channel else core.list_channels()):
        ch = core.Channel(c)
        print(f"\n== {c}: {ch.cfg.get('title', '')}")
        for ep in ch.episodes():
            last = (ep.data.get("log") or [{}])[-1]
            pub = ", ".join(ep.data.get("published", {}) or {}) or "-"
            print(f"  {ep.id:28} {ep.status:10} đăng: {pub:22} bước cuối: {last.get('step', '-')} {last.get('sec', '')}s")


def cmd_new(a):
    ch = core.Channel(a.channel)
    ep = ch.pipeline.new(a.slug, title=a.title, group=a.group)
    print("Tạo tập:", ep.dir)


def cmd_setup(a):
    core.Channel(a.channel).pipeline.setup()


def _do(ch, ep, step, a):
    fn = getattr(ch.pipeline, step, None)
    if fn is None:
        raise SystemExit(f"Kênh {ch.name} không có bước {step}.")
    with ep.step(step, **({"gs": a.gs} if step == "render" and getattr(a, "gs", None) else {})):
        fn(ep, a)
    ep.advance(STEP_STATUS[step])
    if step == "pack":                     # tự soát SEO và thumbnail ngay sau khi đóng gói; lỗi ghi vào tập, không dừng
        from .lib import kiemtra
        try:
            r = kiemtra.run(ep)
            ep.data["check"] = {"ok": r["ok"], "items": [f"{i['muc']} ({i['noi']}): {i['viec']}" for i in r["items"]]}
            print("Tự soát:", "đạt" if r["ok"] else "có lỗi chặn duyệt", *ep.data["check"]["items"], sep="\n  ")
        except SystemExit as e:
            print("Tự soát bỏ qua:", e)
    ep.save()


def cmd_step(a):
    ch = core.Channel(a.channel)
    _do(ch, ch.episode(a.episode), a.cmd, a)


def cmd_run(a):
    ch = core.Channel(a.channel)
    ep = ch.episode(a.episode)
    stop = STEP_ORDER.index(a.to)
    for s in STEP_ORDER[: stop + 1]:
        if not hasattr(ch.pipeline, s):
            continue
        if core.STAGES.index(ep.status) >= core.STAGES.index(STEP_STATUS[s]) and not a.force:
            print(f"bỏ qua {s}: đã xong")
            continue
        _do(ch, ep, s, a)


def cmd_approve(a):
    ch = core.Channel(a.channel)
    ep = ch.episode(a.episode)
    ep.require("packed", "Duyệt bản đã đóng gói, không duyệt bản nháp.")
    issues = (ep.data.get("pack") or {}).get("issues") or []
    if issues and not a.force:
        raise SystemExit("Gói đăng còn lỗi, sửa rồi đóng gói lại trước khi ghi duyệt:\n  - " + "\n  - ".join(issues))
    ep.data["approved"] = {"by": a.by, "at": core.now(), "note": a.note}
    ep.advance("approved")
    ep.save()
    print(f"Đã ghi duyệt cho {ep.id}.")


def cmd_approve_script(a):
    ch = core.Channel(a.channel)
    ep = ch.episode(a.episode)
    if not (ep.dir / "lines.json").exists():
        raise SystemExit("Tập chưa có lines.json: chưa có lời để duyệt.")
    ep.data["script_approved"] = {"by": a.by, "at": core.now(), "note": a.note}
    ep.save()
    print(f"Đã ghi duyệt lời cho {ep.id}.")


def cmd_fix_line(a):
    """Sửa một câu lời theo mã câu (trường k). Sửa cả kich-ban.yaml nếu tập có, rồi bỏ dấu duyệt lời."""
    ch = core.Channel(a.channel)
    ep = ch.episode(a.episode)
    text = " ".join(a.text.split())
    if not text or len(text) > 400 or "<" in text:
        raise SystemExit("Câu mới trống, quá dài hoặc có ký tự <.")
    lp = ep.dir / "lines.json"
    L = json.loads(lp.read_text(encoding="utf-8"))
    hit = [l for l in L if l.get("k") == a.key]
    if not hit:
        raise SystemExit(f"Không có câu mã {a.key}.")
    hit[0]["text"] = text
    lp.write_text(json.dumps(L, ensure_ascii=False, indent=0), encoding="utf-8")
    kb = ep.dir / "kich-ban.yaml"
    if kb.exists():
        import yaml
        d = yaml.safe_load(kb.read_text(encoding="utf-8"))
        for h in d.get("hoi") or []:
            for n in h.get("nhip_dung") or []:
                if n.get("k") == a.key:
                    n["text"] = text
        kb.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=160), encoding="utf-8")
    ep.data["script_approved"] = None
    ep.data.setdefault("log_fix", []).append({"k": a.key, "at": core.now()})
    ep.save()
    print(f"Đã sửa câu {a.key}. Lời cần duyệt lại.")


def cmd_check(a):
    from .lib import kiemtra
    ep = core.Channel(a.channel).episode(a.episode)
    r = kiemtra.run(ep)
    for i in r["items"]:
        print(f"{i['muc']:9} {i['noi']:14} {i['viec']}")
    print("ĐẠT" if r["ok"] else "CÓ LỖI CHẶN DUYỆT")
    if not r["ok"]:
        sys.exit(2)


def cmd_payload(a):
    ch = core.Channel(a.channel)
    ep = ch.episode(a.episode)
    if not ep.data.get("approved"):
        raise SystemExit(f"Tập {ep.id} chưa có duyệt của Leo. Không tạo dữ liệu đăng.")
    print(json.dumps(ch.pipeline.payload(ep, a.platform), ensure_ascii=False, indent=2))


def cmd_published(a):
    ch = core.Channel(a.channel)
    ep = ch.episode(a.episode)
    ep.data.setdefault("published", {})[a.platform] = {"url": a.url, "at": core.now()}
    if set(ep.data["published"]) >= set(ch.cfg.get("platforms", [])):
        ep.advance("published")
    ep.save()
    print("Đã ghi.")


def cmd_webapp(a):
    from pathlib import Path
    from . import webapp
    print("Đã tạo", webapp.build(Path(a.out)))


def cmd_dashboard(a):
    from pathlib import Path
    from . import dashboard
    print("Đã tạo", dashboard.build(Path(a.out)))


def main(argv=None):
    p = argparse.ArgumentParser(prog="studio", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    sp.add_parser("channels").set_defaults(f=cmd_channels)
    s = sp.add_parser("status"); s.add_argument("channel", nargs="?"); s.set_defaults(f=cmd_status)
    s = sp.add_parser("new"); s.add_argument("channel"); s.add_argument("slug")
    s.add_argument("--title", required=True); s.add_argument("--group"); s.set_defaults(f=cmd_new)
    s = sp.add_parser("setup"); s.add_argument("channel"); s.set_defaults(f=cmd_setup)
    for name in STEP_ORDER:
        s = sp.add_parser(name); s.add_argument("channel"); s.add_argument("episode")
        s.add_argument("--gs", type=float, help="độ nét khi dựng (TGTN: 1 = đầy đủ, 0.7 = nhanh hơn)")
        s.add_argument("--redo", help="giọng: đọc lại các đoạn, vd 3_0,5_1")
        s.add_argument("--n", type=int, default=24, help="nháp: số khung xem thử")
        s.set_defaults(f=cmd_step)
    s = sp.add_parser("run"); s.add_argument("channel"); s.add_argument("episode")
    s.add_argument("--to", choices=STEP_ORDER, default="pack"); s.add_argument("--gs", type=float)
    s.add_argument("--redo"); s.add_argument("--n", type=int, default=24); s.add_argument("--force", action="store_true")
    s.set_defaults(f=cmd_run)
    s = sp.add_parser("check"); s.add_argument("channel"); s.add_argument("episode"); s.set_defaults(f=cmd_check)
    s = sp.add_parser("approve"); s.add_argument("channel"); s.add_argument("episode")
    s.add_argument("--by", required=True); s.add_argument("--note", default="")
    s.add_argument("--force", action="store_true", help="ghi duyệt dù gói còn lỗi (chỉ khi Leo nói rõ)"); s.set_defaults(f=cmd_approve)
    s = sp.add_parser("approve-script"); s.add_argument("channel"); s.add_argument("episode")
    s.add_argument("--by", required=True); s.add_argument("--note", default=""); s.set_defaults(f=cmd_approve_script)
    s = sp.add_parser("fix-line"); s.add_argument("channel"); s.add_argument("episode"); s.add_argument("key")
    s.add_argument("--text", required=True); s.set_defaults(f=cmd_fix_line)
    s = sp.add_parser("payload"); s.add_argument("channel"); s.add_argument("episode"); s.add_argument("platform")
    s.set_defaults(f=cmd_payload)
    s = sp.add_parser("published"); s.add_argument("channel"); s.add_argument("episode"); s.add_argument("platform")
    s.add_argument("url"); s.set_defaults(f=cmd_published)
    s = sp.add_parser("webapp"); s.add_argument("out", nargs="?", default="site"); s.set_defaults(f=cmd_webapp)
    s = sp.add_parser("dashboard"); s.add_argument("out", nargs="?", default="docs"); s.set_defaults(f=cmd_dashboard)
    a = p.parse_args(argv)
    a.f(a)


if __name__ == "__main__":
    sys.exit(main())

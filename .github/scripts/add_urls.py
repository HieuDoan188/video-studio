"""Thêm đường dẫn tải file trên Release vào payload.json cho Zapier. python add_urls.py <tag> payload.json"""
import json, os, subprocess, sys

tag, path = sys.argv[1], sys.argv[2]
assets = json.loads(subprocess.check_output(["gh", "release", "view", tag, "--json", "assets"]))["assets"]
urls = {a["name"]: a["url"] for a in assets}
p = json.load(open(path, encoding="utf-8"))
p.update({"platform": os.environ.get("PF"), "channel": os.environ.get("CH"), "episode": os.environ.get("EP")})
p["file_url"] = urls.get(p.get("file"))
for k in ("thumbnail", "srt"):
    if p.get(k):
        p[k + "_url"] = urls.get(p[k])
if not p["file_url"]:
    sys.exit(f"Không thấy {p.get('file')} trên Release {tag}")
json.dump(p, open(path, "w", encoding="utf-8"), ensure_ascii=False)
print(json.dumps(p, ensure_ascii=False, indent=1))

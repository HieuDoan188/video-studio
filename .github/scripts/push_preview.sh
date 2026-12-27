#!/bin/bash
# Đưa bản xem trước của một tập lên nhánh `previews`: ảnh lưới, bìa, gói đăng, video 1080p (khổ gốc).
# Nhánh chỉ giữ một commit (không lưu lịch sử) để không phình to.
# bash push_preview.sh <kênh> <tập> <thư mục out>
set -e; CH=$1; EP=$2; OUT=$3; [ -d "$OUT" ] || { echo "không có $OUT"; exit 0; }
STAGE=$(mktemp -d)
cp "$OUT"/*.jpg "$OUT"/*.png "$OUT"/*.srt "$STAGE"/ 2>/dev/null || true
cp "$OUT"/pack/*.md "$OUT"/pack/post.json "$STAGE"/ 2>/dev/null || true
for v in "$OUT"/*.mp4; do
  [ -f "$v" ] || continue; b=$(basename "${v%.mp4}")
  if [ "$(stat -c%s "$v")" -lt 90000000 ]; then cp "$v" "$STAGE/$b.mp4"
  else ffmpeg -y -v error -i "$v" -c:v libx264 -preset faster -b:v 3000k -maxrate 4500k -bufsize 9000k -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "$STAGE/$b.mp4"; fi
done
for i in 1 2 3 4 5; do
  W=$(mktemp -d)
  if git fetch -q --depth 1 origin previews 2>/dev/null; then L=$(git rev-parse FETCH_HEAD); git worktree add -q --detach "$W" FETCH_HEAD
  else L=""; git worktree add -q --detach "$W"; (cd "$W" && git rm -rqf . >/dev/null); fi
  D="$W/$CH/$EP"; rm -rf "$D"; mkdir -p "$D"; cp "$STAGE"/* "$D"/ 2>/dev/null || true
  (cd "$W" && git add -A && T=$(git write-tree) && C=$(git -c user.name=studio-bot -c user.email=studio-bot@users.noreply.github.com commit-tree "$T" -m "xem trước $CH $EP") && git push -q --force-with-lease="refs/heads/previews:$L" origin "$C:refs/heads/previews") && { git worktree remove --force "$W"; exit 0; }
  git worktree remove --force "$W"; sleep $((i*7))
done; exit 1

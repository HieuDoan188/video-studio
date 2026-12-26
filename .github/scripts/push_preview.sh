#!/bin/bash
# Đưa bản xem trước nhẹ của một tập lên nhánh `previews` để soát nhanh (ảnh lưới, ảnh soát, bìa, video 480p, gói đăng .md).
# bash push_preview.sh <kênh> <tập> <thư mục out>
set -e; CH=$1; EP=$2; OUT=$3; [ -d "$OUT" ] || { echo "không có $OUT"; exit 0; }
W=$(mktemp -d); git fetch -q origin previews 2>/dev/null && git worktree add -q "$W" origin/previews || { git worktree add -q --detach "$W"; (cd "$W" && git checkout -q --orphan previews && git rm -rqf . ); }
D="$W/$CH/$EP"; rm -rf "$D"; mkdir -p "$D"
cp "$OUT"/*.jpg "$OUT"/*.png "$D"/ 2>/dev/null || true
cp "$OUT"/pack/*.md "$OUT"/pack/post.json "$D"/ 2>/dev/null || true
for v in "$OUT"/*.mp4; do [ -f "$v" ] && ffmpeg -y -v error -i "$v" -vf "scale=-2:480" -c:v libx264 -crf 31 -preset veryfast -c:a aac -b:a 96k "$D/$(basename "${v%.mp4}")_480p.mp4"; done
cd "$W"; git add -A; git -c user.name=studio-bot -c user.email=studio-bot@users.noreply.github.com commit -qm "xem trước $CH $EP" || exit 0
for i in 1 2 3 4; do git push -q origin HEAD:previews && exit 0; sleep $((i*5)); git pull -q --rebase origin previews; done; exit 1

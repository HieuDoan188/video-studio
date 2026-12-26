#!/usr/bin/env bash
# Dùng: bash setup.sh <thư mục làm việc>  — dựng dự án Remotion từ khuôn, cài thư viện, chép phông.
set -e
D=$1; T=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$D/public" "$D/src/data"; cp -r "$T"/{package.json,remotion.config.ts,tsconfig.json,stills.mjs} "$D/"; cp "$T"/src/*.ts* "$D/src/"
cp "/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf" "$D/public/Montserrat.ttf"
cp /usr/share/fonts/opentype/inter/Inter-SemiBold.otf "$D/public/Inter.otf"; cp "$T/grain.png" "$D/public/grain.png"
cd "$D" && npm install --no-audit --no-fund 2>&1 | tail -1
echo "OK. Không chạy 'remotion browser ensure' (remotion.media bị chặn): dùng Chrome headless có sẵn trong /opt/pw-browsers."

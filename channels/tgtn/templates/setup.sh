# bash three_template/setup.sh <thư mục làm việc> <thư mục skill>
set -e; W=$1; K=$2; mkdir -p "$W"/{music,sfx}; cp -r "$K"/three_template/* "$W"/; cp -r "$K"/scripts "$W"/; cd "$W"
(cd gl && npm i --no-audit --no-fund)
# TTFLoader mặc định tải opentype từ CDN bị chặn: trỏ về bản cài sẵn
sed -i -E "s#^import opentype from .*#import * as OT from '/node_modules/opentype.js/dist/opentype.module.js';const opentype=OT.default||OT;#" gl/node_modules/three/examples/jsm/loaders/TTFLoader.js
 python3 scripts/sfx.py sfx; ls sfx/whoosh.wav sfx/boom.wav
mkdir -p gl2; cp gl/mont.ttf gl2/; echo 'xong: 2D dùng gl/run2.mjs + fin2d.sh, 3D dùng gl/run.mjs + fin2.sh'

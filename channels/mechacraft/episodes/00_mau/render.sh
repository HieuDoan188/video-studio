#!/bin/bash
# Mẫu render.sh của một tập MechaCraft. Tập thật thay render_gears.py bằng cảnh Blender/Manim của mình.
# bash render.sh draft | final   (biến TIMING, NARRATION, TIMING_SHORT, NARRATION_SHORT, OUT do studio đặt)
set -e; OUT=${OUT:-out}; mkdir -p $OUT
dur(){ python3 -c "import json,sys;print(json.load(open('$1'))['duration']+1.2)" 2>/dev/null || echo 8; }
DL=$(dur "$TIMING"); DS=$(dur "$TIMING_SHORT")
A=; [ -f "$NARRATION" ] && A=$NARRATION; AS=; [ -f "$NARRATION_SHORT" ] && AS=$NARRATION_SHORT
if [ "$1" = draft ]; then python3 render_gears.py draft $OUT/luoi.jpg $DL; exit; fi
python3 render_gears.py long $OUT/long.mp4 $DL $A
python3 render_gears.py short $OUT/short.mp4 $DS $AS
python3 render_gears.py thumb $OUT/thumbnail.jpg

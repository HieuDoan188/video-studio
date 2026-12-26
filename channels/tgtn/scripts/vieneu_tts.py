#!/usr/bin/env python3
"""Bước 1: tạo giọng bằng VieNeu-TTS (CPU, khoảng bằng thời gian thật).
Dùng: vn/bin/python vieneu_tts.py lines.json OUTDIR [--redo 3_0,5_1]
Ra OUTDIR/seg/<câu>_<đoạn>.wav; đoạn không đổi thì bỏ qua. --redo: đọc lại đúng các đoạn bị báo nghi sai."""
import json,os,sys,hashlib,numpy as np
from vieneu import Vieneu
from vieneu_common import segs,speech,say_map
d=json.load(open(sys.argv[1]));out=sys.argv[2]+'/seg';os.makedirs(out,exist_ok=True)
redo=set(sys.argv[sys.argv.index('--redo')+1].split(',')) if '--redo' in sys.argv else set()
say=say_map(d);v=Vieneu()
for i,l in enumerate(d['lines']):
    for j,(c,x) in enumerate(segs(l['text'])):
        vo=d['narrator'] if c=='N' else d['cast'][c][1];t=speech(x,say);h=hashlib.md5((vo+t).encode()).hexdigest();f=f'{out}/{i:02d}_{j}'
        if f'{i}_{j}' not in redo and os.path.exists(f+'.md5') and open(f+'.md5').read()==h: continue
        v.save(np.asarray(v.infer(t,voice=vo)).squeeze(),f+'.wav');open(f+'.md5','w').write(h)
print('xong giọng')

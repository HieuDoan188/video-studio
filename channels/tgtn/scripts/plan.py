"""Tạo giọng trước, đo thời lượng, rồi xếp lịch cảnh khớp lời. python3 plan.py lines.json outdir timing.json narration.json"""
import sys, json, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pipeline as P
lines = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
P.tts_all(lines, out)
LEAD, GAP, TAIL, LAST_TAIL = .6, .4, .8, 2.6
SC = [0.0]; nar = []; cur = None; t = 0; starts = []
nsc = max(l['scene'] for l in lines) + 1
for s in range(nsc):
    ls = [(i, l) for i, l in enumerate(lines) if l['scene'] == s]
    t = LEAD + ls[0][1].get('pre', 0)
    for i, l in ls:
        d = P.dur(f'{out}/n{i:02d}.mp3')
        t += l.get('pre', 0) if i != ls[0][0] else 0
        nar.append({'scene': s, 'start': round(t, 2), 'end': round(t + d, 2), 'text': l['text']})
        t += d + GAP + l.get('post', 0)
    SC.append(round(SC[-1] + t - GAP + (LAST_TAIL if s == nsc - 1 else TAIL), 2))
json.dump({'SC': SC, 'lines': [(n['scene'], n['start'], n['end']) for n in nar]}, open(sys.argv[3], 'w'), ensure_ascii=False, indent=1)
json.dump(nar, open(sys.argv[4], 'w'), ensure_ascii=False, indent=1)
print('SC', SC, 'total', SC[-1])

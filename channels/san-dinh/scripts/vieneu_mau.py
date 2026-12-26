"""Giọng TẠM cho bản mẫu Sân Đình bằng VieNeu-TTS (giọng có sẵn), khi chưa có bộ dựng tập 7.
Không dùng để đăng: em bé chưa dùng giọng mẫu ref/E.wav đã duyệt. Mốc từng chữ chia theo độ dài chữ (gần đúng).
Dùng: vn/bin/python vieneu_mau.py lines.json '<json vai->giọng>' OUTDIR  -> OUTDIR/timing.json, OUTDIR/nar.raw"""
import json, os, sys, hashlib
import numpy as np, soundfile as sf
from vieneu import Vieneu

lines = json.load(open(sys.argv[1], encoding="utf-8")); V = json.loads(sys.argv[2]); out = sys.argv[3]
os.makedirs(out + "/seg", exist_ok=True)
SR, LEAD = 48000, .9
tts = Vieneu(); voice = {}
def get(name):
    if name not in voice: voice[name] = tts.get_preset_voice(name)
    return voice[name]
def load(p):
    a, sr = sf.read(p, dtype="float32"); a = a if a.ndim == 1 else a.mean(1)
    if sr != SR: a = np.interp(np.arange(int(len(a) * SR / sr)) * sr / SR, np.arange(len(a)), a).astype(np.float32)
    e = np.abs(a) > .02 * np.abs(a).max(); k = np.where(e)[0]
    a = a[max(0, k[0] - 900): min(len(a), k[-1] + 2500)]
    r = np.sqrt((a[np.abs(a) > .03] ** 2).mean()); a = a * (.12 / r); return np.clip(a, -.98, .98)
t, buf, tl = LEAD, [np.zeros(int(LEAD * SR), np.float32)], []
for i, l in enumerate(lines):
    vo = V[l["who"]]; h = hashlib.md5((vo + l["text"]).encode()).hexdigest()[:10]; p = f"{out}/seg/{i:02d}_{h}.wav"
    if not os.path.exists(p): tts.save(np.asarray(tts.infer(text=l["text"], voice=get(vo))).squeeze(), p)
    x = load(p); a, b = t, t + len(x) / SR
    ws = l["text"].split(); tot = sum(len(w) + 1 for w in ws); c = a; W = []
    for w in ws:
        d = (b - a) * (len(w) + 1) / tot; W.append(dict(t=round(c, 3), d=round(d, 3), w=w)); c += d
    tl.append(dict(k=l["k"], who=l["who"], text=l["text"], start=round(a, 3), end=round(b, 3), words=W))
    g = np.zeros(int((.08 + float(l.get("post", .5))) * SR), np.float32); buf += [x, g]; t = b + len(g) / SR
A = np.concatenate(buf); (A * 32767 * .8).astype(np.int16).tofile(f"{out}/nar.raw")
json.dump(dict(duration=round(t, 3), lines=tl, voice_note="giọng tạm VieNeu, không phải bộ tập 7"), open(f"{out}/timing.json", "w"), ensure_ascii=False)
print("tổng", round(t, 1), "giây,", len(tl), "câu")

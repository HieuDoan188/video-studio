#!/usr/bin/env python3
"""Tự tổng hợp hiệu ứng âm thanh (không bản quyền): boom (pháo nổ xa), pop (bật chữ), whoosh (chuyển cảnh), tick.
Dùng: python3 sfx.py OUTDIR"""
import numpy as np, wave, sys, os
SR = 48000
def save(name, x):
    x = x / (np.max(np.abs(x)) + 1e-9) * 0.9
    with wave.open(name, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())
def lp(x, a):  # low-pass 1 cực
    y = np.zeros_like(x); s = 0.0
    for i, v in enumerate(x): s += a * (v - s); y[i] = s
    return y
rng = np.random.default_rng(7)
out = sys.argv[1] if len(sys.argv) > 1 else '.'
os.makedirs(out, exist_ok=True)
# boom: tiếng nổ trầm + đuôi vang + vài tiếng lách tách
t = np.arange(int(SR * 2.2)) / SR
body = lp(rng.standard_normal(t.size), 0.02) * np.exp(-t * 3.2)
thump = np.sin(2 * np.pi * (55 - 20 * t) * t) * np.exp(-t * 7)
crk = np.zeros_like(t)
for _ in range(40):
    k = int(SR * (0.25 + rng.random() * 1.4)); n = int(SR * 0.004)
    crk[k:k + n] += rng.standard_normal(n) * np.exp(-np.arange(n) / 60) * (0.5 * np.exp(-(k / SR - .25) * 1.6))
save(f'{out}/boom.wav', 1.4 * body + 0.9 * thump + 0.25 * crk)
# pop
t = np.arange(int(SR * .12)) / SR
save(f'{out}/pop.wav', np.sin(2 * np.pi * (900 - 3000 * t) * t) * np.exp(-t * 45))
# whoosh
t = np.arange(int(SR * .5)) / SR
env = np.sin(np.pi * t / t[-1]) ** 2
save(f'{out}/whoosh.wav', lp(rng.standard_normal(t.size), 0.08) * env)
# tick
t = np.arange(int(SR * .05)) / SR
save(f'{out}/tick.wav', np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 120))
print('OK', out)

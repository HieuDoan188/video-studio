# -*- coding: utf-8 -*-
"""Nhạc nền ấm kiểu hộp nhạc: Đô trưởng, C-Am-F-G, giai điệu tự soạn (không trích từ bài nào)."""
import numpy as np, wave, sys
SR = 44100
def mf(m): return 440.0 * 2 ** ((m - 69) / 12)
N = {'C3':48,'D3':50,'E3':52,'F3':53,'G3':55,'A3':57,'B3':59,'C4':60,'D4':62,'E4':64,'F4':65,'G4':67,'A4':69,'B4':71,
     'C5':72,'D5':74,'E5':76,'F5':77,'G5':79,'A5':81,'B5':83,'C6':84}
BPM = 84; BEAT = 60 / BPM
CH = [('C3',['C4','E4','G4','C5']), ('A3',['A3','C4','E4','A4']), ('F3',['F3','A3','C4','F4']), ('G3',['G3','B3','D4','G4'])]
MEL = [  # (beat, note, dur) cho từng ô nhịp
 [(0,'E5',1.5),(1.5,'G5',.5),(2,'A5',1),(3,'G5',1)],
 [(0,'E5',2),(2,'C5',1),(3,'D5',1)],
 [(0,'A5',1.5),(1.5,'G5',.5),(2,'F5',1),(3,'E5',1)],
 [(0,'D5',2),(2,'G4',1),(3,'B4',1)]]
def bell(f, dur, amp=1.0, dec=1.1):
    n = int(SR * dur); t = np.arange(n) / SR
    y = (np.sin(2*np.pi*f*t) + .35*np.sin(2*np.pi*2*f*t)*np.exp(-t*3) + .12*np.sin(2*np.pi*3*f*t)*np.exp(-t*5)) * np.exp(-t*dec*2.2)
    a = np.minimum(1, t / .004)
    return y * a * amp
def add(buf, y, start):
    i = int(start * SR); j = min(len(buf), i + len(y))
    if i < len(buf): buf[i:j] += y[:j - i]
def synth(path, T):
    n = int(SR * T); out = np.zeros(n)
    bars = int(T / (4 * BEAT)) + 2
    for b in range(bars):
        t0 = b * 4 * BEAT; root, tones = CH[b % 4]
        # bass
        add(out, bell(mf(N[root]) / 1, 4 * BEAT, .55, .35) * np.minimum(1, np.arange(int(SR*4*BEAT))/SR/.05), t0)
        # arpeggio
        pat = [0, 1, 2, 3, 2, 1, 2, 1]
        for k, p in enumerate(pat):
            add(out, bell(mf(N[tones[p]]), 1.2, .32, 1.6), t0 + k * BEAT / 2)
        # pad (không lệch tần): sin sạch, vào ra chậm
        tt = np.arange(int(SR * 4 * BEAT)) / SR
        env = np.minimum(1, tt / .8) * np.minimum(1, (4 * BEAT - tt) / .8)
        for nt in tones[:3]:
            add(out, np.sin(2*np.pi*mf(N[nt])*tt) * env * .07, t0)
        # giai điệu thưa: bắt đầu từ ô nhịp 2, mỗi 4 ô nhịp
        if b >= 2:
            for (bt, nt, d) in MEL[b % 4]:
                add(out, bell(mf(N[nt]), 1.8, .5, .9), t0 + bt * BEAT)
    # vang nhẹ
    rng = np.random.RandomState(7)
    L = int(SR * 1.4); ir = rng.randn(L) * np.exp(-np.arange(L) / SR * 3.2); ir[0] = 0
    ir = np.convolve(ir, np.ones(6) / 6, 'same')
    wet = np.fft.irfft(np.fft.rfft(out, n + L) * np.fft.rfft(ir, n + L))[:n]
    out = out + wet * .045 * (np.abs(out).max() / (np.abs(wet).max() + 1e-9))
    t = np.arange(n) / SR
    out *= np.minimum(1, t / 3) * np.minimum(1, (T - t) / 5)
    out = out / np.abs(out).max() * .55
    w = wave.open(path, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out * 32767).astype('<i2').tobytes()); w.close()
if __name__ == '__main__': synth(sys.argv[1], float(sys.argv[2]))

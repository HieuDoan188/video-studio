#!/usr/bin/env python3
"""Tạo giọng đọc + mốc thời gian TỪNG CHỮ (edge-tts WordBoundary) cho phụ đề kiểu TikTok.

Dùng: python3 tts_words.py lines.json OUTDIR [--voice vi-VN-NamMinhNeural] [--rate +10%] [--lead 0.15]
lines.json: [{"scene":0,"text":"...","post":0.3}, ...]   (post = nghỉ thêm sau câu, giây)
Ra: OUTDIR/narration.wav, OUTDIR/timing.json
timing.json = {"duration":s, "scenes":[{"start":s,"end":s}],
               "lines":[{"scene":i,"start":s,"end":s,"text":..,"words":[{"t":s,"d":s,"w":"chữ"}]}]}
Câu đã tạo được cache (nXX.mp3 + nXX.json); sửa câu nào thì xóa đúng 2 file đó.
"""
import asyncio, json, os, subprocess, sys, argparse

def dur(path):
    out = subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',path],
                         capture_output=True, text=True).stdout.strip()
    return float(out)

async def synth(text, voice, rate, mp3, js):
    import os, certifi
    ca = '/root/.ccr/ca-bundle.crt'
    if os.path.exists(ca):
        certifi.where = lambda: ca   # sandbox có proxy dùng CA riêng
    import edge_tts
    for attempt in range(4):
        try:
            c = edge_tts.Communicate(text, voice, rate=rate, boundary='WordBoundary')
            words, audio = [], bytearray()
            async for ch in c.stream():
                if ch['type'] == 'audio':
                    audio += ch['data']
                elif ch['type'] == 'WordBoundary':
                    words.append({'t': ch['offset']/1e7, 'd': ch['duration']/1e7, 'w': ch['text']})
            if not audio:
                raise RuntimeError('empty audio')
            open(mp3, 'wb').write(audio)
            json.dump(words, open(js, 'w'), ensure_ascii=False)
            return
        except Exception as e:
            print('  thử lại', attempt+1, e); await asyncio.sleep(3)
    raise SystemExit('TTS lỗi: ' + text[:40])

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('lines'); ap.add_argument('out')
    ap.add_argument('--voice', default='vi-VN-NamMinhNeural')
    ap.add_argument('--rate', default='+10%')
    ap.add_argument('--lead', type=float, default=0.15, help='khoảng lặng đầu video (giây)')
    ap.add_argument('--gap', type=float, default=0.12, help='nghỉ mặc định giữa 2 câu')
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    lines = json.load(open(a.lines))
    for i, ln in enumerate(lines):
        mp3, js = f'{a.out}/n{i:02d}.mp3', f'{a.out}/n{i:02d}.json'
        if not (os.path.exists(mp3) and os.path.exists(js)):
            print('TTS', i, ln['text'][:50]); asyncio.run(synth(ln['text'], a.voice, a.rate, mp3, js))
    # ghép: mỗi câu -> wav 48k mono, chèn khoảng lặng
    t = a.lead; parts = []; tl = []
    sil = lambda s, name: subprocess.run(['ffmpeg','-y','-v','error','-f','lavfi','-i','anullsrc=r=48000:cl=mono',
                                          '-t',f'{s:.3f}',name], check=True)
    sil(a.lead, f'{a.out}/s_lead.wav'); parts.append(f'{a.out}/s_lead.wav')
    for i, ln in enumerate(lines):
        w = f'{a.out}/n{i:02d}.wav'
        subprocess.run(['ffmpeg','-y','-v','error','-i',f'{a.out}/n{i:02d}.mp3','-ar','48000','-ac','1',w], check=True)
        d = dur(w); words = json.load(open(f'{a.out}/n{i:02d}.json'))
        tl.append({'scene': ln['scene'], 'start': round(t,3), 'end': round(t+d,3), 'text': ln['text'],
                   'words': [{'t': round(t+x['t'],3), 'd': round(x['d'],3), 'w': x['w']} for x in words]})
        parts.append(w); t += d
        p = a.gap + float(ln.get('post', 0))
        sn = f'{a.out}/s{i:02d}.wav'; sil(p, sn); parts.append(sn); t += p
    lst = f'{a.out}/concat.txt'
    open(lst,'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',lst,'-c','pcm_s16le',f'{a.out}/narration.wav'], check=True)
    total = dur(f'{a.out}/narration.wav')
    ns = max(l['scene'] for l in tl) + 1; scenes = []
    for s in range(ns):
        ls = [l for l in tl if l['scene'] == s]
        scenes.append({'start': ls[0]['start'] if s else 0.0})
    for s in range(ns):
        scenes[s]['end'] = scenes[s+1]['start'] if s+1 < ns else round(total,3)
    json.dump({'duration': round(total,3), 'scenes': scenes, 'lines': tl}, open(f'{a.out}/timing.json','w'),
              ensure_ascii=False, indent=1)
    print(f'OK {total:.1f}s, {len(tl)} câu, {ns} cảnh -> {a.out}/timing.json')

if __name__ == '__main__':
    main()

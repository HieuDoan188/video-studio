"""Sinh các file dựng từ kich-ban.yaml.
  bang                 -> bang-duyet.md (để chủ kênh duyệt trước khi thu)
  lines                -> lines.json (cho bước thu giọng)
  canh  timing.json    -> canh_auto.py (HOI, CAM, LAUGH, CHU, IM) và nhac_auto.py
  chuong timing.json   -> chuong.txt (mốc chương cho mô tả YouTube)"""
import json, sys, yaml

TEN_VAI = {'T': 'Chú Tễu', 'E': 'Em bé', 'D': 'Tiếng đế'}


def nap(path):
    kb = yaml.safe_load(open(path, encoding='utf-8'))
    ten = {**TEN_VAI, **(kb.get('vai') or {})}
    return kb, ten


def bang(kb, ten):
    out = [f"# Tập {kb.get('tap')}: {kb.get('ten')}", '',
           '| Hồi | Ai | Lời | Diễn | Máy | Âm thanh |', '|---|---|---|---|---|---|']
    for h in kb['hoi']:
        dau = f"**{h.get('ten', h['id'])}**"
        for n in h.get('nhip_dung') or []:
            ai = '(không lời)' if 'im' in n else ten.get(n['who'], n['who'])
            loi = f"_{n['im']} giây_" if 'im' in n else n['text']
            am = ', '.join(n.get('sfx') or []) + (' · cười' if n.get('cuoi') else '')
            out.append(f"| {dau} | {ai} | {loi} | {n.get('dien', '')} | {n.get('cam', '')} | {am} |")
            dau = ''
    return '\n'.join(out) + '\n'


def lines(kb):
    out = []
    for h in kb['hoi']:
        for n in h.get('nhip_dung') or []:
            if 'im' in n:
                if not out:
                    sys.exit(f"{n['k']}: nhịp không lời không được đứng đầu tập")
                out[-1]['post'] = round(out[-1]['post'] + float(n['im']), 2)
            else:
                out.append(dict(k=n['k'], who=n['who'], text=n['text'], post=float(n.get('post', 0.5))))
    return out


def moc(kb, timing):
    """Ghép mốc thời gian thật vào từng nhịp; nhịp im lấy sau câu trước."""
    tl = {l['k']: l for l in json.load(open(timing, encoding='utf-8'))['lines']}
    res, prev = [], None
    for h in kb['hoi']:
        for n in h.get('nhip_dung') or []:
            if 'im' in n:
                post = float(prev.get('post', 0.5)) if prev else 0
                t0 = tl[prev['k']]['end'] + post
                res.append((h, n, t0, t0 + float(n['im'])))
            else:
                l = tl[n['k']]; res.append((h, n, l['start'], l['end'])); prev = n
    return res


def canh(kb, timing):
    m = moc(kb, timing)
    hoi, cam, laugh, chu, im = [], [], [], [], []
    for h, n, a, b in m:
        if not hoi or hoi[-1][1] != h['id']:
            hoi.append((round(max(0, a - .3), 2), h['id']))
        if n.get('cam'):
            cam.append((round(a - .2, 2), n['cam']))
        if n.get('cuoi'):
            laugh.append((round(b + .3, 2), 1.2))
        if n.get('chu'):
            chu.append((round(b, 2), n['chu']))
        if 'im' in n:
            im.append((round(a, 2), round(b, 2), n['k']))
    with open('canh_auto.py', 'w', encoding='utf-8') as f:
        f.write('# Sinh tự động từ kich-ban.yaml, không sửa tay\n')
        for k, v in (('HOI', hoi), ('CAM', cam), ('LAUGH', laugh), ('CHU', chu), ('IM', im)):
            f.write(f'{k}={v!r}\n')
    dur = json.load(open(timing, encoding='utf-8'))['duration']
    with open('nhac_auto.py', 'w', encoding='utf-8') as f:
        f.write('# Sinh tự động: mỗi hồi một đoạn nhạc. Chép vào music.py rồi tinh chỉnh\n')
        for i, (t0, hid) in enumerate(hoi):
            t1 = hoi[i + 1][0] if i + 1 < len(hoi) else dur - 1.3
            nh = next(h for h in kb['hoi'] if h['id'] == hid).get('nhac') or {}
            f.write(f"doan({t0},{round(t1, 2)},{nh.get('nhip', 84)},'{nh.get('giai', 'N')}','{nh.get('nhac_cu', 'sao')}',cont=0)  # {hid}\n")
    print(f'canh_auto.py: {len(hoi)} hồi, {len(cam)} lần đổi máy, {len(laugh)} tiếng cười; nhac_auto.py: {len(hoi)} đoạn')


def chuong(kb, timing):
    hoi = []
    for h, n, a, b in moc(kb, timing):
        if not hoi or hoi[-1][1] is not h:
            hoi.append([a, h])
    hoi[0][0] = 0
    gon = [hoi[0]]
    for a, h in hoi[1:]:          # YouTube: mỗi chương ít nhất 10 giây
        if a - gon[-1][0] >= 10:
            gon.append([a, h])
    if len(gon) < 3:
        print('Cảnh báo: dưới 3 chương, YouTube sẽ không hiện chương')
    txt = '\n'.join(f"{int(a // 60)}:{int(a % 60):02d} {h.get('ten', h['id'])}" for a, h in gon)
    open('chuong.txt', 'w', encoding='utf-8').write(txt + '\n'); print(txt)


if __name__ == '__main__':
    kb, ten = nap(sys.argv[1]); mode = sys.argv[2]
    if mode == 'bang':
        open('bang-duyet.md', 'w', encoding='utf-8').write(bang(kb, ten)); print('bang-duyet.md')
    elif mode == 'lines':
        L = lines(kb); json.dump(L, open('lines.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        print(f'lines.json: {len(L)} câu')
    elif mode == 'canh':
        canh(kb, sys.argv[3])
    elif mode == 'chuong':
        chuong(kb, sys.argv[3])
    else:
        sys.exit(__doc__)

"""Soát kịch bản Kể Chuyện Sân Đình trước khi thu giọng.
Dùng: python3 lint_kich_ban.py kich-ban.yaml   (thoát mã 1 nếu có LỖI)"""
import re, sys, yaml

CO_DINH = {'T', 'E', 'D'}
HOI_KHUNG = {'mo', 'y-nghia', 'hieu-biet', 'ket'}   # hồi không cần muon/tro_ngai
CHU_GIAY = 2.8                                       # chữ mỗi giây khi đọc chậm
NOI = ('mới', 'thì', 'mà', 'là', 'nên')              # ", mới" kiểu văn viết


def hoi_tho(text):
    """Tách câu thành các hơi theo dấu kết câu."""
    return [h.strip() for h in re.split(r'[.!?…:]+', text) if h.strip()]


def main(path):
    kb = yaml.safe_load(open(path, encoding='utf-8'))
    vai = CO_DINH | set((kb.get('vai') or {}).keys())
    loi, canh = [], []
    da_co, t, t_ket = set(), 0.0, None

    mhb = kb.get('mau_hieu_biet') or {}
    if len(mhb.get('nguon') or []) < 2:
        loi.append('mau_hieu_biet: cần ít nhất 2 nguồn độc lập đã mở đọc')

    for h in kb.get('hoi') or []:
        hid = h.get('id', '?')
        if hid not in HOI_KHUNG and not (h.get('muon') and h.get('tro_ngai')):
            loi.append(f'hồi {hid}: thiếu "muon" hoặc "tro_ngai"; hồi không có trở ngại mới là hồi thừa')
        nhip = h.get('nhip_dung') or []
        if hid not in HOI_KHUNG and not any(n.get('who') == 'D' for n in nhip):
            canh.append(f'hồi {hid}: chưa có tiếng đế (D)')
        for n in nhip:
            k = n.get('k')
            if not k:
                loi.append(f'hồi {hid}: có nhịp thiếu "k"'); continue
            if k in da_co:
                loi.append(f'{k}: tên nhịp bị trùng')
            da_co.add(k)
            if n.get('ket'):
                t_ket = t
            if 'im' in n:
                t += float(n['im']); continue
            who, text = n.get('who'), (n.get('text') or '').strip()
            if who not in vai:
                loi.append(f'{k}: vai "{who}" chưa khai báo trong "vai"')
            if not text:
                loi.append(f'{k}: không có lời'); continue
            for hh in hoi_tho(text):
                so = len(hh.split())
                if so > 15:
                    canh.append(f'{k}: hơi dài {so} chữ (nên ≤15): "{hh}"')
                if hh.count(',') >= 2:
                    canh.append(f'{k}: {hh.count(",")} dấu phẩy trong một hơi, nghe chẻ vụn: "{hh}"')
                for w in NOI:
                    if re.search(rf',\s+{w}\b', hh):
                        canh.append(f'{k}: dấu phẩy trước "{w}" là kiểu văn viết; bỏ phẩy: "{hh}"')
                if who == 'E' and so > 10:
                    canh.append(f'{k}: câu em bé {so} chữ, dễ thành câu người lớn')
            post = float(n.get('post', 0.5))
            if n.get('cuoi') and post < 0.6:
                canh.append(f'{k}: sau câu đùa nên nghỉ 0,6–1 giây (đang {post})')
            t += len(text.split()) / CHU_GIAY + post + 0.1

    if t_ket is None:
        canh.append('chưa đánh dấu "ket: true" ở câu em bé tự rút ra')
    else:
        con = t - t_ket
        if not 12 <= con <= 25:
            canh.append(f'từ câu rút ra tới hết phim khoảng {con:.0f} giây (nên 15–20)')

    for x in loi: print('LỖI   ', x)
    for x in canh: print('CẢNH BÁO', x)
    print(f'\n{len(da_co)} nhịp, ước {t/60:.1f} phút. {len(loi)} lỗi, {len(canh)} cảnh báo.')
    return 1 if loi else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))

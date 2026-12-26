"""Vẽ khung hình mẫu cho sổ tay visual "Sân đình in tranh".
Dùng: python3 khung_mau.py <thư mục có kit.py, acts.py, teu.py, tranh.py, film.py, timing.json> <thư mục ra>
Ra: khung-mau.jpg (cỡ trung, 3 lớp sâu), in-tung-van.jpg (4 bước in ván), so-sanh.jpg (cũ và mới)."""
import sys, os, glob, math
KIT, OUT = sys.argv[1], sys.argv[2]
sys.path.insert(0, KIT); os.chdir(KIT)
import numpy as np, cv2, cairocffi as C
from PIL import ImageFont
import kit

# Tìm phông thay vì ghi cứng đường dẫn (bộ cũ chết khi thiếu Bitter)
def tim_phong(ten):
    tep = [p for d in (os.path.expanduser('~/w/fonts'), '/usr/share/fonts', '/usr/local/share/fonts')
           for p in glob.glob(f'{d}/**/*.[ot]t[fc]', recursive=True)]
    for t in ten:                      # theo thứ tự ưu tiên, khớp đúng tên file
        for p in tep:
            if os.path.splitext(os.path.basename(p))[0].lower() == t.lower(): return p
    sys.exit('Thiếu phông: ' + ', '.join(ten))
FT = tim_phong(['Bitter[wght]', 'Bitter-Bold', 'FreeSerifBold', 'DejaVuSerif-Bold'])
_f = {}
def font(sz, w=900, cj=False):
    if (sz, cj) not in _f: _f[(sz, cj)] = ImageFont.truetype(FT, sz)
    return _f[(sz, cj)]
kit.font = font
import film as F
from kit import setlay, PAPER, sh, ln, limb

W, H = 1920, 1080

def ban_giay(buf, k=3):
    """Lớp giấy dó + vảy điệp, như frame() của film.py."""
    ox, oy = (k * 137) % 600, (k * 211) % 700
    M = np.float32([[1, 0, -(320 + ox)], [0, 1, -(320 + oy)]])
    tex = cv2.warpAffine(F.TEX, M, (W, H), borderMode=cv2.BORDER_REFLECT)
    sp = cv2.convertScaleAbs(cv2.warpAffine(F.SPK, M, (W, H), borderMode=cv2.BORDER_REFLECT), alpha=.7)
    rgb = buf[..., :3].copy(); sp3 = cv2.merge([sp] * 3); pap = np.empty_like(rgb); pap[:] = [int(c * 255) for c in PAPER[::-1]]
    rgb = cv2.add(cv2.multiply(rgb, cv2.bitwise_not(sp3), scale=1 / 255), cv2.multiply(pap, sp3, scale=1 / 255))
    buf[..., :3] = cv2.multiply(rgb, cv2.merge([tex] * 3), scale=1 / 210); buf[..., 3] = 255

def la_gan(ctx, x, y, z, t, flip=1):
    """Lớp gần: tàu lá chuối che mép khung, đậm hơn lớp giữa."""
    ctx.save(); ctx.translate(x, y); ctx.scale(z * flip, z)
    for q, l in ((1.75, 520), (2.15, 620), (2.6, 470)):   # rủ xuống, chĩa vào trong khung
        ex, ey = l * math.cos(q), l * math.sin(q); nx, ny = -math.sin(q) * 90, math.cos(q) * 90
        sh(ctx, f"M 0 0 C {ex*.4+nx} {ey*.4+ny} {ex*.8+nx} {ey*.9+ny} {ex} {ey} C {ex*.8-nx} {ey*.9-ny} {ex*.4-nx} {ey*.4-ny} 0 0 Z", 'green', 7)
        ln(ctx, f"M 0 0 C {ex*.4} {ey*.4} {ex*.8} {ey*.9} {ex} {ey}", 5)
        for i in range(1, 7):
            a = i / 7; px, py = ex * a, ey * a; ln(ctx, f"M {px} {py} L {px+nx*.8} {py+ny*.8}", 3)
    ctx.restore()

def canh(ctx, t, z, cx, cy, sau=True, lay='RGYWK'):
    """Cảnh 'Mời suông thế thôi à?': mèo vặn, chú rể khúm núm, nhà gái lo phía sau."""
    setlay(lay)
    ctx.save(); ctx.translate(960, F.GY); ctx.scale(F.F16 * z, F.F16 * z); ctx.translate(-cx, -cy)
    F.lang(ctx, t, 'nga', 0, 30 * (z - 1) if sau else 0)          # lớp xa chạy chậm hơn máy
    F.cho(ctx, t, x=1420, s=1.0)
    F.meo(ctx, t, x=150, s=1.62, look=(1, .5), lid=.42, brow=1.3, mood='flat', mopen=.45, hrot=.06, pawp=(110, -70), claw=.3, palm=0)
    F.re(ctx, t, x=700, s=1.70, mouth=0, look=(-1, -.6), eye=1.35, arms='cheek', shake=.35, sweat=1)
    if sau:   # neo vào góc trên phải của màn hình, không vào thế giới
        k = F.F16 * z; la_gan(ctx, cx + 1000 / k, cy - (F.GY + 40) / k, 1.25 / z, t)
    ctx.restore()

def ve(t, z, cx, cy, sau=True, lay='RGYWK', phu_de=True):
    buf = np.zeros((H, W, 4), np.uint8); sf = C.ImageSurface.create_for_data(memoryview(buf.reshape(-1)), C.FORMAT_ARGB32, W, H); ctx = C.Context(sf)
    canh(ctx, t, z, cx, cy, sau, lay); setlay('RGYWK'); F.khan_gia(ctx, t); sf.flush(); ban_giay(buf); sf.mark_dirty()
    if phu_de: F.caps(ctx, t)
    kit.text(ctx, 'KỂ CHUYỆN SÂN ĐÌNH', 232, 44, 34, (255, 226, 150), 6, (60, 14, 8)); sf.flush()
    return cv2.cvtColor(buf, cv2.COLOR_BGRA2BGR)

def nhan(im, s):
    cv2.rectangle(im, (0, im.shape[0] - 44), (im.shape[1], im.shape[0]), (20, 12, 10), -1)
    cv2.putText(im, s, (14, im.shape[0] - 14), cv2.FONT_HERSHEY_SIMPLEX, .8, (190, 230, 255), 2, cv2.LINE_AA); return im

os.makedirs(OUT, exist_ok=True)
t = F.S('suong') + .35
moi = ve(t, 1.22, 520, F.G - 110)
cv2.imwrite(f'{OUT}/khung-mau.jpg', moi)
cu = ve(t, 1.0, 540, F.G, sau=False)
nho = lambda im, s: nhan(cv2.resize(im, (960, 540), interpolation=cv2.INTER_AREA), s)
cv2.imwrite(f'{OUT}/so-sanh.jpg', np.hstack([nho(cu, 'Cu: toan canh, may dung yen'), nho(moi, 'Moi: co trung, 3 lop sau, la gan che mep')]))
buoc = [('K', '1. Van den'), ('KR', '2. + van do'), ('KRG', '3. + van xanh'), ('RGYWK', '4. + van vang, trang')]
pn = [nho(ve(t, 1.22, 520, F.G - 110, lay=l, phu_de=False), s) for l, s in buoc]
cv2.imwrite(f'{OUT}/in-tung-van.jpg', np.vstack([np.hstack(pn[:2]), np.hstack(pn[2:])]))
print('xong', FT)

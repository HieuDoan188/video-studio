import sys,json,subprocess,os,math
from kit import *;import kit
from acts import *;from teu import teu,stage,water,e as el_
import tranh
cv2.setNumThreads(1);setlay('RGYWK')
L=json.load(open('timing.json'));DUR0=L['duration'];L=L['lines'];FPS=30;DUR=DUR0;N=int(DUR*FPS)
S=lambda i:L[i]['start'];E_=lambda i:L[i]['end']
KI={l['k']:i for i,l in enumerate(L)}
S_=S;E0=E_
S=lambda i:S_(KI[i] if isinstance(i,str) else i)
E_=lambda i:E0(KI[i] if isinstance(i,str) else i)
def Wd(i,w,n=0):
    i=KI[i] if isinstance(i,str) else i
    k=[x['t'] for x in L[i]['words'] if x['w'].lower().strip('.,!?:…')==w.lower()]
    if not k: raise SystemExit(f'{w} khong co o {i} '+str([x['w'] for x in L[i]['words']]))
    return k[n]
rng=np.random.default_rng(7)
def mktex():
    h,w=2300,3200
    def nz(s,sx,sy): return cv2.resize(cv2.GaussianBlur(rng.random((max(2,h//sy),max(2,w//sx)),np.float32),(0,0),s) if s else rng.random((h//sy,w//sx)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
    a=1+(nz(0,1,1)-.5)*.07+(nz(0,40,2)-.5)*.10+(nz(0,3,3)-.5)*.05+(nz(0,200,150)-.5)*.09
    fib=np.zeros((h,w),np.uint8)
    for _ in range(1500):
        x,y=rng.integers(0,w),rng.integers(0,h);an=rng.random()*6.3;l=rng.integers(10,40);cv2.line(fib,(int(x),int(y)),(int(x+l*math.cos(an)),int(y+l*math.sin(an))),255,1,cv2.LINE_AA)
    a-=fib/255*.10
    mica=(rng.random((h,w))>.9992).astype(np.float32);a+=cv2.GaussianBlur(mica,(0,0),1.1)*1.5
    tex=np.clip(a*210,0,255).astype(np.uint8)
    sp=nz(0,2,2)*.5+nz(0,60,3)*.3+nz(0,7,7)*.35
    m=np.clip((sp-.80)*3.2,0,.62);m=(m*255).astype(np.uint8)
    return tex,m
if not os.path.exists('tex.npz'): t_,m_=mktex();np.savez('tex.npz',t=t_,m=m_)
_z=np.load('tex.npz');TEX,SPK=_z['t'],_z['m']

G=1340
def talk(t,who):
    for i,l in enumerate(L):
        if l['who']==who and l['start']<=t<=l['end']:
            for w in l['words']:
                if w['t']-.02<=t<=w['t']+w['d']+.02: return .35+.65*abs(math.sin((t-w['t'])*14+.6))
            return .05
    return 0
def lerp(a,b,u): return a+(b-a)*u
def kf(t,*k):
    """nội suy mốc (t,v)"""
    if t<=k[0][0]:return k[0][1]
    for a,b in zip(k,k[1:]):
        if t<b[0]:
            u=ease((t-a[0])/(b[0]-a[0]));return tuple(lerp(x,y,u) for x,y in zip(a[1],b[1])) if isinstance(a[1],tuple) else lerp(a[1],b[1],u)
    return k[-1][1]
def pill(ctx,s,x,y,sz,bg_,fg=(255,246,224),scale=1,rot=0):
    if scale<=.02:return
    _,tw,_h=tsurf(s,sz,fg);w=tw+sz*1.0;h=sz*1.6;ctx.save();ctx.translate(x,y);ctx.rotate(rot);ctx.scale(scale,scale)
    ctx.set_source_rgb(.10,.06,.05);rr(ctx,-w/2-5,-h/2-3,w+14,h+14,16);ctx.fill();ctx.set_source_rgb(*bg_);rr(ctx,-w/2,-h/2,w,h,14);ctx.fill();text(ctx,s,0,sz*.10,sz,fg);ctx.restore()
RED=(.74,.15,.09);TEAL=(.10,.40,.36);NAVY=(.17,.33,.39);INK=(.13,.10,.09)
def groomR(ctx,x,y,s,t,face=-1,**k):
    run=k.pop('run',0);rear=k.pop('rear',0);hat=k.pop('hat','quan');arms=k.pop('arms','ride')
    horse2(ctx,x,y,s,t,face,rear,run,lambda c:mouse(c,0,0,1,t,face=-1,fur='white',robe='cham',trim='yel',hat=hat,arms=arms,legs=0,**k))
# phần cảnh vòng 3 (ghép vào film.py)
PL=(0,)
def mang(ctx,s,c,lw=7): ctx.new_path();P(ctx,s);ctx.set_source_rgb(*c);ctx.fill_preserve();outline(ctx,lw)
def ruoi(ctx,t,x0,y0,n=5):
    for i in range(n):
        q=t*5+i*1.3;x=x0+math.cos(q)*(150+i*18);y=y0+math.sin(q*1.4)*110-i*14;ell(ctx,x-9,y-9,11,7,'white',3);ell(ctx,x+9,y-9,11,7,'white',3);ell(ctx,x,y,14,10,'ink')

def ba_de(ctx,x,y,s,t,m):
    """bà đế: khăn mỏ quạ, áo nâu, chỉ tay"""
    SKN=(.95,.74,.58);ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.rotate(.03*math.sin(t*9))
    mang(ctx,"M -260 420 C -260 180 -150 90 0 90 C 150 90 260 180 260 420 Z",(.12,.36,.32),9);mang(ctx,"M -70 96 L 0 230 L 70 96 Z",(.99,.96,.88),7);mang(ctx,"M -46 110 L 0 200 L 46 110 Z",(.80,.22,.14),5)
    mang(ctx,"M -50 60 L -50 120 C -20 150 20 150 50 120 L 50 60 Z",SKN,7);mang(ctx,"M -128 -60 C -134 60 -70 120 0 120 C 70 120 134 60 128 -60 C 120 -160 -120 -160 -128 -60 Z",SKN,8)
    mang(ctx,"M 0 -96 C -70 -92 -118 -40 -132 40 C -190 -40 -176 -190 0 -200 C 176 -190 190 -40 132 40 C 118 -40 70 -92 0 -96 Z",(.80,.20,.14),8);[ln(ctx,f"M {q_*40} -176 C {q_*90} -150 {q_*130} -90 {q_*138} -20",4) for q_ in(-1,1)];mang(ctx,"M 0 -96 C -40 -120 -40 -150 0 -176 C 40 -150 40 -120 0 -96 Z",(.16,.12,.12),5)
    for q in(-1,1):
        ell(ctx,q*52,-12,22,20,'white',5);ell(ctx,q*52+6,-10,11,12,'ink');ln(ctx,f"M {q*24} -52 C {q*44} -66 {q*70} -60 {q*86} -42",8);disc(ctx,q*80,34,24,17);ctx.set_source_rgb(.93,.52,.42);ctx.fill()
    mang(ctx,"M -128 30 C -110 110 -50 150 0 158 C 50 150 110 110 128 30 C 104 96 50 124 0 124 C -50 124 -104 96 -128 30 Z",(.80,.20,.14),7);mang(ctx,"M -22 140 L -60 214 L -4 176 L 50 220 L 22 140 Z",(.80,.20,.14),7)
    ln(ctx,"M -6 4 C -18 28 -6 36 8 32",5);o=10+m*42;mang(ctx,f"M -44 62 C -20 54 20 54 44 62 C 38 {62+o} -38 {62+o} -44 62 Z",(.60,.10,.08),6);ctx.new_path()
    if not HAND[0]: ctx.restore();return
    w=math.sin(t*16)*10;limb(ctx,f"M 170 260 C 270 250 300 120 {290+w} 0",'green',70,8);limb(ctx,f"M {290+w} -6 L {286+w} -96",'pink',24,6);ell(ctx,290+w,4,42,38,'pink',7);ctx.restore()
pass
HAND=[1]
# ===== Kể Chuyện Sân Đình: khung ngang 16:9 =====
kit.W,kit.H=1920,1080;W,H=1920,1080
F16=.78;GY=862;XL,XR=540-960/F16,540+960/F16  # thế giới: x -691..1771, y 235..G
YT=G-GY/F16
FS=.9;FULL=tranh.full(FS);FW,FH=FULL.get_width(),FULL.get_height()
def san(ctx):
    p,q=BAND['do'];ctx.set_source_rgb(*p);ctx.rectangle(-900,G,2900,800);ctx.fill();ctx.set_source_rgba(*q,.30);ctx.set_line_width(5)
    for r_ in range(5):
        for i in range(-8,18):
            for k in(56,36,16): ctx.new_path();ctx.arc(i*120+(60 if r_%2 else 0),G+110+r_*74,k,math.pi,2*math.pi);ctx.stroke()
    ln(ctx,f"M -900 {G} L 2000 {G}",11);ctx.set_source_rgb(*q);ctx.rectangle(-900,G+16,2900,9);ctx.fill()
def bg(ctx,c,t,G_=None,band='do',rays=None,cloud=0,spin=.05):
    a,b=BG[c];ctx.set_source_rgb(*a);ctx.rectangle(-900,-300,2900,2400);ctx.fill()
    if rays:
        ctx.set_source_rgb(*b);x,y=rays
        for i in range(16):
            q=i*math.pi/8+t*spin;ctx.new_path();ctx.move_to(x,y);ctx.line_to(x+3000*math.cos(q),y+3000*math.sin(q));ctx.line_to(x+3000*math.cos(q+math.pi/16),y+3000*math.sin(q+math.pi/16));ctx.close_path();ctx.fill()
    san(ctx)
def may(ctx,x,y,z): 
    ctx.save();ctx.translate(x,y);ctx.scale(z,z);ctx.new_path();P(ctx,"M -130 20 C -160 -30 -96 -64 -60 -36 C -46 -92 46 -92 54 -36 C 104 -64 150 -20 116 20 Z");ctx.set_source_rgb(.99,.96,.87);ctx.fill_preserve();outline(ctx,5);ln(ctx,"M -70 2 C -92 -22 -48 -34 -42 -8 M 12 -4 C -12 -44 46 -50 46 -12",4);ctx.restore()
def chuoi(ctx,bx,z,t):
    ctx.save();ctx.translate(bx,G);ctx.scale(z,z);limb(ctx,f"M 0 0 C -10 -160 10 -300 {6*math.sin(t)} -430",'sage',40,7)
    for q,l in((-2.5,250),(-1.9,300),(-1.3,300),(-.7,260),(-.2,210),(-2.95,210)):
        q+=.04*math.sin(t*1.3+q*3);ex,ey=l*math.cos(q),-430+l*math.sin(q)*.9;nx,ny=-math.sin(q)*52,math.cos(q)*52
        sh(ctx,f"M 0 -430 C {ex*.4+nx} {-430+(ey+430)*.5+ny} {ex*.8+nx} {-430+(ey+430)*.95+ny} {ex} {ey+60} C {ex*.8-nx} {-430+(ey+430)*.95-ny} {ex*.4-nx} {-430+(ey+430)*.5-ny} 0 -430 Z",'green',5);ln(ctx,f"M 0 -430 C {ex*.4} {-430+(ey+430)*.6} {ex*.8} {-430+(ey+430)*.95} {ex} {ey+55}",3)
    ctx.restore()
def cong(ctx,g):
    ctx.save();ctx.translate(g,G);ctx.scale(1.12,1.12)
    for q in(-1,1): sh(ctx,f"M {q*130} 0 L {q*130} -520 L {q*225} -520 L {q*225} 0 Z",'ora',8);[ln(ctx,f"M {q*132} {-60-j*66} L {q*223} {-60-j*66}",3) for j in range(7)]
    mang(ctx,"M -130 0 L -130 -300 C -120 -400 120 -400 130 -300 L 130 0 Z",(.42,.55,.47),8);sh(ctx,"M -225 -520 L 225 -520 L 225 -400 L 130 -330 C 110 -410 -110 -410 -130 -330 L -225 -400 Z",'ora',8);text(ctx,'LÀNG CHUỘT',0,-440,50,(70,22,14))
    sh(ctx,"M -290 -520 C -240 -540 -210 -590 -190 -620 L 190 -620 C 210 -590 240 -540 290 -520 C 300 -560 320 -576 340 -580 C 336 -520 310 -490 270 -486 L -270 -486 C -310 -490 -336 -520 -340 -580 C -320 -576 -300 -560 -290 -520 Z",'red',8);[ln(ctx,f"M {x} -618 L {x*1.4} -522",3.5) for x in range(-150,151,50)];ctx.restore()
def lang(ctx,t,sky='nga',gate=0,cam=0,trees=((-560,1.05),(1660,1.0)),sun=1420):
    a,b=BG[sky];ctx.set_source_rgb(*a);ctx.rectangle(-900,-300,2900,2400);ctx.fill()
    ell(ctx,sun-cam*.08,440,84,84,'red',8);ell(ctx,sun-cam*.08,440,62,62,'ora',0)
    for i,(x,y,z) in enumerate(((-300,500,.95),(1130,360,.7),(1600,560,.9),(240,330,.6))): may(ctx,x+math.sin(t*.4+i)*22-cam*.12,y,z)
    o=-cam*.25;mang(ctx,f"M -900 1500 L -900 930 C {-600+o} 740 {-330+o} 780 {-150+o} 920 C {120+o} 730 {470+o} 700 {760+o} 900 C {980+o} 760 {1300+o} 720 {1500+o} 890 C {1700+o} 790 1900 830 2000 900 L 2000 1500 Z",(.60,.72,.55),7)
    # ruộng, nhà tranh nhỏ phía xa
    for hx,z in((-150+o,.8),(1010+o,.9)):
        ctx.save();ctx.translate(hx,985);ctx.scale(z,z);sh(ctx,"M -70 60 L -70 0 L 70 0 L 70 60 Z",'white',5);sh(ctx,"M -100 6 C -60 -40 -40 -60 -20 -70 L 20 -70 C 40 -60 60 -40 100 6 Z",'yel',5);sh(ctx,"M -16 60 L -16 20 L 16 20 L 16 60 Z",'nau',4);ctx.restore()
    for i in range(20): x=-800+i*140+o;y=1090+(i%3)*50;ln(ctx,f"M {x} {y} C {x+20} {y-22} {x+50} {y-22} {x+70} {y}",3)
    for bx,z in trees: chuoi(ctx,bx-cam*.5,z,t)
    if gate: cong(ctx,gate-cam*.6)
    san(ctx)
def dinh(ctx,t,sky='vang'):
    """sân đình: mái cong lớn, cột đỏ, bậc thềm, cây đa"""
    a,b=BG[sky];ctx.set_source_rgb(*a);ctx.rectangle(-900,-300,2900,2400);ctx.fill();ell(ctx,1500,420,84,84,'red',8);ell(ctx,1500,420,62,62,'ora',0)
    for i,(x,y,z) in enumerate(((-480,380,.9),(1240,330,.7))): may(ctx,x+math.sin(t*.4+i)*20,y,z)
    sh(ctx,f"M -260 {G} L -260 780 L 1340 780 L 1340 {G} Z",'nau',8)
    for i in range(7):
        x=-250+i*262
        if i<6: mang(ctx,f"M {x+46} {G-60} L {x+46} 850 L {x+222} 850 L {x+222} {G-60} Z",(.36,.16,.11),6);[ln(ctx,f"M {x+46+k*44} 850 L {x+46+k*44} {G-60}",3) for k in(1,2,3)]
        limb(ctx,f"M {x+8} 790 L {x+8} {G-40}",'red',34,7)
    sh(ctx,f"M -330 {G-54} L 1410 {G-54} L 1410 {G-26} L -330 {G-26} Z",'ora',6);sh(ctx,f"M -380 {G-26} L 1460 {G-26} L 1460 {G} L -380 {G} Z",'yel',6)
    sh(ctx,"M -430 800 C -300 770 -180 640 -90 520 L 1170 520 C 1260 640 1380 770 1510 800 C 1540 740 1580 700 1630 690 C 1630 790 1560 860 1460 866 L -380 866 C -480 860 -550 790 -550 690 C -500 700 -460 740 -430 800 Z",'red',10)
    for i in range(24): x=-70+i*53;ln(ctx,f"M {x} 524 C {540+(x-540)*1.10} 640 {540+(x-540)*1.28} 760 {540+(x-540)*1.45} 850",4)
    sh(ctx,"M -130 530 C -120 480 -160 440 -210 430 C -130 410 -70 440 -40 486 L 1120 486 C 1150 440 1210 410 1290 430 C 1240 440 1200 480 1210 530 Z",'yel',8);ell(ctx,540,455,40,40,'red',7)
    sh(ctx,"M 390 838 L 690 838 L 690 914 L 390 914 Z",'red',7);text(ctx,'SÂN ĐÌNH',540,876,54,(255,226,140));chuoi(ctx,-600,1.05,t);chuoi(ctx,1690,1.0,t);san(ctx)
def teuF(ctx,x,y,s,t,**k):
    ctx.save();ctx.rectangle(-900,-300,2900,G+300);ctx.clip();teu(ctx,x,y,s,t,talk(t,'T'),**k);ctx.restore()
def clipG(ctx): ctx.save();ctx.rectangle(-900,-300,2900,G+300);ctx.clip()
def goi(ctx,s,x,y,sz,t,a,b=1e9,c=(255,246,224),sc=(70,22,12),rot=0):
    q=ease((t-a)/.35)*(1-ease((t-b)/.35))
    if q>0:text(ctx,s,x,y+18*(1-q),sz,c,int(sz*.13),sc,a=q,rot=rot)
_A={'ken':((-150,-262),(-118,-246)),'trong':((-128,-214),(-60,-190))}
def _F(c,t,k):
    (a,b),(d,e)=_A[k];c.translate(-(a+d)/2,-(b+e)/2);kit.horn(c,(-150,-262),t) if k=='ken' else kit.drum(c,(-128,-214),t)
KEN=dict(arms=_A['ken'],item=lambda c,t:_F(c,t,'ken'));TRG=dict(arms=_A['trong'],item=lambda c,t:_F(c,t,'trong'));GANH=dict(arms=((-60,-222),(-30,-222)))
def LONG(t0=None): return dict(arms=((-74,-186),(-60,-150)),item=lambda c,t:(c.translate(67,168),kit.long(c,(-74,-186),t)))
def doan(ctx,x0,t,s=1.0,mode='vui'):
    v=mode=='vui';ren=mode=='ren';im=mode=='im';hp=lambda p:(abs(math.sin(t*(5.5 if v else 3.6)+p))*(16 if v else 12))*(0 if im else 1)
    k=dict(eye=1.05 if v else(1.65 if im else 1.3),brow=-1 if v else -1.8,smile=1 if v else 0,look=(-.3,0) if v else((-.2,-.4) if ren else(.9,-.5)),sweat=ren or im,run=.28 if not im else 0,mouth=.7 if im else 0,shake=.5*im)
    ctx.save();ctx.translate(0,G+14);ctx.scale(s,s)
    for x,kw in((-1800,dict(fur='sage',robe='red',hat='khan',hatc='green',**TRG)),(-1560,dict(fur='white',robe='green',hat='non',**GANH)),(-760,dict(fur='sage',robe='yel',trim='red',hat='non',**GANH)),(-500,dict(fur='white',robe='green',hat='khan',hatc='red',**KEN))): mouse(ctx,x0+x,-hp(x),1,t,face=1,ph=x,**{**k,**kw})
    bride(ctx,x0-1160,-hp(2)*.6,1.05,t,face=1,eye=k['eye'],mouth=k['mouth'],look=k['look'],smile=k['smile'],brow=k['brow'],shake=k['shake'])
    mouse(ctx,x0-262,-hp(1),1,t if not im else 0,face=1,ph=1,**{**k,**dict(fur='sage',robe='red',hat='khan',hatc='cham',**LONG())})
    ctx.save();ctx.translate(0,-hp(0)*.5);groomR(ctx,x0+60,0,1,t if not im else 0,face=1,eye=k['eye'],mouth=k['mouth'],look=k['look'],smile=k['smile'],brow=k['brow'],sweat=k['sweat'],shake=k['shake']);ctx.restore();ctx.restore()
def cho(ctx,t,x=1360,s=1.02,lo=1,dau=None,cuoi=0):
    """nhà gái đứng chờ phía sau: kiệu, người khiêng, lọng"""
    k=dict(eye=1.3 if lo else 1.05,brow=-1.7 if lo else -1,look=(-.9,-.3),sweat=lo,smile=cuoi)
    mouse(ctx,x+430,G+14,s,t,face=-1,fur='sage',robe='yel',trim='red',hat='non',ph=2,**GANH,**k)
    d=dict(eye=1.25 if lo else 1.05,look=(-1,-.2),brow=-1.5 if lo else -1,smile=cuoi);d.update(dau or {});bride(ctx,x,G+6,s*1.08,t,**d)
    mouse(ctx,x-420*s,G+14,s,t,face=-1,fur='white',robe='green',hat='non',ph=1,**GANH,**k)
def meo(ctx,t,x=60,s=1.72,**k): cat2(ctx,x,G+22,s,t,**k)
def re(ctx,t,x=668,s=1.62,**k):
    k={**dict(fur='white',robe='cham',hat='quan',eye=1.3,brow=-1.6,sweat=1,look=(-1,-.6),arms='pray'),**k};mouse(ctx,x,G+18,s,t,face=-1,**k)
def zz(ctx,t,x,y):
    for i in range(3): q=(t*.38+i/3)%1;text(ctx,'Z',x+q*130+math.sin(q*6)*16,y-q*200,int(50+q*46)//4*4,(255,246,224),8,(40,60,66),a=math.sin(q*math.pi),rot=.15)
def em(ctx,x,y,s,t,m,vui=1):
    """em bé ba chỏm, yếm đỏ"""
    SKN=(.97,.79,.63);ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.rotate(.05*math.sin(t*3))
    mang(ctx,"M -170 420 C -180 200 -110 104 0 104 C 110 104 180 200 170 420 Z",SKN,9);mang(ctx,"M -70 112 C -110 200 -120 300 -120 420 L 120 420 C 120 300 110 200 70 112 C 40 150 -40 150 -70 112 Z",(.80,.20,.14),8);el_(ctx,0,250,34,34,(.95,.73,.25),7)
    for q in(-1,1): mang(ctx,f"M {q*150} -10 C {q*186} -40 {q*192} 40 {q*150} 44 Z",SKN,7)
    mang(ctx,"M -150 -20 C -160 100 -80 142 0 142 C 80 142 160 100 150 -20 C 140 -140 -140 -140 -150 -20 Z",SKN,9)
    for hx,hy,r_ in((0,-112,0),(-116,-72,-.7),(116,-72,.7)): ctx.save();ctx.translate(hx,hy);ctx.rotate(r_);mang(ctx,"M -40 26 C -50 -24 -10 -50 8 -78 C 14 -40 52 -26 40 26 C 14 36 -14 36 -40 26 Z",(.13,.10,.09),6);mang(ctx,"M -26 12 L 26 12 L 24 26 L -24 26 Z",(.80,.20,.14),4);ctx.restore()
    bl=(t%3.1)<.13
    for q in(-1,1):
        if bl: ln(ctx,f"M {q*38} 6 C {q*50} 16 {q*70} 16 {q*82} 6",7)
        else: ell(ctx,q*60,4,27,28,'white',5);ell(ctx,q*60+5*math.sin(t),6,15,17,'ink');disc(ctx,q*60+8,-2,5,5);ctx.set_source_rgb(1,1,1);ctx.fill()
        ln(ctx,f"M {q*34} -44 C {q*50} -58 {q*74} -56 {q*90} -42",7);disc(ctx,q*98,52,27,19);ctx.set_source_rgb(.95,.55,.45);ctx.fill()
    ln(ctx,"M -8 34 C -4 42 6 42 10 34",5);o=8+m*40;mang(ctx,f"M -44 66 C -18 76 18 76 44 66 C 36 {74+o} -36 {74+o} -44 66 Z",(.62,.11,.09),6);ctx.restore()
def c_de(ctx,t,k,sky='ngoc'):
    a=S(k)-.3;bg(ctx,sky,t,rays=(540,800),spin=.06);clipG(ctx);n=ease((t-a)/.45);E1=talk(t,'E');D1=talk(t,'D');lead=k.startswith('be')
    HAND[0]=not lead;ba_de(ctx,250 if not lead else -140,G-330+200*(1-n) if not lead else G-250+200*(1-n),2.0 if not lead else 1.45,t,D1);HAND[0]=1;em(ctx,1120 if not lead else 560,(G-270 if not lead else G-370)+200*(1-n)-10*abs(math.sin(t*4))*(E1>0),1.6 if not lead else 2.35,t,E1)
    if lead: ell(ctx,1230,G+20,150,150,'cham',8);ell(ctx,1180,G-120,96,96,'nau',8);sh(ctx,f"M {1180-210} {G-120} C {1180-90} {G-230} {1180-20} {G-300} 1180 {G-316} C {1180+20} {G-300} {1180+90} {G-230} {1180+210} {G-120} C {1180+80} {G-90} {1180-80} {G-90} {1180-210} {G-120} Z",'yel',9)
    ctx.restore();san(ctx)
def c_mo(ctx,t):
    dinh(ctx,t);q=ease((t+.3)/.8);teuF(ctx,-160,G+60+260*(1-q),1.18,t,pose='hip',browup=.5)
    goi(ctx,'ĐÁM CƯỚI CHUỘT',770,G-268,146,t,-1,c=(255,240,200),sc=(90,18,10));goi(ctx,'Truyện vui từ tranh Đông Hồ',770,G-140,66,t,-1,c=(255,226,130),sc=(70,22,12))
def c_ruoc(ctx,t):
    a=S('ruoc')-.3;e=S('de1')-.3;q=(t-a)/(e-a);lang(ctx,t,'nga',0,70*q);doan(ctx,lerp(850,2050,q)/1.12,t,1.12,'vui')
def c_khe(ctx,t):
    a=S('khe')-.3;b=E_('khe')+.35;tm=Wd('khe','có')-.2
    if t<b:
        lang(ctx,t,'ngoc',0,10*(t-a));u=ease((t-tm)/.8);cat2(ctx,lerp(2300,1120,u),G+22,1.66,t,look=(0,0),lid=1,brow=-1,mood='smug',hrot=.10+.03*math.sin(t*1.8),pawp=(120,-80),claw=.1,palm=0)
        teuF(ctx,20,G+70,1.12,t,pose='shush',browup=1.2,tilt=.10,wave=.4)
        if u>.6: zz(ctx,t,1270,540)
    else:
        tt=S('ai')-1.75;lang(ctx,t,'ngoc',0,20,trees=((-560,1.05),(1660,1.0)));im=t>=tt;g_=0 if not im else ease((t-tt-.55)/.25)
        cat2(ctx,620,G-6,1.66,t,look=(-.4,.6),lid=lerp(1,.45,g_),brow=-1+1.5*g_,mood='smug' if g_<.5 else 'flat',hrot=(.10+.03*math.sin(t*1.8))*(1-g_),claw=.1,palm=0,arm=0)
        if not im: zz(ctx,t,780,470)
        doan(ctx,lerp(150,1330,min(1,(min(t,tt)-b)/(tt-b)))/.74,t,.74,'im' if im else 'ren')
        if im: goi(ctx,'TOE…!',1130,560,190,t,tt,tt+1.3,(255,232,120),(110,20,10),-.06)
def c_ai(ctx,t):
    lang(ctx,t,'ngoc',0,30);m=dict(brow=-1.7,sweat=1)
    mouse(ctx,-470,G+18,1.2,t,face=1,fur='white',robe='green',hat='non',eye=1.4,look=(-.9,0),arms='cheek',**m)
    bride(ctx,110,G+14,1.5,t,face=1,mouth=.7*talk(t,'B'),look=(-1,0),eye=1.45,**m)
    mouse(ctx,760,G+18,1.58,t,face=-1,fur='white',robe='green',hat='khan',hatc='red',eye=1.2,look=(-.3,.7),brow=-2,arms=((-96,-150),(-70,-120)),item=lambda c,t_:(c.rotate(.9),c.translate(150,262),kit.horn(c,(-150,-262),0)),sweat=1,nod=.12+.03*math.sin(t*3),ear=.2)
    for x,f_,r_,h_ in((1170,'sage','red','khan'),(1480,'white','yel','non')): mouse(ctx,x,G+18,1.25,t,face=-1,fur=f_,robe=r_,hat=h_,hatc='cham',eye=1.4,look=(-1,0),arms=((-150,-230),(-60,-150)),ph=x,**m)
def c_moi(ctx,t):
    a=S('moi')-.3;u=ease((t-a)/1.0);lang(ctx,t,'nga',0,30+8*(t-a),trees=((-600,1.05),));m=talk(t,'M')
    for x,kw in((1000,dict(fur='white',robe='cham',hat='quan')),(1270,dict(fur='sage',robe='red',hat='khan')),(1540,dict(fur='white',robe='green',hat='non'))): mouse(ctx,x,G+18,1.15,t,face=-1,eye=1.5,look=(-1,-.8),brow=-2,arms='cheek',sweat=1,shake=.4,ph=x,**kw)
    clipG(ctx);cat2(ctx,220,G+330,2.05,t,look=(lerp(0,1,ease((t-a-1.6)/.6)),.2),lid=lerp(.9,.42,u),brow=.8*u,mood='flat',mopen=.62*m,hrot=.05*math.sin(t*1.7),arm=0,tail=0);ctx.restore();san(ctx)
def c_da(ctx,t):
    ts=S('suong')-.1;lang(ctx,t,'nga',0,36);c=talk(t,'C');m=talk(t,'M');tk=Wd('da','đi')-.1;ni=tk<t<ts+.3;cho(ctx,t)
    meo(ctx,t,look=(1,.6),lid=.42,brow=.9 if t<ts else 1.3,mood='flat',mopen=.6*m,hrot=.06+.03*math.sin(t*1.8),pawp=(110,-70),claw=.3,palm=0)
    re(ctx,t,mouth=.65*c,look=(-1,-.6) if ni or t>ts else(math.copysign(.8,math.sin(t*4)),-.1),eye=1.25 if not ni else 1.05,smile=ni,arms=((-110,-206+10*math.sin(t*6)),(-96,-190)) if ni else 'cheek',bow=.16*ease((t-tk)/.4)*(ni or t>ts),shake=.35)
def c_chim(ctx,t):
    a=S('chim')-.3;e=E_('chim');sn=e+.55;lang(ctx,t,'nga',0,40);cho(ctx,t);has=t<sn+.16;m=talk(t,'M');tn=S('ngon');pu=ease((t-sn+.12)/.28)-ease((t-sn-.22)/.35);ea=t>sn+.42;ck=max(0,math.sin((t-sn)*9))*(sn+.55<t<tn-.15)
    def fe(c):
        for q in(-1,1): sh(c,f"M {70} -368 C {110} {-392+q*22} {160} {-390+q*30+math.sin(t*9)*5} {190} {-378+q*34} C {160} {-360+q*22} {110} {-352+q*10} {70} -356 Z",'cham',5)
    tk=Wd('ngon','dính')-.25;xr=t>tk
    def tam(c): limb(c,f"M 96 -372 L {150+10*math.sin(t*7)} {-404+7*math.sin(t*7)}",'yel',7,4)
    def M_(): re(ctx,t,mouth=.6*talk(t,'C') if has else 0,smile=has,eye=1.1 if has else 1.3,arms='give' if has else('high' if t<sn+1.2 else 'pray'),item=dove if has else None,bow=.14*ease((t-a)/.5) if has else 0,look=(-1,-.5),shake=.3)
    if not has:M_()
    meo(ctx,t,look=(1,.6) if t<sn+.6 else(.5,.1),lid=.35 if t<sn else(.88 if t<tn-.1 else .5),brow=.6 if t<sn else -1,mood='flat' if t<sn else 'smug',mopen=.75*ease((t-sn+.15)/.2)*(1-ease((t-sn-.42)/.12))+(.55*m),hrot=.05+.03*math.sin(t*2),pawp=(lerp(110,372,pu),lerp(-60,-190,pu)) if not xr else(196+7*math.sin(t*7),-352),pawr=lerp(.2,-.9,pu) if not xr else 2.4,claw=.4 if not xr else .2,palm=0,cheek=ck,stuff=tam if xr else(fe if ea and t<tn-.2 else None))
    if has:M_()
    goi(ctx,'NGOẠM!',620,430,140,t,sn+.05,sn+1.1,(255,232,120),(110,20,10),-.05)
def c_ca(ctx,t):
    a=S('ca')-.3;e=E_('ca');th=e+.45;ea=th+.6;bp=ea+1.35;lang(ctx,t,'vang',0,44);cho(ctx,t);has=t<th;mo=ease((t-e-.1)/.3)*(1-ease((t-ea)/.12));ck=max(0,math.sin((t-ea)*8.5))*(ea+.15<t<bp-.25);bu=ease((t-bp)/.12)*(1-ease((t-bp-.65)/.2))
    def M_(): re(ctx,t,mouth=.6*talk(t,'C') if has else 0,smile=has or t>ea,eye=1.1 if has else 1.25,arms=((-150,-150),(-132,-126)) if has else('up' if t<ea else 'pray'),item=carp if has else None,bow=kf(t,(a,.15),(e+.1,.10),(th,-.18),(th+.4,.08)),look=(-1,-.5),shake=.3)
    if not has:M_()
    def tl(c):
        if ea<t<bp-.2: sh(c,"M 60 -372 L 130 -400 C 124 -376 124 -366 132 -340 L 60 -356 Z",'red',5)
    meo(ctx,t,look=(1,.1),lid=.08 if t<ea else(.95 if t<bp else .55),brow=-.7,mood='smug',mopen=max(mo,.55*bu),hrot=.03+.08*mo-.10*bu+.03*math.sin(t*2),pawp=(110,-70) if t<ea else(90,-150),pawr=.2,claw=.2,palm=0,cheek=ck,stuff=tl)
    if has:M_()
    if th<=t<ea:
        q=(t-th)/(ea-th);x=lerp(538,170,q);y=lerp(800,845,q)-230*4*q*(1-q);z_=1.55*(1-.45*max(0,q-.75)/.25);ctx.save();ctx.translate(x,y);ctx.rotate(lerp(.55,-.75,q));ctx.scale(z_,z_);carp(ctx,t,1);ctx.restore()
    goi(ctx,'Ợ…',600,430,200,t,bp,bp+1.0,(255,250,236),(110,20,10),.06)
def hoitho(ctx,t,x0,x1,y0):
    for i_ in range(4): q=((t*.6+i_*.25)%1);x=lerp(x0,x1,q);y=y0+i_*40+math.sin(q*9+i_)*20;ctx.new_path();ctx.move_to(x,y);ctx.curve_to(x-26,y-26,x-52,y+26,x-80,y);ctx.set_source_rgba(1,.97,.86,.9*math.sin(q*3.14));ctx.set_line_width(12);ctx.stroke()
def c_thom(ctx,t):
    a=S('thom')-.3;tk=Wd('thom','Thế')-.3;m=talk(t,'M');lang(ctx,t,'hong',0,50);u=ease((t-tk)/1.0);v=ease((t-Wd('thom','thơm'))/.7);sn_=math.sin(t*9)*(t>tk+.8)
    mouse(ctx,1540,G+18,1.45,t,face=-1,fur='white',robe='cham',hat='quan',eye=1.55,look=(-1,-.2),brow=-2,arms='cheek',sweat=1,shake=.5);bride(ctx,960,G+14,1.42,t,duck=.18*v,eye=1.1+.4*v,mouth=.15,look=(-1,-.4),brow=-1.5,shake=.4*v,sweat=v)
    meo(ctx,t,x=lerp(20,240,u),s=1.74,look=(lerp(0,1,u),.25),lid=lerp(.6,.25,u),brow=-.8,mood='smug',mopen=.62*m,hrot=.03+.08*u+.025*sn_,hdx=30*u+8*sn_,pawp=(lerp(110,335,v),lerp(-70,-410,v)),pawr=-.3+.10*math.sin(t*5),claw=.8,palm=0)
    if t>tk+.6: hoitho(ctx,t,800,480,760)
def rinh(ctx,t,**k): cat2(ctx,-430,G+22,1.6,t,**{**dict(look=(1,.1),lid=.35,brow=-.4,mood='smug',hrot=.10+.03*math.sin(t*2),hdx=20,pawp=(120,-80),claw=.3,palm=0,tail=0),**k})
def c_tam(ctx,t):
    a=S('tam')-.3;tb=Wd('tam','Ba')-.5;lang(ctx,t,'hong',0,54,trees=((1660,1.0),));c=talk(t,'C');th=Wd('tam','chưa')+.35;an=ease((t-th)/.4);think=tb<t<Wd('tam','chưa')-.1;rinh(ctx,t,look=(1,.1),lid=.35-.25*an,mood='smug' if an<.5 else 'flat')
    bride(ctx,960,G+14,1.52,t,eye=1.1+.35*an,look=(-1,-.2) if t<tb else((.5,0) if an<.5 else(-1,.4)),brow=-1.2*(1-an)+3.4*an,mouth=0,shake=.5*an)
    u=ease((t-a)/.45);mouse(ctx,lerp(1200,400,u) if 0 else lerp(300,400,u),G+20,1.62,t,face=-1 if t<tb-.1 else 1,fur='white',robe='cham',hat='quan',eye=1.4 if t<tb else 1.1,mouth=.65*c,look=(-1,-.5) if t<tb else((math.copysign(.8,math.sin(t*5)),-.6) if think else(.7,-.1)),brow=-1.7 if t<tb else .6,arms=((-168,-246),(168,-246)) if t<tb else((-104,-256),(70,-140)),shake=.4*(t<tb),sweat=1,nod=.08*(t>tb))
    if an>.2: ruoi(ctx,t*.55,960,G-470,4)
    mouse(ctx,1480,G+16,1.1,t,face=-1,fur='sage',robe='yel',hat='non',eye=1.3,look=(-1,0),brow=-1.5,ph=2,**GANH)
def c_hoi(ctx,t):
    a=S('hoi')-.3;tb=S('suyt')-.25;lang(ctx,t,'hong',0,56,trees=((1660,1.0),))
    if t<tb:
        b_=talk(t,'B');u=ease((t-a)/.4);clipG(ctx);mouse(ctx,lerp(1080,990,u),G+250,2.5,t,face=-1,fur='white',robe='pink',trim='green',hat='hoa',eye=1.4,mouth=.75*b_,look=(-1,.4),brow=3.6,shake=.4,arms=((-172,-216+20*math.sin(t*7)),(96,-120)),legs=0,nod=.10+.03*math.sin(t*6));ctx.restore();san(ctx)
        rinh(ctx,t,lid=.2,mood='flat',look=(1,-.1));mouse(ctx,330,G+18,1.4,t,face=1,fur='white',robe='cham',hat='quan',eye=1.45,look=(-.9,-1),brow=-2,arms='pray',bow=-.10,shake=.4,sweat=1)
    else:
        c=talk(t,'C');tn=Wd('suyt','nhưng')-.2;w=t<tn;th=Wd('suyt','thơm');rinh(ctx,t,lid=.4,look=(1,-.3),mood='flat')
        bride(ctx,980,G+14,1.54,t,eye=1.15,look=(-1,.1),brow=3.0*(1-ease((t-th)/.5))-.4,smile=t>th+.3,mouth=0,shut=E_('suyt')+.35<t<E_('suyt')+.8)
        mouse(ctx,480,G+20,1.66,t,face=1,fur='white',robe='cham',hat='quan',eye=1.1,mouth=.5*c,look=(-.9,-.1) if w else(.6,.2),brow=-1.2,arms=((-124,-250),(-60,-150)) if t<Wd('suyt','Mình')+.1 else((-150,-206),(-90,-180)),nod=.10,bow=.10,sweat=1)
        mouse(ctx,1500,G+16,1.1,t,face=-1,fur='sage',robe='yel',hat='non',eye=1.05,smile=t>th,look=(-1,0),brow=-1,ph=2,**GANH)
        if th<t<tn+.3:
            for i in range(4): q=((t*.6+i*.25)%1);ctx.save();ctx.translate(720+i*26,G-560-q*150);ctx.scale(.7,.7);sh(ctx,"M 0 34 C -60 -6 -36 -52 0 -22 C 36 -52 60 -6 0 34 Z",'red',5);ctx.restore()
def c_eo(ctx,t):
    a=S('eo')-.75;b=ease((t-a-.35)/.35);m=talk(t,'M');tt=Wd('eo','đi')-.15;w=ease((t-tt)/.3);lang(ctx,t,'ngoc',0,60,trees=())
    cho(ctx,t,1400,1.0,lo=t<tt+.6,cuoi=t>tt+.6);re(ctx,t,x=960,s=1.25,smile=t>tt+.6,eye=1.2)
    clipG(ctx);cat2(ctx,200,G+240,1.92,t,look=(lerp(.8,-.6,b),lerp(.3,-.2,b)),lid=lerp(.15,.55,b),brow=lerp(-.8,1.4,b),mood='flat',mopen=.55*m*(w>.3),hrot=lerp(.05,-.12,b),hdx=-36*b,pawp=(-4,-368) if w<=0 else(lerp(-4,300+24*math.sin(t*8),w),lerp(-368,-330,w)),pawr=lerp(2.6,-1.3+.35*math.sin(t*8),w),claw=.12,palm=0,tail=0);ctx.restore();san(ctx);ruoi(ctx,t*.5,700,800,3)
def c_ve(ctx,t):
    a=S('ve')-.3;e=S('nay')-.3;q=(t-a)/(e-a);lang(ctx,t,'vang',1440,120*q,trees=((-560,1.05),));doan(ctx,lerp(450,1900,q)/1.08,t,1.08,'vui')
def c_nay(ctx,t):
    ta=S('anh')-.2;b_=talk(t,'B');c=talk(t,'C');lang(ctx,t,'hong',0,70);tl=E_('anh')+.05
    for x,f_,r_,h_ in((1270,'sage','red','khan'),(1530,'white','green','non')): mouse(ctx,x,G+16,1.15,t,face=-1,fur=f_,robe=r_,hat=h_,smile=t>ta,shut=t>ta+.6,eye=1.05,look=(-1,0),arms='cheek',brow=-1,ph=x,hop=14*abs(math.sin(t*8+x))*(t>ta+.6))
    bride(ctx,120,G+14,1.54,t,face=1,mouth=.65*b_,eye=1.15,look=(-1,0),brow=3.0*(1-ease((t-tl)/.4))-1*ease((t-tl)/.4),smile=t>tl,shut=t>tl+.25,shake=.25*(t<ta))
    mouse(ctx,730,G+18,1.60,t,face=-1,fur='white',robe='cham',hat='quan',eye=1.4 if t<ta else 1.15,mouth=.6*c,look=(-1,0),brow=-1.8,arms='cheek' if t<ta+.7 else((-20,-190),(-10,-176)),bow=.20*ease((t-ta-.5)/.4)*abs(math.cos((t-ta)*2.2)),sweat=1,shake=.3*(t<ta))
def treo(ctx,t,z,wx,wy):
    a,b=BG['ngoc'];ctx.set_source_rgb(*a);ctx.rectangle(-900,-300,2900,2400);ctx.fill();clipG(ctx);ctx.translate(540,790);ctx.scale(z,z);ctx.translate(-(wx-1300)*FS,-(wy-850)*FS)
    ctx.set_source_rgba(.1,.05,.03,.45);ctx.rectangle(-FW/2+14,-FH/2+20,FW,FH);ctx.fill();ctx.set_source_surface(FULL,-FW/2,-FH/2);ctx.paint()
    for q in(-1,1): limb(ctx,f"M {-FW/2-40} {q*FH/2} L {FW/2+40} {q*FH/2}",'red',30)
    ctx.restore();san(ctx)
def c_nghia(ctx,t):
    a=S('nghia')-.3;tm=S('meo')-.3;tc=Wd('meo','Còn')-.25;tu=S('thuong')-.3;tv=Wd('thuong','Vậy')-.3;e=S('giay')-.3;Z=.655
    z,cx,cy=kf(t,(a,(Z,1300,850)),(tm+.1,(Z+.02,1300,850)),(tm+2.4,(1.38,1760,500)),(tc,(1.42,1760,500)),(tc+1.8,(1.38,1000,500)),(tu,(1.40,960,500)),(tu+2.0,(1.40,1500,500)),(tv,(1.40,1480,500)),(tv+2.0,(1.38,1700,1230)),(e,(1.38,1000,1230)));treo(ctx,t,z,cx,cy)
    pill(ctx,'Tranh Đông Hồ (vẽ lại)',540,G-34,50,INK,(255,226,150),scale=ease((t-Wd('nghia','tranh'))/.4)*(1-ease((t-tm-.2)/.3)));pill(ctx,'Cách hiểu phổ biến',540,G-34,50,INK,(255,226,150),scale=ease((t-tm-.6)/.4)*(1-ease((t-tu)/.3)))
def bdia(ctx,x,y,u,nm,src,c,ve):
    if u<.03:return
    ctx.save();ctx.translate(x,y);ctx.scale(u,u);ell(ctx,0,0,175,175,'white',10);ell(ctx,0,0,150,150,c,7);ve(ctx);pill(ctx,nm,0,205,58,(.13,.10,.09),(255,232,150));text(ctx,src,0,292,56,(255,246,224),8,(70,22,12));ctx.restore()
def v_soi(c):
    for x,y,r_ in((-50,30,46),(40,40,52),(0,-36,50)): ell(c,x,y,r_,r_*.8,'red',6);ln(c,f"M {x-16} {y-12} C {x-6} {y-22} {x+8} {y-22} {x+16} {y-14}",4)
def v_hoe(c):
    limb(c,"M 0 100 C 6 40 -10 -20 0 -100",'green',9,4)
    for i in range(9): y=-96+i*20;q=1 if i%2 else -1;ell(c,q*(18+i*5),y,22,16,'yel',5,rot=q*.4)
    for q in(-1,1): sh(c,f"M 0 80 C {q*50} 50 {q*90} 60 {q*110} 90 C {q*70} 110 {q*30} 104 0 80 Z",'green',5)
def v_cham(c):
    limb(c,"M 0 110 L 0 -90",'sage',9,4)
    for i in range(4):
        for q in(-1,1): y=80-i*48;sh(c,f"M 0 {y} C {q*40} {y-44} {q*90} {y-40} {q*104} {y-14} C {q*80} {y+14} {q*36} {y+14} 0 {y} Z",'cham',5)
    sh(c,"M 0 -70 C -34 -100 -24 -130 0 -144 C 24 -130 34 -100 0 -70 Z",'cham',5)
def v_tre(c):
    limb(c,"M -60 110 L 50 -120",'green',16,5);[ln(c,f"M {-60+k*37-12} {110-k*77} L {-60+k*37+16} {110-k*77+8}",5) for k in(1,2)]
    for x,y,q in((-10,0,1),(20,-60,1),(-30,40,-1),(10,-40,-1)): sh(c,f"M {x} {y} C {x+q*40} {y-26} {x+q*90} {y-10} {x+q*110} {y+26} C {x+q*66} {y+24} {x+q*26} {y+20} {x} {y} Z",'black' if q>0 else 'green',5)
def c_giay(ctx,t):
    a=S('giay')-.3;dinh(ctx,t,'nga');teuF(ctx,-330,G+60,1.0,t,pose='hip',browup=.6);tg=Wd('giay','Giấy')-.2;td=Wd('giay','quét')-.2;tl=Wd('giay','lấp')-.1
    ctx.save();ctx.translate(760,800);ctx.scale(1+.02*math.sin(t),1);ctx.set_source_rgba(.1,.05,.03,.4);ctx.rectangle(-556,-356,1144,744);ctx.fill();ctx.set_source_rgb(*PAPER);ctx.rectangle(-572,-372,1144,744);ctx.fill();k=min(1144/FW,744/FH)*.97;q=1-ease((t-tg)/.6)
    if q>0: ctx.save();ctx.scale(k,k);ctx.set_source_surface(FULL,-FW/2,-FH/2);ctx.paint_with_alpha(q);ctx.restore()
    if t>tg:
        p=ease((t-tg)/.6)
        for i in range(60): x=((i*173)%1080)-540;y=((i*97)%680)-340;an=(i*1.7)%3.1;ctx.set_source_rgba(.62,.50,.32,.45*p);ctx.set_line_width(4);ctx.new_path();ctx.move_to(x,y);ctx.line_to(x+34*math.cos(an),y+34*math.sin(an));ctx.stroke()
        sw=ease((t-td)/1.8);ctx.set_source_rgba(1,1,.98,.78);ctx.rectangle(-572,-372,1144*sw,744);ctx.fill()
        if 0<sw<1: ctx.save();ctx.translate(-572+1144*sw,40*math.sin(t*8));ctx.rotate(.2);limb(ctx,"M 40 60 L 190 330",'yel',26,7);sh(ctx,"M -70 -70 L 30 -120 L 80 70 L 10 100 Z",'nau',7);[ln(ctx,f"M {-60+k_*16} {-60-k_*8} L {-20+k_*12} {86-k_*4}",3) for k_ in range(6)];ctx.restore()
        if t>tl-.8:
            for i in range(26):
                z_=max(0,math.sin(t*4+i*1.9));x=((i*211)%1060)-530;y=((i*131)%660)-330
                if z_>.1: ctx.set_source_rgb(.98,.86,.45);r_=20*z_;ctx.new_path();ctx.move_to(x,y-r_);ctx.curve_to(x,y,x,y,x+r_,y);ctx.curve_to(x,y,x,y,x,y+r_);ctx.curve_to(x,y,x,y,x-r_,y);ctx.curve_to(x,y,x,y,x,y-r_);ctx.fill()
        text(ctx,'GIẤY ĐIỆP',0,-20,150,(178,40,24),a=ease((t-td-.9)/.5));text(ctx,'vỏ cây dó + bột vỏ điệp',0,110,70,(90,50,34),a=ease((t-td-1.3)/.5),w=700)
    ctx.set_source_rgb(.16,.10,.08);ctx.set_line_width(10);ctx.rectangle(-572,-372,1144,744);ctx.stroke();ctx.restore()
def c_mau(ctx,t):
    dinh(ctx,t,'vang');k=0
    ctx.set_source_rgba(.99,.95,.84,.70);ctx.rectangle(-900,-300,2900,G+300);ctx.fill()
    for i,(nm,src,c,v,w_) in enumerate((('ĐỎ','sỏi son','pink',v_soi,'Đỏ'),('VÀNG','hoa hòe','white',v_hoe,'Vàng'),('XANH','lá chàm','sage',v_cham,'Xanh'),('ĐEN','than lá tre','yel',v_tre,'Đen'))): bdia(ctx,40+i*470,650,pop((t-Wd('mau',w_)+.1)/.45)*1.16,nm,src,c,v)
    teuF(ctx,-430,G+66,.95,t,pose='shrug' if t<Wd('mau','Đỏ')-.2 else 'hip',browup=.9);san(ctx)
def c_ket(ctx,t):
    a=S('ket')-.3;dinh(ctx,t);e=E_('ket');tx=Wd('ket','Tễu')-.2
    for x,f_,kw in((960,-1,dict(robe='cham',hat='quan')),(1230,-1,dict(robe='pink',trim='green',hat='hoa'))): mouse(ctx,x,G+18,1.28,t,face=1 if x<1000 else -1,fur='white',smile=1,shut=(t+x*.01)%3<.2 or t>tx,eye=1.05,look=(-.6,0),brow=-1,arms=((-120,-186),(-60,-160)),hop=16*abs(math.sin(t*4+x)),**kw)
    cat2(ctx,1560,G+22,1.05,t,look=(-1,0),lid=.5,brow=-1,mood='smug',pawp=(120,-80),claw=.1,palm=0,hrot=-.05);teuF(ctx,60,G+66,1.18,t,pose='hip' if t<tx else 'shrug',browup=.6,wink=e<t<e+.6)
    q=ease((t-e+.5)/.5)
    if q>0: ctx.set_source_rgba(.99,.95,.84,.55*q);ctx.rectangle(-900,-300,2900,G+300);ctx.fill();goi(ctx,'KỂ CHUYỆN SÂN ĐÌNH',540,640,170,t,e-.4,c=(255,240,200),sc=(110,20,10));goi(ctx,'Tích xưa kể lại, cả nhà cùng nghe',540,810,76,t,e,c=(255,226,130));san(ctx)
D_=lambda k,s='ngoc':(lambda c,t:c_de(c,t,k,s))
TL=[(0,c_mo),(S('ruoc')-.3,c_ruoc),(S('de1')-.3,D_('de1')),(S('khe')-.3,c_khe),(S('ai')-.3,c_ai),(S('moi')-.3,c_moi),(S('da')-.3,c_da),(S('chim')-.3,c_chim),(S('de2')-.3,D_('de2','hong')),(S('ca')-.3,c_ca),(S('thom')-.3,c_thom),(S('tam')-.3,c_tam),(S('hoi')-.3,c_hoi),(S('eo')-.75,c_eo),(S('ve')-.3,c_ve),(S('nay')-.3,c_nay),(S('nghia')-.3,c_nghia),(S('giay')-.3,c_giay),(S('be1')-.3,D_('be1','vang')),(S('mau')-.3,c_mau),(S('be2')-.3,D_('be2','ngoc')),(S('ket')-.3,c_ket)]
SUB=[E_('khe')+.35,S('suyt')-.25]
TAG={'M':('MÈO',(.80,.36,.08),(255,190,90)),'C':('CHÚ RỂ',(.35,.47,.36),(214,240,205)),'B':('CÔ DÂU',(.80,.36,.40),(255,196,190)),'E':('EM BÉ',(.20,.38,.45),(190,226,255)),'D':('TIẾNG ĐẾ',TEAL,(130,232,205)),'T':('CHÚ TỄU',RED,(255,212,90))}
def caps(ctx,t):
    for l in L:
        if not(l['start']-.04<=t<=l['end']+.30):continue
        ws=l['words'];tok=l['text'].split();txt=tok if len(tok)==len(ws) else[w['w'] for w in ws];pg=[[]]
        for i,w in enumerate(txt):
            pg[-1].append(i)
            if(w[-1] in '.!?:…' and len(pg[-1])>=3) or(w[-1]==',' and len(pg[-1])>=4) or len(pg[-1])>=10: pg.append([])
        pg=[p for p in pg if p]
        if len(pg)>1 and len(pg[-1])<=2: z_=pg.pop();pg[-1]=pg[-1]+z_
        cur=pg[0]
        for p in pg:
            if t>=ws[p[0]]['t']-.05:cur=p
        nm,bc,hl=TAG[l['who']];sz=62;ww=[(i,tsurf(txt[i],sz,(255,250,238),10,(28,12,10))[1]-12) for i in cur];tot=sum(w for _,w in ww)+11*(len(ww)-1);_,tw,_h=tsurf(nm,34,(255,246,224));tw+=34;x=960-(tot+tw+26)/2;pill(ctx,nm,x+tw/2,926,34,bc);x+=tw+26
        for i,w in ww: on=t>=ws[i]['t']-.04 and(i+1>=len(ws) or t<ws[i+1]['t']-.04);text(ctx,txt[i],x+w/2,926,sz,hl if on else(255,250,238),10,(28,12,10),scale=1.07 if on else 1);x+=w+11
        return
LAUGH=[(E_('ca')+2.5,1.2),(E_('tam')-.2,1.2),(S('suyt')+2.2,1.2),(E_('anh')+.1,1.5),(E_('ket'),1.8)]
def khan_gia(ctx,t):
    la=max([math.sin(min(1,(t-a)/d)*math.pi) for a,d in LAUGH if 0<t-a<d]+[0]);de=talk(t,'D');eb=talk(t,'E');onD=any(l['who']=='D' and l['start']-.1<=t<=l['end']+.1 for l in L);onE=any(l['who']=='E' and l['start']-.1<=t<=l['end']+.1 for l in L)
    P_=((90,'non'),(320,'khan'),(550,'be2'),(770,'non'),(985,'de'),(1190,'be'),(1400,'khan'),(1620,'non'),(1840,'khan'))
    ctx.save()
    for i,(x,h) in enumerate(P_):
        up=(h=='de')*(30*onD+8*de)+(h=='be')*(30*onE+10*eb);y=1052+(i%2)*10+math.sin(t*1.6+i)*3-la*14*abs(math.sin(t*13+i))-up
        c=((.24,.13,.10),(.10,.18,.20),(.55,.20,.12),(.20,.12,.10),(.12,.36,.32),(.72,.19,.13),(.24,.20,.12),(.10,.18,.20),(.30,.14,.10))[i];ctx.new_path();P(ctx,f"M {x-100} 1200 C {x-100} {y+66} {x-46} {y+44} {x} {y+44} C {x+46} {y+44} {x+100} {y+66} {x+100} 1200 Z");ctx.set_source_rgb(*c);ctx.fill_preserve();outline(ctx,6)
        if(h=='de' and onD) or(h=='be' and onE): limb(ctx,f"M {x+62} {y+90} C {x+110} {y+50} {x+106} {y-6} {x+98} {y-34}",'green' if h=='de' else 'pink',26,5);ell(ctx,x+98,y-42,16,17,'pink',5)
        r=32 if h in('be','be2') else 40;[ell(ctx,x+q*r*1.05,y+6,10,13,'pink',4) for q in(-1,1)];ctx.new_path();ctx.arc(x,y,r,0,7);ctx.set_source_rgb(.10,.07,.065);ctx.fill_preserve();outline(ctx,5)
        if h=='non': sh(ctx,f"M {x-94} {y+10} C {x-44} {y-38} {x-12} {y-70} {x} {y-78} C {x+12} {y-70} {x+44} {y-38} {x+94} {y+10} C {x+38} {y+26} {x-38} {y+26} {x-94} {y+10} Z",'yel',6);[ln(ctx,f"M {x-94+k*24} {y+8-k*18} C {x-24} {y+18-k*17} {x+24} {y+18-k*17} {x+94-k*24} {y+8-k*18}",2.5) for k in(1,2)]
        elif h=='khan': sh(ctx,f"M {x-46} {y-6} C {x-44} {y-58} {x+44} {y-58} {x+46} {y-6} C {x+24} {y-22} {x-24} {y-22} {x-46} {y-6} Z",'cham' if i!=6 else 'red',5)
        elif h=='de': sh(ctx,f"M {x-48} {y+6} C {x-56} {y-56} {x+56} {y-56} {x+48} {y+6} C {x+38} {y+50} {x-38} {y+50} {x-48} {y+6} Z",'red',6);sh(ctx,f"M {x-12} {y+38} L {x-28} {y+74} L {x} {y+56} L {x+28} {y+74} L {x+12} {y+38} Z",'red',5)
        else:
            for q in(-1,0,1): sh(ctx,f"M {x+q*20-9} {y-26+abs(q)*7} C {x+q*24-8} {y-50} {x+q*26} {y-58} {x+q*29} {y-62} C {x+q*26+8} {y-48} {x+q*22+10} {y-38} {x+q*20+9} {y-26+abs(q)*7} Z",'black',4)
    ctx.restore()
def frame(n):
    t=n/FPS;buf=np.zeros((H,W,4),np.uint8);sf=C.ImageSurface.create_for_data(memoryview(buf.reshape(-1)),C.FORMAT_ARGB32,W,H);ctx=C.Context(sf);setlay('RGYWK');k=[i for i,(a,_) in enumerate(TL) if t>=a][-1]
    def ve(k_,tt):
        a_=TL[k_][0];a2=max([a_]+[x for x in SUB if x<=tt]);e_=min([x for x in SUB+[q[0] for q in TL]+[DUR] if x>a2]);z=1.0+.025*min(1,max(0,tt-a2)/max(.5,e_-a2))
        ctx.save();ctx.translate(960,GY);ctx.scale(F16*z,F16*z);ctx.translate(-540,-G);TL[k_][1](ctx,tt);ctx.restore()
    X_=.40;cuts=[c for c in SUB+[q[0] for q in TL[1:]] if 0<=t-c<X_]
    if cuts: c=cuts[0];kp=[i for i,(q,_) in enumerate(TL) if c-.001>=q][-1];ve(kp,c-.001);ctx.push_group();ve(k,t);ctx.pop_group_to_source();ctx.paint_with_alpha(ease((t-c)/X_))
    else: ve(k,t)
    khan_gia(ctx,t);sf.flush();ox,oy=(k*137)%600,(k*211)%700
    M=np.float32([[1,0,-(320+ox)],[0,1,-(320+oy)]]);tex=cv2.warpAffine(TEX,M,(W,H),borderMode=cv2.BORDER_REFLECT);sp=cv2.convertScaleAbs(cv2.warpAffine(SPK,M,(W,H),borderMode=cv2.BORDER_REFLECT),alpha=.7)
    rgb=buf[...,:3].copy();sp3=cv2.merge([sp]*3);pap=np.empty_like(rgb);pap[:]=[int(c*255) for c in PAPER[::-1]];rgb=cv2.add(cv2.multiply(rgb,cv2.bitwise_not(sp3),scale=1/255),cv2.multiply(pap,sp3,scale=1/255));buf[...,:3]=cv2.multiply(rgb,cv2.merge([tex]*3),scale=1/210);buf[...,3]=255;sf.mark_dirty()
    caps(ctx,t);text(ctx,'KỂ CHUYỆN SÂN ĐÌNH',232,44,34,(255,226,150),6,(60,14,8));sf.flush();return buf
if __name__=='__main__':
    if sys.argv[1]=='s':
        out=[cv2.resize(cv2.cvtColor(frame(int(float(x)*FPS)),cv2.COLOR_BGRA2BGR),(640,360),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]];c=3
        for o,x in zip(out,sys.argv[3:]): cv2.putText(o,x,(4,352),0,.6,(255,255,255),2)
        out+=[np.zeros_like(out[0])]*(-len(out)%c);cv2.imwrite(sys.argv[2],np.vstack([np.hstack(out[i:i+c]) for i in range(0,len(out),c)]),[1,88])
    elif sys.argv[1]=='f': cv2.imwrite(sys.argv[2],cv2.cvtColor(frame(int(float(sys.argv[3])*FPS)),cv2.COLOR_BGRA2BGR))
    else:
        a,b=int(sys.argv[3]),min(N,int(sys.argv[4]));o=sys.argv[2];p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','24','-threads','1','-pix_fmt','yuv420p','-g','60','tmp_'+o],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(frame(n).tobytes())
        p.stdin.close();assert p.wait()==0;os.rename('tmp_'+o,o)

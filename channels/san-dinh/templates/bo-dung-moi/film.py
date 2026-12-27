import sys,json,subprocess,os,math
from kit import *;import kit
from acts import *;from teu import teu,stage,water,e as el_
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
PL=(0,)
def mang(ctx,s,c,lw=7): ctx.new_path();P(ctx,s);ctx.set_source_rgb(*c);ctx.fill_preserve();outline(ctx,lw)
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
HAND=[1]
kit.W,kit.H=1920,1080;W,H=1920,1080
F16=.78;GY=862;XL,XR=540-960/F16,540+960/F16
YT=G-GY/F16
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
def lang(ctx,t,sky='nga',gate=0,cam=0,trees=((-560,1.05),(1660,1.0)),sun=1420):
    a,b=BG[sky];ctx.set_source_rgb(*a);ctx.rectangle(-900,-300,2900,2400);ctx.fill()
    ell(ctx,sun-cam*.08,440,84,84,'red',8);ell(ctx,sun-cam*.08,440,62,62,'ora',0)
    for i,(x,y,z) in enumerate(((-300,500,.95),(1130,360,.7),(1600,560,.9),(240,330,.6))): may(ctx,x+math.sin(t*.4+i)*22-cam*.12,y,z)
    o=-cam*.25;mang(ctx,f"M -900 1500 L -900 930 C {-600+o} 740 {-330+o} 780 {-150+o} 920 C {120+o} 730 {470+o} 700 {760+o} 900 C {980+o} 760 {1300+o} 720 {1500+o} 890 C {1700+o} 790 1900 830 2000 900 L 2000 1500 Z",(.60,.72,.55),7)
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

exec(compile(open("canh.py").read(),"canh.py","exec"))
NOI={'đã','mà','là','thì','nên','với','cho','rồi','nó','sao','lại','có','được','mua','đi','trên','ở','nghề','chỉ','để','giành','đúng','cũng','tranh','vào','của','bằng'}
def trang(w):
    """chia phụ đề theo dấu câu; câu dài thì ngắt trước từ nối gần giữa, không cắt từ ghép"""
    P_=[[]]
    for i,x in enumerate(w):
        P_[-1].append(i)
        if x[-1] in '.!?:…,': P_.append([])
    P_=[p for p in P_ if p];O=[]
    for p in P_:
        while len(p)>10:
            m=len(p)/2 if len(p)<=18 else 8;c=[(abs(j-m),j) for j in range(3,len(p)-2) if w[p[j]].lower().strip(',') in NOI and w[p[j-1]].lower() not in NOI];j=min(c)[1] if c and min(c)[0]<=4 else round(m);O.append(p[:j]);p=p[j:]
        O.append(p)
    R=[O[0]]
    for p in O[1:]:
        het=w[R[-1][-1]][-1] in '.!?:…'
        if len(R[-1])==1 and len(R[-1])+len(p)<=11 or len(R[-1])+len(p)<=9 and (len(R[-1])<=3 or (len(p)<=3 and not het)): R[-1]=R[-1]+p
        else: R.append(p)
    return R
def caps(ctx,t):
    for l in L:
        if not(l['start']-.04<=t<=l['end']+.30):continue
        ws=l['words'];tok=l['text'].split();txt=tok if len(tok)==len(ws) else[w['w'] for w in ws];pg=trang(txt)
        cur=pg[0]
        for p in pg:
            if t>=ws[p[0]]['t']-.05:cur=p
        nm,bc,hl=TAG[l['who']];sz=62;ww=[(i,tsurf(txt[i],sz,(255,250,238),10,(28,12,10))[1]-12) for i in cur];tot=sum(w for _,w in ww)+11*(len(ww)-1);
        if tot>1560: sz=54;ww=[(i,tsurf(txt[i],sz,(255,250,238),10,(28,12,10))[1]-12) for i in cur];tot=sum(w for _,w in ww)+11*(len(ww)-1)
        _,tw,_h=tsurf(nm,34,(255,246,224));tw+=34;x=960-(tot+tw+26)/2;pill(ctx,nm,x+tw/2,926,34,bc);x+=tw+26
        for i,w in ww: on=t>=ws[i]['t']-.04 and(i+1>=len(ws) or t<ws[i+1]['t']-.04);text(ctx,txt[i],x+w/2,926,sz,hl if on else(255,250,238),10,(28,12,10),scale=1.07 if on else 1);x+=w+11
        return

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

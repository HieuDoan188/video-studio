# Tập thử A/B: Sự tích Hồ Gươm — nhân vật và cảnh (tranh số cảm hứng Đông Hồ, vẽ mới, không chép tranh có thật)
SKN=(.96,.77,.60)
def cam(ctx,z,cx,cy): ctx.translate(540,790);ctx.scale(z,z);ctx.translate(-cx,-cy)
def blink(t,ph): return ((t+ph)%3.4)<.12
GOLD=(.93,.70,.22)
# ----- NGƯỜI (Lê Thận, Lê Lợi) -----
def nguoi(ctx,x,y,s,t,face=1,m=0,arm='xuoi',walk=0,look=(.6,0),brow=0,ph=0,eye=1,ao='nau',dai='red',mu='khan',rau=0,lean=0,item=None,glow=0):
    ctx.save();ctx.translate(x,y);ctx.scale(face*s,s);ctx.rotate(-.06*lean)
    w=lambda p:28*math.sin(t*7+p)*walk
    for lx,p in((-36,0),(36,3.1)):
        limb(ctx,f"M {lx} -260 L {lx+w(p)} -120",'white',46,6);limb(ctx,f"M {lx+w(p)} -120 L {lx+w(p)*1.3} -20",'pink',30,5);ell(ctx,lx+w(p)*1.3+14,-16,28,13,'pink' if mu!='mao' else 'black',5)
    if mu=='mao': mang(ctx,"M -110 -480 C -150 -380 -160 -200 -150 -150 L 150 -150 C 160 -200 150 -380 110 -480 Z",col(ao),7);[ln(ctx,f"M {-90+k*45} -300 C {-80+k*45} -260 {-70+k*45} -220 {-66+k*45} -170",3) for k in range(5)]
    else: mang(ctx,"M -86 -480 C -116 -410 -116 -330 -100 -246 L 100 -246 C 116 -330 116 -410 86 -480 Z",col(ao),7)
    sh(ctx,"M -104 -290 L 104 -290 L 104 -266 L -104 -266 Z",dai,5);ln(ctx,"M 0 -470 L 0 -300",3)
    def tay(path,c=ao): limb(ctx,path,c,34,6)
    def tayh(px,py): ell(ctx,px,py,20,20,'pink',5)
    if arm=='xuoi': tay("M -80 -460 C -120 -390 -116 -330 -110 -280");tay("M 80 -460 C 120 -390 116 -330 112 -280");tayh(-110,-272);tayh(112,-272)
    elif arm=='chi': tay("M -80 -460 C -120 -390 -116 -330 -110 -280");tayh(-110,-272);tay("M 80 -460 C 140 -460 190 -470 240 -480");tayh(246,-482)
    elif arm=='len':   # hai tay giơ cao (trèo, reo)
        g=10*math.sin(t*8);tay(f"M -80 -460 C -140 -520 -150 -600 {-120+g} -680");tay(f"M 80 -460 C 140 -520 150 -600 {120-g} -680");tayh(-120+g,-688);tayh(120-g,-688)
    elif arm=='keo':   # kéo lưới về phía sau
        k=18*math.sin(t*5);tay(f"M -80 -460 C -20 -420 {80+k} -400 {170+k} -390");tay(f"M 80 -460 C 140 -440 {190+k} -420 {230+k} -400");tayh(170+k,-390);tayh(230+k,-400)
    elif arm=='nang':  # hai tay nâng vật trước ngực
        tay("M -80 -460 C -110 -400 -40 -380 30 -400");tay("M 80 -460 C 130 -420 120 -400 90 -400");tayh(30,-402);tayh(90,-402)
    elif arm=='gai': tay("M -80 -460 C -120 -390 -116 -330 -110 -280");tayh(-110,-272);g=8*math.sin(t*14);tay(f"M 80 -460 C 150 -500 120 -590 {60+g} -620");tayh(60+g,-626)
    if item=='guom': guom(ctx,60,-400,1.0,-1.25,glow,1)
    elif item=='luoi': luoi(ctx,170,-390,t)
    elif item=='chuoi': chuoi_g(ctx,60,-410,1.0,glow)
    elif item=='co': limb(ctx,"M 112 -272 L 112 -760",'nau',14,5);sh(ctx,f"M 112 -760 C {200+10*math.sin(t*4)} -750 {260+16*math.sin(t*4)} -730 {300+20*math.sin(t*4)} -700 C {250+16*math.sin(t*4+1)} -680 {190+10*math.sin(t*4+1)} -670 112 -660 Z",'red',6)
    mang(ctx,"M -30 -500 L -30 -470 C -10 -458 10 -458 30 -470 L 30 -500 Z",SKN,6)
    mang(ctx,"M -78 -560 C -84 -490 -40 -470 0 -470 C 40 -470 84 -490 78 -560 C 74 -620 -74 -620 -78 -560 Z",SKN,7)
    for q in(-1,1):
        ex=q*32+12
        if blink(t,ph+q*.02): ln(ctx,f"M {ex-14} -556 C {ex-6} -548 {ex+6} -548 {ex+14} -556",6)
        else: ell(ctx,ex,-556,14*eye,15*eye,'white',4);ell(ctx,ex+6*look[0],-554+5*look[1],7,8,'ink')
        ln(ctx,f"M {ex-16} {-582-6*brow*q} L {ex+16} {-582+6*brow*q}",6)
    ln(ctx,"M 18 -540 C 26 -526 22 -518 12 -516",4);o=4+m*24
    if rau: sh(ctx,f"M -40 -506 C -30 {-470+o*.5} 30 {-470+o*.5} 50 -506 C 40 -440 10 -420 6 -410 C 0 -420 -30 -440 -40 -506 Z",'black',4)
    mang(ctx,f"M -14 -500 C -2 -496 18 -496 32 -502 C 28 {-498+o} -10 {-498+o} -14 -500 Z",(.58,.12,.09),4)
    if rau: ln(ctx,"M -30 -514 C -10 -524 24 -524 44 -514",5)
    if mu=='khan': sh(ctx,"M -84 -566 C -90 -640 90 -640 84 -566 C 50 -590 -50 -590 -84 -566 Z",'cham' if ao!='cham' else 'red',6);sh(ctx,"M 60 -600 C 100 -610 120 -580 110 -560 C 96 -580 80 -584 60 -580 Z",'cham' if ao!='cham' else 'red',4)
    elif mu=='non': sh(ctx,"M -170 -572 L 0 -690 L 170 -572 C 70 -598 -70 -598 -170 -572 Z",'yel',7)
    elif mu=='mao':
        sh(ctx,"M -86 -566 C -90 -660 90 -660 86 -566 C 50 -584 -50 -584 -86 -566 Z",'black',6);sh(ctx,"M -20 -640 L 0 -690 L 20 -640 Z",'yel',4)
        for q in(-1,1): sh(ctx,f"M {q*80} -600 C {q*150} -620 {q*190} -600 {q*200} -580 C {q*170} -588 {q*130} -588 {q*84} -584 Z",'black',4)
    ctx.restore()
def guom(ctx,x,y,s,rot,glow=0,chuoi=1,chu=0):
    """thanh gươm: lưỡi bạc, chuôi nạm ngọc. gốc = tay cầm"""
    ctx.save();ctx.translate(x,y);ctx.rotate(rot);ctx.scale(s,s)
    if glow>0:
        for r_,a_ in((150,.10),(100,.16),(60,.22)): ctx.set_source_rgba(1,.95,.70,a_*glow);rr(ctx,-r_*.4,-r_*.4-260,r_*.8,520+r_*.8,r_*.4);ctx.fill()
    sh(ctx,"M -16 -30 L -16 -470 L 0 -520 L 16 -470 L 16 -30 Z",'white',5);ln(ctx,"M 0 -40 L 0 -480",2.5)
    if chu:
        for k in range(6): ln(ctx,f"M -6 {-150-k*36} L 6 {-150-k*36}",3)
    if chuoi:
        sh(ctx,"M -60 -36 L 60 -36 L 60 -14 L -60 -14 Z",'yel',5);sh(ctx,"M -14 -14 L 14 -14 L 12 90 L -12 90 Z",'red',5);ell(ctx,0,100,18,18,'yel',5);ell(ctx,0,-25,8,8,'green',3)
    ctx.restore()
def chuoi_g(ctx,x,y,s,glow=0):
    ctx.save();ctx.translate(x,y);ctx.scale(s,s)
    if glow>0:
        for r_,a_ in((130,.12),(80,.2)): ctx.new_path();ctx.arc(0,30,r_,0,7);ctx.set_source_rgba(1,.95,.70,a_*glow);ctx.fill()
    sh(ctx,"M -60 -10 L 60 -10 L 60 12 L -60 12 Z",'yel',5);sh(ctx,"M -14 12 L 14 12 L 12 116 L -12 116 Z",'red',5);ell(ctx,0,126,18,18,'yel',5)
    for gx in(-34,0,34): ell(ctx,gx,1,7,7,'green',3)
    ctx.restore()
def luoi(ctx,x,y,t,w=260,h=200,thing=0):
    """tấm lưới ướt; thing=1 có thanh sắt đen, 2 có lưỡi gươm sáng"""
    ctx.save();ctx.translate(x,y);ctx.rotate(.05*math.sin(t*3))
    for i in range(7): ln(ctx,f"M {-w/2+i*w/6} 0 C {-w/2+i*w/6+10} {h*.5} {-w/2+i*w/6-6} {h*.8} {-w/2*.6+i*w*.6/6} {h}",3)
    for j in range(5): ln(ctx,f"M {-w/2+j*8} {j*h/4} C {-w/4} {j*h/4+14} {w/4} {j*h/4+14} {w/2-j*8} {j*h/4}",3)
    if thing==1: limb(ctx,f"M {-w*.3} {h*.62} L {w*.3} {h*.5}",'black',22,4)
    if thing==2: guom(ctx,-w*.28,h*.64,.55,1.38,1,0)
    for k in range(4): u=(t*1.4+k*.27)%1;ell(ctx,-w*.3+k*w*.2,h+u*90,6,9,'cham',2)
    ctx.restore()
# ----- RÙA VÀNG -----
def rua(ctx,x,y,s,t,m=0,up=1,look=(-.6,0),ngam=0,eye=1):
    """rùa vàng ngoi lên: mai tròn vàng, cổ vươn. up 0..1 = mức nổi"""
    ctx.save();ctx.translate(x,y+(1-up)*320);ctx.scale(s,s)
    mang(ctx,"M -330 0 C -320 -190 -170 -260 0 -262 C 170 -260 320 -190 330 0 Z",GOLD,9)
    for px,py in((-150,-110),(0,-150),(150,-110),(-80,-40),(80,-40),(0,-210)):
        sh(ctx,f"M {px-50} {py} L {px-25} {py-42} L {px+25} {py-42} L {px+50} {py} L {px+25} {py+42} L {px-25} {py+42} Z",'ora',4)
    ln(ctx,"M -330 0 C -150 20 150 20 330 0",6)
    nk=math.sin(t*1.5)*10;limb(ctx,f"M -250 -60 C -330 -120 -360 -200 {-380+nk} -270",'green',86,8)
    ctx.save();ctx.translate(-390+nk,-300);ctx.rotate(-.1+.05*math.sin(t*1.2))
    mang(ctx,"M -120 0 C -120 -80 -50 -110 10 -100 C 80 -90 110 -40 104 10 C 96 60 40 76 -20 70 C -90 64 -120 40 -120 0 Z",col('green'),8)
    for q in(-1,1):
        ex=-30+q*36
        if blink(t,1.1): ln(ctx,f"M {ex-14} -36 C {ex-4} -28 {ex+6} -28 {ex+14} -36",6)
        else: ell(ctx,ex,-36,17*eye,18*eye,'white',4);ell(ctx,ex-6+6*look[0],-34+5*look[1],8,9,'ink')
    o=4+m*30;mang(ctx,f"M -86 22 C -50 32 0 32 40 20 C 30 {26+o} -70 {26+o} -86 22 Z",(.50,.12,.09),4)
    for k in range(5): ln(ctx,f"M {-80+k*30} 60 C {-82+k*30} {90+k%2*10} {-90+k*30} {110+k%2*20} {-96+k*30} {130+k%2*20}",3)  # râu
    ctx.restore();ctx.restore()
# ----- THUYỀN, CÂY ĐA, BỐI CẢNH -----
def thuyen(ctx,x,y,s,t,rong=0):
    ctx.save();ctx.translate(x,y+6*math.sin(t*1.6));ctx.scale(s,s)
    mang(ctx,"M -420 -60 C -300 40 300 40 420 -60 L 380 -110 L -380 -110 Z",(.55,.36,.22) if not rong else(.74,.15,.09),8)
    for i in range(7): ln(ctx,f"M {-340+i*110} -100 C {-336+i*110} -60 {-330+i*110} -30 {-326+i*110} -8",3)
    if rong:
        sh(ctx,"M -380 -110 C -470 -150 -500 -240 -460 -320 C -440 -270 -420 -250 -380 -240 C -420 -200 -410 -150 -380 -110 Z",'yel',7);ell(ctx,-455,-300,14,14,'white',4);ell(ctx,-452,-300,6,7,'ink')
        sh(ctx,"M 380 -110 C 450 -150 470 -210 450 -270 C 430 -220 410 -200 380 -190 Z",'yel',6)
        sh(ctx,"M -200 -110 L -200 -300 L 200 -300 L 200 -110 Z",'yel',6);sh(ctx,"M -250 -300 C -120 -360 120 -360 250 -300 Z",'red',7)
    ctx.restore()
def cay_da(ctx,x,t,glow=0,s=1.0):
    ctx.save();ctx.translate(x,G);ctx.scale(s,s)
    limb(ctx,"M 0 0 C 20 -240 -30 -480 10 -760",'nau',170,8)
    for dx in(-130,-60,70,140): ln(ctx,f"M {dx} -560 C {dx+6} -380 {dx-4} -200 {dx+4} -10",4)
    for dx,dy,r in((-300,-820,230),(260,-860,250),(0,-1000,270),(-180,-660,180),(240,-680,190)): ell(ctx,dx+8*math.sin(t*1.1+dx),dy,r,r*.78,'green',8)
    if glow>0: ctx.new_path();ctx.arc(240,-900,110+20*math.sin(t*5),0,7);ctx.set_source_rgba(1,.95,.70,.55*glow);ctx.fill();chuoi_g(ctx,240,-930,.9,glow)
    ctx.restore()
def nuoc(ctx,t,y0,c=(.20,.38,.45),ap=1):
    ctx.set_source_rgb(*c);ctx.rectangle(-900,y0,2900,G-y0+5);ctx.fill()
    for k in range(6):
        y=y0+30+k*(G-y0-40)/6
        for j in range(9): x=(j*260+k*90+t*30*(1 if k%2 else -1))%2900-900;ln(ctx,f"M {x} {y} C {x+30} {y-12} {x+70} {y-12} {x+100} {y}",3.5*ap)
def song(ctx,t,sky='ngoc',camx=0):
    lang(ctx,t,sky,0,camx,trees=((-640,1.0),(1720,.95)),sun=1380);nuoc(ctx,t,1100)
def ho(ctx,t,sky='vang',thap=0,camx=0):
    a,b=BG[sky];ctx.set_source_rgb(*a);ctx.rectangle(-900,-300,2900,2400);ctx.fill();ell(ctx,1450-camx*.08,420,84,84,'red',8);ell(ctx,1450-camx*.08,420,62,62,'ora',0)
    for i,(x,y,z) in enumerate(((-300,460,.9),(1100,340,.7))): may(ctx,x+math.sin(t*.4+i)*22-camx*.12,y,z)
    o=-camx*.25;mang(ctx,f"M -900 1000 L -900 860 C {-500+o} 800 {-200+o} 820 {100+o} 860 C {500+o} 790 {900+o} 800 {1300+o} 850 C {1600+o} 810 1900 830 2000 860 L 2000 1000 Z",(.60,.72,.55),7)
    for i in range(10): tx=-800+i*300+o;limb(ctx,f"M {tx} 900 L {tx} 820",'nau',14,4);ell(ctx,tx,800,46,40,'green',5)
    nuoc(ctx,t,920,(.24,.45,.50))
    if thap: thap_rua(ctx,thap-camx*.4,980,.8)
    san(ctx)
def thap_rua(ctx,x,y,s):
    ctx.save();ctx.translate(x,y);ctx.scale(s,s)
    sh(ctx,"M -260 40 C -200 -30 200 -30 260 40 Z",'green',6)
    for i,(w,h) in enumerate(((150,120),(118,100),(86,84))):
        y0=-10-sum(hh for _,hh in((150,120),(118,100),(86,84))[:i]);sh(ctx,f"M {-w} {y0} L {-w} {y0-h} L {w} {y0-h} L {w} {y0} Z",'white',6)
        for k in(-1,0,1): sh(ctx,f"M {k*w*.55-18} {y0} L {k*w*.55-18} {y0-h*.55} C {k*w*.55-18} {y0-h*.8} {k*w*.55+18} {y0-h*.8} {k*w*.55+18} {y0-h*.55} L {k*w*.55+18} {y0} Z",'cham',3)
        sh(ctx,f"M {-w-14} {y0-h} L {w+14} {y0-h} L {w} {y0-h-14} L {-w} {y0-h-14} Z",'red',4)
    sh(ctx,"M -40 -318 L 0 -380 L 40 -318 Z",'red',5);ctx.restore()
def nha(ctx,t,toi=1):
    ctx.set_source_rgb(.36,.22,.15) if toi else ctx.set_source_rgb(.62,.42,.28);ctx.rectangle(-900,-300,2900,2400);ctx.fill()
    for i in range(9): ln(ctx,f"M {-800+i*330} -300 L {-800+i*330} {G}",5)
    sh(ctx,f"M -900 {G-20} L 2000 {G-20} L 2000 {G} L -900 {G} Z",'nau',5);san(ctx)
def rung(ctx,t,sky='ngoc'):
    a,b=BG[sky];ctx.set_source_rgb(*a);ctx.rectangle(-900,-300,2900,2400);ctx.fill()
    for i in range(9): bx=-860+i*330;limb(ctx,f"M {bx} {G} C {bx+10} {G-300} {bx-10} {G-600} {bx+10} {G-900}",'sage',40,5);ell(ctx,bx,G-960,140,110,'green',6)
    san(ctx)
def anhsang(ctx,x,y,r,t,a=1):
    for k,(rr_,aa) in enumerate(((r,.14),(r*.66,.22),(r*.38,.35))): ctx.new_path();ctx.arc(x,y,rr_*(1+.05*math.sin(t*6+k)),0,7);ctx.set_source_rgba(1,.94,.66,aa*a);ctx.fill()
def invan(f,t0):
    """hiện cảnh theo từng ván in: đen, đỏ, xanh, vàng, trắng"""
    def g(ctx,t):
        n=int((t-t0)/.24)+1
        if n<5: kit.setlay('KRGYW'[:max(1,n)])
        f(ctx,t);kit.setlay('RGYWK')
    return g
tk=lambda w:(lambda t:talk(t,w))
tN,tH,tU=tk('N'),tk('H'),tk('U')
# ----- các cảnh -----
def c_hook(ctx,t):
    ctx.save();cam(ctx,1.12,600,880);ho(ctx,t,'vang')
    thuyen(ctx,980,G-170,.9,t,rong=1);nguoi(ctx,980,G-272,.9,t,face=-1,m=tH(t),ao='yel',dai='red',mu='mao',rau=1,arm='nang',item='guom',glow=.6,look=(-.8,0),eye=1.25 if t>S('mocda') else 1,brow=-.6 if t>S('mocda') else 0)
    rua(ctx,160,G-120,.85,t,m=tU(t),up=ease((t+.2)/.8),look=(.9,-.3));ctx.restore()
    if t>E_('mocda'): ctx.set_source_rgba(.99,.95,.84,.35*ease((t-E_('mocda'))/.3));ctx.rectangle(-900,-300,2900,G+300);ctx.fill()
def c_mo(ctx,t):
    dinh(ctx,t);q=ease((t-S('chao')+.3)/.8);teuF(ctx,-170,G+60+260*(1-q),1.18,t,pose='hip',browup=.5)
    rua(ctx,1250,G+20,.38,t,up=1,look=(-.8,0));nguoi(ctx,860,G+30,.62,t,face=1,ao='nau',mu='khan',look=(.8,0),ph=1)
    goi(ctx,'SỰ TÍCH',760,470,150,t,S('ten')-.1,c=(255,240,200),sc=(90,18,10));goi(ctx,'HỒ GƯƠM',760,640,170,t,Wd('ten','Hồ')-.1,c=(255,226,130),sc=(70,22,12))
def _song1(ctx,t):
    a=S('xua')-.3;pull=S('keo1')-.2;up=E_('keo1')+.15;thr=S('vut1')
    ctx.save();cam(ctx,*kf(t,(a,(1.0,540,820)),(pull,(1.2,620,880)),(up,(1.5,700,900)),(thr,(1.25,640,880))));song(ctx,t,'ngoc')
    thuyen(ctx,560,G-150,.8,t)
    arm='keo' if pull<t<up+.3 else ('chi' if t>thr else 'xuoi')
    nguoi(ctx,480,G-240,.95,t,m=tN(t),ao='nau',mu='non',arm=arm,look=(.8,.4) if t>up else(.6,0),eye=1.25 if up<t<thr else 1,brow=.6 if up<t<thr else 0,lean=1 if arm=='keo' else 0)
    if pull<t: luoi(ctx,740,G-560+max(0,1-(t-pull)/2)*200,t,thing=1 if t<thr+.3 else 0)
    if t>thr+.2: u=ease((t-thr-.2)/.9);limb(ctx,f"M {800+u*500} {G-500-u*240+u*u*420} L {860+u*500} {G-540-u*240+u*u*420}",'black',22,4)
    ctx.restore()
    if up<t<thr: goi(ctx,'?',640,360,180,t,up+.1,thr,(255,240,190),(60,20,14))
c_song1=invan(_song1,S('xua')-.3)
def c_song2(ctx,t):
    a=S('keo2')-.3;k3=S('keo3')-.3;so=E_('keo3')+.1;sg=E_('keo3')+.35
    if t<so:
        ctx.save();cam(ctx,1.15,620,860);song(ctx,t,'nga',camx=80);thuyen(ctx,520,G-150,.8,t)
        nguoi(ctx,440,G-240,.95,t,m=tN(t),ao='nau',mu='non',arm='keo',lean=1,look=(.8,.4),brow=.5)
        luoi(ctx,700,G-560,t,thing=1);ctx.restore()
        goi(ctx,'LẦN 2' if t<k3 else 'LẦN 3',560,340,120,t,a+.4 if t<k3 else k3+.2,k3 if t<k3 else so,(255,232,150),(110,20,10),-.04)
    else:
        bg(ctx,'cham',t,rays=(540,780),spin=.04);clipG(ctx);g=ease((t-sg)/1.0)
        anhsang(ctx,540,780,520,t,g);guom(ctx,540,1040,1.25,0,g,0,chu=t>sg+.6);ctx.restore();san(ctx)
        pill(ctx,'THUẬN THIÊN',540,330,70,RED,(255,232,150),scale=pop((t-sg-.6)/.4))
def c_ve(ctx,t):
    ctx.save();cam(ctx,1.35,600,860);song(ctx,t,'vang');thuyen(ctx,520,G-150,.8,t)
    nguoi(ctx,500,G-240,1.0,t,m=tN(t),ao='nau',mu='non',arm='nang',item='guom',glow=.4,look=(.6,-.3),brow=-.4);ctx.restore()
def c_nghia(ctx,t):
    a=S('nghia')-.3;u=ease((t-a)/2.4)
    ctx.save();cam(ctx,1.05,620,820);lang(ctx,t,'nga',0,60*u,trees=((-640,1.0),))
    for i in range(4): nguoi(ctx,1050+i*150,G+10,.7,t,face=-1,ao='cham',mu='khan',walk=.4,ph=i,item='co' if i==0 else None,arm='xuoi')
    nguoi(ctx,760,G+10,1.05,t,face=-1,m=0,ao='cham',dai='yel',mu='khan',rau=1,arm='xuoi',look=(-.7,0))
    nguoi(ctx,lerp(-300,420,u),G+10,1.0,t,face=1,ao='nau',mu='non',walk=1 if u<.98 else 0,arm='nang' if u>.98 else 'xuoi',look=(.7,0))
    ctx.restore()
def c_den(ctx,t):
    a=S('den')-.3;gl=Wd('den','sáng')-.2;ga=E_('den')+.25
    ctx.save();cam(ctx,*kf(t,(a,(1.0,600,860)),(gl,(1.45,280,1000)),(ga,(1.6,300,1080))));nha(ctx,t,toi=1)
    g=ease((t-gl)/.6);anhsang(ctx,220,G-120,380,t,g);guom(ctx,140,G-40,.75,1.2,g,0)
    gx=lerp(560,420,ease((t-ga)/.4)) if t<ga+.6 else lerp(420,620,ease((t-ga-.6)/.4))
    ctx.save();ctx.translate(gx,G-20);ctx.scale(-.8 if t<ga+.6 else .8,.8);ell(ctx,0,-80,70,60,'white',6);ell(ctx,60,-140,34,34,'white',6);sh(ctx,"M 52 -186 C 60 -214 80 -214 84 -186 Z",'red',4);sh(ctx,"M 90 -140 L 120 -132 L 90 -124 Z",'yel',4)
    ell(ctx,64,-146,7,7,'ink');limb(ctx,"M -10 -30 L -14 0",'yel',8,3);limb(ctx,"M 20 -30 L 24 0",'yel',8,3);ctx.restore()
    nguoi(ctx,1060,G+10,1.05,t,face=-1,ao='cham',dai='yel',mu='khan',rau=1,look=(-.9,.2),eye=1.25 if t>gl else 1,brow=-.6 if t>gl else 0)
    nguoi(ctx,1380,G+10,.95,t,face=-1,ao='nau',mu='non',look=(-.9,.2),eye=1.2 if t>gl else 1)
    ctx.restore()
    goi(ctx,'TÁC!',620,420,130,t,ga+.4,ga+1.4,(255,232,120),(110,20,10),.05)
def c_rung(ctx,t):
    a=S('rung')-.3;tr=S('treo')-.2;ch=E_('treo')+.2
    ctx.save();cam(ctx,*kf(t,(a,(.92,540,700)),(tr,(1.05,700,700)),(ch,(1.6,900,520))));rung(ctx,t,'ngoc' if t<ch else 'vang')
    cay_da(ctx,700,t,glow=ease((t-Wd('rung','ánh')+.2)/.6) if t<ch+.3 else 1)
    if t<tr: nguoi(ctx,lerp(-200,380,ease((t-a)/2.0)),G+10,1.0,t,ao='cham',dai='yel',mu='khan',rau=1,walk=1,look=(.6,-.6))
    else:
        cy=lerp(G+10,G-560,ease((t-tr-.6)/2.2));nguoi(ctx,770,cy,1.0,t,m=tH(t),ao='cham',dai='yel',mu='khan',rau=1,arm='len',look=(.5,-.8),eye=1.2)
        ctx.save();ctx.translate(560,G-760);ell(ctx,0,0,40,36,'nau',5);ell(ctx,-14,-6,7,7,'ink');ell(ctx,14,-6,7,7,'ink');ctx.restore()  # chú khỉ ngó
    ctx.restore()
def c_chuoi(ctx,t):
    bg(ctx,'vang',t,rays=(540,760),spin=.05);clipG(ctx);a=E_('treo')+.2;g=ease((t-a)/.5)
    anhsang(ctx,540,760,480,t,g);chuoi_g(ctx,540,700,2.4,g);ctx.restore();san(ctx)
def c_vua(ctx,t):
    a=S('mang')-.3;fit=ease((t-S('vua')+.3)/.6)
    ctx.save();cam(ctx,*kf(t,(a,(1.05,620,860)),(S('vua')-.5,(1.6,600,760))));nha(ctx,t,toi=0)
    nguoi(ctx,300,G+10,1.05,t,face=1,ao='cham',dai='yel',mu='khan',rau=1,arm='nang',item='chuoi',glow=.4,look=(.6,0))
    nguoi(ctx,900,G+10,1.05,t,face=-1,m=tN(t),ao='nau',mu='non',arm='nang',look=(-.6,0),eye=1.25 if t>S('vua') else 1)
    bx=lerp(820,420,fit);guom(ctx,bx,G-400-10*(1-fit),.8,-1.57,.5,0)
    ctx.restore()
    if fit>.95: goi(ctx,'VỪA KHÍT!',540,330,120,t,S('vua')+.3,E_('vua')+1.2,(255,232,150),(110,20,10),-.04)
def c_trao(ctx,t):
    ctx.save();cam(ctx,1.3,640,860);nha(ctx,t,toi=0)
    nguoi(ctx,860,G+10,1.05,t,face=-1,m=tN(t),ao='nau',mu='non',arm='nang',item='guom',glow=.5,look=(-.6,0))
    nguoi(ctx,380,G+10,1.08,t,face=1,ao='cham',dai='yel',mu='khan',rau=1,look=(.6,0),brow=-.4);ctx.restore()
def c_thang(ctx,t):
    a=S('thang')-.3;u=(t-a)/6
    ctx.save();cam(ctx,1.0,540+160*u,800);lang(ctx,t,'vang',0,160*u)
    for i in range(7): nguoi(ctx,-500+i*280+120*u,G+10,.62+.04*(i%2),t,face=1,ao='cham',mu='khan',walk=.6,ph=i,item='co' if i%2==0 else None)
    for i in range(3):   # dân gánh gạo
        x=1100+i*230-40*u;nguoi(ctx,x,G+10,.55,t,face=-1,ao='nau',mu='non',walk=.5,ph=i+3);limb(ctx,f"M {x-90} {G-300} L {x+90} {G-300}",'nau',8,3);ell(ctx,x-90,G-260,30,34,'yel',4);ell(ctx,x+90,G-260,30,34,'yel',4)
    ctx.restore()
def c_ho1(ctx,t):
    a=S('len')-.3;n0=E_('len')+.25;u=ease((t-a)/3)
    ctx.save();cam(ctx,*kf(t,(a,(.95,540,800)),(n0,(1.0,540,820)),(n0+2.8,(1.15,420,880))));ho(ctx,t,'vang',camx=40*u)
    thuyen(ctx,lerp(1500,980,u),G-170,.9,t,rong=1);nguoi(ctx,lerp(1500,980,u),G-272,.9,t,face=-1,ao='yel',dai='red',mu='mao',rau=1,arm='nang',item='guom',glow=.3,look=(-.8,.2))
    if t>n0: up=ease((t-n0)/2.8);rua(ctx,160,G-120,.85,t,up=up,look=(.9,-.3))
    ctx.restore()
def c_doi(ctx,t):
    a=S('doi')-.3
    ctx.save();cam(ctx,*kf(t,(a,(1.5,200,800)),(S('biet')-.3,(1.3,820,760))));ho(ctx,t,'vang')
    thuyen(ctx,980,G-170,.9,t,rong=1);nguoi(ctx,980,G-272,.9,t,face=-1,m=tH(t),ao='yel',dai='red',mu='mao',rau=1,arm='nang',item='guom',glow=.4,look=(-.9,.2),eye=1.2 if t<S('biet')+.5 else 1)
    rua(ctx,160,G-120,.85,t,m=tU(t),up=1,look=(.9,-.3));ctx.restore()
def c_bay(ctx,t):
    a=E_('biet')+.25;u=ease((t-a-.6)/1.4);dv=ease((t-a-2.1)/.8)
    ctx.save();cam(ctx,1.1,560,860);ho(ctx,t,'vang')
    thuyen(ctx,980,G-170,.9,t,rong=1);nguoi(ctx,980,G-272,.9,t,face=-1,ao='yel',dai='red',mu='mao',rau=1,arm='len' if t<a+.7 else 'xuoi',look=(-.9,-.3))
    gx=lerp(1000,200,u);gy=lerp(G-640,G-300,u)-240*math.sin(u*math.pi)
    if dv<1: guom(ctx,gx,gy,.9,lerp(0,-1.0,u)+u*6.28,1,1)
    rua(ctx,160,G-120,.85,t,up=1-dv,look=(.9,-.6));ctx.restore()
    if dv>0: anhsang(ctx,160,G-40,200,t,1-dv*.6)
def c_ten2(ctx,t):
    ctx.save();cam(ctx,.95,540,800);ho(ctx,t,'vang');ctx.restore()
    goi(ctx,'HỒ HOÀN KIẾM',540,420,130,t,Wd('ten2','Hoàn')-.15,c=(255,240,200),sc=(90,18,10));goi(ctx,'HỒ GƯƠM',540,580,110,t,Wd('ten2','Gươm')-.15,c=(255,226,130),sc=(70,22,12))
def c_tt(ctx,t):
    dinh(ctx,t,'nga');teuF(ctx,-150,G+66,1.15,t,pose='hip',browup=.5);rua(ctx,1300,G+20,.38,t,up=1,look=(-.8,0));nguoi(ctx,920,G+30,.62,t,face=1,ao='yel',dai='red',mu='mao',rau=1,look=(.6,0))
def c_hoan(ctx,t):
    ctx.save();cam(ctx,1.0,540,820);ho(ctx,t,'nga');ctx.restore()
    pill(ctx,'HOÀN = TRẢ LẠI',540,380,70,RED,(255,232,150),scale=pop((t-Wd('hoan','Hoàn')+.15)/.4))
    pill(ctx,'KIẾM = GƯƠM',540,540,70,TEAL,(235,250,225),scale=pop((t-Wd('hoan','kiếm')+.15)/.4))
def c_thap(ctx,t):
    a=S('thap')-.3;tp=Wd('thap','tháp')-.2
    ctx.save();cam(ctx,*kf(t,(a,(.95,540,820)),(tp,(1.6,560,900))));ho(ctx,t,'ngoc',thap=560);ctx.restore()
    pill(ctx,'GÒ RÙA',260,1180,50,TEAL,(235,250,225),scale=pop((t-Wd('thap','gò')+.1)/.4)) if t<tp+.2 else None
def c_dung(ctx,t):
    ctx.save();cam(ctx,1.7,560,900);ho(ctx,t,'ngoc',thap=560);ctx.restore();teuF(ctx,1480,G+70,.95,t,pose='shrug',browup=.6)
def c_ket(ctx,t):
    dinh(ctx,t);e=E_('ket');tx=Wd('ket','Tễu')-.2;v=t>tx
    teuF(ctx,-300,G+66,1.18,t,pose='hip' if t<tx else 'shrug',browup=.6,wink=e<t<e+.6)
    nguoi(ctx,560,G+20,.85,t,face=1,ao='nau',mu='non',arm='len' if v else 'xuoi');nguoi(ctx,920,G+20,.85,t,face=-1,ao='yel',dai='red',mu='mao',rau=1);rua(ctx,1400,G+30,.4,t,up=1,look=(-.6,0))
    q=ease((t-e+.2)/.5)
    if q>0: ctx.set_source_rgba(.99,.95,.84,.50*q);ctx.rectangle(-900,-300,2900,G+300);ctx.fill();goi(ctx,'KỂ CHUYỆN SÂN ĐÌNH',540,560,170,t,e,c=(255,240,200),sc=(110,20,10));goi(ctx,'Tích xưa kể lại, cả nhà cùng nghe',540,730,76,t,e+.4,c=(255,226,130));san(ctx)
D_=lambda k,s='ngoc':(lambda c,t:c_de(c,t,k,s))
q_=lambda k:S(k)-.3
TL=[(0,c_hook),(q_('chao'),c_mo),(q_('xua'),c_song1),(q_('keo2'),c_song2),(q_('guom'),c_ve),(q_('be_a'),D_('be_a','vang')),
(q_('nghia'),c_nghia),(q_('den'),c_den),(q_('rung'),c_rung),(E_('treo')+.2,c_chuoi),(q_('mang'),c_vua),(q_('de2'),D_('de2','hong')),(q_('trao'),c_trao),(q_('thang'),c_thang),(q_('be_b'),D_('be_b','ngoc')),
(q_('len'),c_ho1),(q_('cham'),D_('cham','vang')),(q_('doi'),c_doi),(E_('biet')+.25,c_bay),(q_('ten2'),c_ten2),
(q_('tt'),c_tt),(q_('be1'),D_('be1','vang')),(q_('hoan'),c_hoan),(q_('thap'),c_thap),(q_('be2'),D_('be2','ngoc')),(q_('dung'),c_dung),(q_('be_ket'),D_('be_ket','ngoc')),(q_('ket'),c_ket)]
SUB=sorted([E_('mocda')+.05,S('vut1')-.2,Wd('den','sáng')-.2,S('biet')-.3])
TAG={'N':('LÊ THẬN',(.42,.27,.16),(240,215,170)),'H':('LÊ LỢI',(.80,.40,.08),(255,205,110)),'U':('RÙA VÀNG',(.17,.40,.30),(200,240,190)),'E':('EM BÉ',(.20,.38,.45),(190,226,255)),'D':('TIẾNG ĐẾ',TEAL,(130,232,205)),'T':('CHÚ TỄU',RED,(255,212,90))}
LAUGH=[(E_(k)+.1,1.2) for k in('vut1','de1','vua','de2','cham','be2')]+[(E_('keo1')+.6,1.2),(E_('den')+1.0,1.2),(E_('ket'),1.8)]

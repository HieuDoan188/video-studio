# Tập 2: Trí khôn của ta đây — nhân vật và cảnh
SKN=(.96,.77,.60)
def cam(ctx,z,cx,cy): ctx.translate(540,790);ctx.scale(z,z);ctx.translate(-cx,-cy)
def blink(t,ph): return ((t+ph)%3.4)<.12
# ----- HỔ -----
def ho(ctx,x,y,s,t,face=1,m=0,van=0,look=(.6,0),brow=0,walk=0,proud=0,ph=0,smoke=0,eye=1,sit=0,shake=0):
    ctx.save();ctx.translate(x+shake*8*math.sin(t*40),y);ctx.scale(face*s,s)
    w=lambda p:30*math.sin(t*(11 if walk>1 else 7)+p)*min(1,walk)
    lw_=[(-200,0),(-120,1.6),(150,3.1),(225,4.7)]
    for i,(lx,p) in enumerate(lw_[:2]+lw_[2:]):
        if i in(1,3): continue
        limb(ctx,f"M {lx} -180 L {lx+w(p)} -14",'ora',58,7);ell(ctx,lx+w(p)+8,-14,38,18,'white',6)
    q=math.sin(t*2.2+ph)*.25;tail=f"M -255 -255 C -350 -280 {-420+20*q} {-380+60*q} {-360+40*q} {-470+30*q}"
    limb(ctx,tail,'ora',30,7);ell(ctx,-360+40*q,-470+30*q,18,18,'black',4)
    if smoke:
        for i in range(4):
            u=(t*.8+i*.25)%1;ctx.new_path();ctx.arc(-360+40*q-20*u,-490-140*u,16+30*u,0,7);ctx.set_source_rgba(.55,.52,.5,.5*(1-u)*smoke);ctx.fill()
    mang(ctx,"M -265 -210 C -290 -340 -150 -370 0 -358 C 150 -370 265 -340 275 -235 C 285 -160 220 -135 120 -140 L -150 -140 C -235 -135 -260 -165 -265 -210 Z",col('ora'),7)
    sh(ctx,"M -185 -158 C -100 -130 100 -130 195 -158 C 150 -182 -150 -182 -185 -158 Z",'white',0)
    n=int(round(van*8))
    for i in range(n):
        sx=-200+i*58;sh(ctx,f"M {sx-14} -356 C {sx-6} -310 {sx+8} -282 {sx} -246 C {sx+22} -280 {sx+24} -318 {sx+14} -358 Z",'black',2)
    for i,(lx,p) in enumerate(lw_):
        if i not in(1,3): continue
        limb(ctx,f"M {lx} -180 L {lx+w(p)} -14",'ora',62,7);ell(ctx,lx+w(p)+8,-14,40,19,'white',6)
    ctx.save();ctx.translate(300,-360);ctx.rotate(-.18*proud+.04*math.sin(t*1.7+ph));ctx.translate(-300,360)
    for q_ in(-1,1): ell(ctx,300+q_*62,-458,36,36,'ora',7);ell(ctx,300+q_*62,-456,18,18,'pink',0)
    ell(ctx,300,-372,128,110,'ora',8)
    if van>.5:
        for dx in(-26,0,26): sh(ctx,f"M {300+dx-8} -470 L {300+dx} -420 L {300+dx+8} -470 Z",'black',2)
        for q_ in(-1,1): ln(ctx,f"M {300+q_*128} -380 L {300+q_*90} -372 M {300+q_*126} -350 L {300+q_*92} -350",5)
    ell(ctx,330,-318,82,52,'white',6)
    o=6+m*46;mang(ctx,f"M 290 -306 C 310 -300 350 -300 372 -306 C 366 {-302+o} 296 {-302+o} 290 -306 Z",(.55,.10,.08),5)
    sh(ctx,"M 316 -352 L 346 -352 L 331 -330 Z",'black',3)
    for q_ in(-1,1):
        ln(ctx,f"M {330+q_*40} -330 L {330+q_*120} {-342} M {330+q_*40} -318 L {330+q_*118} -310",3)
        ex=300+q_*50+20
        if blink(t,ph+q_*.03): ln(ctx,f"M {ex-22} -392 C {ex-10} -382 {ex+10} -382 {ex+22} -392",6)
        else: ell(ctx,ex,-392,22*eye,24*eye,'white',5);ell(ctx,ex+9*look[0],-390+8*look[1],11,13,'ink')
        ln(ctx,f"M {ex-26} {-428-10*brow*q_} L {ex+26} {-428+10*brow*q_}",8)
    ctx.restore();ctx.restore()
# ----- TRÂU -----
def trau(ctx,x,y,s,t,face=1,m=0,chew=0,laugh=0,rang=1,ph=0,walk=0,yoke=0,look=(.5,0),roll=0,sleepy=1):
    ctx.save();ctx.translate(x,y);ctx.scale(face*s,s);ctx.rotate(roll)
    w=lambda p:24*math.sin(t*5+p)*walk
    for lx,p in((-210,1.6),(170,4.7)): limb(ctx,f"M {lx} -200 L {lx+w(p)} -16",'cham',66,7);ell(ctx,lx+w(p),-14,34,16,'black',4)
    q=math.sin(t*1.8+ph)*.2;limb(ctx,f"M -300 -330 C -350 -300 {-360+20*q} -230 {-350+30*q} -170",'cham',14,5);ell(ctx,-350+30*q,-160,14,24,'black',3)
    mang(ctx,"M -305 -250 C -330 -410 -160 -440 20 -430 C 200 -440 305 -400 315 -290 C 325 -205 265 -180 160 -180 L -205 -180 C -285 -180 -305 -210 -305 -250 Z",col('cham'),8)
    ln(ctx,"M -200 -380 C -120 -400 -40 -404 40 -400 M -150 -330 C -80 -346 0 -350 70 -346",3.5)
    for lx,p in((-130,0),(250,3.1)): limb(ctx,f"M {lx} -200 L {lx+w(p)} -16",'cham',70,7);ell(ctx,lx+w(p),-14,36,17,'black',4)
    if yoke: limb(ctx,"M 250 -470 C 270 -420 280 -380 285 -330",'nau',24,6)
    hx,hy=380,-330;ctx.save();ctx.translate(hx,hy);ctx.rotate(-.25*laugh*abs(math.sin(t*9))-.05*chew*math.sin(t*6));ctx.translate(-hx,-hy)
    for q_ in(-1,1): sh(ctx,f"M {350+q_*20} -420 C {300+q_*60} -500 {220+q_*30} -520 {160+q_*10} {-470-q_*10} C {230+q_*20} -480 {290+q_*40} -470 {330+q_*20} -405 Z",'white',6)
    ell(ctx,300,-400,40,22,'cham',6,rot=-.5)
    mang(ctx,"M 300 -430 C 380 -455 450 -410 462 -330 C 472 -262 445 -222 392 -222 C 340 -222 305 -262 295 -330 Z",col('cham'),8)
    ell(ctx,425,-250,58,40,'sage',6);ell(ctx,410,-252,8,6,'ink');ell(ctx,442,-252,8,6,'ink')
    o=m*34+laugh*40+chew*8*abs(math.sin(t*6))
    if o>4:
        mang(ctx,f"M 385 -222 C 405 -214 440 -214 460 -224 C 456 {-218+o} 392 {-218+o} 385 -222 Z",(.55,.10,.08),5)
        if laugh: (sh(ctx,"M 398 -222 L 450 -222 L 448 -210 L 400 -210 Z",'white',3) if rang else sh(ctx,"M 396 -222 C 410 -212 440 -212 452 -224 Z",'pink',3))
    if sleepy and not laugh:
        if blink(t,ph): ln(ctx,"M 336 -372 C 348 -364 362 -364 374 -372",6)
        else: ell(ctx,355,-372,18,20,'white',5);ell(ctx,358+7*look[0],-370+6*look[1],9,11,'ink');ln(ctx,"M 336 -376 C 348 -388 362 -388 375 -378",6)
    else: ln(ctx,"M 336 -372 C 348 -386 362 -386 374 -372",7)
    ctx.restore();ctx.restore()
def cay_(ctx,x,s,t):
    """cái cày gỗ"""
    ctx.save();ctx.translate(x,G);ctx.scale(s,s);limb(ctx,"M 0 -20 L 160 -10",'nau',22,6);limb(ctx,"M 40 -16 C 30 -120 0 -220 -40 -300",'nau',20,6);limb(ctx,"M -40 -300 L -100 -310",'nau',16,5);sh(ctx,"M 150 -24 L 220 -8 L 150 4 Z",'black',4);ctx.restore()
# ----- BÁC NÔNG DÂN -----
def bac(ctx,x,y,s,t,face=1,m=0,arm='xuoi',walk=0,look=(.6,0),brow=0,ph=0,lui=0,eye=1):
    ctx.save();ctx.translate(x,y);ctx.scale(face*s,s);ctx.rotate(-.06*lui)
    w=lambda p:28*math.sin(t*7+p)*walk
    for lx,p in((-36,0),(36,3.1)):
        limb(ctx,f"M {lx} -260 L {lx+w(p)} -120",'white',46,6);limb(ctx,f"M {lx+w(p)} -120 L {lx+w(p)*1.3} -20",'pink',30,5);ell(ctx,lx+w(p)*1.3+14,-16,28,13,'pink',5)
    mang(ctx,"M -86 -480 C -116 -410 -116 -330 -100 -246 L 100 -246 C 116 -330 116 -410 86 -480 Z",col('nau'),7)
    sh(ctx,"M -104 -290 L 104 -290 L 104 -266 L -104 -266 Z",'red',5);ln(ctx,"M 0 -470 L 0 -300",3)
    def tay(path,c='nau'): limb(ctx,path,c,34,6)
    if arm=='xuoi': tay("M -80 -460 C -120 -390 -116 -330 -110 -280");tay("M 80 -460 C 120 -390 116 -330 112 -280");ell(ctx,-110,-272,20,20,'pink',5);ell(ctx,112,-272,20,20,'pink',5)
    elif arm=='gai': tay("M -80 -460 C -120 -390 -116 -330 -110 -280");ell(ctx,-110,-272,20,20,'pink',5);g=8*math.sin(t*14);tay(f"M 80 -460 C 150 -500 120 -590 {60+g} -620");ell(ctx,60+g,-626,20,20,'pink',5)
    elif arm=='chi': tay("M -80 -460 C -120 -390 -116 -330 -110 -280");ell(ctx,-110,-272,20,20,'pink',5);tay("M 80 -460 C 140 -460 190 -470 240 -480");ell(ctx,246,-482,20,20,'pink',5)
    elif arm=='om':
        sh(ctx,"M -60 -470 C -40 -560 120 -560 160 -470 C 190 -380 150 -300 60 -300 C -20 -300 -80 -380 -60 -470 Z",'yel',6)
        for i in range(7): ln(ctx,f"M {-30+i*26} -520 C {-20+i*24} -440 {-10+i*24} -380 {0+i*22} -320",3)
        tay("M -80 -460 C -60 -380 0 -360 60 -380");tay("M 80 -460 C 150 -420 150 -370 110 -360");ell(ctx,60,-380,20,20,'pink',5);ell(ctx,110,-360,20,20,'pink',5)
    elif arm=='duoc':
        tay("M -80 -460 C -120 -390 -116 -330 -110 -280");ell(ctx,-110,-272,20,20,'pink',5);tay("M 80 -460 C 140 -480 160 -540 170 -600");limb(ctx,"M 170 -560 L 180 -720",'nau',18,5)
        f=math.sin(t*13)*8;sh(ctx,f"M 156 -720 C 150 -760 176 -790 {182+f} -830 C 196 -790 214 -760 206 -720 Z",'ora',4);sh(ctx,f"M 170 -722 C 168 -746 182 -760 {186+f*.6} -786 C 194 -758 200 -742 194 -722 Z",'yel',0);ell(ctx,170,-602,20,20,'pink',5)
    elif arm=='roi': tay("M -80 -460 C -120 -390 -116 -330 -110 -280");ell(ctx,-110,-272,20,20,'pink',5);tay("M 80 -460 C 130 -430 160 -400 180 -380");ell(ctx,184,-378,20,20,'pink',5);ln(ctx,"M 184 -378 C 240 -440 300 -440 330 -400",4)
    mang(ctx,"M -30 -500 L -30 -470 C -10 -458 10 -458 30 -470 L 30 -500 Z",SKN,6)
    mang(ctx,"M -78 -560 C -84 -490 -40 -470 0 -470 C 40 -470 84 -490 78 -560 C 74 -620 -74 -620 -78 -560 Z",SKN,7)
    for q in(-1,1):
        ex=q*32+12
        if blink(t,ph+q*.02): ln(ctx,f"M {ex-14} -556 C {ex-6} -548 {ex+6} -548 {ex+14} -556",6)
        else: ell(ctx,ex,-556,14*eye,15*eye,'white',4);ell(ctx,ex+6*look[0],-554+5*look[1],7,8,'ink')
        ln(ctx,f"M {ex-16} {-582-6*brow*q} L {ex+16} {-582+6*brow*q}",6)
    ln(ctx,"M 18 -540 C 26 -526 22 -518 12 -516",4);o=4+m*24;mang(ctx,f"M -14 -500 C -2 -496 18 -496 32 -502 C 28 {-498+o} -10 {-498+o} -14 -500 Z",(.58,.12,.09),4)
    sh(ctx,"M -170 -572 L 0 -690 L 170 -572 C 70 -598 -70 -598 -170 -572 Z",'yel',7);[ln(ctx,f"M {-130+k*30} {-578+k*0} L {-10+k*5} {-676+k*12}",2.5) for k in range(3)]
    ctx.restore()
# ----- bối cảnh -----
def dong(ctx,t,sky='nga',camx=0,cay=1,tree=0):
    lang(ctx,t,sky,0,camx,trees=((-640,1.0),) if tree else ((-640,1.0),(1720,.95)),sun=1380)
    if cay:
        sh(ctx,f"M -900 {G-150} L 2000 {G-150} L 2000 {G} L -900 {G} Z",'nau',0)
        for i in range(9): ln(ctx,f"M -900 {G-140+i*16} C 0 {G-150+i*16} 900 {G-130+i*16} 2000 {G-140+i*16}",3)
        for i in range(30): x=-880+i*100-camx*.6%100;[ln(ctx,f"M {x+d} {G-150} L {x+d-6} {G-200}",4) for d in(0,14)]
    if tree: goc(ctx,tree,t)
def goc(ctx,x,t):
    limb(ctx,f"M {x} {G} C {x+10} {G-200} {x-10} {G-420} {x+20} {G-600}",'nau',130,8)
    for dx,dy,r in((-160,-640,150),(120,-700,170),(0,-800,180),(-60,-560,120),(180,-560,120)): ell(ctx,x+dx+6*math.sin(t*1.2+dx),G+dy,r,r*.8,'green',7)
    ln(ctx,f"M {x-30} {G-300} C {x-10} {G-280} {x+10} {G-280} {x+30} {G-300}",3)
def khoi(ctx,t,x,y,a,n=10,R=260):
    for i in range(n):
        u=(t*.25+i/n)%1;px=x+math.sin(i*2.3+t*.7)*R*.8;py=y-u*520;r=110+120*u
        ctx.new_path();ctx.arc(px,py,r,0,7);ctx.set_source_rgba(.93,.90,.86,a*(.85-.5*u));ctx.fill()
def invan(f,t0):
    """hiện cảnh theo từng ván in: đen, đỏ, xanh, vàng, trắng"""
    def g(ctx,t):
        n=int((t-t0)/.24)+1
        if n<5: kit.setlay('KRGYW'[:max(1,n)])
        f(ctx,t);kit.setlay('RGYWK')
    return g
talkH=lambda t:talk(t,'H');talkN=lambda t:talk(t,'N');talkU=lambda t:talk(t,'U')
# ----- các cảnh -----
def c_hook(ctx,t):
    ctx.save();cam(ctx,1.18,560,900);dong(ctx,t,'vang');trau(ctx,-420,G-40,.95,t,face=1,chew=1,look=(.8,0))
    bac(ctx,420,G+10,1.25,t,face=-1,m=talkN(t),arm='gai' if t>S('mocda') else 'xuoi',look=(-.6,-.3),brow=-.8,lui=1 if t<S('mocda') else 0)
    ho(ctx,1180,G+20,1.05,t,face=-1,m=talkH(t),look=(-.8,0),brow=.8,proud=.6);ctx.restore()
    if t>E_('mocda'): ctx.set_source_rgba(.99,.95,.84,.35*ease((t-E_('mocda'))/.3));ctx.rectangle(-900,-300,2900,G+300);ctx.fill()
def c_mo(ctx,t):
    dinh(ctx,t);q=ease((t-S('chao')+.3)/.8);teuF(ctx,-170,G+60+260*(1-q),1.18,t,pose='hip',browup=.5)
    ho(ctx,1360,G+30,.62,t,face=-1,look=(-.9,0),proud=.3,ph=1);trau(ctx,820,G+30,.55,t,face=1,chew=1,ph=2)
    goi(ctx,'TRÍ KHÔN',760,470,160,t,S('ten')-.1,c=(255,240,200),sc=(90,18,10));goi(ctx,'CỦA TA ĐÂY',760,630,110,t,Wd('ten','của')-.1,c=(255,226,130),sc=(70,22,12))
def _cay(ctx,t):
    a=S('ngaytruoc')-.3;e=S('hora')-.3;u=(t-a)/(e-a);x=lerp(-300,700,u)
    ctx.save();cam(ctx,1.0,540+120*u,790);dong(ctx,t,'nga',camx=120*u);trau(ctx,x+260,G-30,.9,t,walk=1,yoke=1,chew=0,look=(.6,0))
    cay_(ctx,x-130,1.0,t);bac(ctx,x-310,G+10,1.1,t,arm='roi',walk=1,m=0,look=(.6,0))
    if t>E_('ngaytruoc'): bx=x+260+40*math.sin(t*2);hop=12*abs(math.sin(t*5));ell(ctx,bx,G-440-hop,30,22,'black',4);sh(ctx,f"M {bx+26} {G-444-hop} L {bx+50} {G-438-hop} L {bx+26} {G-430-hop} Z",'yel',3);ell(ctx,bx+10,G-448-hop,5,5,'white',0)
    ctx.restore()
c_cay=invan(_cay,S('ngaytruoc')-.3)
def c_hora(ctx,t):
    a=S('hora')-.3;k=S('dep')-.2;u=ease((t-a)/2.4)
    if t<k:
        ctx.save();cam(ctx,1.05,600,800);dong(ctx,t,'ngoc',cay=0)
        for i in range(5): limb(ctx,f"M {-500+i*60} {G} C {-490+i*60} {G-300} {-520+i*60} {G-560} {-480+i*60} {G-760}",'sage',26,5)
        ho(ctx,lerp(-700,420,u),G+10,1.0,t,walk=1 if u<.98 else 0,look=(.6,0),proud=.4 if u>.98 else 0);ctx.restore()
    else:
        z=ease((t-k)/.6);ctx.save();cam(ctx,lerp(1.05,1.5,z),lerp(600,640,z),lerp(800,900,z));dong(ctx,t,'ngoc',cay=0)
        sh(ctx,f"M 120 {G-6} C 300 {G-40} 900 {G-40} 1100 {G-6} C 900 {G+30} 300 {G+30} 120 {G-6} Z",'cham',5)
        ho(ctx,560,G-40,1.0,t,m=talkH(t),look=(.3,.7),proud=1,brow=-.4,eye=1.1)
        ctx.save();ctx.translate(0,2*G-20);ctx.scale(1,-.35);ctx.push_group();ho(ctx,560,G-40,1.0,t,look=(.3,.7),proud=1);ctx.pop_group_to_source();ctx.paint_with_alpha(.35);ctx.restore();ctx.restore()
def c_thay(ctx,t):
    ctx.save();cam(ctx,1.12,520,860);dong(ctx,t,'ngoc');trau(ctx,820,G-30,.9,t,walk=.6,yoke=1);cay_(ctx,450,1.0,t);bac(ctx,300,G+10,1.05,t,arm='roi',walk=.6)
    for i in range(6): limb(ctx,f"M {-520+i*55} {G} C {-510+i*55} {G-260} {-540+i*55} {G-520} {-500+i*55} {G-720}",'sage',28,5)
    ho(ctx,-330,G+10,1.0,t,m=talkH(t),look=(.9,-.1),eye=1.25,brow=-1);ctx.restore()
def c_hoi(ctx,t):
    a=S('trua')-.3;sp=[('trua',(1.0,560,800)),('hoi1',(1.3,300,900)),('dap1',(1.3,760,900)),('trikhon',(1.45,200,860)),('dap2',(1.25,640,900))]
    k=[(S(x)-.35,c) for x,c in sp];z=kf(t,*[(q,c) for q,c in k]+[(E_(sp[-1][0])+1,sp[-1][1])])
    ctx.save();cam(ctx,*z);dong(ctx,t,'vang',tree=1520)
    if t<S('hoi1')-.4: bac(ctx,lerp(800,2300,ease((t-a)/2.5)),G+10,1.0,t,walk=1,face=1)
    up=t>Wd('trikhon','Trí')-.1 and t<E_('trikhon')+.6
    trau(ctx,1000,G-20,.95,t,face=-1,m=talkU(t),chew=0 if talkU(t) else 1,look=(-.8,0))
    ho(ctx,lerp(-700,-150,ease((t-a-1.2)/2.0)),G+20,1.0,t,walk=1 if t<a+3.2 else 0,m=talkH(t),look=(.8,-.1),brow=-.8 if up else .3,eye=1.3 if up else 1)
    ctx.restore()
    if up: goi(ctx,'?',300,420,180,t,Wd('trikhon','Trí'),E_('trikhon')+.5,(255,240,190),(60,20,14))
def _doi(ctx,t):
    a=S('dam')-.3;sp=[('dam',(1.0,640,800)),('xem',(1.25,740,860)),('onha',(1.45,980,880)),('giuc',(1.35,560,880)),('lo',(1.4,940,880)),('hua',(1.45,520,860))]
    z=kf(t,*[(S(x)-.35,c) for x,c in sp]+[(E_('hua')+1.4,(1.7,560,820))])
    ctx.save();cam(ctx,*z);dong(ctx,t,'nga')
    ty=E_('xem')+.1;y_=t>ty+1.0;liec=t>E_('hua')
    bac(ctx,1060,G+10,1.12,t,face=-1,m=talkN(t),arm='gai' if ty<t<S('onha')+.2 else('chi' if S('lo')<t<E_('lo') else 'xuoi'),lui=ty<t<ty+.8,look=(-.7,-.2),eye=1.2 if ty<t<ty+.8 else 1)
    trau(ctx,1560,G-20,.7,t,face=-1,chew=1,ph=1)
    ho(ctx,lerp(-500,260,ease((t-a)/1.6)),G+20,1.05,t,walk=1 if t<a+1.6 else 0,m=talkH(t),look=((.9,.0) if not liec or t>E_('hua')+.9 else(.9,.2)),proud=.8 if S('hua')<t<E_('hua') else 0,brow=.6)
    ctx.restore()
    if ty<t<ty+1.0: goi(ctx,'!',1060,330,180,t,ty+.2,ty+1.0,(255,240,190),(60,20,14))
    goi(ctx,'ỰC!',700,420,140,t,E_('hua')+.4,E_('hua')+1.6,(255,232,120),(110,20,10),-.06)
c_doi=invan(_doi,S('dam')-.3)
def day(ctx,x,n):
    for i in range(n): limb(ctx,f"M {x-140} {G-160-i*50} C {x} {G-130-i*50} {x+200} {G-130-i*50} {x+360} {G-170-i*50}",'yel',14,4)
def c_buoc(ctx,t):
    a=S('khongtin')-.3;b=E_('sodau1')+.1;e=S('de2')-.3;u=max(0,min(1,(t-b)/(e-b)))
    ctx.save();cam(ctx,*kf(t,(a,(1.15,720,860)),(S("sodau1")-.3,(1.45,980,880)),(b,(1.2,880,860))));dong(ctx,t,'nga',tree=1140)
    ho(ctx,900,G+20,1.05,t,m=talkH(t),proud=1 if t>S('sodau1') else .2,look=(.2,-.3),brow=-.6)
    if t>b: day(ctx,940,int(u*6)+1);bac(ctx,lerp(620,1460,(math.sin(u*math.pi*5)*.5+.5)),G+10,1.0,t,face=1 if math.cos(u*math.pi*5)>0 else -1,walk=1,arm='xuoi')
    else: bac(ctx,420,G+10,1.08,t,m=talkN(t),arm='chi' if t>Wd('khongtin','buộc')-.2 else 'xuoi',look=(.6,0))
    ctx.restore()
def c_chat(ctx,t):
    ctx.save();cam(ctx,1.7,1020,900);dong(ctx,t,'nga',tree=1140);ho(ctx,900,G+20,1.05,t,m=talkH(t),proud=.6 if t<Wd('chat','hơi') else 0,look=(.0,.7) if t>Wd('chat','hơi')-.2 else(.3,-.3),brow=-1 if t>Wd('chat','hơi')-.2 else .2,shake=.4*(t>Wd('chat','hơi')-.2));day(ctx,940,6);ctx.restore()
def _rom(ctx,t):
    a=S('mangrom')-.3;u=ease((t-a)/2.6);td=Wd('tadat','Trí')-.1;kh=E_('tadat')+.1
    ctx.save();cam(ctx,*kf(t,(a,(1.1,820,860)),(S("gi")-.3,(1.5,1000,900)),(td,(1.2,860,860))));dong(ctx,t,'hong',tree=1140)
    ho(ctx,900,G+20,1.05,t,m=talkH(t),look=(.2,.8) if t<S('tadat') else(-.6,0),brow=-1 if t>S('gi') else 0,eye=1.2);day(ctx,940,6)
    nrom=min(5,int(u*6))
    for i in range(nrom): sh(ctx,f"M {640+i*120} {G} C {650+i*120} {G-90} {700+i*120} {G-130} {720+i*120} {G-140} C {740+i*120} {G-130} {790+i*120} {G-90} {800+i*120} {G} Z",'yel',6)
    if t<td: bac(ctx,lerp(200,520,u),G+10,1.05,t,arm='om' if u<.95 else 'xuoi',walk=u<.95,m=talkN(t))
    else: bac(ctx,lerp(520,260,ease((t-td-1.0)/1.2)),G+10,1.1,t,arm='duoc',m=talkN(t),look=(.8,-.3),face=1,walk=t>td+1.0)
    if t>kh:
        f=ease((t-kh)/.6)
        for i in range(5): fx=720+i*120;sh(ctx,f"M {fx-30} {G} C {fx-40} {G-60*f} {fx} {G-110*f} {fx+8*math.sin(t*12+i)} {G-150*f} C {fx+20} {G-90*f} {fx+40} {G-60*f} {fx+30} {G} Z",'ora',4)
        khoi(ctx,t,960,G-60,min(1,(t-kh)/.8),14,320)
        trong=int((t-kh)*6)%2
    ctx.restore()
    goi(ctx,'TRÍ KHÔN CỦA TA ĐÂY!',540,330,92,t,td+.1,E_('tadat')+.6,(255,232,150),(110,20,10),-.03)
c_rom=invan(_rom,S('mangrom')-.3)
def c_chay(ctx,t):
    a=S('dut')-.3;k=S('sodau2')-.3;u=(t-a)/(E_('sodau2')+.6-a)
    ctx.save();cam(ctx,1.05,600,820);dong(ctx,t,'hong',tree=1300);khoi(ctx,t,1300,G-80,max(0,.9-u),10,260)
    for i in range(4): ln(ctx,f"M {1180-u*1500+i*40} {G-360+i*60} L {1500-u*1500+i*40} {G-360+i*60}",4)
    ho(ctx,lerp(1200,-500,ease(u)),G+20,1.05,t,face=-1,walk=2,van=min(1,max(0,(t-S('sodau2'))/1.5)),m=talkH(t),look=(-.9,-.2),brow=-1,eye=1.2,smoke=1)
    bac(ctx,180,G+10,.9,t,face=1,arm='xuoi',look=(.6,0)) if u<.3 else None;ctx.restore()
def c_van(ctx,t):
    a=S('vang')-.3;ctx.save();cam(ctx,1.4,540,860);dong(ctx,t,'ngoc',cay=0)
    for i in range(8): limb(ctx,f"M {-300+i*220} {G} C {-290+i*220} {G-300} {-320+i*220} {G-560} {-280+i*220} {G-800}",'sage',30,5)
    ho(ctx,560,G+20,1.1,t,face=-1,van=1,look=(-.2,.6),brow=-1,eye=1,m=0);ctx.restore()
def c_trau(ctx,t):
    a=E_('vang')+.25;cp=a+1.9;g=S('gay')
    ctx.save();cam(ctx,1.35,640,880);dong(ctx,t,'vang');sh(ctx,f"M 900 {G} C 900 {G-120} 1040 {G-150} 1140 {G-120} C 1220 {G-90} 1240 {G-30} 1240 {G} Z",'sage',7)
    lg=t<cp;roll=(.15*math.sin(t*10)) if lg else .32
    trau(ctx,640,G-20,1.0,t,face=1,laugh=1 if lg else 0,rang=1 if lg else 0,roll=roll,m=talkU(t),sleepy=not lg,look=(.2,.4))
    ctx.restore()
    goi(ctx,'HA HA HA!',520,420,110,t,a,cp-.2,(255,240,190),(60,20,14),.05);goi(ctx,'CỘP!',1240,520,170,t,cp-.1,cp+1.0,(255,232,120),(110,20,10),-.05)
def c_tudo(ctx,t):
    ctx.save();cam(ctx,1.25,600,860);dong(ctx,t,'nga');trau(ctx,560,G-20,1.0,t,face=1,chew=1,rang=0,look=(.6,.2));ctx.restore();teuF(ctx,1480,G+70,.95,t,pose='shrug',browup=.6)
def giay2(ctx,x,y,w,h):
    ctx.set_source_rgba(.1,.05,.03,.35);ctx.rectangle(x-w/2+12,y-h+16,w,h);ctx.fill();ctx.set_source_rgb(*PAPER);ctx.rectangle(x-w/2,y-h,w,h);ctx.fill()
    ln(ctx,f"M {x-w/2} {y-h} L {x+w/2} {y-h} L {x+w/2} {y} L {x-w/2} {y} Z",7);ln(ctx,f"M {x-w/2+18} {y-h+18} L {x+w/2-18} {y-h+18} L {x+w/2-18} {y-18} L {x-w/2+18} {y-18} Z",3.5)
def c_nghia(ctx,t):
    bg(ctx,'nga',t);clipG(ctx);giay2(ctx,420,G-80,1300,860)
    ctx.save();ctx.translate(420,G-140);ctx.scale(.62,.62);ctx.translate(-540,-G)
    goc(ctx,1150,t);ho(ctx,lerp(980,-200,ease((t-S('nghia1'))/6)),G,1.0,t,face=-1,walk=2,van=1);bac(ctx,560,G,1.0,t,arm='duoc');trau(ctx,140,G-20,.9,t,laugh=1,rang=0)
    ctx.restore();ctx.restore();san(ctx);teuF(ctx,1500,G+70,1.05,t,pose='hip' if t<S('nghia3') else 'shrug',browup=.6)
    pill(ctx,'Nhiều người hiểu rằng',420,330,50,TEAL,(235,250,225),scale=pop((t-Wd('nghia3','Nhiều'))/.4))
def mieng(ctx,t,u,co=0,ham=0):
    """mặt cắt miệng trâu: hàm trên có tấm đệm, hàm dưới có răng cửa, lưỡi cuốn cỏ"""
    ctx.save();ctx.translate(470,1010);ctx.scale(1.15,1.15)
    mang(ctx,"M -560 -330 C -300 -400 160 -380 380 -250 C 450 -210 460 -150 430 -110 L -560 -110 Z",col('cham'),8)
    sh(ctx,"M 150 -126 C 240 -150 360 -150 432 -112 C 410 -70 250 -66 150 -86 Z",'pink',7)
    mang(ctx,"M -560 160 L 380 160 C 430 150 440 90 410 60 C 340 20 120 10 -560 20 Z",col('cham'),8)
    lx=lerp(300,420,u);sh(ctx,f"M 40 30 C 200 0 {lx} -20 {lx+70} 10 C {lx+40} 40 200 50 40 50 Z",'red',5)
    if co:
        for i in range(7): limb(ctx,f"M {500+i*14} {-200+i*8} C {470+i*8} -110 {430+i*6} -60 {lerp(420,330,u)+i*6} {-30+i*5}","green",12,3)
    for i in range(4): sh(ctx,f"M {300+i*30} 40 L {304+i*30} -40 C {310+i*30} -52 {322+i*30} -52 {326+i*30} -40 L {330+i*30} 40 Z",'white',4)
    if ham:
        for i in range(6): sh(ctx,f"M {-480+i*76} -112 L {-480+i*76} -64 L {-420+i*76} -64 L {-420+i*76} -112 Z",'white',4);sh(ctx,f"M {-480+i*76} 22 L {-480+i*76} -26 L {-420+i*76} -26 L {-420+i*76} 22 Z",'white',4)
    ctx.restore()
def c_rang(ctx,t):
    bg(ctx,'ngoc',t,rays=(540,800),spin=.03);clipG(ctx);a=S('that')
    if t<S('dem')-.3: trau(ctx,540,G-20,1.25,t,face=1,chew=1,rang=0,look=(.6,0));ctx.restore();san(ctx);teuF(ctx,1500,G+70,1.0,t,pose='hip',browup=.6);return
    u=ease((t-Wd('an','cuốn'))/1.2) if t>S('an') else 0;mieng(ctx,t,u,co=t>S('an')-.3);ctx.restore();san(ctx)
    pill(ctx,'TẤM ĐỆM RĂNG',1100,560,54,RED,(255,232,150),scale=pop((t-Wd('dem','tấm')+.2)/.4))
    pill(ctx,'RĂNG CỬA DƯỚI',1000,1250,50,INK,(255,226,150),scale=pop((t-Wd('an','răng')+.1)/.4))
    pill(ctx,'LƯỠI',300,1250,50,TEAL,(235,250,225),scale=pop((t-Wd('an','lưỡi')+.1)/.4))
def c_rang2(ctx,t):
    bg(ctx,'ngoc',t,rays=(540,800),spin=.03);clipG(ctx);mieng(ctx,t,0,ham=1);ctx.restore();san(ctx)
    pill(ctx,'RĂNG HÀM',0,560,54,RED,(255,232,150),scale=pop((t-Wd('rangham','răng')+.1)/.4))
    pill(ctx,'NHAI LẠI',1100,560,50,TEAL,(235,250,225),scale=pop((t-Wd('rangham','nhai')+.1)/.4))
def c_vui(ctx,t):
    dinh(ctx,t,'nga');trau(ctx,960,G+20,.9,t,face=-1,chew=1,rang=0,look=(-.8,0));teuF(ctx,-120,G+66,1.15,t,pose='shrug',browup=.8)
def c_ket(ctx,t):
    dinh(ctx,t);e=E_('ket');tx=Wd('ket','Tễu')-.2;v=t>tx;h=14*abs(math.sin(t*5))
    teuF(ctx,-300,G+66,1.18,t,pose='hip' if t<tx else 'shrug',browup=.6,wink=e<t<e+.6)
    bac(ctx,560,G+20,.95,t,face=1,look=(.6,0),arm='xuoi');ho(ctx,1060,G+30,.7,t,face=-1,van=1,brow=-.6,look=(-.6,0),ph=2);trau(ctx,1480,G+30,.62,t,face=-1,chew=1,rang=0,laugh=v,ph=3)
    q=ease((t-e+.2)/.5)
    if q>0: ctx.set_source_rgba(.99,.95,.84,.50*q);ctx.rectangle(-900,-300,2900,G+300);ctx.fill();goi(ctx,'KỂ CHUYỆN SÂN ĐÌNH',540,560,170,t,e,c=(255,240,200),sc=(110,20,10));goi(ctx,'Tích xưa kể lại, cả nhà cùng nghe',540,730,76,t,e+.4,c=(255,226,130));san(ctx)
D_=lambda k,s='ngoc':(lambda c,t:c_de(c,t,k,s))
q_=lambda k:S(k)-.3
TL=[(0,c_hook),(q_('chao'),c_mo),(q_('ngaytruoc'),c_cay),(q_('hora'),c_hora),(q_('thay'),c_thay),(q_('de1'),D_('de1')),(q_('trua'),c_hoi),(q_('be_a'),D_('be_a','vang')),
(q_('dam'),c_doi),(q_('khongtin'),c_buoc),(q_('de2'),D_('de2','hong')),(q_('chat'),c_chat),(q_('be_b'),D_('be_b','ngoc')),(q_('mangrom'),c_rom),(q_('dut'),c_chay),(q_('vang'),c_van),(E_('vang')+.25,c_trau),
(q_('de3'),D_('de3','hong')),(q_('tudo'),c_tudo),(q_('nghia1'),c_nghia),(q_('be1'),D_('be1','vang')),(q_('that'),c_rang),(q_('be2'),D_('be2','ngoc')),(q_('rangham'),c_rang2),(q_('be3'),D_('be3','vang')),(q_('vui'),c_vui),(q_('be_ket'),D_('be_ket','ngoc')),(q_('ket'),c_ket)]
SUB=sorted([S('dep')-.2,E_('mocda')+.05,S('dem')-.3])
TAG={'H':('HỔ',(.80,.40,.08),(255,205,110)),'N':('BÁC NÔNG DÂN',(.42,.27,.16),(240,215,170)),'U':('TRÂU',(.17,.33,.39),(190,226,255)),'E':('EM BÉ',(.20,.38,.45),(190,226,255)),'D':('TIẾNG ĐẾ',TEAL,(130,232,205)),'T':('CHÚ TỄU',RED,(255,212,90))}
LAUGH=[(E_(k)+.1,1.2) for k in('dep','trikhon','onha','sodau1','de2','chat','gi','sodau2','gay','de3','be3')]+[(E_('hua')+.6,1.2),(E_('vang')+1.2,1.6),(E_('ket'),1.8)]

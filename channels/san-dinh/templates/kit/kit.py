# Bộ vẽ "ván khắc gỗ": mỗi hình tô thuộc 1 ván màu, nét thuộc ván đen. LAY = các ván đã in.
import cairocffi as C, numpy as np, math, cv2
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
PAPER=(0.955,0.905,0.79)
COL={'red':(.79,.25,.17),'pink':(.89,.53,.42),'green':(.23,.49,.35),'cham':(.20,.38,.45),'sage':(.60,.70,.60),
 'yel':(.91,.67,.20),'ora':(.90,.54,.20),'white':(.995,.98,.94),'black':(.13,.10,.085),'nau':(.55,.36,.22)}
PLATE={'red':'R','pink':'R','green':'G','cham':'G','sage':'G','yel':'Y','ora':'Y','white':'W','black':'K','nau':'R'}
LAY=set('RGYWK'); GHOST=.30; LW=6.5
def setlay(s,ghost=.30):
    global GHOST; LAY.clear(); LAY.update(s); GHOST=ghost
def col(c): return COL[c] if PLATE[c] in LAY else PAPER
def ink(ctx):
    a=1 if 'K' in LAY else GHOST
    p=PAPER;k=COL['black']; ctx.set_source_rgb(*[k[i]*a+p[i]*(1-a) for i in range(3)])
def P(ctx,s):
    """path mini: M x y / L / C / Z"""
    t=s.replace(',',' ').split();i=0
    while i<len(t):
        c=t[i];i+=1
        if c=='Z':ctx.close_path();continue
        n={'M':2,'L':2,'C':6}[c]
        while i<len(t) and t[i] not in 'MLCZ':
            v=[float(x) for x in t[i:i+n]];i+=n
            {'M':ctx.move_to,'L':ctx.line_to,'C':ctx.curve_to}[c](*v)
def outline(ctx,lw=None):
    lw=lw or LW; ctx.set_line_join(C.LINE_JOIN_ROUND);ctx.set_line_cap(C.LINE_CAP_ROUND); ink(ctx)
    p=ctx.copy_path();ctx.set_line_width(lw);ctx.stroke()
    ctx.save();ctx.translate(lw*.22,lw*.16);ctx.append_path(p);ctx.set_line_width(lw*.8);ctx.stroke();ctx.restore()
def sh(ctx,s,c,lw=None,off=3):
    """tô lệch ván nhẹ + viền"""
    ctx.new_path();P(ctx,s);p=ctx.copy_path();ctx.set_source_rgb(*PAPER);ctx.fill()
    ctx.save();ctx.append_path(p);ctx.clip();ctx.translate(off,off*.6);ctx.append_path(p);ctx.set_source_rgb(*col(c));ctx.fill();ctx.restore()
    ctx.new_path();ctx.append_path(p)
    if lw!=0: outline(ctx,lw)
    ctx.new_path()
def ell(ctx,x,y,rx,ry,c,lw=None,rot=0):
    ctx.new_path();ctx.save();ctx.translate(x,y);ctx.rotate(rot);ctx.scale(rx,ry);ctx.arc(0,0,1,0,7);ctx.restore()
    p=ctx.copy_path();ctx.set_source_rgb(*col(c)) if c!='ink' else ink(ctx);ctx.fill()
    if lw!=0 and c!='ink': ctx.append_path(p);outline(ctx,lw)
    ctx.new_path()
def ln(ctx,s,lw=None): ctx.new_path();P(ctx,s);outline(ctx,lw)
def limb(ctx,s,c,w,lw=6):
    ctx.set_line_cap(C.LINE_CAP_ROUND);ctx.set_line_join(C.LINE_JOIN_ROUND)
    ctx.new_path();P(ctx,s);p=ctx.copy_path();ink(ctx);ctx.set_line_width(w+lw*2);ctx.stroke()
    ctx.append_path(p);ctx.set_source_rgb(*col(c));ctx.set_line_width(w);ctx.stroke();ctx.new_path()

def head(ctx,fur,look=0,brow=0,hat=None,hatc='red',sweat=0,blink=0):
    ell(ctx,42,-338,35,36,fur);ell(ctx,40,-336,18,20,'red',4)
    sh(ctx,"M -128 -262 C -95 -308 -60 -348 -5 -348 C 52 -346 72 -300 62 -262 C 52 -224 0 -212 -40 -222 C -82 -230 -112 -240 -128 -262 Z",fur)
    ell(ctx,-128,-264,11,10,'ink')
    ln(ctx,"M -112 -247 C -95 -238 -80 -238 -62 -246",5)
    sh(ctx,"M -108 -244 L -107 -226 L -94 -226 L -93 -241 Z",'white',4)
    for a in(-14,4,22): ln(ctx,f"M -88 -262 C -60 {-262+a*.4} -35 {-258+a} -14 {-256+a*1.5}",2.6)
    if blink: ln(ctx,"M -62 -298 C -50 -288 -34 -288 -22 -298",5)
    else:
        ell(ctx,-42,-298,21,19,'white',5);ell(ctx,-42+look*10,-297,9.5,10,'ink')
    ln(ctx,f"M -66 {-326+brow*8} C -52 -334 -36 -334 -20 {-326-brow*8}",5)
    if hat=='khan':
        sh(ctx,"M -58 -330 C -50 -372 10 -384 34 -350 C 20 -346 -20 -340 -58 -326 Z",hatc)
        ln(ctx,"M -50 -340 C -20 -362 0 -364 26 -356",4)
    if hat=='quan':
        sh(ctx,"M -30 -362 C -70 -372 -120 -372 -128 -356 C -110 -346 -60 -348 -30 -354 Z",'black',4)
        sh(ctx,"M 20 -372 C 70 -390 118 -386 124 -370 C 104 -358 60 -358 22 -362 Z",'black',4)
        sh(ctx,"M -52 -336 C -56 -380 -40 -392 -18 -392 C -14 -420 20 -420 26 -390 C 36 -372 34 -356 30 -346 C 0 -354 -24 -350 -52 -336 Z",'black')
        ell(ctx,-22,-366,9,9,'yel',3)
    if hat=='non':
        sh(ctx,"M -92 -326 C -40 -372 -20 -410 -4 -424 C 14 -404 44 -364 84 -334 C 30 -346 -40 -342 -92 -326 Z",'yel')
        ln(ctx,"M -50 -350 C -10 -362 20 -362 52 -354",3)
    if hat=='hoa':
        for x,y in((-44,-350),(-18,-366),(12,-366)): ell(ctx,x,y,17,17,'red',4);ell(ctx,x,y,6,6,'yel',2.5)
    if sweat:
        y=-330+ (sweat%1)*70
        ctx.new_path();P(ctx,f"M -78 {y-20} C -92 {y} -90 {y+12} -78 {y+12} C -66 {y+12} -64 {y} -78 {y-20} Z");ctx.set_source_rgb(.62,.80,.86);ctx.fill_preserve();outline(ctx,3.5)

def rat(ctx,fur='white',robe='red',trim='yel',hand=(-95,-190),hat='khan',hatc='green',t=0,ph=0,look=-.6,brow=1,item=None,walk=1,sweat=0,legs=True,half=False,hand2=None,blink=0):
    b=abs(math.sin(t*5.2+ph))*9*walk; st=math.sin(t*5.2+ph)*16*walk
    if not half: limb(ctx,f"M 55 -75 C 130 -40 {175+st*.3} -70 {168+st} -140",fur,8,5)
    if legs:
        for sx,q in((26,-st),(-30,st)):
            limb(ctx,f"M {sx} -80 L {sx+q} -22",'white',30,5); ell(ctx,sx+q-12,-10,31,13,'ink' if robe!='x' else fur)
    ctx.save();ctx.translate(0,-b);ctx.rotate(math.sin(t*5.2+ph)*.02*walk)
    if hand2: limb(ctx,f"M 10 -205 L {hand2[0]} {hand2[1]}",robe,40)
    sh(ctx,"M -42 -240 C -78 -180 -88 -120 -84 -58 C -30 -46 40 -46 88 -58 C 84 -130 68 -200 46 -240 Z",robe)
    sh(ctx,"M -86 -84 L -84 -58 C -30 -46 40 -46 88 -58 L 87 -84 C 40 -72 -30 -72 -86 -84 Z",trim,4.5)
    ln(ctx,"M -30 -225 C -46 -170 -44 -120 -40 -78",4)
    ln(ctx,"M 34 -190 C 46 -150 50 -120 50 -84",3.2)
    sh(ctx,"M -76 -150 C -30 -138 30 -138 72 -152 L 75 -134 C 30 -120 -30 -120 -80 -132 Z",trim,4)
    head(ctx,fur,look,brow,hat,hatc,sweat,blink)
    if item: item(ctx,hand,t+ph)
    hx,hy=hand
    limb(ctx,f"M 8 -205 C {-10} -170 {hx*.5} {hy+34} {hx+18} {hy+8}",robe,42); ell(ctx,hx,hy,17,16,fur,5)
    ctx.restore()

def bird(ctx,h,t):
    f=math.sin(t*6)*5
    ctx.save();ctx.translate(-176,-124);ctx.rotate(-.06);ctx.scale(1.05,1.05)
    sh(ctx,"M 40 8 L 96 2 L 100 18 L 94 32 L 42 32 Z",'cham',4.5);ln(ctx,"M 60 16 L 96 13 M 60 24 L 94 24",3)
    sh(ctx,"M -58 -40 C -50 -68 -16 -66 -10 -38 C -4 -16 38 -14 58 12 C 44 46 -22 52 -40 16 C -48 0 -44 -14 -48 -24 Z",'cham',5)
    sh(ctx,f"M -20 2 C 0 {-20-f} 40 {-14-f} 74 {10-f} C 50 34 6 40 -20 2 Z",'white',4.5);ln(ctx,f"M 6 6 C 24 {2-f*.5} 40 {6-f*.6} 56 {12-f} M 8 18 C 22 18 34 18 46 20",3)
    sh(ctx,"M -56 -46 L -84 -36 L -54 -30 Z",'ora',4);ell(ctx,-36,-45,8,8,'white',3);ell(ctx,-37,-45,3.5,3.5,'ink')
    ctx.restore()
def fish(ctx,h,t):
    x,y=h;ctx.save();ctx.translate(x,y);ctx.rotate(math.sin(t*4)*.09)
    ln(ctx,"M 0 0 L 0 26",5);ctx.translate(0,20);ctx.scale(1.15,1.15)
    sh(ctx,"M -14 118 L -40 158 C -14 148 14 148 40 158 L 14 118 Z",'red',5)
    sh(ctx,"M 0 0 C -46 24 -46 90 -12 124 L 12 124 C 46 90 46 24 0 0 Z",'pink',5)
    sh(ctx,"M 34 50 L 62 72 L 34 88 Z",'red',4)
    ln(ctx,"M -32 38 C -10 50 10 50 32 38",4)
    for yy in(62,80,98):
        for xx in(-18,0,18): ln(ctx,f"M {xx-9} {yy} C {xx-7} {yy+11} {xx+7} {yy+11} {xx+9} {yy}",2.6)
    ell(ctx,-14,24,7,7,'white',3.5);ell(ctx,-14,24,3,3,'ink');ctx.restore()
def horn(ctx,h,t):
    x,y=h;k=1+.06*math.sin(t*10)
    sh(ctx,f"M -112 -254 L -118 -238 L -218 {-268} L -206 {-292} Z",'yel',5)
    ctx.save();ctx.translate(-212,-280);ctx.rotate(-.25);ctx.scale(k,k);sh(ctx,"M 4 -14 C -30 -24 -46 -44 -56 -56 C -72 -20 -72 20 -56 50 C -44 34 -28 20 4 14 Z",'yel',5.5);ell(ctx,-58,-3,14,52,'ora',5);ctx.restore()
def drum(ctx,h,t):
    sh(ctx,"M -152 -190 C -166 -160 -166 -120 -152 -92 L -72 -92 C -58 -120 -58 -160 -72 -190 Z",'red',6)
    ell(ctx,-112,-190,42,15,'white',5.5);ln(ctx,"M -160 -160 L -64 -160 M -160 -122 L -64 -122",4)
    a=abs(math.sin(t*7))*46
    limb(ctx,f"M {h[0]} {h[1]} L {-126} {-206-a}",'yel',9,4)
def flag(ctx,h,t):
    x,y=h;w=lambda k:math.sin(t*5+k)*12
    limb(ctx,f"M {x} {y+110} L {x} -610",'yel',9,4)
    sh(ctx,f"M {x} -600 C {x+60} {-620+w(0)} {x+110} {-580+w(1)} {x+190} {-600+w(2)} L {x+170} {-520+w(2)} L {x+195} {-440+w(2)} C {x+120} {-420+w(1)} {x+60} {-460+w(0)} {x} -440 Z",'red')
    sh(ctx,f"M {x+22} -576 C {x+70} {-590+w(0)} {x+100} {-560+w(1)} {x+146} {-570+w(1.5)} L {x+146} {-468+w(1.5)} C {x+100} {-454+w(1)} {x+60} {-480+w(0)} {x+22} -468 Z",'green',4.5)
    q=w(.8);sh(ctx,f"M {x+46} {-552+q} L {x+122} {-548+q} L {x+122} {-490+q} L {x+46} {-494+q} Z",'white',4);sh(ctx,f"M {x+66} {-536+q} L {x+102} {-534+q} L {x+102} {-506+q} L {x+66} {-508+q} Z",'yel',4)
    for i in range(5): yy=-590+i*31+w(2);sh(ctx,f"M {x+180} {yy} L {x+216} {yy+15} L {x+178} {yy+28} Z",'yel',3.5)
def lantern(ctx,h,t):
    x,y=h;limb(ctx,f"M {x} {y+90} L {x} -480 L {x-60} -500",'yel',8,4)
    ctx.save();ctx.translate(x-60,-498);ctx.rotate(math.sin(t*4)*.13)
    ln(ctx,"M 0 0 L 0 28",4);ell(ctx,0,78,48,50,'red');ln(ctx,"M -22 34 C -34 60 -34 96 -22 122 M 22 34 C 34 60 34 96 22 122 M 0 28 L 0 128",3.5)
    sh(ctx,"M -22 26 L 22 26 L 22 36 L -22 36 Z",'yel',4);sh(ctx,"M -22 122 L 22 122 L 18 134 L -18 134 Z",'yel',4)
    for k in(-10,0,10): ln(ctx,f"M {k} 134 L {k*1.3} 172",3.5)
    ctx.restore()
def long(ctx,h,t):
    x,y=h;limb(ctx,f"M {x} {y+80} L {x} -590",'yel',9,4)
    sh(ctx,f"M {x-150} -540 C {x-120} -620 {x-40} -660 {x} -665 C {x+40} -660 {x+120} -620 {x+150} -540 C {x+60} -560 {x-60} -560 {x-150} -540 Z",'green')
    for k in(-75,0,75): ln(ctx,f"M {x} -660 C {x+k*.7} -630 {x+k} -590 {x+k*1.05} -554",3.5)
    for i in range(9):
        xx=x-144+i*36;yy=-542-14*math.sin(math.pi*i/8);s=math.sin(t*5+i*.6)*5
        sh(ctx,f"M {xx-15} {yy} L {xx+15} {yy} L {xx+12+s} {yy+36} L {xx-12+s} {yy+36} Z",'red' if i%2 else 'yel',3.5)
def horse(ctx,t,ph=0):
    s=math.sin(t*5.2+ph);g=22
    for x,q,c in((-95,s,'pink'),(120,-s,'pink')): limb(ctx,f"M {x+16} -130 L {x+16+q*g*.6} -75 L {x+16+q*g} -18",c,24);ell(ctx,x+10+q*g,-9,24,12,'ink')
    limb(ctx,f"M 178 -205 C 235 -200 {232+s*8} -120 {250+s*14} -80",'yel',26)
    sh(ctx,"M -150 -205 C -100 -250 60 -236 130 -242 C 196 -236 206 -150 180 -112 C 100 -84 -80 -86 -140 -112 C -165 -140 -165 -180 -150 -205 Z",'pink')
    sh(ctx,"M -92 -232 C -118 -300 -150 -350 -182 -382 L -186 -420 L -212 -388 C -250 -360 -278 -320 -296 -292 C -300 -272 -280 -262 -262 -268 C -230 -292 -212 -290 -196 -268 C -186 -210 -172 -160 -148 -130 C -110 -150 -90 -190 -92 -232 Z",'pink')
    for i in range(6): x,y=-178+i*17,-384+i*29; sh(ctx,f"M {x} {y} C {x+34} {y-10} {x+42} {y+20} {x+16} {y+32} Z",'yel',4)
    ell(ctx,-228,-338,12,10,'white',4);ell(ctx,-230,-337,5,5,'ink');ell(ctx,-282,-286,4,4,'ink')
    ln(ctx,"M -262 -340 C -240 -300 -236 -290 -232 -282 M -238 -290 C -180 -300 -140 -260 -60 -262",5)
    sh(ctx,"M -52 -244 C -10 -238 50 -238 92 -244 L 100 -140 C 50 -124 -10 -124 -60 -140 Z",'green');sh(ctx,"M -58 -160 L -60 -140 C -10 -124 50 -124 100 -140 L 99 -160 C 50 -146 -10 -146 -58 -160 Z",'yel',4)
    for x,q in((-115,-s),(100,s)): limb(ctx,f"M {x} -130 L {x+q*g*.6} -75 L {x+q*g} -18",'pink',26);ell(ctx,x-6+q*g,-9,25,12,'ink')
def groom(ctx,t,ph=0,sweat=0,look=-.6):
    b=abs(math.sin(t*5.2+ph))*8;ctx.save();ctx.translate(0,-b*.5);horse(ctx,t,ph)
    ctx.save();ctx.translate(18,-170-b*.4);ctx.scale(.9,.9)
    limb(ctx,"M 0 -60 C -30 -20 -30 10 -34 40",'white',34);ell(ctx,-48,52,30,14,'ink')
    rat(ctx,'white','cham','yel',(-95,-130),'quan',t=t,ph=ph,walk=0,legs=False,sweat=sweat,look=look);ctx.restore();ctx.restore()
def kieu(ctx,t,ph=0,sweat=0,look=-.6,blink=0):
    b=abs(math.sin(t*5.2+ph))*8
    ctx.save();ctx.translate(0,-b)
    limb(ctx,"M -440 -212 L 440 -212",'yel',18)
    sh(ctx,"M -150 -400 L 150 -400 L 158 -84 L -158 -84 Z",'red')
    sh(ctx,"M -112 -386 L 112 -386 L 112 -170 L -112 -170 Z",'white',5)
    ctx.save();ctx.new_path();ctx.rectangle(-110,-384,220,212);ctx.clip();ctx.translate(16,-6);ctx.scale(.86,.86);rat(ctx,'white','pink','green',(-60,-150),'hoa',t=t,ph=ph,walk=0,legs=False,half=True,sweat=sweat,look=look,blink=blink);ctx.restore()
    for s in(-1,1): sh(ctx,f"M {s*112} -386 C {s*70} -386 {s*66} -340 {s*78} -290 C {s*86} -270 {s*112} -270 {s*112} -262 Z",'green',4.5)
    ln(ctx,"M -112 -386 L 112 -386 L 112 -170 L -112 -170 Z",5)
    for x in(-100,-50,0,50,100): ell(ctx,x,-126,17,17,'yel',4)
    sh(ctx,"M -210 -392 C -150 -404 -120 -450 -84 -482 L 84 -482 C 120 -450 150 -404 210 -392 C 216 -420 232 -436 246 -442 C 244 -400 226 -370 196 -366 L -196 -366 C -226 -370 -244 -400 -246 -442 C -232 -436 -216 -420 -210 -392 Z",'yel')
    for x in(-60,0,60): ln(ctx,f"M {x} -480 C {x*1.3} -440 {x*1.9} -410 {x*2.2} -384",3.5)
    sh(ctx,"M -84 -482 C -60 -520 60 -520 84 -482 Z",'red');ell(ctx,0,-528,18,18,'yel')
    for i in range(11): x=-190+i*38;s=math.sin(t*5+i)*4;ln(ctx,f"M {x} -364 L {x+s} -338",4)
    ctx.restore()
def cat(ctx,t,claw=1,look=1,grin=1):
    br=math.sin(t*2.2)*5; r=math.sin(t*3)*.06
    limb(ctx,f"M -150 -40 C -280 -30 -300 -160 {-226+br*2} -250",'ora',34)
    sh(ctx,"M -160 -6 C -225 -170 -150 -330 -50 -350 L 70 -350 C 170 -310 205 -130 180 -6 C 80 8 -80 8 -160 -6 Z",'ora')
    sh(ctx,"M -60 -300 C -110 -200 -90 -60 -40 -10 L 70 -10 C 110 -70 110 -200 80 -300 Z",'white',4.5)
    for y in(-260,-205,-150,-95): ln(ctx,f"M {-176+abs(y+150)*.3} {y} C -150 {y-8} -130 {y+4} -118 {y+14}",9)
    for x in(-90,60): sh(ctx,f"M {x-50} 0 C {x-60} -46 {x+60} -46 {x+66} 0 C {x+40} 12 {x-30} 12 {x-50} 0 Z",'yel');ln(ctx,f"M {x-10} -4 L {x-10} -22 M {x+22} -4 L {x+22} -22",4.5)
    ctx.save();ctx.translate(20,-330+br);ctx.rotate(r*.5);ctx.translate(-20,330)
    for s in(-1,1): sh(ctx,f"M {20+s*150} -470 C {20+s*158} -560 {20+s*150} -606 {20+s*138} -622 C {20+s*96} -600 {20+s*60} -580 {20+s*44} -556 Z",'ora');sh(ctx,f"M {20+s*132} -510 L {20+s*128} -586 L {20+s*82} -556 Z",'red',4)
    sh(ctx,"M 20 -572 C 130 -572 200 -510 196 -426 C 190 -340 110 -306 20 -306 C -70 -306 -150 -340 -156 -426 C -160 -510 -90 -572 20 -572 Z",'ora')
    sh(ctx,"M 20 -410 C 60 -430 120 -410 120 -372 C 110 -330 60 -318 20 -318 C -20 -318 -70 -330 -80 -372 C -80 -410 -20 -430 20 -410 Z",'white',4.5)
    for x in(-24,20,64): ln(ctx,f"M {x} -566 C {x+2} -545 {x} -530 {x-(x-20)*.2} -512",9)
    for s in(-1,1):
        ell(ctx,20+s*70,-462,43,40,'yel',6.5);ell(ctx,20+s*70,-462,34,32,'white',4)
        ell(ctx,20+s*70+look*13,-460,12,24,'ink');ln(ctx,f"M {20+s*116} {-522} C {20+s*90} -528 {20+s*60} -516 {20+s*34} -496",9)
        for a in(-26,0,26): ln(ctx,f"M {20+s*92} {-382+a*.4} C {20+s*150} {-392+a} {20+s*200} {-396+a*1.6} {20+s*240} {-388+a*2.3}",3.6)
    sh(ctx,"M 0 -418 L 40 -418 L 20 -396 Z",'red',5)
    sh(ctx,f"M -48 -376 C -20 -360 60 -360 88 -376 C 80 {-348+grin*14} -40 {-348+grin*14} -48 -376 Z",'red',5.5);ln(ctx,"M 20 -396 L 20 -368",5)
    for x in(-26,60): sh(ctx,f"M {x-9} -368 L {x+9} -368 L {x} -342 Z",'white',4)
    ctx.restore()
    sh(ctx,"M -70 -318 C -20 -288 70 -288 112 -318 L 112 -296 C 70 -264 -20 -264 -74 -294 Z",'green',5);ell(ctx,24,-274,20,20,'yel',5);ln(ctx,"M 24 -272 L 24 -256",4)
    ctx.save();ctx.translate(140,-230);ctx.rotate(math.sin(t*3.4)*.12)
    limb(ctx,"M 0 0 C 50 10 80 -30 96 -80",'ora',56);ctx.translate(100,-100)
    for a in(-.55,-.1,.35):
        ctx.save();ctx.rotate(a);L=26+claw*34;sh(ctx,f"M -9 -36 C -10 {-36-L*.6} 2 {-36-L} 12 {-38-L} C 12 {-36-L*.5} 10 -44 9 -36 Z",'white',4.5);ctx.restore()
    ell(ctx,0,0,48,44,'yel');ell(ctx,0,10,17,13,'red',4)
    for a,b in((-24,-10),(0,-20),(24,-10)): ell(ctx,a,b,8,8,'red',3)
    ctx.restore()
def toad(ctx,t):
    b=abs(math.sin(t*5))*20;ctx.translate(0,-b)
    limb(ctx,"M 90 -70 C 170 -90 180 -30 110 -16",'green',40);limb(ctx,"M -80 -70 L -110 -14",'green',34)
    sh(ctx,"M -190 -120 C -190 -200 -90 -220 0 -190 C 90 -180 150 -120 140 -50 C 60 -14 -110 -14 -160 -50 C -190 -70 -196 -100 -190 -120 Z",'green')
    ell(ctx,-120,-200,32,30,'green');ell(ctx,-124,-202,17,16,'yel',4);ell(ctx,-128,-202,7,8,'ink')
    ln(ctx,"M -188 -112 C -150 -92 -110 -92 -80 -112",6)
    for x,y in((-20,-140),(40,-120),(90,-100),(20,-80),(-50,-80)): ell(ctx,x,y,12,10,'yel',4)

FT='/usr/share/fonts/truetype/google-fonts/ofl/bitter/Bitter[wght].ttf';CJ='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
_f={};_t={}
def font(sz,w=900,cj=False):
    k=(sz,w,cj)
    if k not in _f:
        f=ImageFont.truetype(CJ if cj else FT,sz,index=3 if cj else 0)
        if not cj: f.set_variation_by_axes([w])
        _f[k]=f
    return _f[k]
def tsurf(s,sz,c=(255,246,224),st=0,sc=(35,24,18),w=900,cj=False):
    k=(s,sz,c,st,sc,w,cj)
    if k not in _t:
        f=font(sz,w,cj);x0,y0,x1,y1=f.getbbox(s,stroke_width=st);im=Image.new('RGBA',(x1-x0+8,int(sz*1.78)+2*st),sc+(0,))
        ImageDraw.Draw(im).text((4-x0,st+sz*.22),s,font=f,fill=c+(255,),stroke_width=st,stroke_fill=sc+(255,))
        a=np.asarray(im).astype(np.uint16);al=a[...,3:];b=np.concatenate([(a[...,[2,1,0]]*al//255),al],2).astype(np.uint8).copy()
        if len(_t)>900:_t.clear()
        _t[k]=(C.ImageSurface.create_for_data(bytearray(b.tobytes()),C.FORMAT_ARGB32,b.shape[1],b.shape[0]),b.shape[1],b.shape[0])
    return _t[k]
def text(ctx,s,x,y,sz,c=(255,246,224),st=0,sc=(35,24,18),a=1,scale=1,rot=0,anchor='c',w=900,cj=False):
    if a<=0 or scale<=0.01:return
    S,tw,th=tsurf(s,sz,c,st,sc,w,cj);ctx.save();ctx.translate(x,y);ctx.rotate(rot);ctx.scale(scale,scale)
    ctx.set_source_surface(S,-tw/2 if anchor=='c' else 0,-th*.5);ctx.paint_with_alpha(min(1,a));ctx.restore();return tw
def rr(ctx,x,y,w,h,r):
    ctx.new_path();ctx.arc(x+w-r,y+r,r,-math.pi/2,0);ctx.arc(x+w-r,y+h-r,r,0,math.pi/2);ctx.arc(x+r,y+h-r,r,math.pi/2,math.pi);ctx.arc(x+r,y+r,r,math.pi,1.5*math.pi);ctx.close_path()
def ease(x): x=min(1,max(0,x));return x*x*(3-2*x)
def pop(x):
    if x<=0:return 0
    if x>=1:return 1
    return max(.012,1+2.4*(x-1)**3+1.4*(x-1)**2)

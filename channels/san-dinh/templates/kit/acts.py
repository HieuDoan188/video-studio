# Nhân vật có diễn xuất: chuột (mouse), mèo (cat2). Toạ độ gốc ở chân.
import math
from kit import *
import kit
def disc(ctx,x,y,rx,ry):
    ctx.new_path();ctx.save();ctx.translate(x,y);ctx.scale(rx,ry);ctx.arc(0,0,1,0,7);ctx.restore()
def mhead(ctx,fur,look=(-.6,0),brow=0,eye=1,mouth=0,hat=None,hatc='red',sweat=0,ear=0,shut=0,t=0,smile=0,hatdy=0):
    ctx.save();ctx.translate(42,-318);ctx.rotate(ear);ctx.translate(-42,318)
    ell(ctx,42,-338,37,39,fur);ell(ctx,40,-336,20,22,'red',4);ctx.restore()
    if mouth>.05: sh(ctx,f"M -112 -246 C -100 {-222+mouth*40} -50 {-214+mouth*44} -34 -232 Z",'red',5);sh(ctx,f"M -92 {-226+mouth*22} C -80 {-214+mouth*30} -62 {-214+mouth*30} -54 {-226+mouth*22} Z",'pink',3)
    sh(ctx,"M -130 -262 C -96 -308 -60 -350 -5 -350 C 54 -348 74 -300 64 -262 C 54 -224 0 -212 -40 -222 C -82 -230 -114 -240 -130 -262 Z" if mouth<.05 else "M -130 -270 C -96 -312 -60 -352 -5 -352 C 54 -350 74 -300 64 -262 C 54 -224 10 -212 -30 -228 C -72 -238 -112 -244 -130 -270 Z",fur)
    ell(ctx,-130,-266,12,11,'ink')
    if mouth<.05:
        ln(ctx,"M -114 -247 C -95 -230 -70 -230 -50 -250" if smile else "M -112 -245 C -95 -238 -80 -238 -62 -246",5)
    sh(ctx,"M -110 -246 L -109 -226 L -95 -226 L -94 -243 Z",'white',4)
    for a in(-14,4,22): ln(ctx,f"M -88 -262 C -60 {-262+a*.4} -35 {-258+a} -14 {-256+a*1.5}",2.6)
    if fur!='white': pass
    ell(ctx,-20,-262,15,10,'pink',0)
    if shut: ln(ctx,"M -66 -296 C -52 -312 -34 -312 -20 -296" if smile else "M -66 -304 C -52 -290 -34 -290 -20 -304",6)
    else:
        ell(ctx,-42,-300,23*eye,21*eye,'white',5);ell(ctx,-42+look[0]*11*eye,-299+look[1]*9*eye,10 if eye<1.2 else 7,11 if eye<1.2 else 8,'ink')
    yb=-328-(eye-1)*26;ln(ctx,f"M -68 {yb+brow*9} C -52 {yb-8} -36 {yb-8} -18 {yb-brow*9}",6)
    if sweat:
        for k,(sx,sy) in enumerate(((-88,-318),(86,-312))):
            q=(sweat*1.6+k*.37)%1;x=sx+(sx/40)*q*30;y=sy-50*q*(1-q)*4+q*60
            ctx.new_path();P(ctx,f"M {x} {y-17} C {x-13} {y} {x-11} {y+12} {x} {y+12} C {x+11} {y+12} {x+13} {y} {x} {y-17} Z");ctx.set_source_rgb(.60,.80,.88);ctx.fill_preserve();outline(ctx,3.5)
    ctx.save();ctx.translate(0,hatdy)
    if hat=='khan':
        sh(ctx,"M -58 -332 C -50 -376 10 -388 36 -352 C 20 -348 -20 -342 -58 -328 Z",hatc);ln(ctx,"M -50 -342 C -20 -364 0 -366 26 -358",4)
    if hat=='quan':
        sh(ctx,"M -30 -364 C -70 -374 -120 -374 -128 -358 C -110 -348 -60 -350 -30 -356 Z",'black',4);sh(ctx,"M 20 -374 C 70 -392 118 -388 124 -372 C 104 -360 60 -360 22 -364 Z",'black',4)
        sh(ctx,"M -52 -338 C -56 -382 -40 -394 -18 -394 C -14 -422 20 -422 26 -392 C 36 -374 34 -358 30 -348 C 0 -356 -24 -352 -52 -338 Z",'black');ell(ctx,-22,-368,9,9,'yel',3)
    if hat=='non':
        sh(ctx,"M -98 -326 C -40 -374 -20 -412 -4 -428 C 14 -406 44 -366 90 -334 C 30 -346 -40 -342 -98 -326 Z",'yel');ln(ctx,"M -50 -350 C -10 -364 20 -364 52 -354",3)
    if hat=='hoa':
        for x,y in((-46,-350),(-20,-368),(12,-368),(38,-350)): ell(ctx,x,y,17,17,'red',4);ell(ctx,x,y,6,6,'yel',2.5)
    if hat=='tu':
        sh(ctx,"M -62 -326 C -74 -396 -30 -408 6 -404 C 70 -398 104 -340 96 -262 C 92 -214 70 -196 40 -196 C 66 -230 72 -290 40 -330 C 10 -352 -30 -346 -62 -326 Z",'nau');ln(ctx,"M -40 -352 C 0 -376 50 -352 70 -290",4)
    if hat=='noi':
        sh(ctx,"M -78 -326 C -84 -400 -50 -424 0 -424 C 50 -424 76 -396 72 -330 C 20 -346 -30 -342 -78 -326 Z",'cham');limb(ctx,"M 70 -372 L 128 -388",'cham',12,5);ln(ctx,"M -56 -396 C -44 -408 -30 -412 -14 -412",4)
    ctx.restore()
def mouse(ctx,x,y,s,t,face=-1,fur='sage',robe='red',trim='yel',hat='khan',hatc='cham',bow=0,nod=0,eye=1,mouth=0,look=(-.6,0),brow=1,shake=0,sweat=0,arms='low',item=None,run=0,hop=0,sq=1,ear=0,shut=0,smile=0,legs=1,hatdy=0,ph=0,body=1):
    ctx.save();ctx.translate(x+shake*math.sin(t*61+ph)*5,y-hop);ctx.scale(-face*s,s);ctx.scale(2-sq,sq)
    st=math.sin(t*15+ph)*34*run
    if body: limb(ctx,f"M 55 -75 C 130 -40 {175+math.sin(t*4+ph)*14} -70 {168+math.sin(t*4+ph)*22} -145",fur,8,5)
    if legs:
        for sx,q in((26,-st),(-30,st)): limb(ctx,f"M {sx} -80 L {sx+q} {-22-max(0,q)*.5}",'white',30,5);ell(ctx,sx+q-12,-10-max(0,q)*.5,31,13,'ink')
    ctx.translate(0,-70);ctx.rotate(-bow);ctx.translate(0,70)
    if body:
        sh(ctx,"M -42 -240 C -78 -180 -88 -120 -84 -58 C -30 -46 40 -46 88 -58 C 84 -130 68 -200 46 -240 Z",robe)
        sh(ctx,"M -86 -84 L -84 -58 C -30 -46 40 -46 88 -58 L 87 -84 C 40 -72 -30 -72 -86 -84 Z",trim,4.5)
        ln(ctx,"M -30 -225 C -46 -170 -44 -120 -40 -78",4);ln(ctx,"M 34 -190 C 46 -150 50 -120 50 -84",3.2)
        sh(ctx,"M -76 -150 C -30 -138 30 -138 72 -152 L 75 -134 C 30 -120 -30 -120 -80 -132 Z",trim,4)
        ell(ctx,-10,-186,17,17,trim,4)
    A={'low':((-96,-150),(-70,-120)),'give':((-168,-186),(-150,-160)),'high':((-150,-250),(-132,-226)),'pray':((-96,-196),(-90,-186)),'up':((-88,-372),(70,-372)),'ride':((-95,-132),(-80,-120)),'cheek':((-100,-232),(54,-240)),'back':((40,-130),(60,-120))}[arms] if isinstance(arms,str) else arms
    (hx,hy),(kx,ky)=A
    def arm(sx,hx,hy): limb(ctx,f"M {sx} -205 C {sx*.5+hx*.2} {-170} {hx*.6} {hy+30} {hx} {hy}",robe,38);ell(ctx,hx,hy,17,16,fur,5)
    arm(26,kx,ky)
    ctx.save();ctx.translate(0,-240);ctx.rotate(-nod);ctx.translate(0,240);mhead(ctx,fur,look,brow,eye,mouth,hat,hatc,sweat and t+ph,ear,shut,t,smile,hatdy);ctx.restore()
    if item: ctx.save();ctx.translate((hx+kx)/2,(hy+ky)/2);item(ctx,t);ctx.restore()
    arm(-8,hx,hy);ctx.restore()
def dove(ctx,t,fl=1):
    f=math.sin(t*22)*14*fl
    ctx.save();ctx.translate(-20,-46);ctx.scale(1.3,1.3)
    sh(ctx,"M 40 8 L 96 2 L 100 18 L 94 32 L 42 32 Z",'cham',4.5);ln(ctx,"M 60 16 L 96 13 M 60 24 L 94 24",3)
    sh(ctx,"M -58 -40 C -50 -68 -16 -66 -10 -38 C -4 -16 38 -14 58 12 C 44 46 -22 52 -40 16 C -48 0 -44 -14 -48 -24 Z",'cham',5)
    sh(ctx,f"M -20 2 C 0 {-20-f} 40 {-24-f*2} 74 {-6-f*2.2} C 50 34 6 40 -20 2 Z",'white',4.5);ln(ctx,f"M 6 6 C 24 {-2-f} 40 {-4-f*1.2} 56 {-2-f*1.5}",3)
    sh(ctx,"M -56 -46 L -84 -36 L -54 -30 Z",'ora',4);ell(ctx,-36,-45,9,9,'white',3);ell(ctx,-37,-45,4,4,'ink');ctx.restore()
def carp(ctx,t,wig=1):
    """cá chép nằm ngang, đầu bên trái"""
    w=math.sin(t*16)*12*wig
    ctx.save();ctx.translate(-10,-44);ctx.scale(1.35,1.35)
    sh(ctx,f"M 96 0 L 150 {-40+w} C 138 {-12+w} 138 {12+w} 150 {40+w} L 96 12 Z",'red',5);sh(ctx,"M 0 -40 C 20 -70 60 -62 74 -28 Z",'red',4.5)
    sh(ctx,f"M -100 4 C -70 -50 30 -56 104 {-4+w*.2} C 40 52 -66 52 -100 4 Z",'pink',5.5);ln(ctx,"M -52 -30 C -36 -8 -38 14 -54 32",4.5)
    for yy in(-18,2,22):
        for xx in range(-20,76,22): ln(ctx,f"M {xx} {yy-9} C {xx+12} {yy-6} {xx+12} {yy+6} {xx} {yy+9}",2.8)
    ell(ctx,-72,-8,11,11,'white',4);ell(ctx,-74,-8,5,5,'ink');ln(ctx,"M -98 8 C -112 18 -116 26 -114 34 M -94 12 C -100 26 -98 34 -94 40",3.5);ctx.restore()
def paw(ctx,x,y,s,rot=0,claw=1,palm=0):
    ctx.save();ctx.translate(x,y);ctx.rotate(rot);ctx.scale(s,s)
    for a in(-.5,-.08,.34):
        ctx.save();ctx.rotate(a);L=20+claw*42;sh(ctx,f"M -11 34 C -13 {34+L*.6} 0 {34+L} 14 {38+L} C 14 {34+L*.5} 13 42 11 34 Z",'white',4.5);ctx.restore()
    ell(ctx,0,0,60,50,'yel')
    if palm:
        ell(ctx,0,-10,20,15,'red',4)
        for a,b in((-28,12),(0,22),(28,12)): ell(ctx,a,b,9,9,'red',3)
    else: ln(ctx,"M -20 18 L -22 44 M 18 18 L 20 44",6)
    ctx.restore()
def cat2(ctx,x,y,s,t,look=(.8,.3),lid=.15,brow=1,mopen=0,mood='grin',hrot=0,hdx=0,hdy=0,pawp=(235,-330),pawr=0,claw=1,palm=1,pup=1,cheek=0,stuff=None,hat=0,arm=1,behind=0,tail=1,lean=0):
    """đầu ở (20,-440). mood: grin | shout | flat | smug"""
    ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.rotate(lean);br=math.sin(t*2.4)*4
    if tail: limb(ctx,f"M -150 -40 C -290 -20 -330 -150 {-250+math.sin(t*3)*30} -270",'ora',36)
    sh(ctx,"M -170 -6 C -235 -170 -160 -330 -60 -350 L 80 -350 C 180 -310 215 -130 190 -6 C 80 8 -80 8 -170 -6 Z",'ora')
    sh(ctx,"M -60 -300 C -110 -200 -90 -60 -40 -10 L 70 -10 C 110 -70 110 -200 80 -300 Z",'white',4.5)
    for yy in(-260,-205,-150,-95): ln(ctx,f"M {-184+abs(yy+150)*.3} {yy} C -158 {yy-8} -138 {yy+4} -122 {yy+14}",9)
    for xx in(-90,60): sh(ctx,f"M {xx-50} 0 C {xx-60} -46 {xx+60} -46 {xx+66} 0 C {xx+40} 12 {xx-30} 12 {xx-50} 0 Z",'yel');ln(ctx,f"M {xx-10} -4 L {xx-10} -22 M {xx+22} -4 L {xx+22} -22",4.5)
    def armf():
        px,py=pawp;limb(ctx,f"M 130 -230 C 190 -190 {(130+px)/2+50} {(py-210)/2+40} {px} {py}",'ora',62);paw(ctx,px,py,1,pawr,claw,palm)
    if arm and behind: armf()
    ctx.save();ctx.translate(20+hdx,-320+br+hdy);ctx.rotate(hrot);ctx.translate(-20,320)
    j=mopen*62
    if j>4: sh(ctx,f"M -110 -380 C -120 {-320+j} -40 {-300+j} 20 {-300+j} C 80 {-300+j} 160 {-320+j} 150 -380 Z",'ora')
    for q in(-1,1): sh(ctx,f"M {20+q*150} -470 C {20+q*160} -560 {20+q*154} -606 {20+q*142} -624 C {20+q*96} -602 {20+q*60} -580 {20+q*44} -556 Z",'ora');sh(ctx,f"M {20+q*134} -510 L {20+q*130} -588 L {20+q*82} -556 Z",'red',4)
    sh(ctx,"M 20 -572 C 134 -572 206 -510 202 -426 C 196 -340 110 -306 20 -306 C -70 -306 -156 -340 -162 -426 C -166 -510 -94 -572 20 -572 Z" if j<=4 else "M 20 -572 C 134 -572 206 -510 202 -426 C 198 -380 160 -352 120 -346 L -80 -346 C -124 -352 -158 -380 -162 -426 C -166 -510 -94 -572 20 -572 Z",'ora')
    c=cheek*26
    if j>4:
        sh(ctx,f"M -64 -386 C -20 -366 60 -366 104 -386 C 112 {-350+j*1.0} 70 {-322+j} 20 {-322+j} C -30 {-322+j} -72 {-350+j*1.0} -64 -386 Z",'red',6)
        sh(ctx,f"M -20 {-340+j} C 0 {-366+j} 40 {-366+j} 62 {-340+j} C 50 {-326+j} -8 {-326+j} -20 {-340+j} Z",'pink',4)
        for xx in(-44,-14,20,54,84): L=40 if abs(xx-20) in(34,64) and xx in(-14,54) else 18; sh(ctx,f"M {xx-11} -380 L {xx+11} -380 L {xx} {-380+L+8} Z",'white',4)
    sh(ctx,f"M 20 -414 C 66 -438 {130+c} -420 {130+c} -384 C {124+c} -352 60 -356 20 -372 C -20 -356 {-84-c} -352 {-90-c} -384 C {-90-c} -420 -26 -438 20 -414 Z" if j>4 else f"M 20 -412 C 62 -434 {124+c} -416 {126+c} -374 C {118+c} -326 60 -316 20 -316 C -20 -316 {-78-c} -326 {-86-c} -374 C {-84-c} -416 -22 -434 20 -412 Z",'white',4.5)
    for xx in(-24,20,64): ln(ctx,f"M {xx} -566 C {xx+2} -545 {xx} -530 {xx-(xx-20)*.2} -512",9)
    for q in(-1,1):
        ex,ey=20+q*70,-464
        ell(ctx,ex,ey,45,42,'yel',6.5);ell(ctx,ex,ey,36,34,'white',4)
        ctx.save();disc(ctx,ex,ey,36,34);ctx.clip();ell(ctx,ex+look[0]*16,ey+2+look[1]*14,13*pup,25,'ink')
        L=lid*70
        if L>2: ctx.set_source_rgb(*COL['ora']);ctx.rectangle(ex-40,ey-36,80,L);ctx.fill();ln(ctx,f"M {ex-40} {ey-36+L} L {ex+40} {ey-36+L}",7)
        ctx.restore();disc(ctx,ex,ey,45,42);outline(ctx,6)
        b=brow*14;ln(ctx,f"M {20+q*118} {-524-b*.7} C {20+q*92} -532 {20+q*60} {-520+b*.3} {20+q*32} {-508+b}",11)
        for a in(-26,0,26): ln(ctx,f"M {20+q*96} {-382+a*.4} C {20+q*150} {-392+a} {20+q*200} {-396+a*1.6} {20+q*248} {-388+a*2.3+math.sin(t*3+a)*5}",3.6)
    sh(ctx,"M -4 -422 L 44 -422 L 20 -396 Z",'red',5)
    if j<=4:
        if mood=='grin':
            sh(ctx,"M -50 -376 C -20 -360 60 -360 90 -376 C 80 -334 -40 -334 -50 -376 Z",'red',5.5);ln(ctx,"M 20 -396 L 20 -368",5)
            for xx in(-26,60): sh(ctx,f"M {xx-9} -368 L {xx+9} -368 L {xx} -342 Z",'white',4)
        elif mood=='smug': ln(ctx,"M 20 -396 L 20 -372 C 0 -346 -50 -350 -64 -382 M 20 -372 C 44 -340 100 -346 112 -392",7)
        else: ln(ctx,"M 20 -396 L 20 -372 C 0 -366 -34 -360 -48 -346 M 20 -372 C 40 -366 74 -360 88 -346",7)
    if stuff: stuff(ctx)
    if hat:
        ctx.save();ctx.translate(20,-556+hat-1);ctx.scale(1.5,1.5)
        sh(ctx,"M -40 -20 C -100 -40 -150 -34 -160 -14 C -130 0 -80 -4 -40 -6 Z",'black',4);sh(ctx,"M 40 -20 C 100 -40 150 -34 160 -14 C 130 0 80 -4 40 -6 Z",'black',4)
        sh(ctx,"M -66 14 C -72 -46 -50 -62 -30 -62 C -24 -104 30 -104 36 -62 C 60 -56 72 -40 66 14 C 24 -2 -24 -2 -66 14 Z",'black');ell(ctx,0,-22,13,13,'yel',4);ctx.restore()
    ctx.restore()
    sh(ctx,f"M -74 {-318+j*.35} C -20 {-286+j*.35} 74 {-286+j*.35} 118 {-318+j*.35} L 116 {-296+j*.35} C 70 {-262+j*.35} -20 {-262+j*.35} -76 {-294+j*.35} Z",'green',5);ell(ctx,24,-272+j*.35,21,21,'yel',5);ln(ctx,f"M 24 {-270+j*.35} L 24 {-254+j*.35}",4)
    if arm and not behind: armf()
    ctx.restore()
# ---- nền in giấy màu ----
BG={'dieu':((.84,.31,.20),(.78,.25,.15)),'vang':((.97,.78,.38),(.95,.71,.28)),'nga':((.965,.915,.80),(.945,.875,.72)),'cham':((.17,.33,.39),(.13,.27,.33)),'ngoc':((.66,.78,.64),(.58,.72,.58)),'dem':((.13,.12,.17),(.10,.09,.13)),'hong':((.96,.70,.58),(.94,.62,.49))}
BAND={'do':((.45,.10,.07),(.93,.68,.26)),'xanh':((.10,.25,.24),(.86,.74,.42)),'cham':((.08,.17,.22),(.80,.70,.45))}
def bg(ctx,c,t,G=1300,band='do',rays=None,cloud=1,spin=.05):
    a,b=BG[c];ctx.set_source_rgb(*a);ctx.rectangle(-600,-600,2300,3200);ctx.fill()
    if rays:
        ctx.set_source_rgb(*b);x,y=rays;n=14
        for i in range(n):
            q=i*2*math.pi/n+t*spin;ctx.new_path();ctx.move_to(x,y);ctx.line_to(x+2600*math.cos(q),y+2600*math.sin(q));ctx.line_to(x+2600*math.cos(q+math.pi/n),y+2600*math.sin(q+math.pi/n));ctx.close_path();ctx.fill()
    if cloud:
        for i,(x,y,z) in enumerate(((130,250,1),(900,190,.85),(560,120,.6))):
            ctx.save();ctx.translate(x+math.sin(t*.7+i)*14,y);ctx.scale(z,z);ctx.new_path();P(ctx,"M -110 20 C -140 -30 -80 -60 -50 -34 C -40 -84 40 -84 46 -34 C 90 -60 130 -20 100 20 Z");ctx.set_source_rgba(.98,.94,.83,.9);ctx.fill_preserve();outline(ctx,5);ln(ctx,"M -60 4 C -80 -20 -40 -30 -36 -6 M 10 -2 C -10 -40 40 -46 40 -10",4);ctx.restore()
    p,q=BAND[band];ctx.set_source_rgb(*p);ctx.rectangle(-600,G,2300,1800);ctx.fill();ln(ctx,f"M -600 {G} L 1700 {G}",11)
    ctx.set_source_rgba(*q,.34);ctx.set_line_width(5)
    for r in range(8):
        for i in range(-3,13):
            cx=i*120+(60 if r%2 else 0);cy=G+110+r*74
            for k in(56,36,16): ctx.new_path();ctx.arc(cx,cy,k,math.pi,2*math.pi);ctx.stroke()
    ctx.set_source_rgb(*q);ctx.rectangle(-600,G+16,2300,9);ctx.fill()
def burst(ctx,x,y,r,t,n=12,c=(.99,.93,.72)):
    if r<=1:return
    ctx.new_path()
    for i in range(2*n):
        q=i*math.pi/n+.2;k=r*(1 if i%2==0 else .56+.05*math.sin(i*7))
        (ctx.move_to if i==0 else ctx.line_to)(x+k*math.cos(q),y+k*math.sin(q)*.8)
    ctx.close_path();ctx.set_source_rgb(*c);ctx.fill_preserve();outline(ctx,8)
def speed(ctx,t,y0,y1,d=1,c=(.99,.95,.84),n=16):
    ctx.set_source_rgba(*c,.75)
    for i in range(n):
        y=y0+(y1-y0)*((i*.618)%1);x=((i*317+t*2600*d)%1700)-300;ctx.set_line_width(5+(i%3)*3);ctx.new_path();ctx.move_to(x,y);ctx.line_to(x+220+(i%4)*70,y);ctx.stroke()
def horse2(ctx,x,y,s,t,face=-1,rear=0,run=0,rider=None):
    ctx.save();ctx.translate(x,y);ctx.scale(-face*s,s);ctx.translate(150,0);ctx.rotate(rear);ctx.translate(-150,0)
    if run: ctx.translate(0,-abs(math.sin(t*14))*22);ctx.rotate(math.sin(t*14)*.05)
    horse(ctx,t*(2.6 if run else 1),0)
    if rider: ctx.save();ctx.translate(18,-172);ctx.scale(.9,.9);limb(ctx,"M 0 -60 C -30 -20 -30 10 -34 40",'white',34);ell(ctx,-48,52,30,14,'ink');rider(ctx);ctx.restore()
    ctx.restore()
def bride(ctx,x,y,s,t,face=-1,duck=0,**k):
    """kiệu + cô dâu diễn"""
    ctx.save();ctx.translate(x,y);ctx.scale(-face*s,s)
    limb(ctx,"M -440 -212 L 440 -212",'yel',18);sh(ctx,"M -170 -420 L 170 -420 L 178 -84 L -178 -84 Z",'red');sh(ctx,"M -134 -404 L 134 -404 L 134 -150 L -134 -150 Z",'vang2' if 0 else 'white',5)
    ctx.save();ctx.new_path();ctx.rectangle(-131,-402,262,250);ctx.clip();mouse(ctx,20,50+duck*170,1,t,face=-1,fur='white',robe='pink',trim='green',hat='hoa',legs=0,**k);ctx.restore()
    for q in(-1,1): sh(ctx,f"M {q*134} -404 C {q*84} -404 {q*80} -350 {q*96} -290 C {q*104} -270 {q*134} -270 {q*134} -262 Z",'green',4.5)
    ln(ctx,"M -134 -404 L 134 -404 L 134 -150 L -134 -150 Z",6)
    for xx in(-120,-60,0,60,120): ell(ctx,xx,-116,18,18,'yel',4)
    sh(ctx,"M -230 -412 C -170 -424 -130 -482 -94 -516 L 94 -516 C 130 -482 170 -424 230 -412 C 238 -442 254 -458 270 -464 C 268 -420 248 -388 214 -384 L -214 -384 C -248 -388 -268 -420 -270 -464 C -254 -458 -238 -442 -230 -412 Z",'yel')
    for xx in(-60,0,60): ln(ctx,f"M {xx} -514 C {xx*1.3} -470 {xx*2} -430 {xx*2.4} -402",3.5)
    sh(ctx,"M -94 -516 C -70 -556 70 -556 94 -516 Z",'red');ell(ctx,0,-566,20,20,'yel');ctx.restore()

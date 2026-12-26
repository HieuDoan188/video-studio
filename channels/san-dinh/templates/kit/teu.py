import math,cairocffi as C
from kit import *
def g(ctx,s,c,lw=8,dark=(.16,.07,.05)):
    ctx.new_path();P(ctx,s);ctx.set_source_rgb(*c);ctx.fill_preserve();ctx.set_source_rgb(*dark);ctx.set_line_width(lw);ctx.set_line_join(1);ctx.stroke()
def e(ctx,x,y,rx,ry,c,lw=7,dark=(.16,.07,.05)):
    ctx.new_path();ctx.save();ctx.translate(x,y);ctx.scale(rx,ry);ctx.arc(0,0,1,0,7);ctx.restore();ctx.set_source_rgb(*c)
    if lw: ctx.fill_preserve();ctx.set_source_rgb(*dark);ctx.set_line_width(lw);ctx.stroke()
    else: ctx.fill()
def lb(ctx,s,c,w,dark=(.16,.07,.05)):
    ctx.set_line_cap(1);ctx.set_line_join(1);ctx.new_path();P(ctx,s);ctx.set_source_rgb(*dark);ctx.set_line_width(w+15);ctx.stroke_preserve();ctx.set_source_rgb(*c);ctx.set_line_width(w);ctx.stroke()
SK=(.83,.49,.33);SKH=(.93,.65,.48);RD=(.77,.16,.11);GD=(.95,.73,.25);BK=(.12,.08,.07)
def teu(ctx,x,y,s,t,talk=0,wave=1,point=0,pose='hip',wink=0,browup=0,tilt=0):
    """chú Tễu: tượng gỗ sơn, 3 chỏm tóc, áo gi-lê đỏ hở bụng, quạt mo. gốc = eo (mặt nước)"""
    ctx.save();ctx.translate(x,y+math.sin(t*2.6)*8);ctx.rotate(math.sin(t*2.1)*.035);ctx.scale(s,s)
    # tay trái
    a=math.sin(t*3.1)*18
    if pose=='hip': lb(ctx,f"M -120 -270 C -200 -230 -210 -170 {-170+a*.3} {-120+a*.4}",SK,48);e(ctx,-166+a*.3,-112+a*.4,32,30,SK)
    if pose=='shrug': lb(ctx,f"M -120 -270 C -190 -190 -230 -230 {-262} {-300+a*.5}",SK,48);e(ctx,-268,-312+a*.5,38,28,SK)
    g(ctx,"M -130 -310 C -190 -160 -160 10 -140 60 L 140 60 C 160 10 190 -160 130 -310 C 60 -340 -60 -340 -130 -310 Z",SK,8)
    e(ctx,0,-110,104,112,SKH,0);e(ctx,0,-92,8,11,BK,0)
    ctx.set_source_rgb(.55,.24,.16);ctx.set_line_width(5);ctx.new_path();P(ctx,"M -62 -238 C -40 -214 -14 -218 0 -234 C 14 -218 40 -214 62 -238");ctx.stroke()
    for q in(-1,1):
        g(ctx,f"M {q*60} -330 C {q*130} -330 {q*160} -290 {q*172} -200 C {q*180} -100 {q*170} 0 {q*146} 60 L {q*92} 60 C {q*120} -60 {q*110} -200 {q*60} -330 Z",RD,6)
        ctx.set_source_rgb(*GD);ctx.set_line_width(10);ctx.new_path();P(ctx,f"M {q*66} -322 C {q*116} -200 {q*126} -60 {q*100} 56");ctx.stroke()
        for yy in(-210,-120,-30): e(ctx,q*143,yy,9,9,GD,0)
    g(ctx,"M -146 30 C -60 60 60 60 146 30 L 150 90 L -150 90 Z",GD,6)
    # đầu
    ctx.save();ctx.translate(0,-330);ctx.rotate(math.sin(t*2.7+1)*.06+tilt)
    for q in(-1,1): e(ctx,q*158,-120,30,44,SK,8);e(ctx,q*160,-118,14,24,(.7,.34,.22),0)
    e(ctx,0,-130,158,150,SK,8);None
    for hx,hy,r in((0,-292,1),(-128,-236,-.75),(128,-236,.75)):
        ctx.save();ctx.translate(hx,hy);ctx.rotate(0 if hx==0 else r);g(ctx,"M -36 22 C -44 -20 -18 -50 6 -76 C 8 -44 44 -30 36 22 C 14 32 -14 32 -36 22 Z",BK,4);g(ctx,"M -26 12 L 26 12 L 24 24 L -24 24 Z",RD,3);ctx.restore()
    bl=(t%3.4)<.13
    for q in(-1,1):
        ctx.set_source_rgb(*BK);ctx.set_line_width(11);ctx.set_line_cap(1);ctx.new_path();ctx.save();ctx.translate(0,-18*browup);P(ctx,f"M {q*28} -190 C {q*48} -212 {q*78} -212 {q*98} -188");ctx.restore();ctx.stroke()
        if bl or (wink and q<0): ctx.new_path();ctx.set_line_width(8);P(ctx,f"M {q*36} -152 C {q*52} -140 {q*72} -140 {q*88} -152");ctx.stroke()
        else:
            e(ctx,q*62,-154,29,24,(1,.98,.93),5);e(ctx,q*62+math.sin(t*1.3)*8,-153,13,14,BK,0);e(ctx,q*62+5+math.sin(t*1.3)*8,-159,4,4,(1,1,1),0)
        e(ctx,q*98,-100,28,20,(.90,.42,.33),0)
    g(ctx,"M -14 -138 C -30 -110 -26 -96 0 -96 C 26 -96 30 -110 14 -138 Z",SKH,0);ctx.set_source_rgb(.55,.24,.16);ctx.set_line_width(5);ctx.new_path();P(ctx,"M -22 -108 C -16 -92 16 -92 22 -108");ctx.stroke()
    o=8+talk*34
    g(ctx,f"M -66 -74 C -30 -58 30 -58 66 -74 C 52 {-54+o} 20 {-42+o} 0 {-42+o} C -20 {-42+o} -52 {-54+o} -66 -74 Z",(.45,.08,.07),6)
    g(ctx,"M -52 -68 C -24 -58 24 -58 52 -68 L 44 -54 C 20 -46 -20 -46 -44 -54 Z",(1,.97,.9),3)
    ctx.restore()
    if pose=='shush': lb(ctx,"M -120 -270 C -230 -260 -190 -330 -40 -346",SK,46);e(ctx,-30,-348,32,30,SK);lb(ctx,"M -14 -356 L -2 -412",SK,20)
    # tay phải cầm quạt
    r=math.sin(t*4.2)*.22*wave
    ctx.save();ctx.translate(132,-270);ctx.rotate(r-.2*point)
    lb(ctx,"M 0 0 C 70 20 110 -30 128 -110",SK,48);ctx.translate(134,-130);ctx.rotate(.25+r)
    lb(ctx,"M 0 20 L 0 -50",(.62,.42,.2),12)
    g(ctx,"M -14 -40 C -90 -80 -100 -190 -30 -230 C 20 -250 90 -220 92 -140 C 92 -90 50 -50 14 -40 Z",(.87,.74,.48),6)
    ctx.set_source_rgb(.62,.48,.26);ctx.set_line_width(4)
    for k in(-46,-14,20,52): ctx.new_path();P(ctx,f"M 0 -44 C {k*.8} -100 {k} -150 {k*.95} -205");ctx.stroke()
    e(ctx,0,4,32,30,SK,5);ctx.restore();ctx.restore()
def stage(ctx,t):
    """thủy đình: mái cong, mành, mặt nước"""
    gr=C.LinearGradient(0,0,0,1920)
    for p,c in((0,(.20,.05,.05)),(.5,(.48,.11,.08)),(1,(.2,.05,.05))): gr.add_color_stop_rgb(p,*c)
    ctx.set_source(gr);ctx.paint()
    n=27
    for i in range(n):
        x=i*W/n;w=W/n;s=math.sin(t*1.3+i*.5)*3
        ctx.set_source_rgb(*((.70,.17,.11) if i%2 else (.60,.13,.09)));ctx.rectangle(x+s,430,w+1,900);ctx.fill()
    for y in range(520,1300,150):
        ctx.set_source_rgba(.95,.73,.25,.55)
        for i in range(12): ctx.new_path();cx=45+i*90;ctx.move_to(cx,y-22);ctx.line_to(cx+22,y);ctx.line_to(cx,y+22);ctx.line_to(cx-22,y);ctx.close_path();ctx.set_line_width(5);ctx.stroke()
    gl=C.RadialGradient(540,860,60,540,860,760);gl.add_color_stop_rgba(0,1,.82,.45,.55);gl.add_color_stop_rgba(1,1,.7,.3,0);ctx.set_source(gl);ctx.paint()
    for q in(0,1):
        x=30 if q==0 else 970;ctx.set_source_rgb(.45,.09,.06);ctx.rectangle(x,360,80,1000);ctx.fill();ctx.set_source_rgb(.95,.73,.25)
        for y in(400,1180): ctx.rectangle(x-6,y,92,22);ctx.fill()
    g(ctx,"M -60 330 C 40 330 130 260 190 180 L 890 180 C 950 260 1040 330 1140 330 L 1140 440 C 800 400 280 400 -60 440 Z",(.55,.22,.13),8)
    for i in range(17):
        x=200+i*42.5;ctx.set_source_rgb(.36,.12,.08);ctx.set_line_width(5);ctx.new_path();ctx.move_to(x,184);ctx.curve_to(540+(x-540)*1.1,260,540+(x-540)*1.35,330,540+(x-540)*1.6,410);ctx.stroke()
    g(ctx,"M 150 190 C 160 140 130 110 100 100 C 170 90 220 130 240 160 L 840 160 C 860 130 910 90 980 100 C 950 110 920 140 930 190 Z",(.93,.70,.24),7);e(ctx,540,130,34,34,(.86,.22,.14),7)
    for i in range(14): e(ctx,40+i*77,440-26*math.sin(math.pi*i/13)-6,15,15,GD,4)
def water(ctx,t,y0=1290):
    gr=C.LinearGradient(0,y0,0,1920);gr.add_color_stop_rgb(0,.20,.45,.36);gr.add_color_stop_rgb(1,.04,.14,.13)
    ctx.new_path();ctx.move_to(0,1920);ctx.line_to(0,y0)
    for x in range(0,1101,20): ctx.line_to(x,y0+math.sin(x*.012+t*2.2)*10+math.sin(x*.031-t*3)*5)
    ctx.line_to(1100,1920);ctx.close_path();ctx.set_source(gr);ctx.fill()
    for k in range(11):
        y=y0+28+k*k*4.4+k*20;ctx.set_source_rgba(.93,.88,.6,.40-.03*k);ctx.set_line_width(4+k*.5)
        for j in range(5):
            cx=(j*257+k*131+math.sin(t*1.1+k)*46)%1240-80;ln_=70+((j*37+k*53)%90);ctx.new_path();ctx.move_to(cx,y);ctx.curve_to(cx+ln_*.3,y-9,cx+ln_*.7,y+9,cx+ln_,y);ctx.stroke()

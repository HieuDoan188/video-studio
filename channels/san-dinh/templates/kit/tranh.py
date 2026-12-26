# Bức tranh hai tầng đầy đủ (bố cục vẽ mới), vẽ một lần thành ảnh nền
from kit import *
import kit,cairocffi as C
WW,WH=2600,1700
def flip(ctx,f,x,y,s):
    ctx.save();ctx.translate(x,y);ctx.scale(-s,s);f();ctx.restore()
def pr(ctx,t,view,adv=0,claw=.4,walk=1,sweat=0,look=None,blink=0,chars=True,glow=0):
    x0,y0,x1,y1=view
    ctx.set_source_rgb(.33,.20,.13);ctx.paint()
    ctx.set_source_rgba(0,0,0,.35);ctx.rectangle(-6,14,WW+26,WH+14);ctx.fill()
    ctx.set_source_rgb(*PAPER);ctx.rectangle(-20,-20,WW+40,WH+40);ctx.fill()
    ln(ctx,f"M 24 24 L {WW-24} 24 L {WW-24} {WH-24} L 24 {WH-24} Z",9);ln(ctx,f"M 44 44 L {WW-44} 44 L {WW-44} {WH-44} L 44 {WH-44} Z",4)
    ln(ctx,f"M 44 850 C 600 844 1500 856 {WW-44} 850",8)
    ctx.save();ctx.rectangle(44,44,WW-88,WH-88);ctx.clip()
    for gy in(822,1640):
        for i in range(26): xx=70+i*100+((i*37)%50);ln(ctx,f"M {xx} {gy} L {xx+30+((i*23)%40)} {gy}",4)
    # cụm cỏ
    for gx,gy in((960,824),(2040,824),(330,1642),(1010,1642),(1690,1642)):
        for k in(-1,0,1): sh(ctx,f"M {gx+k*12-6} {gy} C {gx+k*18} {gy-26} {gx+k*30} {gy-40} {gx+k*40} {gy-52} C {gx+k*34} {gy-30} {gx+k*22} {gy-14} {gx+k*12+6} {gy} Z",'green',3.5)
    vis=lambda x,r:x+r>x0 and x-r<x1
    if y0<850:
        ctx.save();ctx.translate(2600,0);ctx.scale(-1,1)
        up=[(862,dict(fur='sage',robe='red',trim='yel',hand=(-128,-106),hat='khan',hatc='cham',item=bird,brow=1)),
            (1215,dict(fur='white',robe='green',trim='yel',hand=(-104,-250),hat='khan',hatc='red',item=fish,brow=1)),
            (1665,dict(fur='sage',robe='yel',trim='red',hand=(-120,-246),hat='non',item=horn,brow=0)),
            (2030,dict(fur='white',robe='cham',trim='yel',hand=(-70,-216),hat='khan',hatc='red',item=drum,brow=0)),
            (2445,dict(fur='sage',robe='red',trim='green',hand=(-120,-246),hat='non',item=horn,brow=0))]
        for i,(x,k) in enumerate(up):
            if vis(x,330):
                ctx.save();ctx.translate(x,818);ctx.scale(1.27,1.27)
                kk=dict(k);kk['look']=-.8 if look is None else look
                rat(ctx,t=t,ph=i*1.3,walk=walk if i>1 else walk*.35,sweat=(t*.8+i*.4) if (sweat and i<2) else 0,blink=blink,**kk);ctx.restore()
        if vis(330,420): ctx.save();ctx.translate(320,820);ctx.scale(1.14,1.14);cat(ctx,t,claw=claw);ctx.restore()
    if y0<850: ctx.restore()
    if y1>850:
        a=adv
        lk=-.7 if look is None else look
        s=1.12;g_=1638
        def R(x,ph,**k):
            if vis(x,330): flip(ctx,lambda:rat(ctx,t=t,ph=ph,walk=walk,look=lk,blink=blink,sweat=(t*.8+ph) if sweat else 0,**k),x,g_,s)
        R(190+a,.3,fur='white',robe='green',trim='yel',hand=(-80,-196),hat='khan',hatc='red',item=lantern)
        R(480+a,1.5,fur='sage',robe='yel',trim='red',hand=(-70,-180),hat='khan',hatc='green',item=flag)
        if vis(1200+a,600): flip(ctx,lambda:kieu(ctx,t,.8,sweat=(t*.8) if sweat else 0,look=lk,blink=blink),1200+a,g_-6,s)
        R(775+a,.8,fur='white',robe='cham',trim='yel',hand=(-46,-222),hat='non')
        R(1610+a,.8,fur='sage',robe='green',trim='yel',hand=(-46,-222),hat='non')
        if vis(2230+a,420): flip(ctx,lambda:groom(ctx,t,0,sweat=(t*.8+.3) if sweat else 0,look=lk),2250+a,g_,s)
        R(1865+a,2.1,fur='white',robe='red',trim='yel',hand=(-74,-186),hat='khan',hatc='cham',item=long)
    ctx.restore()
    if 'K' in LAY and chars:
        k=(33,26,22)
        def V(s,x,y,sz,hl=0):
            for i,c in enumerate(s): text(ctx,c,x,y+i*sz*1.08,sz,k if not hl else (176,40,24),cj=True)
        V('貓',1900,130,92);V('送禮',1560,110,84);V('作樂',750,110,84);V('迎婚',2130,960,84) if adv<20 else None
        V('老鼠守身',1160,100,78,0)

def full(scale=.62):
    w,h=int((WW+60)*scale),int((WH+60)*scale);sf=C.ImageSurface(C.FORMAT_ARGB32,w,h);c=C.Context(sf);c.scale(scale,scale);c.translate(30,30);kit.setlay('RGYWK')
    pr(c,1.3,(-50,-50,2700,1800),claw=1,walk=1);return sf

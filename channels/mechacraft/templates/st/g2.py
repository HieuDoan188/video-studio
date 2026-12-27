import cairo,math,functools
import os
W,H=(1080,1920) if os.environ.get('SH') else (1920,1080)
BG=(.027,.075,.145);OR=(1,.49,.10);CY=(.16,.80,.90);BL=(.16,.40,.76);ST=(.70,.76,.83);WH=(.95,.97,1);GR=(.60,.69,.80);RED=(1,.27,.27);GN=(.35,.88,.52);YE=(1,.82,.30)
A20=math.radians(20);pi=math.pi
def inv(a): return math.tan(a)-a
@functools.lru_cache(None)
def ext(z,add=1.0,ded=1.25,bl=.03,n=6):   # units: module = 1
    r=z/2;rb=r*math.cos(A20);ra=r+add;rf=r-ded;hp=pi/(2*z)-bl/(2*r);a0=inv(A20);p=[]
    lo=max(rb,rf);rs=[lo+(ra-lo)*i/(n-1) for i in range(n)];h=lambda q:hp+a0-inv(math.acos(min(1,rb/q)))
    for t in range(z):
        c=2*pi*t/z
        if rf<rb:p.append((rf,c-h(rb)))
        p+=[(q,c-h(q)) for q in rs]+[(q,c+h(q)) for q in reversed(rs)]
        if rf<rb:p.append((rf,c+h(rb)))
    return tuple((q*math.cos(a),q*math.sin(a)) for q,a in p)
def poly(c,pts):
    c.move_to(*pts[0])
    for p in pts[1:]:c.line_to(*p)
    c.close_path()
def mix(a,b,t):return tuple(x+(y-x)*t for x,y in zip(a,b))
def ease(x):x=max(0,min(1,x));return x*x*(3-2*x)
def disc(c,x,y,r,col,a=1):c.new_path();c.arc(x,y,r,0,2*pi);c.set_source_rgba(*col,a);c.fill()
def shade(c,r,col,a):
    g=cairo.RadialGradient(-r*.4,r*.4,r*.1,0,0,r*1.15)
    g.add_color_stop_rgba(0,*mix(col,(1,1,1),.28),a);g.add_color_stop_rgba(.6,*col,a);g.add_color_stop_rgba(1,*mix(col,(0,0,0),.35),a);c.set_source(g)
def ringpath(c,zr,rot,body):
    c.new_path();c.arc(0,0,zr/2+body,0,2*pi);c.close_path()
    c.save();c.rotate(rot);poly(c,ext(zr,1.25,1.0,-.03));c.restore()
def gear(c,x,y,z,rot,col,a=1,holes=0,bore=.18,mark=True,lw=.12):
    c.save();c.translate(x,y);c.save();c.rotate(rot);c.new_path();poly(c,ext(z));c.restore()
    shade(c,z/2+1,col,a);c.fill_preserve();c.set_line_width(lw);c.set_source_rgba(*mix(col,(1,1,1),.55),a);c.stroke()
    c.rotate(rot)
    for j in range(holes):
        b=2*pi*j/holes;disc(c,z*.31*math.cos(b),z*.31*math.sin(b),z*.055,(.04,.11,.2),a)
    if mark:disc(c,z/2*.78 if not holes else z*.42,0,max(.55,z*.022),WH,a)
    disc(c,0,0,z*bore/1.4,(.04,.10,.18),a)
    c.restore()
def planetary(c,cx,cy,S,ts,tc,z=(18,27,72),N=3,al=None,pins=True,carrier=True,mark=True,skew=(0,0),body=6.5,only=None):
    """ts,tc: goc banh mat troi, can dan (rad, CCW+). Goc vanh tinh tu Willis."""
    zs,zp,zr=z;al=al or {};A=lambda k:al.get(k,1)
    tr=((zs+zr)*tc-zs*ts)/zr+(0 if zp%2 else pi/zr)
    R=(zs+zp)/2
    c.save();c.translate(cx,cy);c.scale(S,-S)
    if carrier and A('c')>0:
        c.save();c.rotate(tc);disc(c,0,0,R*1.33,mix(CY,(0,.05,.1),.55),A('c'))
        c.set_line_width(zp*.38);c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_source_rgba(*mix(CY,(0,.05,.1),.22),A('c'))
        for k in range(N):
            c.move_to(0,0);c.line_to(R*math.cos(2*pi*k/N),R*math.sin(2*pi*k/N))
        c.stroke();c.restore()
    if A('r')>0:
        ringpath(c,zr,tr,body);c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);shade(c,zr/2+body,BL,A('r'));c.fill_preserve()
        c.set_line_width(.13);c.set_source_rgba(*mix(BL,(1,1,1),.55),A('r'));c.stroke();c.set_fill_rule(cairo.FILL_RULE_WINDING)
        if mark:
            c.save();c.rotate(tr-(0 if zp%2 else pi/zr)+pi/2);disc(c,zr/2+body*.62,0,1.0,WH,A('r'));c.restore()
    P=[]
    for k in range(N):
        a=2*pi*k/N+tc;rot=a+pi+pi/zp-(ts-a)*zs/zp;x,y=R*math.cos(a),R*math.sin(a);P.append((x,y,rot))
        ak=A('p') if only is None or k in only else A('p')*.25
        if ak>0:
            gear(c,x,y,zp,rot,ST,ak,holes=6,mark=mark)
            if pins:disc(c,x,y,zp*.115,CY,ak*max(A('c'),.3));disc(c,x,y,zp*.04,(.03,.1,.17),ak)
    if A('s')>0:
        gear(c,skew[0],skew[1],zs,ts,OR,A('s'),bore=.3,mark=mark)
    c.restore();return P,tr
# ---- text
FONT="Inter"
def setf(c,s,b=False,it=False):
    c.select_font_face(FONT,cairo.FONT_SLANT_ITALIC if it else 0,cairo.FONT_WEIGHT_BOLD if b else 0);c.set_font_size(s)
def runs(t):   # ω_s  -> subscript for one char after _
    o=[];i=0;b=''
    while i<len(t):
        if t[i]=='_' and i+1<len(t):
            if b:o.append((b,0))
            o.append((t[i+1],1));b='';i+=2
        else:b+=t[i];i+=1
    if b:o.append((b,0))
    return o
def tw(c,t,s,b=False):
    w=0
    for r,sub in runs(t):
        setf(c,s*.66 if sub else s,b);w+=c.text_extents(r).x_advance
    return w
def text(c,x,y,t,s=34,col=WH,b=False,a=1,al='l'):
    if a<=0:return 0
    w=tw(c,t,s,b)
    if al=='c':x-=w/2
    if al=='r':x-=w
    c.set_source_rgba(*col,a)
    for r,sub in runs(t):
        setf(c,s*.66 if sub else s,b);c.move_to(x,y+(s*.2 if sub else 0));c.show_text(r);x+=c.text_extents(r).x_advance
    return w
def wrap(c,t,s,mw,b=False):
    L=[];cur=''
    for w in t.split(' '):
        n=(cur+' '+w).strip()
        if tw(c,n,s,b)>mw and cur:L.append(cur);cur=w
        else:cur=n
    return L+[cur]
def para(c,x,y,t,s,mw,col=WH,b=False,a=1,lh=1.38,al='l'):
    for l in wrap(c,t,s,mw,b):text(c,x,y,l,s,col,b,a,al);y+=s*lh
    return y
def rrect(c,x,y,w,h,r=16):
    c.new_path();c.arc(x+w-r,y+r,r,-pi/2,0);c.arc(x+w-r,y+h-r,r,0,pi/2);c.arc(x+r,y+h-r,r,pi/2,pi);c.arc(x+r,y+r,r,pi,1.5*pi);c.close_path()
def box(c,x,y,w,h,col=CY,a=1,fill=.55,lw=2,r=16):
    if a<=0:return
    rrect(c,x,y,w,h,r);c.set_source_rgba(.02,.06,.12,fill*a);c.fill_preserve();c.set_source_rgba(*col,a);c.set_line_width(lw);c.stroke()
def arrow(c,x0,y0,x1,y1,col=YE,w=8,a=1,hd=None):
    L=math.hypot(x1-x0,y1-y0)
    if a<=0 or L<2:return
    hd=min(hd or w*3.2,L*.8);ux,uy=(x1-x0)/L,(y1-y0)/L;bx,by=x1-ux*hd,y1-uy*hd
    c.set_source_rgba(*col,a);c.set_line_width(w);c.set_line_cap(cairo.LINE_CAP_BUTT);c.move_to(x0,y0);c.line_to(bx+ux,by+uy);c.stroke()
    c.move_to(x1,y1);c.line_to(bx-uy*hd*.55,by+ux*hd*.55);c.line_to(bx+uy*hd*.55,by-ux*hd*.55);c.close_path();c.fill()
def arcarrow(c,cx,cy,r,a0,a1,col=YE,w=7,a=1):
    """goc do, CCW duong (nhu toan hoc)"""
    if a<=0:return
    s=1 if a1>a0 else -1;hd=w*3/r*180/pi;e=a1-s*hd
    c.new_path();c.set_line_cap(cairo.LINE_CAP_BUTT)
    pts=[math.radians(a0+(e-a0)*i/24) for i in range(25)]
    for i,q in enumerate(pts):(c.line_to if i else c.move_to)(cx+r*math.cos(q),cy-r*math.sin(q))
    c.set_source_rgba(*col,a);c.set_line_width(w);c.stroke()
    q=math.radians(e);t=math.radians(a1);h=w*1.7
    c.move_to(cx+r*math.cos(t),cy-r*math.sin(t));c.line_to(cx+(r+h)*math.cos(q),cy-(r+h)*math.sin(q));c.line_to(cx+(r-h)*math.cos(q),cy-(r-h)*math.sin(q));c.close_path();c.fill()
def dash(c,on=True):c.set_dash([12,9] if on else [])
def line(c,pts,col=WH,w=3,a=1,d=False):
    if a<=0:return
    c.new_path();dash(c,d)
    for i,p in enumerate(pts):(c.line_to if i else c.move_to)(*p)
    c.set_source_rgba(*col,a);c.set_line_width(w);c.stroke();dash(c,False)
def circle(c,x,y,r,col=WH,w=3,a=1,d=False):
    if a<=0:return
    c.new_path();dash(c,d);c.arc(x,y,r,0,2*pi);c.set_source_rgba(*col,a);c.set_line_width(w);c.stroke();dash(c,False)
def dim(c,x0,x1,y,t,col=YE,a=1,s=30):
    if a<=0:return
    line(c,[(x0,y),(x1,y)],col,3,a)
    for x in(x0,x1):line(c,[(x,y-14),(x,y+14)],col,3,a)
    w=tw(c,t,s,True)+24;c.set_source_rgba(*BG,a);c.rectangle((x0+x1)/2-w/2,y-20,w,40);c.fill();text(c,(x0+x1)/2,y+s*.36,t,s,col,True,a,'c')
def lock(c,x,y,s=1,a=1,col=RED):
    if a<=0:return
    c.new_path();c.set_line_width(7*s);c.set_source_rgba(*col,a);c.arc(x,y-14*s,13*s,pi,2*pi);c.line_to(x+13*s,y);c.move_to(x-13*s,y-14*s);c.line_to(x-13*s,y);c.stroke();rrect(c,x-22*s,y-4*s,44*s,34*s,6*s);c.fill()
def tick(c,x,y,ok,s=1,a=1):
    if a<=0:return
    c.set_line_width(9*s);c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_source_rgba(*(GN if ok else RED),a)
    if ok:c.move_to(x-18*s,y);c.line_to(x-4*s,y+15*s);c.line_to(x+22*s,y-18*s)
    else:c.move_to(x-17*s,y-17*s);c.line_to(x+17*s,y+17*s);c.move_to(x+17*s,y-17*s);c.line_to(x-17*s,y+17*s)
    c.stroke();c.set_line_cap(cairo.LINE_CAP_BUTT)
def background():
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(s)
    g=cairo.RadialGradient(W*.45,H*.45,100,W*.5,H*.5,1200);g.add_color_stop_rgb(0,.05,.135,.245);g.add_color_stop_rgb(1,.018,.05,.105);c.set_source(g);c.paint()
    for st,al,lw in((40,.05,1),(200,.10,1.5)):
        c.set_line_width(lw);c.set_source_rgba(.5,.75,1,al)
        for x in range(0,W+1,st):c.move_to(x+.5,0);c.line_to(x+.5,H)
        for y in range(0,H+1,st):c.move_to(0,y+.5);c.line_to(W,y+.5)
        c.stroke()
    return s

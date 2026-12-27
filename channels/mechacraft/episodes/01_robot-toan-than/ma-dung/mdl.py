"""Tap 1: canh quay cua robot hinh nguoi. md: 1 di bo, 2 dung/bung, 3 thanh rong, 4 khop mo, 5 ban chan 6 bac, 6 hong, 7 hai robot, 8 mat doc, 9 tay va tay nam, 10 nang hop"""
import lib,numpy as np,math
from lib import *
import robot as rb
from robot import T as Tr,RX,RY,RZ,S as Sc,ROOT,M4,HY,AK,WZ,SY,SZ,LT,LS,LU,LF,ORN,CYA,CAP,DRK,BLK,FRM,SHL,BAT
from g2 import ext
G=rb.GRP+['ob','x'];JT=['hp','hr','hy','kn','ap','ar','wa','sp','sr','sy','el','wr']
ST=dict(md=1.,ex=0.,vx=0.,dx=0.,dy=0.,dz=0.,rx=0.,ry=0.,rz=0.,q1=0.,q2=0.,q3=0.,q4=.25,af=0.,wa=0.,s1=0.,s2=0.,s3=0.,s4=-.35,s5=0.,wq=0.,w7=0.,sw=0.,gh=0.,fu=0.,bx=0.,ms=0.,wt=0.,wx=5.,wm=1.,fs=0.,fc=0.,sg=0.,lf=0.,bn=0.,tl=0.,cnt=0.,one=0.,sq=0.,av=0.,w8=1.)
ARC=[]        # (t0,t1,ten khop,ban kinh,mau)
gs=lambda z:[(x*.1,y*.1) for x,y in ext(z,n=6)]
_X={}
def dist():
    if 'X' not in _X:_X['X']=np.cumsum(lib.ST_[:,lib.IX['vx']])/FPS
    return _X['X']
def parts():
    P=rb.parts();P['ball']=ball(1.,18)
    P['wdg']=extrude([(-3,0),(3,0),(3,.62+.6),(-3,.62-.6)],[],-3.2,3.2,.03)       # doc 11,3 do
    zz=np.linspace(-4,4,41);P['barS']=lathe([(0,-4)]+[(.25,z) for z in zz]+[(0,4)],n=48);P['barH']=lathe([(.433,-4)]+[(.5,z) for z in zz]+[(.433,z) for z in zz[::-1]],n=64)
    P['kg']=cat(cyl(.52,-.42,.34,.06,48),move(cyl(.16,.3,.62,.03,24),0,0,0));P['hk']=move(rot(tube(.10,.16,-.04,.04,.01,n=24),'x',pi/2),0,0,.72)
    P['bars']=cat(rot(cyl(.13,-1.3,1.3,.03,24),'x',pi/2),*[move(rot(cyl(.10,0,.72,.02,20),'y',pi/2),0,s*1.12,0) for s in(-1,1)])
    # khop mo: ban kinh 3.6
    P['jh']=cat(lathe([(3.55,-1.6),(3.85,-1.6),(3.85,1.6),(3.55,1.6),(3.55,-1.6)],n=96,a0=.0,a1=2*pi,crease=20),*[rotz(move(box(.24,.30,3.0,.03),3.92,0,0),2*pi*i/24) for i in range(24)])
    P['stt']=cat(tube(3.0,3.45,-.7,.7,.02,n=96),*[rotz(move(box(.62,.26,1.3,.02),2.78,0,0),2*pi*i/24) for i in range(24)]);P['coi']=np.vstack([rotz(move(box(.46,.50,1.75,.12),2.74,0,0),2*pi*i/24) for i in range(24)])
    P['rtr']=cat(tube(2.05,2.22,-.65,.65,.02,n=96),tube(.55,2.1,-.62,-.45,.02,n=72),tube(.35,.62,-.7,1.0,.02,n=48));P['mag']=np.vstack([rotz(move(box(.14,.38,1.2,.02),2.27,0,0),2*pi*i/28) for i in range(28)])
    P['sunG']=extrude(gs(30),[circ(.35)],-.5,.5);P['plG']=extrude(gs(18),[circ(.40,40)]+[circ(.09,16,.58*math.cos(2*pi*j/6),.58*math.sin(2*pi*j/6)) for j in range(6)],-.45,.45)
    P['rgG']=extrude(circ(3.75,150),[[(x*.1,y*.1) for x,y in ext(66,1.25,1.0,-.03)]],-.5,.5,.02);P['car']=cat(extrude([((1.35+1.6*(.5+.5*math.cos(3*a))**1.7)*math.cos(a),(1.35+1.6*(.5+.5*math.cos(3*a))**1.7)*math.sin(a)) for a in np.linspace(0,2*pi,180,endpoint=False)],[],.62,.92,.03),*[rotz(move(cyl(.38,-.6,.7,.03,30),2.4),2*pi*i/3) for i in range(3)])
    P['bgO']=tube(3.35,3.75,-.35,.35,.05,n=96);P['bgI']=tube(2.45,2.85,-.35,.35,.05,n=96);P['bgB']=np.vstack([rotz(move(ball(.27,14),3.1),2*pi*i/20) for i in range(20)])
    P['ofl']=cat(tube(.8,2.8,-.2,.2,.05,n=96),*[rotz(move(cyl(.14,.1,.36,.02,14),2.1),2*pi*i/8) for i in range(8)]);P['enc']=cat(tube(.5,1.9,-.05,.05,.01,n=72));P['encT']=np.vstack([rotz(move(box(.34,.09,.03,.005),1.62,0,.06),2*pi*i/40) for i in range(40)]);P['encR']=cat(move(box(.9,.7,.22,.04),1.62,0,.38))
    P['fru']=loft4();P['ring']=tube(.985,1.,-.012,.012,.004,n=120)
    P['bin']=cat(move(box(2.6,3.4,.12,.02),0,0,0),*[move(box(.10,3.4,1.1,.02),s*1.25,0,.5) for s in(-1,1)],*[move(box(2.6,.10,1.1,.02),0,s*1.65,.5) for s in(-1,1)])
    return P
def loft4():
    o=[];a=np.array([[0,0,0]]*4,'f8');L=6.;b=np.array([[L,-2.6,-1.7],[L,2.6,-1.7],[L,2.6,1.7],[L,-2.6,1.7]])
    for i in range(4):
        p=[a[0],b[i],b[(i+1)%4]];n=np.cross(p[1]-p[0],p[2]-p[0]);n/=np.linalg.norm(n);o+=[np.r_[q,n] for q in p]
    return np.array(o,'f4')
def ob(c,n,m,o,g='ob',a=1.):c.add(n,B@m,o,g,a)
def rod(c,p,q,r,o,g='ob',a=1.):
    p,q=np.array(p,'f8'),np.array(q,'f8');L=np.linalg.norm(q-p);ob(c,'urod',M4(np.eye(3),p)@rb.tow(q-p)@Sc(r,r,L),o,g,a)
class RC:           # dua chi tiet robot vao he the gioi
    def __init__(s,c):s.c=c
    def add(s,n,m,o,g):s.c.add(n,B@m,o,g)
def robot(c,q,W0=None,tag='',**k):
    F=rb.draw(RC(c),q,W0,**k)
    for n,m in F.items():
        if not isinstance(m,tuple):c.anc[tag+n]=B@m
    return F
def stand(z=7.25,x=-.1,dy=0.):return [(np.eye(3),np.array([x,s*(HY+dy),AK])) for s in(1,-1)],(0.,0.,z)
def boxarms(yw=2.05,dp=0.):
    r=math.asin((SY-yw)/LU);o=[]
    for s in(1,-1):
        m=rb.RY(pi/2)@RX(s*r)@RY(-pi/2);o.append((dp,-s*r,0.,-pi/2-dp,math.atan2(m[1,0],m[0,0])))
    return o,SZ-LU*math.cos(r)
FLAT=dict(fing=(.26,.2),th=(0.,0.,-1.15))
def cbox(c,M,h=(1.35,1.68,1.25),a=1.,g='x'):
    ob(c,'ubox',M@Sc(2*h[0],2*h[1],2*h[2]),dict(col=(.70,.47,.27),metal=0.,rough=.75),g,a);ob(c,'ubox',M@Sc(2*h[0]+.02,.42,2*h[2]+.02),dict(col=(.88,.74,.50),metal=0.,rough=.4),g,a)
def walk(c,X,W0,load=0.,lock=False,full=0.,tag='',**k):
    f,p=rb.gait(X,lock=lock);u=X/(2*rb.ST_);ph=2*pi*(u-.2);sw=math.sin(ph)
    if load>.5:ar,ez=boxarms();q=dict(FLAT)
    else:
        a=.42*math.cos(2*pi*u+.5);ar=[(a+.05,.12,0,-.55-.15*math.cos(2*pi*u+.5),0),(-a+.05,-.12,0,-.55+.15*math.cos(2*pi*u+.5),0)];q={}
    q.update(feet=f,p=p,arms=ar,wa=(.02 if load>.5 else -.10)*math.cos(2*pi*u+.5),yaw=.05*math.cos(2*pi*u+.5),roll=0. if lock else .025*math.cos(ph),full=full,pit=.03);F=robot(c,q,W0,tag,**k)
    if load>.5:cbox(c,F['to']@Tr(2.95,0,ez-.1));c.anc[tag+'box']=B@F['to']@Tr(2.95,0,ez)
    return F,f,p
def arcs(c,F):
    for t0,t1,n,r,col in ARC:
        a=ease((c.T-t0)/.35)*(1-ease((c.T-t1)/.3))
        if a>.02 and n in F:
            m=F[n];o=dict(col=col,metal=0.,rough=.5,hi=.6,hic=col,nosh=1,alpha=.999*a if a<.99 else 1.);z=.95*r+.25
            c.I.append(('arc',B@m@RZ(.7*math.sin(c.T*2.2))@Sc(r*1.35),o));c.I.append(('urod',B@m@Tr(0,0,-1.5*r)@Sc(.03,.03,3*r),o))
def ovf(c,f):c.o.setdefault('ov',[]).append(f)
def meas(c,a,b,txt,col,al,s=54,off=(0,0)):
    """duong do giua hai diem (he the gioi m), co so"""
    if al<.03:return
    A,B_=(B@np.append(a,1.))[:3],(B@np.append(b,1.))[:3]
    def f(cr,r):
        x0,y0,_=r.proj(A);x1,y1,_=r.proj(B_);x0+=off[0];x1+=off[0];y0+=off[1];y1+=off[1];d=math.hypot(x1-x0,y1-y0)+1e-6;nx,ny=-(y1-y0)/d*16,(x1-x0)/d*16
        for w,k in((11,(0,0,0)),(5,col)):
            for p,q in(((x0,y0),(x1,y1)),((x0-nx,y0-ny),(x0+nx,y0+ny)),((x1-nx,y1-ny),(x1+nx,y1+ny))):line(cr,[p,q],k,w,al*(.5 if w>9 else 1))
        w=tw(cr,txt,s,True)+44;mx,my=(x0+x1)/2,(y0+y1)/2;h=s*1.55
        if abs(y1-y0)>abs(x1-x0):mx+=w/2+30
        else:my+=h/2+26
        rrect(cr,mx-w/2,my-h/2,w,h,18);cr.set_source_rgba(.012,.035,.075,.88*al);cr.fill();text(cr,mx,my+s*.36,txt,s,col,True,al,'c')
    ovf(c,f)
vi=lambda v,n=1:f'{v:.{n}f}'.replace('.',',')
def build(c):
    g=c.g;T=c.T;m=round(g('md'));f=c.f;e=g('ex');c.anc['r']=B@ROOT;id_=.5*math.sin(T*1.1)
    if m==1:
        X=float(dist()[f]);F,ft,p=walk(c,X,ROOT,g('bx'),full=g('fu'));c.o['off']=(0,0,X)
        c.anc['r']=B@ROOT@Tr(X,0,0)
        c.o['stp']=X
    elif m==2:
        fe,p=stand(7.25-g('sq'));p=(-.0,0,p[2]);br=.012*math.sin(T*1.7);a=.06*math.sin(T*.9)
        L=[(g('s1')+.08+a*.3,g('s2')+.10,g('s3'),g('s4'),g('s5')),(.08-a*.3,-.10,0.,-.35,0.)]
        if g('ms')>.02:         # hai tay doi xung
            L[1]=(L[0][0],-L[0][1],-L[0][2],L[0][3],-L[0][4])
        q=dict(p=(p[0],0,p[2]+br),feet=fe,arms=L,wa=g('wa'),ex=e,full=g('fu'),fing=(.35,.3))
        if g('q1')or g('q2') or g('q3') or g('one')>.5:
            H=np.array([0,-HY,0.]);R=rb.leg_ik(np.eye(3),fe[1][1]-np.array(q['p']),H);q['legs']=[(-.30+g('q1'),g('q2'),g('q3'),g('q4'),-g('q4')+.30-g('q1'),-g('q2')),R] if g('one')>.5 else None
        if e>.05:c.o['off']=(0,2.2*e,0)
        F=robot(c,q);arcs(c,F)
        # can chan do do dai
        if g('one')>.5:
            hp=(F['hp0']@np.array([0,0,0,1.]));h=(F['pel']@np.array([0,HY,0,1.]))[:3];an=F['an0'][:3,3];sd=np.array([0,-1.15 if 0 else 0,0.])
            k=g('tl')
            if k>.02:meas(c,h,an,vi(np.linalg.norm(h-an)*10,0 if abs(g('q4'))<.03 else 1)+' cm',YE,k,58,(-0,0))
        if g('wt')>.02:
            k=g('wt');w=F['fa0'];wx=g('wx');A=(w@np.array([0,0,-(wx-LU),1.]))[:3];ln=2.0;z=A-np.array([0,0,ln]);sc=g('wm')**(1/3);o=dict(col=(.95,.45,.12),metal=.3,rough=.4)
            s0=F['S0'][:3,3];rod(c,A,z+[0,0,.72*sc],.03,BLK,'x',k);ob(c,'kg',M4(np.eye(3),z)@Sc(sc),o,'x',k);ob(c,'hk',M4(np.eye(3),z)@Sc(sc),CAP,'x',k)
            c.anc['kg']=B@M4(np.eye(3),z);meas(c,s0+[0,0,1.2],[A[0],A[1],s0[2]+1.2] if 0 else A+[0,0,1.2],vi((A-s0)@np.array([0,-1.,0])/10,2 if abs(wx-round(wx))>.02 else 1)+' m',CY,k,50,(0,-120))
        if g('av')>.02:         # vung nhin cam bien
            k=g('av');h=F['hed'];c.I.append(('fru',B@h@Tr(.75,0,4.95),dict(col=(.10,.75,1.),metal=0.,rough=.6,hi=.35,hic=(.2,.85,1.),alpha=.16*k,nosh=1)))
            for i in range(4):
                t=(T*.55+i/4)%1;c.I.append(('ring',B@h@Tr(-.04,0,5.77)@Sc(.4+6*t,.4+6*t,2.+3*t),dict(col=(.2,1.,.75),metal=0.,rough=.6,hi=.7,hic=(.2,1.,.75),alpha=.8*k*(1-t)*min(1,t*6),nosh=1)))
        sig(c,F,g('fs'),g('fc'))
    elif m==3:
        b=g('bn');LD=1.0
        for i,(n,y,k,o) in enumerate((('barS',1.7,7.,FRM),('barH',-1.7,1.,FRM))):
            d=-.19*k*b;M=Tr(y,0,0)@RX(pi/2)      # truc z cua thanh -> -y model
            ob(c,n,M,dict(o,bow=(0.,d,-4.,8.)),'x');
            for s in(-1,1):ob(c,'ubox',Tr(y,s*3.8,-1.05-(.25 if i==0 else .5))@Sc(1.5,.5,2.0),DRK,'x')
            r=.25 if i==0 else .5;z=d-r;rod(c,(y,0,z+r*0),(y,0,z-.9),.04,BLK,'x',cl(b*4+.0));ob(c,'kg',Tr(y,0,z-1.5)@Sc(.9),dict(col=(.95,.45,.12),metal=.3,rough=.4),'x',cl(b*4))
            c.anc['b%d'%i]=B@Tr(y,0,d);c.anc['e%d'%i]=B@Tr(y,-4.,0)
    elif m==4:
        jo(c,e)
    elif m==5:
        W=ROOT;A=np.array([.35+g('dx'),HY+g('dy'),AK+1.0+g('dz')]);Rf=(RZ(g('rz'))@RY(g('ry'))@RX(g('rx')))[:3,:3]
        fe=[(Rf,A),(np.eye(3),np.array([-.1,-HY,AK]))];F=robot(c,dict(p=(0,0,7.25),feet=fe,arms=boxless()),W)
        arcs(c,F);M=W@M4(np.eye(3),A);c.anc['ft']=B@W@M4(Rf,A)
        for t0,t1,n,r,col in ARC:
            a=ease((T-t0)/.35)*(1-ease((T-t1)/.3))
            if a<.02:continue
            o=dict(col=col,metal=0.,rough=.5,hi=.6,hic=col,nosh=1)
            if n in('tx','ty','tz'):
                v={'tx':(1,0,0),'ty':(0,1,0),'tz':(0,0,1)}[n];
                for s in(1,-1):
                    d=np.array(v,'f8')*s;p0=(M@np.append(d*({'tx':1.55 if s>0 else 1.0,'ty':.65,'tz':.95 if s>0 else .75}[n])+np.array([0,0,-.2]),1))[:3];c.I.append(('arrow',B@M4(np.eye(3),p0)@rb.tow(M[:3,:3]@d)@Sc(1.25*a*r),o))
            if n in('ox','oy','oz'):
                Q={'ox':RY(pi/2),'oy':RX(-pi/2),'oz':np.eye(4)}[n];c.I.append(('arc',B@M@Tr(*({'ox':(1.45,0,-.1),'oy':(0,.75,-.1),'oz':(0.2,0,.55)}[n]))@Q@RZ({'ox':.5,'oy':3.7,'oz':-1.}[n]+.35*math.sin(T*2))@Sc(r),dict(o,alpha=1. if a>.98 else a)))
    elif m==7:
        X=float(dist()[f]);c.o['off']=(0,0,X)
        F,_,_=walk(c,X,ROOT@Tr(0,-3.3,0),tag='a')
        F2,ft,p=walk(c,X,ROOT@Tr(0,3.3,0),lock=True,tag='b')
        u=X/rb.ST_;b=int(math.floor(u))%2;j=1-b;k=g('sg');P=(ROOT@Tr(0,3.3,0)@M4(np.eye(3),ft[j][1]))[:3,3];v=min(1,g('vx')/2)
        if k>.02:c.I.append(('disk',B@M4(np.eye(3),(P[0],P[1]-.2,.03))@Sc(1.0,1.5,.02),dict(col=(1.,.10,.06),metal=0.,rough=.6,hi=.7+.3*math.sin(T*9),hic=(1.,.15,.08),nosh=1,alpha=.75*k)))
        c.anc['drag']=B@M4(np.eye(3),(P[0],P[1],.2))
    elif m==8:
        th=math.atan2(1.2,6.);ph=th*g('af');dl=th-ph;W=ROOT;y0=HY;zb=.62+math.tan(th)*0  # mat doc tai y=y0
        n=np.array([0,-math.sin(th),math.cos(th)]);A=np.array([.0,y0,zb])+n*(AK*math.cos(dl)+.44*math.sin(abs(dl)))+np.array([0,math.cos(th),math.sin(th)])*(-AK*math.sin(dl)*1.)
        ob(c,'wdg',ROOT@Tr(.3,y0,0)@np.array([[0,0,1,0],[1,0,0,0],[0,1,0,0],[0,0,0,1.]]),dict(col=(.36,.44,.56),metal=.1,rough=.7),'ob')
        F=robot(c,dict(p=(0,.25,A[2]+6.5),feet=[(RX(ph)[:3,:3],A),(np.eye(3),np.array([-.1,-HY,A[2]]))],arms=boxless()),W,side=1);arcs(c,F)
        pt=A+RX(ph)[:3,:3]@np.array([.5,.43,-AK]);k=1-g('af')
        ed=(ROOT@np.append(pt,1))[:3];c.anc['edge']=B@M4(np.eye(3),ed)
        if k>.03:c.I.append(('ubox',B@ROOT@Tr(.32,pt[1],pt[2]+.02)@RX(th)@Sc(2.0,.09,.04),dict(col=(1.,.12,.06),metal=0.,rough=.5,hi=.9,hic=(1.,.15,.08),nosh=1,alpha=.95*k)))
        if k<.9:c.I.append(('ubox',B@ROOT@Tr(.32,y0,zb+.012)@RX(th)@Sc(2.15,1.0,.03),dict(col=(.15,.95,.45),metal=0.,rough=.5,hi=.8,hic=(.2,1.,.5),nosh=1,alpha=.8*(1-k))))
        c.anc['sole']=B@ROOT@Tr(.9,y0+.3,zb+.1)
    elif m==9:
        fe,p=stand(7.25);Sh=np.array([0,SY,SZ]);Wr=np.array([2.55,2.75,SZ-2.75]);x=np.array([0,-1.,0]);Rh=np.stack([x,[0,0,1.],[-1.,0,0]],1)
        o,b=rb.arm_ik(Wr,Sh,g('sw'),Rh);k=g('wq');ar=tuple(o)+(b[0]*k+(1-k)*(b[0]-.75),b[1]*k,b[2]*k)
        F=robot(c,dict(p=p,feet=fe,arms=[ar,(.08,-.1,0,-.35,0)],wr7=1. if g('w7')>.5 else 0.,full=0.,fing=(.80,.15)));arcs(c,F);To=F['to']
        Hd=To@M4(Rh,Wr);bar=Hd@Tr(0,-.33,-1.02);C=(bar[:3,3]);c.anc['bar']=B@M4(np.eye(3),C)
        inv=np.linalg.inv(ROOT)@np.append(C,1);bx,by,bz=inv[:3];ob(c,'bars',ROOT@Tr(bx,by,bz),CAP,'ob')
        zt=bz+1.0
        ob(c,'ubox',ROOT@Tr(bx+.72+1.3,by,zt/2)@Sc(2.6,3.2,zt),dict(col=(.23,.30,.40),metal=.2,rough=.5),'ob')
        for k_ in range(3):ob(c,'ubox',ROOT@Tr(bx+.70,by,bz-1.95*k_)@Sc(.12,2.95,1.75),dict(col=(.46,.54,.66),metal=.2,rough=.4),'ob')
        if g('gh')>.02:
            o_=dict(col=(.10,.85,1.),metal=0.,rough=.5,hi=.5,hic=(.2,.9,1.),nosh=1,alpha=.42*g('gh'));c.I.append(('palm',B@Hd@Tr(0,0,-.0),o_))
            for x_ in(-.21,.21):m2=Hd@Tr(x_,.06,-.98)@RX(-.8);c.I.append(('fg1',B@m2,o_));c.I.append(('fg2',B@m2@Tr(0,0,-.46)@RX(-.88),o_))
        c.anc['hd']=B@F['hn0'];c.anc['gho']=B@Hd@Tr(0,.2,-.7)
        if g('sg')>.02:         # duong khuyu tay di qua, vai va co tay dung yen
            E=(To@np.append(Wr,1))[:3];S0_=(To@np.append(Sh,1))[:3];rod(c,S0_,E,.035,dict(col=(1.,.8,.2),metal=0.,rough=.5,hi=.7,hic=(1.,.8,.2),nosh=1),'x',g('sg'))
    elif m==10:
        l=g('lf');z=4.6+2.65*l;pt=.95*(1-l);bz=2.75+7.15*l;bxc=np.array([3.0+.75*(1-l) -.15,0,bz]);fe=stand(z,0.,.35)[0]
        P=Tr(-1.15*(1-l),0,z)@RY(pt);To=P@Tr(0,0,WZ);ar=[]
        for s in(1,-1):
            Q=np.stack([[0,0,1.],[0,1.,0],[-1.,0,0]],1);W=np.array([bxc[0]-.55,s*2.05,bz+.1]);iv=np.linalg.inv(To);Rh=iv[:3,:3]@Q
            o,b=rb.arm_ik((iv@np.append(W,1))[:3],np.array([0,s*SY,SZ]),s*.25,Rh);ar.append(tuple(o)+tuple(b))
        F=robot(c,dict(p=(-1.15*(1-l),0,z),pit=pt,feet=fe,arms=ar,full=1.,**FLAT))
        cbox(c,ROOT@Tr(*(bxc+[.45,0,0])),(1.3,1.68,1.2));c.anc['box']=B@ROOT@Tr(*bxc)
        ob(c,'ubox',ROOT@Tr(3.6,0,.75)@Sc(3.0,3.8,1.5),dict(col=(.36,.43,.54),metal=.2,rough=.5),'ob')
        for x_ in(-4.6,):
            for z_ in(1.6,5.4,9.2):
                ob(c,'ubox',ROOT@Tr(5.2,x_*1.15,z_)@Sc(3.2,4.6,.16),dict(col=(.95,.45,.12),metal=.3,rough=.45),'ob')
                ob(c,'bin',ROOT@Tr(5.2,x_*1.15,z_+.15)@Sc(.95,1.05,1.),dict(col=(.12,.42,.62),metal=.1,rough=.5),'ob')
                for i in range(3):ob(c,'disk',ROOT@Tr(5.2,x_*1.15-1.+i,z_+.75)@Sc(.42,.42,.5),FRM,'ob')
            for a in(-1,1):
                for d in(-1,1):ob(c,'ubox',ROOT@Tr(5.2+a*1.55,x_*1.15+d*2.3,5.6)@Sc(.16,.16,11.2),dict(col=(.20,.26,.36),metal=.4,rough=.5),'ob')
def boxless():return [(.12,.12,0,-.4,0),(.12,-.12,0,-.4,0)]
def path(*M):
    P=[np.asarray(p,'f8') for p in M];o=[]
    for a,b in zip(P,P[1:]):
        for t in np.linspace(0,1,12,endpoint=False):o.append(a+(b-a)*t)
    return arclen(np.array(o+[P[-1]]))
def sig(c,F,fs,fc):
    if max(fs,fc)<.03:return
    p=lambda n,q=(0,0,0):(F[n]@np.append(np.array(q,'f8'),1.))[:3]
    cp=p('cpu',(.45,0,2.76));cy=(.15,.85,1.);og=(1.,.5,.1);sp=p('to',(0,0,.1))
    J=[];FO=np.array([0,-.72,0])
    for j,s in((0,1),(1,-1)):J+=[[cp,p('to',(.4,s*1.3,SZ)),p(f'S{j}'),p(f'el{j}'),p(f'fa{j}',(0,0,-2.2))],[cp,sp,p('pel'),p(f'hp{j}'),p(f'kn{j}'),p(f'an{j}')]]
    if fs>.03:
        for q in([p('hed',(.7,0,4.95)),p('to',(.3,0,4.)),cp],[p('imu',(0,0,2.32)),cp]):c.flow(path(*q),fs,3.2,.7,.15,cy)
        for q in J:c.flow(path(*[v+FO+[.16,0,0] for v in q[::-1]]),fs,3.2,.9,.14,cy)
    if fc>.03:
        for q in J:c.flow(path(*[v+FO-[.16,0,0] for v in q]),fc,3.8,.9,.15,og)
def jo(c,e):
    """khop mo theo truc: truc model x; e khoang bung"""
    g=c.g;w=dist()[c.f]*1.;co=w*30/96;Q=RY(pi/2)@RZ(.2);D=lambda x:Tr(x*e,0,0)@Q
    a=lambda n,m,o,gp:ob(c,n,m,o,gp)
    a('jh',D(-6.2),dict(DRK,alpha=1.),'hp');a('stt',D(-3.6),dict(FRM,col=(.45,.47,.52)),'hr');a('coi',D(-3.6),dict(CU,hi=.12),'hr');a('rtr',D(-.4)@RZ(w),FRM,'hr');a('mag',D(-.4)@RZ(w),dict(col=(.25,.27,.32),metal=.7,rough=.25),'hr')
    G_=D(2.4)@Tr(0,0,1.2*(1-e));a('sunG',G_@RZ(w),ORN,'hy');a('rgG',G_,dict(col=(.35,.50,.80),metal=.7,rough=.3),'hy')
    for i in range(3):
        an=co+2*pi*i/3;a('plG',G_@Tr(2.4*math.cos(an),2.4*math.sin(an),0)@RZ(an+pi+pi/18-(w-an)*30/18),STL,'hy')
    a('car',G_@RZ(co)@Tr(0,0,.5*e),dict(CYA,col=(.35,.75,.85),metal=.6),'hy')
    Z=D(5.2)@Tr(0,0,2.1*(1-e));a('bgO',Z,STL,'kn');a('bgI',Z@RZ(co),STL,'kn');a('bgB',Z@RZ(co*.45),dict(CAP,col=(.9,.91,.95)),'kn');O=D(6.9)@Tr(0,0,2.3*(1-e));a('ofl',O@RZ(co),ORN,'ap');E=D(8.8)@Tr(0,0,-1.9*(1-e));a('enc',E@RZ(co),dict(CYA),'ar');a('encT',E@RZ(co),BLK,'ar');a('encR',E,dict(col=(.05,.45,.32),metal=.2,rough=.4),'ar')
    for n,x in(('jm',-3.6),('jr',-.4),('jg',2.4),('jb',5.2),('jf',6.9),('je',8.8)):c.anc[n]=B@Tr(x*e,0,0)
def RUM(g):return np.zeros(lib.NF)+.0*g('md')
EXTRA.update(build=build,parts=parts)

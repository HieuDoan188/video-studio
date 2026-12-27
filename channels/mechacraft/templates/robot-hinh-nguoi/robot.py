"""Robot hinh nguoi tu thiet ke cua MechaCraft, dung chung cho ca series. Don vi: 1 = 10 cm.
He toa do robot: x ra truoc, y sang trai, z len. ROOT doi sang he model cua lib (nhin tu truoc: robot quay mat ve may o az=0).
draw(c, pose): pose = dict, xem POSE. Nhom ve: shl frm hp hr hy kn ap ar wa w2 sp sr sy el wr wp bat cpu imu cam hd ft"""
import numpy as np,math
from geo import lathe,extrude,tube,cyl,box,move,rot,rotz,cat,circ,ball,_tri
pi=math.pi;LT=LS=3.5;HY=1.15;AK=.62;WZ=1.1;SY,SZ=2.65,3.3;LU,LF=2.4,2.2
GRP=['shl','frm','hp','hr','hy','kn','ap','ar','wa','w2','sp','sr','sy','el','wr','wp','bat','cpu','imu','cam','hd','ft','rod']
JT=['hp','hr','hy','kn','ap','ar','wa','sp','sr','sy','el','wr']
# ---------- ma tran
def T(x=0,y=0,z=0):m=np.eye(4);m[:3,3]=(x,y,z);return m
def _r(i,j,a):m=np.eye(4);c,s=math.cos(a),math.sin(a);m[i,i]=c;m[j,j]=c;m[i,j]=-s;m[j,i]=s;return m
RX=lambda a:_r(1,2,a);RZ=lambda a:_r(0,1,a);RY=lambda a:_r(2,0,a)
S=lambda x,y=None,z=None:np.diag([x,x if y is None else y,x if z is None else z,1.])
ROOT=np.array([[0,1,0,0],[-1,0,0,0],[0,0,1,0],[0,0,0,1]],'f8')     # x truoc -> -y model ; y trai -> +x model
AY=RX(-pi/2);AX=RY(pi/2)     # dua truc z cua chi tiet ve truc y, x
def M4(R,p=(0,0,0)):m=np.eye(4);m[:3,:3]=R;m[:3,3]=p;return m
def tow(d):
    d=np.asarray(d,'f8');d=d/np.linalg.norm(d);u=np.cross([0,0,1.] if abs(d[2])<.9 else [1.,0,0],d);u/=np.linalg.norm(u);return M4(np.stack([u,np.cross(d,u),d],1))
# ---------- dong hoc nguoc
def leg_ik(Rf,A,H):
    """Rf,A: huong va tam co chan; H: tam hong (cung he). Tra ve hp,hr,hy,kn,ap,ar"""
    r=Rf.T@(H-A);C=min(np.linalg.norm(r),LT+LS-1e-4);k=math.acos(max(-1,min(1,(C*C-LT*LT-LS*LS)/(2*LT*LS))))
    ar=math.atan2(r[1],r[2]);ap=math.atan2(-LT*math.sin(k),LS+LT*math.cos(k))-math.atan2(r[0],math.hypot(r[1],r[2]))
    R=Rf@(RX(-ar)@RY(-ap)@RY(-k))[:3,:3];hr=-math.asin(max(-1,min(1,R[1,2])));return math.atan2(R[0,2],R[2,2]),hr,math.atan2(R[1,0],R[1,1]),k,ap,ar
def arm_ik(W,Sh,sw,Rh=None):
    """W: tam co tay, Sh: tam vai, sw: goc xoay khuyu quanh truc vai-co tay. Tra ve sp,sr,sy,el,(wr,wp,wy)"""
    d=W-Sh;D=min(np.linalg.norm(d),LU+LF-.02);u=d/np.linalg.norm(d);a=(LU*LU-LF*LF+D*D)/(2*D);h=math.sqrt(max(0,LU*LU-a*a))
    v=np.array([-.35,0,-1.]);v=v-u*(v@u);v/=np.linalg.norm(v);v=v*math.cos(sw)+np.cross(u,v)*math.sin(sw);E=Sh+u*a+v*h
    zu=(Sh-E)/LU;zf=(E-(Sh+u*D))/LF;y=-np.cross(zu,zf);y/=np.linalg.norm(y);el=-math.acos(max(-1,min(1,zu@zf)));R=np.stack([np.cross(y,zu),y,zu],1)
    o=(math.atan2(R[0,2],R[2,2]),-math.asin(max(-1,min(1,R[1,2]))),math.atan2(R[1,0],R[1,1]),el)
    if Rh is None:return o,None
    Q=(R@RY(el)[:3,:3]).T@Rh;return o,(math.atan2(Q[1,0],Q[0,0]),-math.asin(max(-1,min(1,Q[2,0]))),math.atan2(Q[2,1],Q[2,2]))
# ---------- khoi hinh
def loft(sec,n=44,a0=0.,a1=2*pi,cap=True):
    """sec: (z,cx,cy,hx,hy,e) mat cat sieu elip; tron deu theo ca hai chieu"""
    full=abs(a1-a0-2*pi)<1e-6;A=np.linspace(a0,a1,n+1);G=[]
    for z,cx,cy,hx,hy,e in sec:
        c,s=np.cos(A),np.sin(A);G.append(np.stack([cx+hx*np.sign(c)*np.abs(c)**(2/e),cy+hy*np.sign(s)*np.abs(s)**(2/e),np.full(n+1,z)],1))
    G=np.array(G)
    dv=np.gradient(G,axis=0);du=np.empty_like(G);du[:,1:-1]=G[:,2:]-G[:,:-2]
    if full:du[:,0]=du[:,-1]=G[:,1]-G[:,-2]
    else:du[:,0]=G[:,1]-G[:,0];du[:,-1]=G[:,-1]-G[:,-2]
    N=np.cross(du,dv);N/=np.linalg.norm(N,axis=2)[...,None]+1e-9
    q=lambda X:np.stack([X[:-1,:-1],X[:-1,1:],X[1:,1:],X[:-1,:-1],X[1:,1:],X[1:,:-1]],2).reshape(-1,3)
    out=[_tri(q(G),q(N))]
    if cap and full:
        for i,s in((0,-1),(-1,1)):
            p=G[i];m=p[:-1].mean(0);a,b=p[:-1],p[1:];t=np.stack([np.tile(m,(n,1)),a,b] if s>0 else [np.tile(m,(n,1)),b,a],1);out.append(_tri(t,np.tile([0,0,s],(3*n,1))))
    return np.vstack(out)
def pill(z0,z1,h0,h1,e=3.,cx=0.,r=.16,m=5):
    """vo thon bo tron hai dau; h=(hx,hy)"""
    o=[];
    for i in range(m+1):a=pi/2*i/m;k=1-(1-math.sin(a))*r/min(h0);o.append((z0+(z1-z0)/abs(z1-z0)*r*(1-math.cos(a)),cx,0,h0[0]*k,h0[1]*k,e))
    for i in range(1,8):t=i/8;b=1+.06*math.sin(pi*t);o.append((z0+(z1-z0)*(.08+.84*t),cx,0,(h0[0]+(h1[0]-h0[0])*t)*b,(h0[1]+(h1[1]-h0[1])*t)*b,e))
    for i in range(m+1):a=pi/2*(1-i/m);k=1-(1-math.sin(a))*r/min(h1);o.append((z1-(z1-z0)/abs(z1-z0)*r*(1-math.cos(a)),cx,0,h1[0]*k,h1[1]*k,e))
    return loft(sorted(o,key=lambda q:q[0]))
def rod(a,b,r,n=16):
    a,b=np.array(a,'f8'),np.array(b,'f8');L=np.linalg.norm(b-a);m=tow(b-a).astype('f4');v=cyl(r,0,L,min(.02,r*.2),n);v[:,:3]=v[:,:3]@m[:3,:3].T+a.astype('f4');v[:,3:]=v[:,3:]@m[:3,:3].T;return v
def rr(w,h,r,n=6,cx=0,cy=0):return [(cx+sx*(w-r)+r*math.cos(a),cy+sy*(h-r)+r*math.sin(a)) for sx,sy,q in((1,1,0),(-1,1,1),(-1,-1,2),(1,-1,3)) for a in np.linspace(q*pi/2,(q+1)*pi/2,n)]
def parts():
    P={}
    # khop: ban kinh 1, dai 1
    P['jB']=lathe([(0,-.5),(.80,-.5),(.90,-.44),(.90,-.30),(.97,-.27),(.97,-.16),(.92,-.14),(.92,-.08),(.97,-.06),(.97,.04),(.92,.06),(.92,.10),(.97,.12),(.97,.20),(0,.20)],n=48,crease=20)
    P['jR']=lathe([(.6,.20),(1.0,.20),(1.0,.36),(.94,.40),(.6,.40),(.6,.20)],n=48,crease=20)
    P['jC']=cat(lathe([(0,.30),(.86,.30),(.86,.46),(.80,.5),(.34,.5),(.30,.46),(0,.46)],n=48,crease=20),np.vstack([rotz(move(cyl(.07,.44,.56,.01,8),.62),2*pi*i/8) for i in range(8)]))
    P['jE']=cat(np.vstack([rotz(move(cyl(.05,-.54,-.48,.01,8),.70),2*pi*i/6) for i in range(6)]),lathe([(0,-.56),(.36,-.56),(.40,-.52),(.40,-.48),(0,-.48)],n=32))
    # hong, eo
    P['pel']=cat(loft([(-.62,-.05,0,.30,.28,3),(-.55,-.05,0,.48,.38,3.4),(-.2,-.05,0,.62,.42,4),(.25,-.05,0,.66,.60,4),(.45,-.05,0,.62,.72,4),(.52,-.05,0,.50,.62,4)]))
    P['pelS']=loft([(-.70,-.02,0,.36,.30,3),(-.62,-.02,0,.56,.40,3),(-.1,-.0,0,.74,.44,3.4),(.3,0,0,.80,.62,3.4),(.50,0,0,.74,.74,3.4),(.58,0,0,.60,.60,3.4)])
    P['bk1']=cat(move(box(1.18,.16,.80,.04),-.42,-.12,0),move(box(.14,.62,.80,.04),-1.06,.12,0))                      # hp -> hr (y ra ngoai la +)
    P['bk2']=cat(move(box(.14,.86,.84,.04),-.36,0,-.02),move(box(.80,.86,.14,.04),-.02,0,-.38))                       # hr -> hy
    # chan
    P['thF']=cat(tube(.20,.30,-3.0,-1.0,.02,n=36),move(cyl(.46,-.08,.08,.03,40),0,0,-1.08),*[move(box(.66,.10,1.05,.04),0,s*.48,-3.2) for s in(-1,1)],move(box(.62,1.0,.14,.04),0,0,-2.74))
    P['thS']=pill(-2.72,-1.12,(.60,.56),(.72,.64),3.,.02)
    P['shF']=cat(tube(.17,.26,-3.05,-.72,.02,n=36),move(box(.60,.52,.30,.05),0,0,-.66),move(cyl(.30,-.10,.10,.03,32),0,0,-3.08),*[move(box(.40,.08,.42,.03),0,s*.24,-3.32) for s in(-1,1)])
    P['shS']=loft([(-2.95,.03,0,.28,.28,2.6),(-2.88,.03,0,.34,.33,2.8),(-2.3,.03,0,.40,.38,3),(-1.6,-.02,0,.54,.50,3),(-1.0,-.02,0,.60,.54,3),(-.80,.0,0,.54,.50,3),(-.74,.0,0,.42,.40,3)])
    P['crk']=cat(extrude([(-.02+.13*math.cos(a),.13*math.sin(a)) for a in np.linspace(pi/2,3*pi/2,10)]+[(-.02+.0,-.13),(.36,-.08)]+[(.36+.08*math.cos(a),.08*math.sin(a)) for a in np.linspace(-pi/2,pi/2,8)][1:],[],-.05,.05,.012))
    P['urod']=cyl(1.,0,1.,.0,14);P['ball']=ball(1.,18)
    P['cross']=cat(rot(cyl(.12,-.34,.34,.02,20),'x',pi/2),ball(.17,18))
    P['crosx']=rot(cyl(.12,-.42,.42,.02,20),'y',pi/2)
    sole=[(1.32*math.cos(a)**1*(1 if math.cos(a)>0 else .62)+.02,.44*np.sign(math.sin(a))*abs(math.sin(a))**.55) for a in np.linspace(0,2*pi,48,endpoint=False)]
    P['ftF']=cat(extrude([(x*.96,y*.94) for x,y in sole],[],-.52,-.38,.03),*[move(box(.16,.60,.46,.03),s*.38,0,-.20) for s in(-1,1)],move(box(.18,.80,.10,.03),-.62,0,-.33));P['ftB']=extrude(sole,[],-.62,-.50,.04)
    P['ftS']=loft([(-.46,.24,0,1.02,.38,3.2),(-.34,.24,0,1.0,.37,3.2),(-.24,.36,0,.80,.33,3),(-.16,.44,0,.56,.26,2.6),(-.12,.46,0,.36,.16,2.4)])
    # than
    P['toF']=cat(*[move(tube(.06,.11,.15,3.45,.01,n=14),sx*.62,sy*1.12) for sx in(-1,1) for sy in(-1,1)],extrude(rr(.78,1.28,.2),[circ(.45,32)],.02,.16,.02),extrude(rr(.74,1.24,.2),[rr(.40,.80,.15)],2.10,2.20,.02),extrude(rr(.74,1.24,.2),[circ(.30,24)],3.40,3.54,.02),
        move(box(.50,3.0,.42,.05),0,0,3.30-.0),cyl(.26,3.5,4.22,.03,28))
    ch=[(.02,.0,0,.80,1.22,3.4),(.12,.0,0,.90,1.36,3.4),(.9,.0,0,.96,1.42,3.4),(1.8,.03,0,1.04,1.50,3.4),(2.7,.05,0,1.12,1.58,3.4),(3.3,.03,0,1.06,1.56,3.4),(3.62,.0,0,.92,1.36,3.2),(3.80,.0,0,.66,1.0,3),(3.86,.0,0,.40,.62,2.6)]
    P['chA']=loft(ch,40,-pi/2+.012,pi/2-.012);P['chB']=loft(ch,40,pi/2+.012,3*pi/2-.012)
    nf=lambda z,i:[(q[i]) for q in ch];sec=lambda z,k:(z,)+tuple(np.interp(z,[q[0] for q in ch],[q[i]*(k if i in(3,4) else 1) for q in ch]) for i in range(1,6))
    P['acc']=loft([sec(z,1.006) for z in(2.60,2.63,2.66)],24,-.42,.42);P['acd']=loft([sec(z,1.004) for z in np.linspace(.35,.95,6)],24,-.55,.55);P['acb']=loft([sec(z,1.004) for z in np.linspace(.6,2.7,9)],24,pi-.5,pi+.5)
    P['bat']=cat(extrude(rr(.50,1.0,.12),[],.38,1.90,.05));P['batL']=cat(*[move(box(1.04,2.04,.05,.01),0,0,z) for z in(.62,1.14,1.66)],move(box(.3,.7,.12,.03),0,0,1.95));P['batT']=move(box(.05,.9,.55,.01),.51,0,1.14)
    P['cpu']=cat(move(box(.10,1.9,.95,.02),.30,0,2.76));P['cpuC']=cat(*[move(box(.10,.42,.42,.02),.39,y,2.78) for y in(-.55,.05)],*[move(box(.08,.22,.12,.01),.38,.62,2.45+.17*i) for i in range(5)],*[move(box(.06,.1,.3,.01),.37,-.95+.12*i*0+.02,2.45) for i in range(1)])
    P['cpuH']=cat(*[move(box(.36,.05,.9,.01),.02,-.85+.17*i,2.76) for i in range(11)],move(box(.06,1.85,.92,.01),.22,0,2.76));P['imu']=move(box(.34,.34,.20,.03),0,0,2.32);P['imuR']=move(cyl(.10,.09,.13,.01,20),0,0,2.32)
    P['hed']=loft([(4.18,-.02,0,.30,.30,2.6),(4.26,-.02,0,.44,.42,2.8),(4.55,0,0,.60,.54,3),(4.95,.02,0,.68,.60,3),(5.30,.0,0,.64,.58,3),(5.52,-.03,0,.50,.46,2.8),(5.60,-.04,0,.34,.32,2.6)])
    P['vis']=loft([(4.52,.09,0,.54,.46,3),(4.60,.10,0,.60,.51,3),(4.95,.10,0,.645,.55,3),(5.20,.09,0,.63,.54,3),(5.28,.08,0,.58,.49,3)],30,-1.12,1.12)
    P['lens']=cat(*[move(rot(cyl(.10,0,.06,.01,24),'y',pi/2),.70,y,4.95) for y in(-.24,.24)]);P['lid']=cat(move(cyl(.27,0,.10,.02,36),-.04,0,5.60),move(cyl(.27,.24,.32,.04,36),-.04,0,5.60));P['lidG']=move(cyl(.245,.10,.24,.005,36),-.04,0,5.60)
    # tay
    P['shB']=cat(move(box(.62,.12,.72,.04),0,-.36,0),);P['uaB']=cat(move(box(.74,.72,.14,.04),0,0,-.50))
    P['uaF']=cat(tube(.15,.22,-1.95,-1.05,.02,n=30),*[move(box(.46,.08,.80,.03),0,s*.38,-2.2) for s in(-1,1)],move(box(.44,.80,.12,.03),0,0,-1.86));P['uaS']=pill(-1.86,-1.12,(.42,.43),(.50,.48),3.,0,.12)
    P['faF']=cat(tube(.14,.21,-2.0,-.98,.02,n=30),move(box(.40,.34,.24,.03),0,0,-.42));P['faS']=pill(-2.0,-1.04,(.30,.29),(.44,.42),3.,0,.12);P['cuf']=cyl(.22,-2.42,-1.94,.03,28)
    P['palm']=cat(loft([(-.98,0,0,.28,.15,3.4),(-.92,0,0,.36,.19,3.6),(-.55,0,0,.36,.20,3.6),(-.30,0,0,.27,.19,3),(-.22,0,0,.20,.17,2.6)]))
    seg=lambda l,r:cat(cyl(r,-l+r*.4,-.02,r*.5,18),move(rot(cyl(r*1.12,-r*1.25,r*1.25,.02,18),'y',pi/2),0,0,0),move(ball(r*.98,14),0,0,-l+r*.4));P['fg1']=seg(.46,.115);P['fg2']=seg(.38,.10)
    P['fgJ']=rot(tube(.06,.145,-.15,.15,.01,n=20),'y',pi/2)
    P['arrow']=cat(cyl(.05,0,.72,.01,20),lathe([(0,.7),(.13,.7),(0,1.0)],n=24))
    o=[];A_=np.linspace(0,4.4,61);m=10;w=.045
    for i in range(60):
        for j in range(m):
            q=[]
            for aa,b in((A_[i],j),(A_[i],j+1),(A_[i+1],j+1),(A_[i+1],j)):f=2*pi*b/m;nr,nz=math.cos(f),math.sin(f);q.append(((1+w*nr)*math.cos(aa),(1+w*nr)*math.sin(aa),w*nz,nr*math.cos(aa),nr*math.sin(aa),nz))
            o+=[q[0],q[2],q[1],q[0],q[3],q[2]]
    P['arc']=cat(np.array(o,'f4'),rotz(move(rot(lathe([(0,0),(w*3.4,0),(0,w*8)],n=20),'x',-pi/2),1.),4.4))
    P['ubox']=box(1,1,1,.02);P['disk']=cyl(1.,-.5,.5,.0,48)
    return P
# ---------- vat lieu
SHL=dict(col=(.80,.82,.86),metal=.10,rough=.34,hic=(.7,.85,1));FRM=dict(col=(.66,.69,.74),rough=.30,hic=(.5,.8,1));DRK=dict(col=(.13,.145,.17),metal=.6,rough=.42,hic=(1,.5,.12));ORN=dict(col=(1.,.42,.07),metal=.55,rough=.30,hic=(1,.5,.12));CAP=dict(col=(.60,.62,.66),rough=.28,hic=(1,.5,.12))
BLK=dict(col=(.05,.055,.065),metal=.2,rough=.55,hic=(1,.5,.12));CYA=dict(col=(.08,.72,.86),metal=.2,rough=.30,hic=(.2,.9,1));BAT=dict(col=(.95,.66,.10),metal=.15,rough=.40,hic=(1,.8,.25));PCB=dict(col=(.04,.38,.30),metal=.1,rough=.45,hic=(.2,1,.8));VIS=dict(col=(.02,.025,.035),metal=.5,rough=.12)
Z6=(0.,)*6
POSE=dict(p=(0,0,7.5),yaw=0.,roll=0.,pit=0.,feet=None,legs=None,wa=0.,w2=(0.,0.),arms=None,wr7=0.,fing=(.25,.25),ex=0.,full=0.)
def ident(R,p):return M4(R,p)
def draw(c,q=None,W0=None,hl='',only=None,a=1.,side=None,mir=None):
    """c.add(ten,ma tran model,vat lieu,nhom). W0: ma tran dat robot. side: chi ve chan/tay phia do (1 trai,-1 phai). tra ve dict khung"""
    q={**POSE,**(q or {})};e=q['ex'];W=ROOT if W0 is None else W0;F={}
    def add(n,m,o,g):
        if only and g not in only:return
        c.add(n,m,o if a>=.999 else dict(o,alpha=o.get('alpha',1.)*a),g)
    def act(m,r,l,g,name=None):
        for n,o in(('jB',DRK),('jR',ORN),('jC',CAP),('jE',CAP)):add(n,m@S(r,r,l),o,g)
        if name:F[name]=m
    Pl=W@T(*q['p'])@RZ(q['yaw'])@RX(q['roll'])@RY(q['pit']);F['pel']=Pl
    add('pel',Pl,FRM,'frm');add('pelS',Pl@T(1.7*e,0,-.1*e),SHL,'shl')
    # than
    wt=Pl@T(0,0,.80+.45*e);act(wt@RZ(q['wa']),.62,.52,'wa','wa')
    To=Pl@T(0,0,WZ+1.0*e)@RZ(q['wa'])@RX(q['w2'][0])@RY(q['w2'][1]);F['to']=To
    if q['full']>.5:add('jR',To@T(0,0,-.02)@AY@S(.50,.50,.4),ORN,'w2');add('jR',To@T(0,0,-.02)@AX@S(.50,.50,.4),ORN,'w2')
    add('toF',To,FRM,'frm');add('chA',To@T(2.3*e,0,0),SHL,'shl');add('chB',To@T(-2.3*e,0,0),SHL,'shl');add('acc',To@T(2.3*e,0,0),dict(CYA,hi=.5),'shl');add('acd',To@T(2.3*e,0,0),BLK,'shl');add('acb',To@T(-2.3*e,0,0),BLK,'shl')
    b=To@T(1.15*e,0,-.05*e);add('bat',b,BAT,'bat');add('batL',b,BLK,'bat');add('batT',b,dict(CYA,hi=.3),'bat');k=To@T(.95*e,0,.35*e);add('cpu',k,PCB,'cpu');add('cpuC',k,BLK,'cpu');add('cpuH',k,FRM,'cpu');i_=To@T(1.3*e,0,.1*e);add('imu',i_,CYA,'imu');add('imuR',i_,dict(ORN),'imu')
    hd=To@T(0,0,.9*e);add('hed',hd,SHL,'shl');add('vis',hd@T(.02+.5*e,0,0),VIS,'cam');add('lens',hd@T(.02+.6*e,0,0),dict(CYA,hi=.5),'cam');add('lid',hd@T(0,0,.4*e),BLK,'cam');add('lidG',hd@T(0,0,.4*e),dict(CYA,hi=.35),'cam');F['bat']=b;F['cpu']=k;F['imu']=i_;F['hed']=hd
    # chan
    for j,s in((0,1),(1,-1)):
        if side and side!=s:continue
        if q['legs'] is not None and q['legs'][j] is not None:h=q['legs'][j]
        else:
            Rf,A=q['feet'][j];Pi=np.linalg.inv(T(*q['p'])@RZ(q['yaw'])@RX(q['roll'])@RY(q['pit']));h=leg_ik(Pi[:3,:3]@Rf,(Pi@np.append(A,1))[:3],np.array([0,s*HY,0.]))
        F[f'q{j}']=h;fl=S(1,s,1);y1=1.3*e
        H=Pl@T(0,s*(HY+y1),0);act(Pl@T(0,s*(.66+.65*e),0)@(AY if s>0 else RX(pi/2))@RZ(h[0]*s),.60,.50,'hp',f'hp{j}')
        m=H@RY(h[0]);add('bk1',m@fl,FRM,'frm');m1=m@T(-.70-.8*e,0,0);act(m1@AX@RZ(h[1]),.48,.62,'hr',f'hr{j}')
        m=m@RX(h[1]);add('bk2',m@T(0,0,-.15*e),FRM,'frm');act(m@T(0,0,-.74-.55*e)@RX(pi)@RZ(-h[2]),.46,.56,'hy',f'hy{j}')
        m=m@RZ(h[2])@T(0,0,-1.15*e);F[f'th{j}']=m;add('thF',m,FRM,'frm');add('thS',m@T(1.5*e,0,0),SHL,'shl')
        m=m@T(0,0,-LT-.75*e);act(m@T(0,-s*.02,0)@(AY if s>0 else RX(pi/2)),.60,.80,'kn',f'kn{j}')
        m=m@RY(h[3])@T(0,0,-.75*e);F[f'sh{j}']=m;add('shF',m,FRM,'frm');add('shS',m@T(1.4*e,0,0),SHL,'shl')
        an=m@T(0,0,-LS-.7*e);f1=an@RY(h[4]);f=f1@RX(h[5]);F[f'an{j}']=an;F[f'ft{j}']=f
        for t,z in((1,-1.02),(-1,-1.74)):       # hai dong co co chan nam tren bap chan, day hai thanh
            y=t*.20;c0=np.array([-.05,y,z]);act(m@T(*c0)@(AY if t>0 else RX(pi/2)),.33,.34,'rod');kq=np.array([-.62,t*.34,-.34,1.]);fb=(np.linalg.inv(m)@f@kq)[:3]
            L0=np.linalg.norm(np.array([-.62,t*.34,-LS-.34-.7*e])-np.array([-.41,t*.42,z]));d=np.array([fb[0]-c0[0],fb[2]-c0[2]]);dy=fb[1]-t*.42;D=np.hypot(*d);r1=.36;l2=math.sqrt(max(1e-6,L0*L0-dy*dy));w=max(-1,min(1,(r1*r1+D*D-l2*l2)/(2*r1*D)));an_=math.atan2(d[1],d[0])-math.acos(w);tip=np.array([c0[0]+r1*math.cos(an_),t*.42,c0[2]+r1*math.sin(an_)])
            add('crk',m@T(c0[0],t*.42,c0[2])@RY(-an_)@RX(pi/2),CAP,'rod');dd=fb-tip;L=np.linalg.norm(dd);add('urod',m@T(*tip)@tow(dd)@S(.055,.055,L),CAP,'rod')
            for z_ in(tip,fb):add('ball',m@T(*z_)@S(.095),FRM,'rod')
        add('cross',f1,ORN,'ap');add('crosx',f1,ORN,'ar');add('ftF',f@T(0,0,-.35*e),FRM,'frm' if not only else 'ft');add('ftB',f@T(0,0,-.35*e),BLK,'ft');add('ftS',f@T(.0,0,-.0*e),SHL,'shl')
    # tay
    for j,s in((0,1),(1,-1)):
        if side and side!=s:continue
        g=(q['arms'] or (Z6,Z6))[j];g=tuple(g)+(0.,)*(7-len(g));fl=S(1,s,1)
        act(To@T(0,s*(1.98+.35*e),SZ)@(AY if s>0 else RX(pi/2))@RZ(g[0]*s),.54,.62,'sp',f'sp{j}')
        m=To@T(0,s*(SY+.9*e),SZ)@RY(g[0]);F[f'S{j}']=m;add('shB',m@fl,FRM,'frm');act(m@AX@RZ(g[1]),.44,.80,'sr',f'sr{j}')
        m=m@RX(g[1]);add('uaB',m@T(0,0,-.2*e),FRM,'frm');act(m@T(0,0,-.82-.5*e)@RX(pi)@RZ(-g[2]),.40,.48,'sy',f'sy{j}')
        m=m@RZ(g[2])@T(0,0,-1.0*e);F[f'ua{j}']=m;add('uaF',m,FRM,'frm');add('uaS',m@T(1.1*e,0,0),SHL,'shl')
        m=m@T(0,0,-LU-.6*e);act(m@(AY if s>0 else RX(pi/2)),.44,.62,'el',f'el{j}')
        m=m@RY(g[3])@T(0,0,-.5*e);act(m@T(0,0,-.74)@RX(pi)@RZ(-g[4]),.36,.44,'wr',f'wr{j}')
        m=m@RZ(g[4])@T(0,0,-.55*e);F[f'fa{j}']=m;add('faF',m,FRM,'frm');add('faS',m@T(1.0*e,0,0),SHL,'shl')
        w=m@T(0,0,-LF-.45*e)
        if q['full']>.5 or q['wr7']>.5:
            act(w@AY,.24,.50,'wp',f'wp{j}');w=w@RY(g[5]);add('jR',w@AX@S(.24,.24,1.5),ORN,'wp');add('urod',w@T(-.32,0,0)@AX@S(.12,.12,.64),CAP,'wp');w=w@RX(g[6])
        else:add('cuf',m@T(0,0,-.3*e),FRM,'frm')
        w=w@T(0,0,-.25*e)@fl;F[f'hn{j}']=w;add('palm',w,DRK,'hd');fj='hd'
        a1,a2=q['fing'];L=q.get('flex');fo=CAP if q['full']>.5 else DRK;jt=q['full']>.5;th=q.get('th')
        def seg(n,m,ring=True):
            add(n,m,fo,fj)
            if jt and ring:add('fgJ',m,ORN,fj)
        for n,x in enumerate((-.21,.21)):
            u=a1+(.0 if L is None else L[n]);m2=w@T(x,.06,-.98)@RX(-u);seg('fg1',m2);seg('fg2',m2@T(0,0,-.46)@RX(-u*1.1))
        u=a2+(.0 if L is None else L[2]);b1,b2,b3=th or (-1.15+u*.9,.75+u*.6,0.);m2=w@T(0,-.24,-.48)@RY(b3)@RX(b1);seg('fg1',m2);seg('fg2',m2@T(0,0,-.46)@RX(b2))
        if jt:add('fgJ',w@T(0,-.24,-.40)@RY(pi/2)@S(1.1),ORN,fj)
    return F
# ---------- dang di: moi thu la ham cua quang duong X
ST_=3.2;SW=.40
def gait(X,hz=7.18,lift=.85,sway=.42,lock=False,stp=ST_):
    """tra ve (feet, p) voi X quang duong than; stp = chieu dai mot buoc"""
    u=X/(2*stp);feet=[];sm=lambda t:t*t*t*(10-15*t+6*t*t)
    if lock:         # khoa goi: hai chan thang, ban chan dang dua luon ngang tam ban chan tru
        i=math.floor(X/stp);f=X/stp-i;st=(.5-f)*stp;h=math.sqrt((LT+LS-.001)**2-st**2);o=[None,None];b=i%2;o[b]=(X+st,0.);o[1-b]=(X-st,0.);return [(np.eye(3),np.array([o[k][0],(1,-1)[k]*HY,AK])) for k in(0,1)],(X,0.,h+AK)
    for j,s in((0,1),(1,-1)):
        v=u-(0 if j==0 else .5);k=math.floor(v);f=v-k;base=lambda n:2*stp*(n+.70+(0 if j==0 else .5));z=0;pt=0
        if f<SW:t=f/SW;x=base(k-1)+(base(k)-base(k-1))*sm(t);z=lift*math.sin(pi*t)**1.5*(1.15-.3*t);pt=.30*math.sin(2*pi*t)*(1-t)*1.2-.16*math.sin(pi*t)*t
        else:x=base(k)
        feet.append((RY(pt)[:3,:3],np.array([x,s*(HY-.12),AK+z+abs(pt)*.45])))
    return feet,(X,-sway*math.cos(2*pi*(u-.2)),hz+.05*math.cos(4*pi*(u-.2)))
if __name__=='__main__':
    # kiem tra IK: dung goc tinh duoc phai dua ve dung vi tri
    rg=np.random.default_rng(1);w=0
    for _ in range(300):
        A=np.array([rg.uniform(-2,2.5),HY+rg.uniform(-.8,1.2),-rg.uniform(4.6,6.3)]);Rf=(RZ(rg.uniform(-.5,.5))@RY(rg.uniform(-.4,.4))@RX(rg.uniform(-.3,.3)))[:3,:3];H=np.array([0,HY,0.]);h=leg_ik(Rf,A,H)
        m=T(*H)@RY(h[0])@RX(h[1])@RZ(h[2])@T(0,0,-LT)@RY(h[3])@T(0,0,-LS)@RY(h[4])@RX(h[5]);w=max(w,abs(m[:3,3]-A).max(),abs(m[:3,:3]-Rf).max())
        Wr=np.array([rg.uniform(1,3),SY+rg.uniform(-1,1),SZ-rg.uniform(.5,3)]);Rh=Rf@RY(-1.2)[:3,:3];g,b=arm_ik(Wr,np.array([0,SY,SZ]),rg.uniform(-1,1),Rh);m=T(0,SY,SZ)@RY(g[0])@RX(g[1])@RZ(g[2])@T(0,0,-LU)@RY(g[3])@RZ(b[0])@T(0,0,-LF)@RY(b[1])@RX(b[2]);w=max(w,abs(m[:3,3]-Wr).max(),abs(m[:3,:3]-Rh).max())
    print('sai so IK lon nhat',w)
    lo=9
    for X in np.linspace(0,13,400):
        F,p=gait(X)
        for j,(R,A) in enumerate(F):
            C=np.linalg.norm(A-np.array([p[0],p[1]+(1,-1)[j]*HY,p[2]]));lo=min(lo,LT+LS-C)
            for q in((-.75,0),(1.3,0)):z=(R@np.array([q[0],0,-AK]))[2]+A[2];assert z>-.03,(X,z)
    print('du tru duoi chan nho nhat',lo)

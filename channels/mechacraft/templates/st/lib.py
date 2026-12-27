"""Khung dung chung cho series: loi doc -> moc thoi gian, cue, nhan, dung khung hinh."""
import sys,os,json,math,re,difflib,glob
EP=os.environ['EP'];sys.path.insert(0,'/tmp/st');sys.path.insert(0,EP)
import numpy as np
from g2 import *
from geo import lathe,extrude,tube,cyl,box,move,rot,rotz,cat,circ,ball
from lines import L
FPS=30;pi=math.pi;norm=lambda s:re.sub(r'\W','',s.lower());NUM=dict(zip('một hai ba bốn năm'.split(),'12345'))
def load(GAP,tail=3.4):
    global LN,ids,TOTAL,NF
    O={};t=1.0;prev=None
    for id,sp,sub in L:
        J=[(json.load(open(f)),f[:-5]+'.wav') for f in sorted(glob.glob(f'{EP}/take/{id}_*.json'))]
        if J:j,f=max(J,key=lambda x:round(x[0]['r'],3))
        else:
            import wave;f=f'{EP}/take/{id}_0.wav'
            if os.path.exists(f):w=wave.open(f);d=w.getnframes()/w.getframerate()
            else:d=len(sp.split())/4.05
            j=dict(r=0,ws=[],d=d)
        if prev:t+=GAP.get(id,1.05 if id[0]!=prev[0] else .45)
        O[id]=dict(id=id,sp=sp,sub=sub or sp,t=t,d=j['d'],ws=j['ws'],f=f,r=j['r']);t+=j['d'];prev=id
    LN=O;ids=list(O);e=O[ids[-1]];TOTAL=e['t']+e['d']+tail;NF=int(TOTAL*FPS);exec(open('/tmp/st/core.py').read(),globals());return O
S0=dict(az=.5,el=.05,ld=math.log(11),tx=0.,ty=0.,tz=0.,fov=30.,day=0.,spc=0.,flr=0.,fy=0.,pad=0.,roll=0.)
GR_=[];CUE=[];WH_=[];TK=[];CUTS=[];LAB=[];NOTE=[];BASE={}
def setup(groups,**kw):
    GR_[:]=groups;S0.update({k:float(v) for k,v in kw.items()})
    for g in GR_:S0.update({f'a.{g}':1.,f'h.{g}':0.,f'd.{g}':0.})
    BASE.update(S0)
def D(*a,**k):
    o={}
    for x in a:o.update(x)
    o.update(k);return o
def cue(id,ph=0,dt=0,*ks,snd=None,CC=False,**kw):
    T=at(id,ph,dt);v=D(*ks,**kw);b=[k for k in v if k not in S0]
    assert not b,(id,b)
    if CC:v=D(BASE,v);CUTS.append(T);WH_.append(T-.1)
    CUE.append((T,v,CC))
    if snd=='w':WH_.append(T)
def cam(az,el,di,x=0,y=0,z=0):return dict(az=az,el=el,ld=math.log(di),tx=x,ty=y,tz=z)
def foc(*hi,rest=.75,h=.0):return {**{f'h.{g}':(h if g in hi else 0.) for g in GR_},**{f'd.{g}':(0. if g in hi or not hi else rest) for g in GR_}}
def show(*on,a=0.):return {f'a.{g}':(1. if g in on else a) for g in GR_}
def hide(*o):return {f'a.{g}':0. for g in o}
def lab(id,ph,dt,end,txt,anc,off,col=WH,s=38):
    T=at(id,ph,dt);LAB.append((T,at(*end) if isinstance(end,tuple) else T+end,txt,anc,off,col,s));TK.append(T)
def note(id,ph,dt,end,txt,x=1430,y=900,s=56,col=YE):NOTE.append((at(id,ph,dt),at(*end) if isinstance(end,tuple) else at(id,ph,dt)+end,txt,x,y,s,col));TK.append(at(id,ph,dt))
OM={}   # tan so rieng cho tung bien trang thai
def finish(fast=(),slow=()):
    global LAB,NOTE,IX,ST_
    CUTS.sort()
    def clip(t0,t1):
        n=min([c for c in CUTS if c>t0+.1],default=1e9);return min(t1,n-.42)
    LAB=[(l[0],clip(l[0],l[1]))+l[2:] for l in LAB];NOTE=[(l[0],clip(l[0],l[1]))+l[2:] for l in NOTE];CUE.sort(key=lambda c:c[0]);LAB.sort(key=lambda c:c[0])
    KY=list(S0);ix={k:i for i,k in enumerate(KY)};x=np.array([BASE[k] for k in KY]);tg=x.copy();v=np.zeros_like(x);om=np.full(len(KY),3.4)
    for k in KY:
        if k in('az','el','ld','tx','ty','tz','fov','roll'):om[ix[k]]=2.5
        if k in slow:om[ix[k]]=1.6
        if k[:2] in('a.','h.','d.') or k in fast:om[ix[k]]=6.
        if k in OM:om[ix[k]]=OM[k]
    X=np.zeros((NF,len(KY)));ci=0;dt=1/FPS/4
    for f in range(NF):
        T=f/FPS
        while ci<len(CUE) and CUE[ci][0]<=T:
            _,c,cut=CUE[ci];ci+=1
            for k,q in c.items():tg[ix[k]]=q
            if cut:x[:]=tg;v[:]=0
        for _ in range(4):acc=om*om*(tg-x)-2*om*v;v+=acc*dt;x+=v*dt
        X[f]=x
    IX,ST_=ix,X
# ---------------- vat the va phep dat
B=np.array([[1,0,0,0],[0,0,1,0],[0,-1,0,0],[0,0,0,1]],'f8')   # truc may z -> truc y cua man hinh
def TM(x=0,y=0,z=0,a=0):
    m=np.eye(4);c,q=math.cos(a),math.sin(a);m[:2,:2]=[[c,-q],[q,c]];m[:3,3]=(x,y,z);return m
def RXm(a):
    m=np.eye(4);c,q=math.cos(a),math.sin(a);m[1:3,1:3]=[[c,-q],[q,c]];return m
def RYm(a):
    m=np.eye(4);c,q=math.cos(a),math.sin(a);m[0,0]=c;m[0,2]=q;m[2,0]=-q;m[2,2]=c;return m
def SC(x,y=None,z=None):return np.diag([x,x if y is None else y,x if z is None else z,1.])
def tow(d):
    d=np.asarray(d,'f8');d=d/np.linalg.norm(d);u=np.cross([0,0,1.] if abs(d[2])<.9 else [1.,0,0],d);u/=np.linalg.norm(u);m=np.eye(4);m[:3,0]=u;m[:3,1]=np.cross(d,u);m[:3,2]=d;return m
def TW(p):m=np.eye(4);m[:3,3]=p;return m
w3=lambda p:(p[0],p[2],-p[1])
STL=dict(col=(.68,.69,.72),rough=.28);DK=dict(col=(.30,.32,.36),rough=.38);CU=dict(col=(.95,.47,.25),rough=.26,hic=(1,.6,.25));NI=dict(col=(.74,.71,.63),rough=.25);IN=dict(col=(.42,.44,.49),rough=.35);GD=dict(col=(.72,.56,.38),rough=.30);TI=dict(col=(.62,.64,.70),rough=.24);WT=dict(col=(.86,.87,.90),metal=.05,rough=.45)
HC=(.10,.72,1.);OC=(.45,.62,1.);GC=(1.,.62,.18);YL=(1.,.80,.25);MC=(.95,.35,.75)
cl=lambda v:min(1.,max(0.,v))
class Ctx:
    def __init__(c,f):c.f=f;c.T=f/FPS;c.x=ST_[f];c.I=[];c.anc={'w':np.eye(4),'m':B};c.o={}
    def g(c,k):return c.x[IX[k]]
    def add(c,n,m,o,gp=None,a=1.):
        g=c.g
        if gp and 'a.'+gp in IX:a*=cl(g('a.'+gp));o=dict(o,hi=o.get('hi',0)+(.42+.16*math.sin(c.T*4.5))*max(0,g('h.'+gp)),dim=cl(g('d.'+gp)))
        al=a*o.get('alpha',1.);al=1. if al>.985 else al
        if al>.012:c.I.append((n,m,dict(o,alpha=al)))
    def dot(c,p,r,col,hi=.35,al=1.):
        if al>.05:c.I.append(('ball',TW(p)@SC(r*al),dict(col=col,metal=0.,rough=.4,hi=hi,hic=col,nosh=1)))
    def arw(c,p,d,ln,col,al=1.,gl=.5,w=1.):
        if al>.03:c.I.append(('arrow',TW(p)@tow(d)@SC(ln*al*w,ln*al*w,ln*al),dict(col=col,metal=0.,rough=.5,hi=gl,hic=col,nosh=1)))
    def flow(c,P,q,sp,ds,r,c0,c1=None,M=None,tail=.06):
        """hat chay doc duong P=(diem, chieu dai cong don)"""
        q=cl(q)
        if q<.04:return
        p,d=P;Lg=d[-1]
        for i in range(int(Lg/ds)+1):
            s=(i*ds+c.T*sp)%Lg;e=min(1.,s/tail,(Lg-s)/tail);z=np.array([np.interp(s,d,p[:,k]) for k in range(3)])
            if M is not None:z=(M@np.append(z,1.))[:3]
            c.dot(w3(z),r,mix(c0,c1,s/Lg) if c1 else c0,.4,q*max(0.,e))
def arclen(p):p=np.asarray(p,'f8');return p,np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
EXTRA=dict(end='',lib=None)
def scene(f):
    c=Ctx(f);T=c.T;g=c.g;EXTRA['build'](c)
    az=g('az')+.05*math.sin(T*.29)+.015*math.sin(T*.71+1);el=g('el')+.012*math.sin(T*.41+2);d=math.exp(g('ld'))*(1+.01*math.sin(T*.37));tgt=np.array([g('tx'),g('ty'),g('tz')])
    if c.o.get('off') is not None:tgt=tgt+np.asarray(c.o['off'])
    if c.o.get('shake'):tgt=tgt+d*.0014*c.o['shake']*np.array([math.sin(T*31),math.sin(T*27+1),0])
    e=np.array([math.sin(az)*math.cos(el),math.sin(el),math.cos(az)*math.cos(el)]);eye=tgt+d*e;fy=g('fy') if g('flr')>.5 else None
    if fy is not None:eye[1]=max(eye[1],fy+d*.02)
    r=g('roll');u=np.array([0,1.,0]);w=np.cross(-e,u);up=u*math.cos(r)+w*math.sin(r)
    def anchor(a):n,p=a;return (c.anc[n]@np.append(np.array(p,'f8'),1.))[:3]
    fd=1.
    for t in CUTS[1:]:fd=min(fd,abs(T-t)/.22)
    fd=min(fd,(T+.05)/.5 if W>H else 1.,max(0,TOTAL-T)/(.9 if W>H else .3));fd=max(0,min(1,fd));fd=fd*fd*(3-2*fd)
    return dict(I=c.I,eye=eye,tgt=tgt,up=up,fov=g('fov'),fy=fy,day=cl(g('day')),spc=cl(g('spc')),pad=max(0,g('pad'))*(1+.08*math.sin(T*33)),fade=.06+.94*fd if (1 if W>H else 0)<=T<TOTAL-1.2 else fd,anchor=anchor,T=T,ov=c.o.get('ov'))
REN=None
def ren():
    global REN
    if REN is None:
        from gl5 import R
        REN=R(W,H)
        for k,v in EXTRA['parts']().items():REN.add(k,v)
    return REN
def frame(f):
    r=ren();s=scene(f);T=s['T'];b=r.draw(s['I'],s['eye'],s['tgt'],s['fov'],up=s['up'],floor=s['fy'],day=s['day'],spc=s['spc'],tm=T,fade=1. if s['ov'] else s['fade'],pad=s['pad'])
    b=np.ascontiguousarray(b);b[...,3]=255;sf=cairo.ImageSurface.create_for_data(b,cairo.FORMAT_RGB24,W,H);c=cairo.Context(sf)
    if s['ov']:
        for q in s['ov']:q(c,r)
        if s['fade']<.999:sf.flush();b[...,:3]=(b[...,:3]*(s['fade']*256)).astype(np.uint16)>>8 if 0 else np.clip(b[...,:3]*float(s['fade']),0,255).astype(np.uint8);sf.mark_dirty()
    for t0,t1,txt,anc,(dx,dy),col,sz in LAB:
        if t0-.05<=T<=t1+.3:
            a=ease((T-t0)/.35)*(1-ease((T-t1)/.3))
            if a<=0:continue
            px,py,_=r.proj(s['anchor'](anc));px=max(40,min(W-40,px));py=max(40,min(H-60,py));w=tw(c,txt,sz,True)+44;h=sz*1.75
            tx,ty=px+dx,py+dy;tx=max(50,min((W-50 if W>H else W-90)-w,tx));ty=max(60 if W>H else 190,min(H-80 if W>H else 1430,ty));e=ease((T-t0)/.4)
            ax=min(max(px,tx+14),tx+w-14);ay=ty+h/2 if ty<py else ty-h/2
            if abs(ty-py)<h*.8:ax=tx if tx>px else tx+w;ay=ty
            X1,Y1=px+(ax-px)*e,py+(ay-py)*e
            c.set_source_rgba(0,0,0,.45*a);c.set_line_width(8);c.move_to(px,py);c.line_to(X1,Y1);c.stroke()
            line(c,[(px,py),(X1,Y1)],col,3.5,a);k=(T-t0)%1.6/1.6;circle(c,px,py,10+26*k,col,3,a*(1-k));disc(c,px,py,8,col,a)
            rrect(c,tx,ty-h/2,w,h,h/2);c.set_source_rgba(.012,.035,.075,.88*a);c.fill_preserve();c.set_source_rgba(*col,a);c.set_line_width(2.5);c.stroke();text(c,tx+22,ty+sz*.36,txt,sz,WH,True,a)
    for t0,t1,txt,x0,y0,sz,col in NOTE:
        a=ease((T-t0)/.35)*(1-ease((T-t1+.25)/.25))
        if a>0:
            w=tw(c,txt,sz,True)+80;h=sz*1.7;x1=max(60,min(x0-w/2,W-60-w));rrect(c,x1,y0-h/2,w,h,24);c.set_source_rgba(.012,.035,.075,.86*a);c.fill();text(c,x1+w/2,y0+sz*.36,txt,sz,col,True,a,'c')
    a=ease((T-(at(ids[-1],0,.5) if W>H else at(ids[-1],'Mời bạn',0)))/.6)
    if a>0 and W<H:
        rrect(c,90,330,W-180,250,36);c.set_source_rgba(.012,.035,.075,.88*a);c.fill();text(c,W/2,435,'MECHACRAFT',92,WH,True,a,'c');text(c,W/2,525,EXTRA['end'],50,OR,True,a,'c')
    elif a>0:
        g_=cairo.LinearGradient(620,0,1250,0);g_.add_color_stop_rgba(0,.01,.04,.09,0);g_.add_color_stop_rgba(1,.01,.04,.09,.72*a);c.set_source(g_);c.rectangle(620,0,W-620,H);c.fill()
        text(c,1110,470,'MECHACRAFT',96,WH,True,a);text(c,1114,532,'Mechanical Engineering & Mechatronics',36,CY,False,a);text(c,1114,640,EXTRA['end'],36,OR,True,a)
    sf.flush();return b
def main():
    from PIL import Image
    m=sys.argv[1]
    if m=='info':
        print('TOTAL',TOTAL,NF)
        for l in LN.values():print(l['id'],round(l['t'],1),round(l['r'],2),end=' | ')
    elif m=='seg':
        import subprocess
        a,b,o=int(sys.argv[2]),min(NF,int(sys.argv[3])),sys.argv[4]
        if a>=b:sys.exit(0)
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','fast','-crf','18','-bf','2','-pix_fmt','yuv420p','-threads','1',o],stdin=subprocess.PIPE)
        for f in range(a,b):p.stdin.write(frame(f).tobytes())
        p.stdin.close();sys.exit(p.wait())
    elif m in('strip','chk'):
        from PIL import ImageDraw
        if m=='strip':
            o,q_=sys.argv[2],sys.argv[3:];ts=[]
            for q in q_:
                if ':' in q:
                    i,fr=q.split(':')
                    for z in fr.split(','):ts.append((f'{i} {z}',LN[i]['t']+float(z)*LN[i]['d']))
                elif q in LN:ts.append((q,LN[q]['t']+.6*LN[q]['d']))
                else:ts.append((q,float(q)))
        else:   # chk k n out : tat ca nhan va khoang giua cac cue
            k,n,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
            TT=sorted({round(min(l[0]+.8,l[1]-.1),2) for l in LAB+NOTE}|{round((a+b)/2,2) for a,b in zip([c[0] for c in CUE],[c[0] for c in CUE][1:]) if b-a>3.5});sz=-(-len(TT)//n)
            nm=lambda t:[i for i in ids if LN[i]['t']<=max(t+.5,1.01)][-1];ts=[(f'{nm(t)} {t}',t) for t in TT[k*sz:(k+1)*sz]]
        TW_,TH_=(480,270) if W>H else (270,480);NC=5 if W>H else 8;S=Image.new('RGB',(NC*TW_,-(-len(ts)//NC)*TH_))
        for i,(n_,t) in enumerate(ts):
            q=Image.fromarray(frame(min(NF-1,int(t*FPS)))[...,[2,1,0]]).resize((TW_,TH_));ImageDraw.Draw(q).text((6,4),n_,fill=(255,255,0));S.paste(q,((i%NC)*TW_,i//NC*TH_))
        S.save(o,quality=88)

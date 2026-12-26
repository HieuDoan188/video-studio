# nhạc nền bản 5: tranh + sáo + bầu + nền hòa âm, bass nhẹ, nhiều giai điệu, stereo
import re,numpy as np,subprocess,film as F
from scipy.signal import lfilter,butter,fftconvolve,sosfilt
SR=48000;D=F.DUR;n=int(D*SR);S,E,W=F.S,F.E_,F.Wd;rg=np.random.default_rng(8)
r=rg
mf=lambda m:440*2**((m-69)/12)
def pluck(m,d=1.0,a=1):
    p=int(SR/mf(m));N=int(SR*d);x=np.zeros(N);x[:p]=np.convolve(r.random(p)*2-1,np.ones(5)/5,'same');y=lfilter([1],np.r_[1,np.zeros(p-1),-.498,-.498],x);t=np.arange(N)/SR;return y*np.exp(-t*2.8)*a*np.minimum(1,(d-t)/.05)
def ken(m,d,a=1):
    t=np.arange(int(SR*d))/SR;ph=2*np.pi*np.cumsum(mf(m)*(1+.012*np.sin(2*np.pi*6*t)-.05*np.exp(-t*30)))/SR;y=sum(np.sin(k*ph)/k**.7 for k in(1,2,3,4,5,6));return y*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.05)*a*.4
def drum(f=95,d=.6,a=1,s=.25):
    t=np.arange(int(SR*d))/SR;return a*(np.sin(2*np.pi*(f*t+f*.35*(1-np.exp(-t*30))/30))*np.exp(-t*8)+s*lfilter(*butter(2,1800/24000),r.standard_normal(t.size))*np.exp(-t*45))
def cac(a=1,f=1150):
    t=np.arange(int(SR*.12))/SR;return a*(np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.51*t))*np.exp(-t*60)
def slide(f0,f1,d,a=1,sq=0):
    t=np.arange(int(SR*d))/SR;f=f0*(f1/f0)**(t/d);y=np.sin(2*np.pi*np.cumsum(f)/SR);y=np.sign(y)*.4+y*.6 if sq else y;return a*y*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.04)
def wh(d=.3,a=1,lo=300,hi=2600):
    x=np.arange(int(SR*d))/SR;return a*lfilter(*butter(2,[lo/24000,hi/24000],'band'),r.standard_normal(x.size))*np.sin(np.pi*x/d)**2
def add(b,y,t):
    i=int(t*SR)
    if 0<=i<len(b): j=min(len(b),i+len(y));b[i:j]+=y[:j-i]
mus=np.zeros((n,2));dry=np.zeros((n,2));fx=np.zeros(n)
def put(y,t,pan=0,b=None):
    b=mus if b is None else b;i=int(t*SR)
    if 0<=i<n:
        j=min(n,i+len(y));q=(pan+1)*np.pi/4;b[i:j,0]+=y[:j-i]*np.cos(q)*1.41;b[i:j,1]+=y[:j-i]*np.sin(q)*1.41
_c={}
def tranh(m,d=1.6,a=1):
    k=(m,d)
    if k not in _c:
        f=mf(m);per=SR/f-1;p=int(per);fr=per-p;N=int(SR*d);x=np.zeros(N);x[:p]=np.convolve(rg.random(p)*2-1,np.ones(4)/4,'same');h=np.convolve([.22,.56,.22],[1-fr,fr])*(.9985 if m>70 else .997)
        y=lfilter([1],np.r_[1,np.zeros(p-1),-h],x);t=np.arange(N)/SR;y*=np.exp(-t*1.7)*np.minimum(1,(d-t)/.08);_c[k]=y/abs(y).max()
    return _c[k]*a
def sao(m,d,a=1,pre=None):
    t=np.arange(int(SR*d))/SR;f=mf(m)*np.ones(t.size)
    if pre:f*=(mf(pre)/mf(m))**np.exp(-t*38)
    f*=1+.006*np.sin(2*np.pi*5.2*t)*np.clip((t-.18)/.25,0,1);ph=2*np.pi*np.cumsum(f)/SR
    y=np.sin(ph)+.28*np.sin(2*ph)+.10*np.sin(3*ph);br=lfilter(*butter(2,[mf(m)*.9/24000,min(.95,mf(m)*2.6/24000)],'band'),rg.standard_normal(t.size))*.10
    return (y+br)*np.minimum(1,t/.045)*np.minimum(1,(d-t)/.09)*a*.5
def bau(m,d,a=1,pre=0):
    t=np.arange(int(SR*d))/SR;f=mf(m)*2**(pre*np.exp(-t*12)/12)*(1+.008*np.sin(2*np.pi*5*t)*np.clip(t/.4,0,1));ph=2*np.pi*np.cumsum(f)/SR
    return (np.sin(ph)+.35*np.sin(2*ph)*np.exp(-t*3)+.12*np.sin(3*ph)*np.exp(-t*5))*np.exp(-t*1.3)*np.minimum(1,t/.008)*np.minimum(1,(d-t)/.1)*a*.6
def nen(ms,d,a=1):
    t=np.arange(int(SR*d))/SR;y=0
    for m in ms:
        for dt in(-.05,.05): ph=2*np.pi*mf(m+dt)*t+rg.random()*6;y=y+np.sin(ph)+.30*np.sin(2*ph)+.12*np.sin(3*ph)
    return y*np.minimum(1,t/.5)*np.minimum(1,(d-t)/.6)*a/(2*len(ms))
def phach(a=1,f=1500): return cac(a,f)
def lac(a=1): t=np.arange(int(SR*.07))/SR;return a*lfilter(*butter(2,[5000/24000,11000/24000],'band'),rg.standard_normal(t.size))*np.exp(-t*60)
def trong(a=1,f=175): return drum(f,.35,a,.35)
# giai điệu: (nốt, độ dài theo móc đơn); 8 móc một nhịp, ngũ cung Sol
RUOC=['74.2 76.1 79.1 81.2 79.2','83.2 81.1 79.1 76.2 0.2','79.1 81.1 83.2 86.2 83.2','81.3 79.1 81.2 0.2','83.2 86.1 83.1 81.2 79.2','76.1 79.1 81.2 79.2 76.2','74.2 76.1 79.1 76.2 74.2','79.4 0.4']
NHE=['79.3 81.1 76.4','74.2 76.2 79.4','81.3 83.1 81.2 79.2','76.6 0.2','74.3 76.1 79.2 81.2','83.4 81.2 79.2','76.2 79.2 74.2 76.2','79.6 0.2']
TOMO=['0.2 79.1 76.1 0.2 74.2','0.2 76.1 79.1 81.2 0.2','83.1 0.1 81.1 0.1 79.2 0.2','76.1 74.1 76.1 79.1 0.4','0.2 81.1 83.1 86.2 0.2','83.1 81.1 79.1 81.1 0.4','79.1 0.1 76.1 0.1 74.1 0.1 71.2','74.3 0.5']
LO=['76.6 0.2','74.4 71.4','69.6 0.2','71.4 74.4','76.4 79.4','81.4 79.4','76.4 74.4','71.6 0.2']
HA={'G':(55,[62,67,71]),'Em':(52,[59,64,67,71]),'D':(50,[57,62,69]),'Am':(57,[60,64,67]),'C':(48,[60,64,67,74])}
HD={'R':'G Em C D G C Em G','N':'G Em C G Em C D G','T':'G G Em D C Em D G','L':'Em Em Am G C D Am Em'}
TUNE={'R':RUOC,'N':NHE,'T':TOMO,'L':LO};ptr={k:0 for k in TUNE}
def doan(t0,t1,bpm,tune='N',lead='sao',arp='roll',perc=0,a=1,pad=1,cont=1,oct=0):
    """một đoạn nhạc: giai điệu, hòa âm rải, nền, bass thưa"""
    h=30/bpm;bar=ptr[tune] if cont else 0;t=t0;rl=[0,2,1,3,2,1,3,2]
    while t<t1-.3:
        ch=HD[tune].split()[bar%8];rt,ns=HA[ch];ns=ns+[ns[0]+12,ns[1]+12];rest=lambda q:q<t1-.05
        if pad:
            d=min(8*h+.5,t1-t+.5);put(nen(ns[:3],d,.17*a*pad),t,-.25);put(nen([x+12 for x in ns[:2]],d,.06*a*pad),t,.3)
        put(tranh(rt if rt>=50 else rt+12,1.5,.17*a),t,0)
        for i in range(8):
            q=t+i*h
            if not rest(q):break
            if arp=='roll' and(i%2==0 or(bar%2 and i in(3,7))): put(tranh(ns[rl[i]%len(ns)]+(12 if i in(4,) else 0),1.5,(.24 if i%4 else .30)*a),q+rg.uniform(0,.012),-.45)
            if arp=='nay' and i%2==1: [put(tranh(x,.35,.17*a),q+k*.012,-.4) for k,x in enumerate(ns[:2])]
            if perc:
                if i%2==1:put(lac(.05*perc),q,.5)
                if i in(2,6) and bar%2:put(phach(.055*perc),q,.35)
                if i in(0,5) or(bar%4==3 and i in(6,7)):put(trong((.20 if i==0 else .12)*perc,175 if i==0 else 215),q,.1)
        q=t;pre=None
        for w in TUNE[tune][bar%8].split():
            m,l=w.split('.');m,l=int(m),int(l)
            if m and rest(q):
                m+=oct;d=min(l*h*.97,t1-q)
                if d>.09:
                    if lead in('sao','ca'):put(sao(m,d,.34*a,pre if pre and abs(pre-m)<5 and l>1 else None),q,.28)
                    if lead=='bau':put(bau(m-12,max(.6,d*1.3),.55*a,-2 if l>2 else 0),q,.2)
                    if lead in('tranh','ca'):
                        put(tranh(m,1.6,(.50 if lead=='tranh' else .28)*a),q,.05)
                        if l>=3: [put(tranh(m,.5,.18*a*(1-k*.2)),q+h*(1.5+k*.5),.05) for k in range(3)]
                pre=m
            q+=l*h
        bar+=1;t+=8*h
    ptr[tune]=bar
def vuot(t,up=1,a=.22): 
    N=[67,69,71,74,76,79,81,83,86,88];N=N if up else N[::-1];[put(tranh(x,1.4,a*(.6+.04*i)),t+i*.045,-.5+i*.1) for i,x in enumerate(N)]
def kr(t0,ns,d,a): [put(ken(x,d*1.05,a),t0+i*d,.3) for i,x in enumerate(ns) if x]
X=lambda k:S(k)-.3
for i in range(3):add(fx,drum(135,.6,.30),.12+i*.24)
vuot(.75);doan(.95,X('ruoc'),84,'N','sao',perc=0)
doan(X('ruoc')+.1,X('de1'),92,'R','ca',perc=1);kr(E('ruoc')-.1,[74,76,79,81,79,76],.2,.13)
doan(X('de1')+.1,X('khe'),88,'T','tranh','nay',a=.8,pad=.5);doan(X('khe')+.1,S('ai')-1.85,76,'T','tranh','nay',a=.9,pad=.35,cont=0)
tt=S('ai')-1.75;add(fx,ken(67,.55,.8),tt);add(fx,slide(420,300,.5,.28,1),tt+.05)
doan(X('ai')+.2,X('moi'),84,'T','tranh','nay',a=.7,pad=.3)
doan(X('moi')+.1,X('da'),63,'L','bau','roll',a=.9);doan(X('da')+.1,X('chim'),80,'T','tranh','nay',a=.75,pad=.5)
sn=E('chim')+.55;th=E('ca')+.45;ea=th+.6;bp=ea+1.35
doan(X('chim')+.1,sn-.15,80,'N','sao',a=.85);doan(sn+.9,X('de2'),72,'L','bau','nay',a=.8)
doan(X('de2')+.1,X('ca'),88,'T','tranh','nay',a=.75,pad=.4);doan(X('ca')+.1,th-.1,84,'R','sao',a=.8)
doan(X('thom')+.1,X('tam'),66,'L','bau',a=.9);doan(X('tam')+.1,E('tam')+.1,80,'T','tranh','nay',a=.75,pad=.4)
doan(X('hoi')+.2,X('suyt'),100,'T','tranh','nay',perc=.6,a=.8,pad=.4);doan(X('suyt')+.4,S('eo')-.75,72,'N','sao',a=.9)
doan(S('eo')+.2,X('ve'),84,'T','bau','nay',a=.75,pad=.4)
vuot(X('ve')-.1);doan(X('ve')+.1,X('nay'),96,'R','ca',perc=1,cont=0,a=1.05);kr(E('ve')-.1,[74,76,79,81,83,81,79,76,79],.24,.13)
doan(X('nay')+.1,X('nghia'),80,'N','tranh',a=.8)
doan(X('nghia')+.1,X('meo'),72,'N','sao',a=.85,cont=0);doan(X('meo')+.1,X('thuong'),66,'L','bau',a=.8);doan(X('thuong')+.1,X('giay'),72,'N','sao',a=.85)
doan(X('giay')+.1,X('be1'),80,'R','tranh',a=.8);doan(X('be1')+.1,X('mau'),84,'T','sao','nay',a=.75,pad=.6)
doan(X('mau')+.1,X('be2'),80,'N','tranh',a=.8);doan(X('be2')+.1,X('ket'),88,'T','sao','nay',a=.8,pad=.6)
vuot(X('ket'));doan(X('ket')+.1,D-1.3,90,'R','ca',perc=.8,cont=0);vuot(D-1.5,1,.2);put(nen([55,62,67,71],1.4,.2),D-1.4)
for i_,w_ in enumerate(('Đỏ','Vàng','Xanh','Đen')):add(fx,tranh((86,88,91,93)[i_],1.2,.28),W('mau',w_)-.05)
for i_ in range(6):add(fx,tranh((86,88,91,93,95,98)[i_],.8,.16),W('giay','lấp')+i_*.13)
for l in F.L:
    if l['who'] in 'DE':add(fx,cac(.18),l['start']-.24);add(fx,cac(.13,900),l['start']-.13)
add(fx,wh(.25,.6,900,5000),sn-.1)
for i in range(5):add(fx,cac(.12,300+30*(i%2)),sn+.6+i*.24)
add(fx,slide(380,820,.5,.18),th);add(fx,slide(600,180,.16,.40),ea-.03)
for i in range(4):add(fx,cac(.12,300+30*(i%2)),ea+.2+i*.25)
t_=np.arange(int(SR*.6))/SR;burp=np.sign(np.sin(2*np.pi*np.cumsum(84+22*np.sin(2*np.pi*11*t_)-34*t_)/SR));burp=lfilter(*butter(2,[90/24000,800/24000],'band'),burp)*np.sin(np.pi*np.minimum(1,t_/.6))**.5;add(fx,burp*.60,bp);add(fx,slide(480,170,.7,.16),S('eo')-.45)
# vang nhẹ, cắt trầm
N=int(1.3*SR);t=np.arange(N)/SR;wet=np.zeros_like(mus);hp=butter(2,250,'high',fs=SR,output='sos')
for c in(0,1): ir=rg.standard_normal(N)*np.exp(-t*5.2);ir=lfilter(*butter(1,5200/24000),ir);ir/=np.sqrt((ir**2).sum());wet[:,c]=fftconvolve(sosfilt(hp,mus[:,c]),ir)[:n]
mus=sosfilt(butter(2,95,'high',fs=SR,output='sos'),mus+.22*wet,axis=0);low=sosfilt(butter(2,210,'low',fs=SR,output='sos'),mus,axis=0);mus-=.35*low
v=np.zeros(n);nar=np.fromfile('nar.raw',np.int16)/32768;m=min(n,len(nar));v[:m]=nar[:m];v/=abs(v).max()
act=abs(v)>.02;rms=lambda x:np.sqrt(np.mean(x**2)+1e-12);dB=lambda x:20*np.log10(rms(x))
env=np.convolve(act.astype(float),np.ones(14400)/14400,'same');du=10**(-(5*np.clip(env*2,0,1))/20);du=np.convolve(du,np.ones(9600)/9600,'same')
g=10**(-15/20)*rms(v[act]*.8)/rms(mus);mus=mus*g*1.0;mus=np.tanh(mus*2.2)/2.2;mus*=du[:,None]
mix=v[:,None]*.80+mus+fx[:,None]*.42;pk=abs(mix).max();mix=np.tanh(mix*1.1)*.86;(mix*32767).astype(np.int16).tofile('mix.raw');(np.clip(mus*3,-1,1)*32767).astype(np.int16).tofile('mus.raw')
o=subprocess.run('ffmpeg -hide_banner -f s16le -ar 48000 -ac 2 -i mix.raw -af loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json -f null -',shell=True,capture_output=True,text=True).stderr
I=float(re.search(r'"input_i" : "([-\d.]+)',o)[1]);gain=-15-I
subprocess.run(f'ffmpeg -y -v error -f s16le -ar 48000 -ac 2 -i mix.raw -af volume={gain}dB,alimiter=limit=0.84:level=0 -ar 48000 mix.wav',shell=True,check=True)
print('gain',round(gain,1),'loi-nhac dB',round(dB(v[act]*.8)-dB(mus[act].mean(1)),1),'nghi: nhac so voi loi',round(dB(mus[~act].mean(1))-dB(v[act]*.8),1),'dinh',round(pk,2))

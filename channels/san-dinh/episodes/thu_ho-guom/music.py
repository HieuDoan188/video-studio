# nhạc nền ngũ cung: sáo + đàn tranh + đàn bầu + mõ; không trầm, tự hạ khi có lời → mix.wav
import json,numpy as np,subprocess,yaml,soundfile as sf
SR=48000;rng=np.random.default_rng(2)
T=json.load(open('timing.json'));L=T['lines'];DUR=T['duration']+1.5;N=int(DUR*SR)
KB=yaml.safe_load(open('kich-ban.yaml'));st={l['k']:l['start'] for l in L};en={l['k']:l['end'] for l in L}
SC=[0,2,5,7,9]  # ngũ cung Bắc
def hz(deg,base=62):
    o,d=divmod(deg,5);return 440*2**((base+SC[d]+12*o-69)/12)
def env(n,a,r):
    e=np.ones(n);a=min(a,n//2);r=min(r,n-a);e[:a]=np.linspace(0,1,a);e[n-r:]=np.linspace(1,0,r);return e
def sao(f,d,vib=1):
    n=int(d*SR);t=np.arange(n)/SR;v=1+.006*np.sin(2*np.pi*5.2*t)*np.clip(t/.25,0,1)*vib;ph=2*np.pi*np.cumsum(f*v)/SR
    x=np.sin(ph)+.18*np.sin(2*ph)+.06*np.sin(3*ph);x+=.05*rng.standard_normal(n)*np.exp(-t*6);return x*env(n,int(.06*SR),int(.12*SR))*.5
def tranh(f,d):
    n=int(d*SR);p=max(2,int(SR/f));buf=rng.uniform(-1,1,p);out=np.zeros(n)
    for i in range(n): out[i]=buf[i%p];buf[i%p]=.5*(buf[i%p]+buf[(i+1)%p])*.996
    return out*env(n,40,int(.05*SR))*.45
def bau(f,d):
    n=int(d*SR);t=np.arange(n)/SR;bend=1+.03*np.sin(np.pi*np.clip(t/d,0,1))*(t>d*.4);ph=2*np.pi*np.cumsum(f*bend)/SR
    return (np.sin(ph)+.1*np.sin(2*ph))*np.exp(-t*1.2)*env(n,int(.02*SR),int(.1*SR))*.45
def mo(d=.08):
    n=int(d*SR);t=np.arange(n)/SR;return (np.sin(2*np.pi*900*t)+.5*np.sin(2*np.pi*1450*t))*np.exp(-t*60)*.35
_tc={}
def tr_(f,d):
    k=(round(f,1),round(d,2))
    if k not in _tc:_tc[k]=tranh(f,d)
    return _tc[k]
# giai điệu: mỗi giai có 2 câu nhạc, đổi luân phiên
MEL={'R':[[4,5,7,5,4,2,4,5, 7,9,7,5,4,5,4,2],[2,4,5,4,2,0,2,4, 5,7,5,4,2,4,2,0]],
     'N':[[4,2,4,5,4,2,0,2, 4,5,4,2,0,2,0,-1],[0,2,4,2,0,-1,0,2, 4,2,4,5,4,2,0,0]],
     'T':[[2,4,2,5,4,2,4,7, 5,4,2,4,5,4,2,4],[5,4,5,7,5,4,2,4, 2,0,2,4,2,4,5,4]],
     'L':[[2,1,2,0,2,1,0,-1, 0,2,1,0,-1,0,-1,-2],[0,-1,0,1,0,-1,-2,-1, 0,1,2,1,0,-1,0,0]]}
def doan(t0,t1,nhip,giai,nc,out_l,out_r,k=0):
    b=60/nhip;mel=MEL[giai];t=t0;i=0;ph=k
    while t<t1-.05:
        m=mel[(ph+i//16)%2];deg=m[i%16];d=b*(1.5 if i%4==3 else 1)*(1 if giai!='N' else 1.2);d=min(d,t1-t)
        a=int(t*SR)
        if 'sao' in nc or nc=='ca':
            x=sao(hz(deg+5,62),d*.95);x=x[:N-a];out_l[a:a+len(x)]+=x*.55;out_r[a:a+len(x)]+=x*.45
        if 'tranh' in nc or nc=='ca' or i%2==0:
            if i%2==0:
                for j,dd in enumerate((0,2,4)):
                    q=int((t+j*b/3)*SR);x=tr_(hz(deg+dd-5+5,62),min(1.2,t1-t))*(.8 if j else 1);x=x[:max(0,N-q)];out_l[q:q+len(x)]+=x*.35;out_r[q:q+len(x)]+=x*.5
        if 'bau' in nc and i%4==0:
            x=bau(hz(deg,62),min(b*3,t1-t));x=x[:N-a];out_l[a:a+len(x)]+=x*.4;out_r[a:a+len(x)]+=x*.4
        if i%2==1 and giai in 'RT':
            x=mo();out_l[a:a+len(x)]+=x*.5;out_r[a:a+len(x)]+=x*.3
        t+=d;i+=1
l_=np.zeros(N);r_=np.zeros(N)
for j,h in enumerate(KB['hoi']):
    ks=[n['k'] for n in h['nhip_dung'] if 'k' in n and n['k'] in st]
    t0=st[ks[0]]-.6 if j else 0;nxt=KB['hoi'][j+1] if j+1<len(KB['hoi']) else None
    t1=(st[[n['k'] for n in nxt['nhip_dung'] if n['k'] in st][0]]-.6) if nxt else DUR
    m=h['nhac'];doan(max(0,t0),t1,m['nhip'],m['giai'],m['nhac_cu'],l_,r_,k=j)
# tiếng động
def add(t,x,g=1):
    a=int(t*SR);x=x[:N-a];l_[a:a+len(x)]+=x*g;r_[a:a+len(x)]+=x*g
def nz(d,lo,hi):
    n=int(d*SR);x=rng.standard_normal(n);X=np.fft.rfft(x);f=np.fft.rfftfreq(n,1/SR);X[(f<lo)|(f>hi)]=0;return np.fft.irfft(X,n)
def trong(d=.25,f=230):
    n=int(d*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*f*t*(1-.2*t))*np.exp(-t*14)*.8
xoa=nz(1.1,1500,6000)*env(int(1.1*SR),2000,20000)*.10
for h in KB['hoi'][1:5]:
    k=[n['k'] for n in h['nhip_dung'] if n['k'] in st][0];add(st[k]-.4,xoa)
ting=lambda f=1760:np.sin(2*np.pi*f*np.arange(int(.6*SR))/SR)*np.exp(-np.arange(int(.6*SR))/SR*6)*.35
for k in('keo1','keo3'): add(en[k]+.3,nz(.35,300,3000)*env(int(.35*SR),800,9000)*.5)   # tiếng nước khi kéo lưới
add(en['keo1']+.9,trong(.12,420),.6);add(en['keo3']+.4,ting(1760));add(en['keo3']+.55,ting(2349))   # cộc thanh sắt; lưỡi gươm sáng
add(en['den']+.25,ting(1568));add(en['treo']+.25,ting(1760));add(en['treo']+.4,ting(2637))   # gươm sáng trong nhà; chuôi gươm trên cây đa
for i in range(10): add(en['thang']-3.5+i*.32,trong(.22,230+20*(i%2)),.45)   # trống nghĩa quân
for i in range(4): add(en['len']+.5+i*.7,nz(.6,200,1500)*env(int(.6*SR),4000,16000)*.18)   # rùa nổi lên, sóng nước
add(en['biet']+1.0,ting(1318));add(en['biet']+2.4,nz(.5,250,2500)*env(int(.5*SR),500,15000)*.6)   # gươm bay, rùa lặn
# hạ nhạc khi có lời
nar=np.fromfile('nar.raw',np.int16).astype(float)/32767;nar=np.r_[nar,np.zeros(max(0,N-len(nar)))][:N]
e=np.sqrt(np.convolve(nar**2,np.ones(4800)/4800,'same'));e=np.convolve((e>.01).astype(float),np.ones(14400)/14400,'same');g=1-.82*np.clip(e,0,1)
mus=np.stack([l_*g,r_*g],1)
sf.write('nhac_tho.wav',mus/np.abs(mus).max()*.5,SR)
subprocess.run(['ffmpeg','-y','-v','error','-i','nhac_tho.wav','-af','highpass=f=95,equalizer=f=150:t=q:w=1:g=-6,aecho=0.8:0.7:60:0.18','nhac.wav'],check=True)
m,_=sf.read('nhac.wav');rm=lambda x:np.sqrt(np.mean(x[np.abs(x)>1e-3]**2))
vn=rm(nar[nar!=0]);m=m*(vn/rm(m.mean(1)))*10**(-20/20)
m=m[:N];m=np.r_[m,np.zeros((N-len(m),2))];mix=np.stack([nar+m[:,0],nar+m[:,1]],1);sf.write('mix_tho.wav',mix/max(1,np.abs(mix).max()),SR)
subprocess.run(['ffmpeg','-y','-v','error','-i','mix_tho.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000','mix.wav'],check=True)
print('nhac thap hon loi ~20 dB; mix.wav xong')

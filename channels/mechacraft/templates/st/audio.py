import os,ep,lib;from ep import *
import subprocess
WH_=lib.WH_;TK=lib.TK;ST_=lib.ST_;IX=lib.IX;TOTAL=lib.TOTAL;LN=lib.LN
def bp(w,a,b):
    F=np.fft.rfft(w);f=np.fft.rfftfreq(len(w),1/48000);return np.fft.irfft(F/np.sqrt((1+(a/np.maximum(f,1))**4)*(1+(f/b)**4)),len(w))
SR=48000;n=int(TOTAL*SR);x=np.zeros((n,2),'f4');rg=np.random.default_rng(3)
def whoosh(d=.75):
    m=int(d*SR);t=np.linspace(0,1,m);w=rg.standard_normal(m);lo=bp(w,180,900);hi=bp(w,700,2600)
    e=np.sin(pi*t**.7)**2;k=np.sin(pi*t);return (lo*(1-.6*k)+hi*.5*k)*e,t
def tick():
    m=int(.09*SR);t=np.arange(m)/SR;return (np.sin(2*pi*1900*t)*np.exp(-t*70)+.5*np.sin(2*pi*3100*t)*np.exp(-t*110))*np.minimum(1,t*2500)
last=-9
for T in sorted(WH_):
    if T-last<.9:continue
    last=T;w,t=whoosh();i=int((T+.0)*SR);p=rg.uniform(.3,.7);w=w/np.abs(w).max()*.060;s=x[i:i+len(w)];w=w[:len(s)];s[:,0]+=w*(1-p*t[:len(s)]);s[:,1]+=w*(1-p*(1-t[:len(s)]))
last=-9
for T in sorted(TK):
    if T-last<.25:continue
    last=T;w=tick()*.045;i=int(T*SR);x[i:i+len(w)]+=w[:,None]
# tieng am tram khi dong co chay trong khi quyen
g=lambda k:ST_[:,IX[k]]
amp=np.asarray(ep.RUM(g),'f8');amp=np.convolve(amp,np.ones(9)/9,'same');amp=np.interp(np.arange(n)/SR,np.arange(len(amp))/FPS,amp)
m_=1<<20;ru=bp(rg.standard_normal(m_),35,190);ru/=np.abs(ru).max();x+=(np.resize(ru,n)*amp*.16)[:,None]   # chu ky 21,8 s, tuan hoan nho FFT
import wave
f=wave.open('sfx.wav','wb');f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes((x*32767).astype('i2').tobytes());f.close()
A=['ffmpeg','-y','-loglevel','error'];fl=[];K=list(LN.values());N=len(K)
for i,l in enumerate(K):A+=['-i',l['f']];fl.append(f"[{i}]aresample=48000,aformat=channel_layouts=mono,adelay={int(l['t']*1000)}[a{i}]")
fl=';'.join(fl)+';'+''.join(f'[a{i}]' for i in range(N))+f"amix=inputs={N}:normalize=0:duration=longest,highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=9,aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={TOTAL}[v];[{N}]apad=whole_dur={TOTAL}[s];[v][s]amix=inputs=2:normalize=0,alimiter=limit=.84:level=0,atrim=0:{TOTAL}[o]"
subprocess.run(A+['-i','sfx.wav','-filter_complex',fl,'-map','[o]','-ac','2','mix.wav'],check=True)
subprocess.run(['ffmpeg','-hide_banner','-i','mix.wav','-af','ebur128=peak=true:framelog=quiet','-f','null','-'])

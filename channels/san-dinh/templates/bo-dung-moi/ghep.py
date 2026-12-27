# ghép các câu đã thu → nar.raw, timing.json
import json,os,subprocess,numpy as np,soundfile as sf
from thu import ma
SR=48000;LEAD=.9
RB=b'rubberband' in subprocess.run(['ffmpeg','-hide_banner','-filters'],capture_output=True).stdout  # ffmpeg có rubberband không
def act(x): return np.sqrt(np.mean(x[abs(x)>.03*abs(x).max()]**2))
TOC={'T':4.4,'D':4.7,'E':4.6,'H':4.6,'N':4.4,'U':3.9}   # tốc độ trần, tiếng mỗi giây
out=[np.zeros(int(LEAD*SR))];t=LEAD;tl=[]
for l in json.load(open('lines.json')):
    p='take/'+ma(l);x,_=sf.read(p+'.wav');J=json.load(open(p+'.json'));A=l['text'].split();v=len(A)/(len(x)/SR);k=max(.90,min(1,TOC.get(l['who'],4.4)/v))
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p+'.wav','-af',f'highpass=70,rubberband=tempo={k:.4f}:formant=preserved:pitchq=quality,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120' if k<.995 and RB else (f'highpass=70,atempo={k:.4f},acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120' if k<.995 else 'highpass=70,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120') if k<.995 else 'highpass=70,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120','-f','f32le','-ar',str(SR),'-ac','1','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    x=x/act(x)*.19;x=np.tanh(x/.85)*.85;n=len(x);f=np.ones(n);f[:240]=np.linspace(0,1,240);f[-1200:]=np.linspace(1,0,1200);x=x*f;D=n/SR
    R=[None if r is None else max(0,r/k) for r in J['R']];R[0]=0.02 if R[0] is None else min(R[0],.15);R.append(D-.05)
    for i in range(1,len(R)):
        if R[i] is not None and R[i]<=max(r for r in R[:i] if r is not None):R[i]=None if i<len(R)-1 else R[i]
    i=0
    while i<len(A):
        if R[i] is None:
            j=i
            while R[j] is None:j+=1
            for q in range(i,j):R[q]=R[i-1]+(R[j]-R[i-1])*(q-i+1)/(j-i+1)
            i=j
        else:i+=1
    ws=[dict(t=round(t+R[i],3),d=round(min(R[i+1]-R[i]-.03,.42),3),w=A[i]) for i in range(len(A))]
    tl.append(dict(k=l['k'],who=l['who'],text=l['text'],start=round(t,3),end=round(t+D,3),words=ws))
    g=np.zeros(int((.08+l['post'])*SR));out+=[x,g];t+=(n+len(g))/SR
(np.concatenate(out)*32767).astype(np.int16).tofile('nar.raw');json.dump(dict(duration=t,lines=tl),open('timing.json','w'),ensure_ascii=False,indent=0)
print('TONG',round(t,1))

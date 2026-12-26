import asyncio,json,os,subprocess,hashlib,certifi,numpy as np
ca='/root/.ccr/ca-bundle.crt'
if os.path.exists(ca): certifi.where=lambda:ca
import edge_tts
N='vi-VN-NamMinhNeural';H='vi-VN-HoaiMyNeural'
# giọng, tốc độ, cao độ, hệ số đổi âm sắc (mèo trầm, chuột the thé)
V={'T':(N,'-6%','+6Hz',1.0),'D':(H,'-4%','+4Hz',1.0),'M':(N,'-8%','-12Hz',.86),'C':(H,'-6%','+10Hz',1.20),'B':(H,'-4%','+24Hz',1.05),'E':(H,'+4%','+0Hz','tre')}
os.makedirs('tts',exist_ok=True)
async def syn(l,p):
    v,r,pi,_=V[l['who']]
    for k in range(4):
        try:
            a=bytearray();w=[]
            async for c in edge_tts.Communicate(l['text'],v,rate=r,pitch=pi,boundary='WordBoundary').stream():
                if c['type']=='audio':a+=c['data']
                elif c['type']=='WordBoundary':w.append(dict(t=c['offset']/1e7,d=c['duration']/1e7,w=c['text']))
            assert a;open(p+'.mp3','wb').write(a);json.dump(w,open(p+'.json','w'),ensure_ascii=False);return
        except Exception as e:print(e);await asyncio.sleep(3)
    raise SystemExit('TTS lỗi')
# giọng em bé: cao độ và âm sắc chỉnh riêng bằng WORLD. Chủ kênh đã duyệt (300 Hz, 1.15, 1.12)
def tre(x,f0med,form,exp):
    f0,t=pw.harvest(x,SR,f0_floor=90,f0_ceil=600);f0=pw.stonemask(x,f0,t,SR);sp=pw.cheaptrick(x,f0,t,SR);ap=pw.d4c(x,f0,t,SR)
    v=f0>0;m=np.exp(np.median(np.log(f0[v])));g=f0.copy();g[v]=f0med*(f0[v]/m)**exp
    b=np.arange(sp.shape[1]);src=np.clip(b/form,0,b[-1]);sp2=np.array([np.exp(np.interp(src,b,np.log(s))) for s in sp]);ap2=np.array([np.interp(src,b,s) for s in ap])
    y=pw.synthesize(g,np.ascontiguousarray(sp2),np.ascontiguousarray(np.clip(ap2,1e-3,1)),SR);return y,m,g[v]
def act(x): return np.sqrt(np.mean(x[abs(x)>.03*abs(x).max()].astype(float)**2))
SR=48000;LEAD=.9;out=[np.zeros(int(LEAD*SR),np.int16)];t=LEAD;tl=[]
for l in json.load(open('lines.json')):
    p='tts/'+hashlib.md5((l['text']+str(V[l['who']])).encode()).hexdigest()[:10];k=V[l['who']][3]
    if not os.path.exists(p+'.json'):asyncio.run(syn(l,p))
    af=[] if k in(1,'tre') else['-af',f'aresample=48000,asetrate={int(48000*k)},aresample=48000,atempo={1/k:.5f}']
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p+'.mp3',*af,'-f','s16le','-ar',str(SR),'-ac','1','-'],capture_output=True).stdout,np.int16)
    if k=='tre':
        import pyworld as pw
        y=tre(x/32768.,300,1.15,1.12)[0];x=y/act(y)*6395;x=np.tanh(x/28000)*28000
    x=(x/abs(x).max()*26000).astype(np.int16) if k!='tre' else x.astype(np.int16)
    nz=np.where(abs(x.astype(int))>500)[0];a=max(0,nz[0]-900);b=min(len(x),nz[-1]+2500);x=x[a:b];o=a/SR
    tl.append(dict(k=l['k'],who=l['who'],text=l['text'],start=round(t,3),end=round(t+len(x)/SR,3),words=[dict(t=round(t+w['t']-o,3),d=w['d'],w=w['w']) for w in json.load(open(p+'.json'))]))
    g=np.zeros(int((.08+l['post'])*SR),np.int16);out+=[x,g];t+=(len(x)+len(g))/SR
np.concatenate(out).tofile('nar.raw');json.dump(dict(duration=t,lines=tl),open('timing.json','w'),ensure_ascii=False,indent=0)
print('TOTAL',round(t,1));print('\n'.join(f"{i} {l['who']} {l['start']} {l['end']} {l['text']}" for i,l in enumerate(tl)))

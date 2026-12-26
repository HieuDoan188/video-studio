#!/usr/bin/env python3
"""Bước 2: ghép lời, dò mốc từng chữ bằng Whisper, kiểm tra độ rõ.
Dùng: vq/bin/python vieneu_align.py lines.json OUTDIR
Ra OUTDIR/narration.wav + OUTDIR/timing.json (đúng khuôn kit.tsx; words[].s = nhãn nhân vật).
Dòng "? câu_đoạn tỉ_lệ | chữ | nghe:" là đoạn máy nghe chưa khớp: đọc kỹ, nhất là khi nghe thành từ tục hay sai nghĩa."""
import re,sys,json,os,subprocess,difflib,numpy as np,soundfile as sf
from faster_whisper import WhisperModel
from vieneu_common import segs,syl,say_map
SR=48000
def load(f):
    a,_=sf.read(f,dtype='float32');a=a if a.ndim==1 else a.mean(1)
    w=int(.01*SR);e=np.array([np.sqrt((a[i:i+w]**2).mean()+1e-12) for i in range(0,len(a)-w,w)]);th=max(e.max()*.03,1e-3);k=np.where(e>th)[0]
    a=a[max(0,k[0]*w-int(.03*SR)):min(len(a),(k[-1]+1)*w+int(.08*SR))]
    r=np.sqrt((a[np.abs(a)>.02]**2).mean());a=a*(.12/r);pk=np.abs(a).max();a=a*min(1,.95/pk)
    # rút khoảng lặng giữa câu dài quá 0,38 giây
    e=np.array([np.sqrt((a[i:i+w]**2).mean()+1e-12) for i in range(0,len(a),w)])<.004;out=[];i=0
    while i<len(e):
        j=i
        while j<len(e) and e[j]==e[i]:j+=1
        if e[i] and j-i>38: out.append(a[i*w:(i+19)*w]);out.append(a[(j-19)*w:j*w])
        else: out.append(a[i*w:j*w])
        i=j
    a=np.concatenate(out);n=int(.005*SR);a[:n]*=np.linspace(0,1,n);a[-n:]*=np.linspace(1,0,n);return a
def align(exp,hyp):
    n,m=len(exp),len(hyp);S=np.zeros((n+1,m+1));B=np.zeros((n+1,m+1),int)
    for i in range(n+1):S[i,0]=-.4*i
    for j in range(m+1):S[0,j]=-.4*j
    for i in range(1,n+1):
        for j in range(1,m+1):
            q=1 if exp[i-1]==hyp[j-1] else difflib.SequenceMatcher(None,exp[i-1],hyp[j-1]).ratio()-.45
            c=[S[i-1,j-1]+q,S[i-1,j]-.4,S[i,j-1]-.4];B[i,j]=int(np.argmax(c));S[i,j]=max(c)
    i,j=n,m;M={}
    while i and j:
        if B[i,j]==0:M[i-1]=j-1;i-=1;j-=1
        elif B[i,j]==1:i-=1
        else:j-=1
    return M
m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=2)
d=json.load(open(sys.argv[1]));OUT=sys.argv[2];say=say_map(d);CAST=d.get('cast',{})
EPL=[(l['scene'],l['text'],l.get('post',.2)) for l in d['lines']]
if True:
    au=[];pos=0;G=[];LN=[]
    for i,(s,t,p) in enumerate(EPL):
        q=segs(t)
        for j,(c,x) in enumerate(q):
            a=load(f'{OUT}/seg/{i:02d}_{j}.wav');G.append(dict(i=i,j=j,c=c,x=x,a=pos/SR,b=(pos+len(a))/SR));au.append(a);pos+=len(a)
            g=int((.14 if j<len(q)-1 else p)*SR);au.append(np.zeros(g,np.float32));pos+=g
    A=np.concatenate(au);sf.write(f'{OUT}/narration.wav',A,SR)
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{OUT}/narration.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    R=[w for g in m.transcribe(y,language='vi',word_timestamps=True,beam_size=1,condition_on_previous_text=False)[0] for w in g.words]
    H=[]
    for w in R:
        for tk in w.word.split():
            sy=syl(tk,say);d=(w.end-w.start)/len(sy)
            for k,z in enumerate(sy):H.append((z,w.start+k*d,w.start+(k+1)*d))
    lines=[dict(scene=s,start=None,end=None,text=re.sub(r'\s*//\w\s*',' ',re.sub(r'\s*\[.*?\]','',t)),words=[]) for s,t,_ in EPL]
    for g in G:
        toks=re.sub(r'\[.*?\]','',g['x']).split();ex=[(z,k) for k,t in enumerate(toks) for z in syl(t,say)]
        h=[q for q in H if g['a']-.1<=(q[1]+q[2])/2<=g['b']+.1]
        M=align([z for z,_ in ex],[q[0] for q in h]);n=len(ex);st=[None]*n
        for a,b in M.items():st[a]=max(g['a'],h[b][1])
        st[0]=g['a']+.02;last=g['b']-.06
        if '[cười]' in g['x'] and g['x'].rstrip().endswith('[cười]') and M: last=min(last,h[M[max(M)]][2]+.1)
        kn=[k for k in range(n) if st[k] is not None];st=list(np.interp(range(n+1),kn+[n],[st[k] for k in kn]+[last]))
        for k in range(1,n+1):st[k]=max(st[k],st[k-1]+.03)
        lab=None if g['c']=='N' else CAST[g['c']][0]
        for k,t in enumerate(toks):
            ii=[q for q,(z,kk) in enumerate(ex) if kk==k];w=dict(t=round(st[ii[0]],3),d=round(max(.08,st[ii[-1]+1]-st[ii[0]]),3),w=t)
            if re.search(r'[,.:!?]$',t) and w['d']>.45: w['d']=.45
            if lab:w['s']=lab
            lines[g['i']]['words'].append(w)
        l=lines[g['i']];l['start']=l['start'] if l['start'] is not None else round(g['a'],3);l['end']=round(g['b'],3)
        r=sum(1 for a,b in M.items() if ex[a][0]==h[b][0])/n
        if r<.86: print('  ? %d_%d'%(g['i'],g['j']),'%.2f'%r,'|',g['x'],'| nghe:',' '.join(q[0] for q in h),flush=True)
    ns=max(l['scene'] for l in lines)+1;sc=[]
    for s in range(ns):
        q=[l for l in lines if l['scene']==s];nx=[l for l in lines if l['scene']==s+1]
        sc.append(dict(start=0 if s==0 else q[0]['start'],end=nx[0]['start'] if nx else len(A)/SR))
    json.dump(dict(duration=round(len(A)/SR,3),scenes=sc,lines=lines),open(f'{OUT}/timing.json','w'),ensure_ascii=False)
    print('tổng %.1fs'%(len(A)/SR),flush=True)

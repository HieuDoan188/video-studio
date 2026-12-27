# thu từng câu nhiều lượt, máy nghe lại rồi giữ lượt đúng chữ và có ngữ điệu nhất → take/<mã>.wav + .json
import os,json,hashlib,sys;os.environ['HF_HUB_DISABLE_XET']='1'
from vieneu import Vieneu;import soundfile as sf,numpy as np,pyworld as pw,re
from asr import nghe,ch
SR=48000;V={'T':'Hải Đăng','D':'Ngọc Huyền','E':'E','H':'Adam bựa','N':'Xuân Vĩnh','U':'Thiện Minh'}
if os.path.exists('giong.json'): V.update(json.load(open('giong.json')))   # vai riêng của tập
def ma(l): return hashlib.md5((l['who']+V[l['who']]+l['text']).encode()).hexdigest()[:10]
def am(w):
    """quy âm gần nhau của giọng Bắc về một, để không bắt lỗi oan"""
    for a,b in(('gi','d'),('r','d'),('tr','ch'),('s','x'),('ngh','ng'),('gh','g'),('k','c'),('q','c')):
        if w.startswith(a) and not(a=='s' and len(w)==1): w=b+w[len(a):];break
    w=w.replace('y','i');return {'nhá':'nhé','giời':'dời'}.get(w,w)
def canh(text,toks,ts):
    """khớp chữ trong kịch bản với chữ máy nghe → mốc từng chữ, số lỗi"""
    W=[];T=[]
    for k,t in zip(toks,ts):
        if k.startswith((' ','▁')) or not W: W.append('');T.append(t)
        W[-1]+=k.strip(' ▁').lower()
    A=text.split();a=[am(''.join(ch(x))) for x in A];b=[am(x) for x in W];n,m=len(a),len(b);D=np.zeros((n+1,m+1));D[:,0]=range(n+1);D[0]=range(m+1)
    same=lambda x,y:x==y or x in('tễu','unesco')
    for i in range(n):
        for j in range(m): D[i+1,j+1]=min(D[i,j]+(not same(a[i],b[j])),D[i,j+1]+1,D[i+1,j]+1)
    i,j=n,m;R=[None]*n
    while i and j:
        if D[i,j]==D[i-1,j-1]+(not same(a[i-1],b[j-1])): R[i-1]=T[j-1];i-=1;j-=1
        elif D[i,j]==D[i-1,j]+1:i-=1
        else:j-=1
    return R,int(D[n,m]),' '.join(W)
def gon(x):
    e=np.sqrt(np.convolve(x**2,np.ones(480)/480,'same'));z=np.where(e>.012*max(e.max(),.2))[0];return x[max(0,z[0]-1000):z[-1]+3500]
if __name__=='__main__':
    m=Vieneu(threads=4);os.makedirs('take',exist_ok=True)
    for k in sorted({l['who'] for l in json.load(open('lines.json'))}):
        if os.path.exists(f'ref/{k}.wav'): m.add_voice(k,f'ref/{k}.wav',denoise=False)
    for l in json.load(open('lines.json')):
        p='take/'+ma(l)
        if os.path.exists(p+'.json'):continue
        best=None
        for q in range(5):
            a=gon(m.infer(l['text'],voice=V[l['who']],apply_watermark=False,temperature=.8));t,c,s=nghe(a,SR);R,e,h=canh(l['text'],c,s);n=len(l['text'].split())
            g,_=pw.dio(a[::3].astype(float),16000);g=g[g>0];st=12*np.log2(g/np.median(g));rg=np.percentile(st,90)-np.percentile(st,10);v=n/(len(a)/SR)
            sc=-e*2+min(rg,13)*.12-max(0,v-5.2)*2-max(0,2.6-v)*2
            if best is None or sc>best[0]: best=(sc,a,R,e,h,v,rg)
            if q>=1 and best[3]==0: break
        _,a,R,e,h,v,rg=best;sf.write(p+'.wav',a,SR);json.dump(dict(R=R,e=e,h=h),open(p+'.json','w'),ensure_ascii=False)
        print(l['k'],l['who'],f'{len(a)/SR:.1f}s loi={e} {v:.1f}t/s {rg:.0f}st',h if e else '',flush=True)
    print('XONG')

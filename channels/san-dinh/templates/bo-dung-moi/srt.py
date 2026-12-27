import json,sys,re
L=json.load(open(sys.argv[1]))['lines'];out=[];D=json.load(open(sys.argv[1]))['duration']
def ts(x): h=int(x//3600);m=int(x%3600//60);s=x%60;return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s%1)*1000))%1000:03d}"
def chia(ws,mx=42):
    """cắt câu thành các mục ≤2 dòng, mỗi dòng ≤42 ký tự, ưu tiên cắt ở dấu câu"""
    muc=[];cur=[]
    for w in ws:
        txt=' '.join(x['w'] for x in cur+[w])
        if len(txt)>mx*2-4 or (cur and cur[-1]['w'][-1] in '.!?' and len(' '.join(x['w'] for x in cur))>16): muc.append(cur);cur=[w]
        else: cur.append(w)
    if cur: muc.append(cur)
    return muc
def hai_dong(s,mx=42):
    if len(s)<=mx: return s
    w=s.split();best=None
    for i in range(1,len(w)):
        a,b=' '.join(w[:i]),' '.join(w[i:])
        if len(a)<=mx and len(b)<=mx:
            sc=abs(len(a)-len(b))-(30 if a[-1] in ',.!?…' else 0)
            if best is None or sc<best[0]: best=(sc,a+'\n'+b)
    return best[1] if best else s
n=0;prev=0
for i,l in enumerate(L):
    nx=L[i+1]['start'] if i+1<len(L) else D
    for j,m in enumerate(chia(l['words'])):
        a=max(prev,m[0]['t']-.05);nxt=chia(l['words'])[j+1][0]['t']-.05 if j+1<len(chia(l['words'])) else min(l['end']+.4,nx-.02)
        n+=1;out.append(f"{n}\n{ts(a)} --> {ts(nxt)}\n{hai_dong(' '.join(x['w'] for x in m))}\n");prev=nxt
open(sys.argv[2],'w',encoding='utf-8').write('\n'.join(out));print(n,'muc')

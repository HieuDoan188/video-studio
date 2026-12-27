def align(l):
    sw=[norm(x) for x in l['sp'].split()];ww=[norm(x[0]) for x in l['ws']];sn=[NUM.get(x,x) for x in sw];M={}
    for b in difflib.SequenceMatcher(None,sn,ww,False).get_matching_blocks():
        for k in range(b.size):M[b.a+k]=l['ws'][b.b+k][1]
    n=len(sw);K=sorted(M);T=[]
    for i in range(n):
        if i in M:T.append(M[i]);continue
        a=max([k for k in K if k<i],default=None);b=min([k for k in K if k>i],default=None);ta=M[a] if a is not None else 0;tb=M[b] if b is not None else l['d'];a=-1 if a is None else a;b=n if b is None else b;T.append(ta+(tb-ta)*(i-a)/(b-a))
    return T
for l in LN.values():l['wt']=align(l)
def at(id,ph=0,dt=0):
    """thoi diem doc toi cum tu ph trong cau id"""
    l=LN[id]
    if ph==0:return l['t']+dt
    if ph==1:return l['t']+l['d']+dt
    s=[norm(x) for x in l['sp'].split()];p=[norm(x) for x in ph.split()]
    for i in range(len(s)):
        if s[i:i+len(p)]==p:return l['t']+l['wt'][i]+dt
    raise KeyError((id,ph))
KEEP={tuple(x.split()) for x in 'động cơ|buồng đốt|vòi phun|áp suất|khí quyển|nhiên liệu|tua-bin|bánh bơm|sơ cấp|hợp kim|chiều dài|họng rộng|mặt đất|làm mát|tái sinh|mã lực|ô tô|móng tay|dẫn nhiệt|con thoi|Mặt Trăng|vì sao|hơi nước|ô-xy lỏng|hydro lỏng|thu hồi|chi phí|thành buồng|khối lượng|siêu tốc|lực đẩy|chế tạo'.split('|')}
def subs():
    im=cairo.ImageSurface(cairo.FORMAT_A8,8,8);c=cairo.Context(im);O=[]
    for l in LN.values():
        st=l['sub'].split();sw=[norm(x) for x in l['sp'].split()];sn=[norm(x) for x in st];A={}
        for b in difflib.SequenceMatcher(None,sn,sw,False).get_matching_blocks():
            for k in range(b.size):A[b.a+k]=b.b+k
        def tm(i):
            if i in A:return l['wt'][A[i]]
            p=max([k for k in A if k<i],default=0);return l['wt'][min(len(sw)-1,A.get(p,0)+i-p)]
        ch=[];cur=0
        while cur<len(st):
            e=cur
            while e<len(st) and tw(c,' '.join(st[cur:e+1]),42)<=1250:e+=1
            best=[k for k in range(cur+4,e+1) if k<len(st) and st[k-1][-1] in ',.:;?']
            if e<len(st):
                if best:e=best[-1]
                elif len(st)-e<4:e=max(cur+4,e-4)
            sen=[k for k in range(cur+4,e) if st[k-1][-1] in '.?']
            if sen and e-cur>9:e=sen[-1]
            while e<len(st) and e>cur+3 and (norm(st[e-1]),norm(st[e])) in KEEP:e-=1
            ch.append((cur,e));cur=e
        ts=[max(0,tm(a)-.05) for a,_ in ch];ts[0]=0
        for k in range(1,len(ts)):ts[k]=max(ts[k],ts[k-1]+.7)
        for k,(a,b) in enumerate(ch):O.append((l['t']+ts[k],l['t']+(ts[k+1] if k+1<len(ch) else l['d']+.25),' '.join(st[a:b])))
    return O
SUB=subs()

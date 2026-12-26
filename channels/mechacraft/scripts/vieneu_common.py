# Dùng chung cho vieneu_tts.py và vieneu_align.py
"""lines.json của một tập:
{"narrator": "Phạm Tuyên",
 "cast": {"G": ["GÀ TRỐNG", "Adam bựa"]},          # mã: [nhãn hiện dưới phụ đề, giọng]
 "say": {"garum": "ga rum"},                        # chữ hiện -> cách đọc (tên riêng, viết tắt)
 "lines": [{"scene":0, "text":"Câu dẫn. //G Lời nhân vật! //N Dẫn tiếp. [cười]", "post":0.2}]}
//X = đổi người nói (//N = về người dẫn). [cười] [thở dài] [hắng giọng] = tiếng đệm, không hiện phụ đề."""
import re
SAY0={'Follow':'Phô lâu','decibel':'đề xi ben','ADN':'a đê nờ','Amazon':'A ma dôn','Pompeii':'Pom pê i','Fansipan':'Phan xi păng'}
D='không một hai ba bốn năm sáu bảy tám chín'.split()
def n3(n,full=False):
    h,r=divmod(n,100);t,u=divmod(r,10);o=[]
    if h or full:o+=[D[h],'trăm']
    if t>1:o+=[D[t],'mươi']
    elif t==1:o+=['mười']
    elif u and (h or full):o+=['linh']
    if u:o+=['mốt' if u==1 and t>1 else 'lăm' if u==5 and t else 'tư' if u==4 and t>1 else D[u]]
    return o
def num(n):
    if n==0:return ['không']
    o=[]
    if n>=1000:o+=n3(n//1000)+['nghìn'];n%=1000; return o+(n3(n,True) if n else [])
    return n3(n)
def segs(t):
    o=[];cur='N'
    for p in re.split(r'\s*//(\w)\s*',t):
        if re.fullmatch(r'\w',p): cur=p
        elif p.strip(): o.append((cur,p.strip()))
    return o
def say_map(d): return {**SAY0,**d.get('say',{})}
def speech(t,say):
    for a,b in say.items(): t=re.sub(rf'\b{re.escape(a)}\b',b,t)
    return re.sub(r'\d{1,3}(?:\.\d{3})+',lambda m:' '.join(num(int(m[0].replace('.','')))),t)
def syl(tok,say):
    t=tok.lower().strip('.,:;!?…"\'()-')
    m=re.fullmatch(r'(\d{1,3}(?:\.\d{3})+|\d+)(%?)',t)
    if m:return num(int(m[1].replace('.','')))+(['phần','trăm'] if m[2] else [])
    return {k.lower():v.lower() for k,v in say.items()}.get(t,t).split() or ['']

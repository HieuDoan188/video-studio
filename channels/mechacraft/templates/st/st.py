import json,glob,re,difflib
import os,sys;E=os.environ['EP'];sys.path.insert(0,E)
from lines import L
n=lambda s:re.findall(r'\w+',s.lower())
for i,sp,sub in L:
    J=[(json.load(open(f)),f) for f in sorted(glob.glob(f'{E}/take/{i}_*.json'))];j,f=max(J,key=lambda x:x[0]['r']);a=n(sp);b=n(' '.join(w[0] for w in j['ws']));o=[]
    for t,x,y,u,v in difflib.SequenceMatcher(None,a,b,False).get_opcodes():
        if t!='equal':o.append(' '.join(a[x:y])+'>'+' '.join(b[u:v]))
    print(i,round(j['r'],2),[round(q[0]['d'],1) for q in J],' | '.join(o))

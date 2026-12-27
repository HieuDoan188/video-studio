import sys,os;sys.path.insert(0,os.environ['EP']);E=os.environ['EP']
from lines import L
from vieneu import Vieneu
k,q0,q1=map(int,sys.argv[1:4]);only=sys.argv[4:]
tts=Vieneu();v=tts.get_preset_voice('Phạm Tuyên')
for q in range(q0,q1):
    for i,(id,t,_) in enumerate(L):
        if i%2!=k or (only and id not in only):continue
        f=f'{E}/take/{id}_{q}.wav'
        if not os.path.exists(f):tts.save(tts.infer(text=t,voice=v),f)
print('done')

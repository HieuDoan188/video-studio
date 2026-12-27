# tạo giọng riêng (theo giong.py của skill, tập 7): lấy giọng có sẵn của VieNeu, đổi cao độ và âm sắc → ref/<vai>.wav
# Giọng là giọng tổng hợp, không lưu trong repo; mỗi lần dựng ở máy mới thì tạo lại. Chỉ tạo vai còn thiếu file.
import os,sys,json;os.environ['HF_HUB_DISABLE_XET']='1'
from vieneu import Vieneu;import soundfile as sf,numpy as np,pyworld as pw
SR=48000
def doi(x,f0med,form,exp):
    x=x.astype(float);f0,t=pw.harvest(x,SR,f0_floor=80,f0_ceil=600);f0=pw.stonemask(x,f0,t,SR);sp=pw.cheaptrick(x,f0,t,SR);ap=pw.d4c(x,f0,t,SR)
    v=f0>0;m=np.exp(np.median(np.log(f0[v])));g=f0.copy();g[v]=f0med*(f0[v]/m)**exp
    b=np.arange(sp.shape[1]);src=np.clip(b/form,0,b[-1]);sp2=np.array([np.exp(np.interp(src,b,np.log(s))) for s in sp]);ap2=np.array([np.interp(src,b,s) for s in ap])
    y=pw.synthesize(g,np.ascontiguousarray(sp2),np.ascontiguousarray(np.clip(ap2,1e-3,1)),SR);return y/abs(y).max()*.8
G={'E':('Đoan Trang',280,1.15,1.12,'Chú ơi, sao con gà lại đứng ở đây thế ạ? Cháu thích con lợn cơ, con lợn tròn ơi là tròn!'),
 'C':('Trúc Ly',312,1.20,1.15,'Mẹ ơi, con đói lắm rồi! Có cái gì thơm thế hả mẹ, cho con ăn thử một miếng thôi nhé!'),
 'B':('Ngọc Linh',178,.96,1.05,'Các cháu ơi, vào đây với bà nào. Tết đến nơi rồi, để bà gói cho mỗi đứa một cái bánh chưng.'),
 'L':('Mai Anh',172,.90,1.10,'Ôi giời, vội gì mà vội thế chị ơi. Cứ ăn cho no cái đã, rồi mình ngồi đây nói chuyện với nhau.')}
if __name__=='__main__':
    can={l['who'] for l in json.load(open('lines.json'))}&set(G)
    can={k for k in can if not os.path.exists(f'ref/{k}.wav')}
    if not can: print('đủ giọng riêng');sys.exit()
    m=Vieneu(threads=4);os.makedirs('ref',exist_ok=True)
    for k in sorted(can):
        v,f,fo,ex,t=G[k];a=doi(m.infer(t,voice=v,apply_watermark=False),f,fo,ex);sf.write(f'ref/{k}.wav',a,SR);print('tạo giọng',k,round(len(a)/SR,1),'giây',flush=True)

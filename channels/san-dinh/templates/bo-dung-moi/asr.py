import sherpa_onnx,numpy as np,soxr,re,glob,os
D=os.path.expanduser(os.environ.get('ASR_DIR','~/w/dl/asr/sherpa-onnx-zipformer-vi-int8-2025-04-20/'))
def mk(): return sherpa_onnx.OfflineRecognizer.from_transducer(encoder=D+'encoder-epoch-12-avg-8.int8.onnx',decoder=D+'decoder-epoch-12-avg-8.onnx',joiner=D+'joiner-epoch-12-avg-8.int8.onnx',tokens=D+'tokens.txt',num_threads=2)
R=None
def nghe(x,sr):
    """→ (chữ, token, mốc)"""
    global R
    if R is None:R=mk()
    s=R.create_stream();y=soxr.resample(np.asarray(x,np.float32),sr,16000);s.accept_waveform(16000,np.r_[np.zeros(4800,np.float32),y,np.zeros(8000,np.float32)]);R.decode_stream(s);r=s.result;return r.text.lower(),r.tokens,[t-.3 for t in r.timestamps]
def ch(s): return re.sub(r'[^\w\s]',' ',re.sub(r'\[.*?\]','',s).lower()).split()
def loi(a,b):
    a,b=ch(a),ch(b);d=np.arange(len(b)+1)
    for i,x in enumerate(a):
        n=[i+1]
        for j,y in enumerate(b): n.append(min(d[j+1]+1,n[j]+1,d[j]+(x!=y)))
        d=n
    return d[-1],len(a)

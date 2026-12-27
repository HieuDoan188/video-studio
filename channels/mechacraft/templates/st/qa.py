import os,sys,json,re,difflib,subprocess,glob,numpy as np
sys.path.insert(0,'/tmp/st')
E=os.environ['EP'];sys.path.insert(0,E)
from lines import L
from faster_whisper import WhisperModel
au=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
T={l[0]:l[1] for l in L};m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=4)
DG=dict(zip('một hai ba bốn năm'.split(),'12345'))
norm=lambda s:[DG.get(x,x) for x in re.findall(r'\w+',s.lower())]
G=[];cur=[];d=0
for f in sorted(glob.glob(''+E+'/take/*.wav')):
    if os.path.exists(f[:-4]+'.json'):continue
    a=au(f)
    if cur and d+len(a)/16000+.6>29:G.append(cur);cur=[];d=0
    cur.append((f,a,d));d+=len(a)/16000+.6
if cur:G.append(cur)
for g in G:
    x=np.concatenate([np.concatenate([a,np.zeros(9600,np.float32)]) for _,a,_ in g])
    W=[(w.word,w.start,w.end) for s in m.transcribe(x,language='vi',beam_size=1,word_timestamps=True,condition_on_previous_text=False)[0] for w in s.words]
    for f,a,o in g:
        D=len(a)/16000;ws=[(w,max(0,s-o),e-o) for w,s,e in W if o-.3<=(s+e)/2<o+D+.3];id=f.split('/')[-1][:2]
        r=difflib.SequenceMatcher(None,norm(T[id]),norm(' '.join(w[0] for w in ws))).ratio();json.dump(dict(r=r,ws=ws,d=D),open(f[:-4]+'.json','w'),ensure_ascii=False)

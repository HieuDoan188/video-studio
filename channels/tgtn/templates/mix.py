# python3 mix.py ep music vol  -> ep/mix.wav
import sys,json,subprocess as sp
ep,mu,vol=sys.argv[1],sys.argv[2],sys.argv[3];tm=json.load(open(f'{ep}/tts/timing.json'));D=tm['duration']+.85
ins=['-i',f'{ep}/tts/narration.wav','-stream_loop','-1','-i',mu,'-i','sfx/whoosh.wav','-i','sfx/boom.wav'];S=[s['start']+.2 for s in tm['scenes'][1:]]
f='[0]aresample=48000,adelay=350:all=1,apad,asplit[v][k];'
f+=f'[1]aresample=48000,aformat=channel_layouts=stereo,volume={vol},afade=t=in:d=0.6,afade=t=out:st={D-1.4}:d=1.4[m0];[m0][k]sidechaincompress=threshold=0.03:ratio=5:attack=30:release=450[m];'
f+=f'[2]aresample=48000,asplit={len(S)}'+''.join(f'[w{i}]' for i in range(len(S)))+';'+''.join(f'[w{i}]adelay={int(x*1000)}:all=1,volume=0.3[x{i}];' for i,x in enumerate(S))
f+='[3]aresample=48000,volume=0.45[b];'
f+='[v][m][b]'+''.join(f'[x{i}]' for i in range(len(S)))+f'amix=inputs={3+len(S)}:normalize=0:duration=longest,atrim=0:{D},loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[o]'
sp.run(['ffmpeg','-y','-v','error',*ins,'-filter_complex',f,'-map','[o]','-t',str(D),f'{ep}/mix.wav'],check=True)

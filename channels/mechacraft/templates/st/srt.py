import sys,ep,lib
def ts(x):
    ms=int(round(x*1000));return f'{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}'
S=lib.subs();open(sys.argv[1],'w').write('\n'.join(f'{i+1}\n{ts(a)} --> {ts(b)}\n{x}\n' for i,(a,b,x) in enumerate(S)))
for a,b,x in S:print(f'{a:.1f} {x}')

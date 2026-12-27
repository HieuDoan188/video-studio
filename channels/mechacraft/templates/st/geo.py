"""Hinh hoc dung chung (khoi xoay, khoi dun, ong, hop). Truc may = z.
Ban goc trong kit MechaCraft con co parts()/extra() cho hop so hanh tinh, tua bin gio, banh xe dap
(series cu); repo chi giu phan dung chung ma series robot can."""
import numpy as np,math
import mapbox_earcut as ec
from g2 import ext
pi=math.pi;M=.1;ZS,ZP,ZR=18,27,72;RC=M*(ZS+ZP)/2
def _tri(pos,nrm):return np.hstack([np.asarray(pos,'f4').reshape(-1,3),np.asarray(nrm,'f4').reshape(-1,3)])
def cat(*a):return np.vstack(a)
def move(v,x=0,y=0,z=0):
    v=v.copy();v[:,:3]+=np.array([x,y,z],'f4');return v
def rotz(v,a):
    c,s=math.cos(a),math.sin(a);R=np.array([[c,-s,0],[s,c,0],[0,0,1]],'f4');v=v.copy();v[:,:3]=v[:,:3]@R.T;v[:,3:]=v[:,3:]@R.T;return v
def rot(v,axis,a):
    c,s=math.cos(a),math.sin(a);R={'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[axis];R=np.array(R,'f4')
    v=v.copy();v[:,:3]=v[:,:3]@R.T;v[:,3:]=v[:,3:]@R.T;return v
def circ(r,n=72,cx=0,cy=0):return [(cx+r*math.cos(2*pi*i/n),cy+r*math.sin(2*pi*i/n)) for i in range(n)]
def _area(p):
    x,y=p[:,0],p[:,1];return .5*np.sum(x*np.roll(y,-1)-y*np.roll(x,-1))
def extrude(outer,holes,z0,z1,bev=.018,crease=38):
    """da giac co lo -> khoi day, vat mep nho"""
    out=[];rings=[]
    for i,p in enumerate([outer]+list(holes)):
        p=np.array(p,'f8')
        if (_area(p)>0)!=(i==0):p=p[::-1]
        d=np.roll(p,-1,0)-p;L=np.linalg.norm(d,axis=1);p=p[L>1e-7];d=np.roll(p,-1,0)-p;d/=np.linalg.norm(d,axis=1)[:,None]
        n=np.stack([d[:,1],-d[:,0]],1);np_=np.roll(n,1,0);m=n+np_;m/=np.maximum(np.linalg.norm(m,axis=1),1e-6)[:,None]
        k=1/np.maximum((m*n).sum(1),.55);q=p-m*(bev*k)[:,None];rings.append(q)
        sm=(n*np_).sum(1)>math.cos(math.radians(crease))
        na=np.where(sm[:,None],m,n);nb=np.where(np.roll(sm,-1)[:,None],np.roll(m,-1,0),n)
        p2=np.roll(p,-1,0);q2=np.roll(q,-1,0);N=len(p);Z=lambda a,z:np.column_stack([a,np.full(N,z)])
        def quad(a,b,c,dd,n1,n2,nz):
            n1=np.column_stack([n1*(1 if nz==0 else .7),np.full(N,nz*.7)]);n2=np.column_stack([n2*(1 if nz==0 else .7),np.full(N,nz*.7)])
            P=np.stack([a,b,c,a,c,dd],1).reshape(-1,3);Q=np.stack([n1,n2,n2,n1,n2,n1],1).reshape(-1,3);out.append(_tri(P,Q))
        quad(Z(p,z0+bev),Z(p2,z0+bev),Z(p2,z1-bev),Z(p,z1-bev),na,nb,0)
        quad(Z(p,z1-bev),Z(p2,z1-bev),Z(q2,z1),Z(q,z1),na,nb,1);quad(Z(q,z0),Z(q2,z0),Z(p2,z0+bev),Z(p,z0+bev),na,nb,-1)
    V=np.vstack(rings);idx=ec.triangulate_float64(V,np.cumsum([len(r) for r in rings]).astype('u4')).reshape(-1,3)
    T=V[idx];e1,e2=T[:,1]-T[:,0],T[:,2]-T[:,0];ar=e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0];T=np.where((ar<0)[:,None,None],T[:,::-1],T)
    for z,s in((z1,1),(z0,-1)):
        t=T if s>0 else T[:,::-1];P=np.concatenate([t,np.full(t.shape[:2]+(1,),z)],2).reshape(-1,3);out.append(_tri(P,np.tile([0,0,s],(len(P),1))))
    return np.vstack(out)
def lathe(prof,n=96,a0=0,a1=2*pi,crease=35):
    """prof: [(r,z)] di nguoc chieu kim dong ho trong mat phang (r,z) -> mat ngoai ben phai huong di"""
    p=np.array(prof,'f8');full=abs(a1-a0-2*pi)<1e-6;d=p[1:]-p[:-1];d/=np.maximum(np.linalg.norm(d,axis=1),1e-9)[:,None];nn=np.stack([d[:,1],-d[:,0]],1);out=[];closed=np.allclose(p[0],p[-1])
    A=np.linspace(a0,a1,n+1);C,S=np.cos(A),np.sin(A);cc=math.cos(math.radians(crease))
    for i in range(len(d)):
        def sn(j,own):
            if 0<=j<len(d) or closed:
                o=nn[j%len(d)]
                if (o*own).sum()>cc:
                    s=o+own;return s/np.linalg.norm(s)
            return own
        n0=sn(i-1,nn[i]);n1=sn(i+1,nn[i]);r0,z0=p[i];r1,z1=p[i+1]
        def pt(r,z,k):return np.stack([r*C[k],r*S[k],np.full(len(k),z)],1)
        def nm(m,k):return np.stack([m[0]*C[k],m[0]*S[k],np.full(len(k),m[1])],1)
        k=np.arange(n);a,b,c,e=pt(r0,z0,k),pt(r0,z0,k+1),pt(r1,z1,k+1),pt(r1,z1,k)
        P=np.stack([a,b,c,a,c,e],1).reshape(-1,3);Q=np.stack([nm(n0,k),nm(n0,k+1),nm(n1,k+1),nm(n0,k),nm(n1,k+1),nm(n1,k)],1).reshape(-1,3);out.append(_tri(P,Q))
    if not full:
        idx=ec.triangulate_float64(p[:-1] if closed else p,np.array([len(p)-(1 if closed else 0)],'u4')).reshape(-1,3);T=p[idx]
        for a,s in((a0,-1),(a1,1)):
            P=np.stack([T[...,0]*math.cos(a),T[...,0]*math.sin(a),T[...,1]],-1).reshape(-1,3);out.append(_tri(P,np.tile([-math.sin(a)*s,math.cos(a)*s,0],(len(P),1))))
    return np.vstack(out)
def tube(ri,ro,z0,z1,b=.02,**k):
    return lathe([(ri+b,z0),(ro-b,z0),(ro,z0+b),(ro,z1-b),(ro-b,z1),(ri+b,z1),(ri,z1-b),(ri,z0+b),(ri+b,z0)],**k)
def cyl(r,z0,z1,b=.02,n=48):return lathe([(0,z0),(r-b,z0),(r,z0+b),(r,z1-b),(r-b,z1),(0,z1)],n=n)
def ball(r,n=20):return lathe([(r*math.sin(pi*i/12),-r*math.cos(pi*i/12)) for i in range(13)],n=n,crease=60)
def bolt(r,L):  # dau luc giac chim, huong +z
    h=r*1.7;hx=[(r*.95*math.cos(pi/3*i),r*.95*math.sin(pi/3*i)) for i in range(6)]
    return cat(extrude(circ(h,32),[hx],0,r*1.7,.015),cyl(r,-L,.01,n=20),move(extrude(hx,[],.01,r*.5,.0001),0,0,0))
def box(x,y,z,b=.03):return extrude([(-x/2,-y/2),(x/2,-y/2),(x/2,y/2),(-x/2,y/2)],[],-z/2,z/2,b)
def polar(m,n,r,a0=0):return np.vstack([rotz(move(m,r),a0+2*pi*i/n) for i in range(n)])

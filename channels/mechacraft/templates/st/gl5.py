"""Bo dung canh ten lua. Don vi met; moi canh duoc thu phong de may quay luon cach diem nhin 20 don vi."""
import moderngl,numpy as np,math
from gl3base import norm,look,persp,ortho,QV,AO,BL,FN
BOW='''uniform vec4 bow;vec3 bend(vec3 p){float t=clamp((p.z-bow.z)/max(bow.w,.001),0.,1.);p.xy+=bow.xy*sin(3.14159*t);return p;}
'''
CUTF='''
uniform float cut,ca,lvl;
void clipit(vec3 q){if(q.z>lvl)discard;if(cut>.001){float d=atan(q.y,q.x)-ca;d=abs(mod(d+3.14159265,6.2831853)-3.14159265);if(d<cut)discard;}}'''
VS='''#version 330
in vec3 p;in vec3 n;uniform mat4 VP,Mo,LVP;uniform mat3 NM;out vec3 wp,wn;out vec4 lp;out vec3 op;
uniform vec4 bow;vec3 bend(vec3 p){float t=clamp((p.z-bow.z)/max(bow.w,.001),0.,1.);p.xy+=bow.xy*sin(3.14159*t);return p;}
void main(){vec4 w=Mo*vec4(bend(p),1);wp=w.xyz;wn=NM*n;lp=LVP*w;op=p;gl_Position=VP*w;}'''
FS='''#version 330
in vec3 wp,wn;in vec4 lp;in vec3 op;out vec4 o;
uniform vec3 eye,col,L,hic;uniform float rough,metal,hi,dim,alpha,tm,day,S,glow,per,cnt;uniform int mt;uniform vec3 org,fogc;uniform vec2 kk,res;uniform sampler2DShadow sm;
'''+CUTF+'''
float h1(float x){return fract(sin(x*127.1)*43758.5);}
float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
float bx(vec3 R,vec3 D,vec3 U,vec2 s,float k){float d=dot(R,D);if(d<=0.02)return 0.;vec3 V=cross(D,U);vec2 q=abs(vec2(dot(R,U),dot(R,V))/d)-s;return (1.-smoothstep(-k,k,q.x))*(1.-smoothstep(-k,k,q.y));}
vec3 env(vec3 R,float r){float k=.06+r*.9;float g=smoothstep(-.7,.9,R.y);vec3 c=mix(vec3(.02,.035,.07),vec3(.20,.26,.36),g);
 float a=1./(1.+2.2*r);
 c+=a*vec3(3.3,3.1,2.8)*bx(R,normalize(vec3(-.55,.75,.55)),normalize(vec3(.8,.1,.6)),vec2(.55,.3),k);
 c+=a*vec3(1.3,1.7,2.3)*bx(R,normalize(vec3(.95,.15,.25)),vec3(0,1,0),vec2(2.2,.14),k);
 c+=a*vec3(1.1,1.4,1.8)*bx(R,normalize(vec3(-.9,.1,.5)),vec3(0,1,0),vec2(2.2,.10),k);
 c+=a*vec3(1.2,1.25,1.3)*bx(R,normalize(vec3(.1,.25,1.)),vec3(1,0,0),vec2(1.3,.12),k)*.6;
 c+=a*vec3(.9,1.2,1.7)*bx(R,normalize(vec3(.2,.5,-1.)),vec3(1,0,0),vec2(.9,.2),k);
 vec3 dd=mix(vec3(.16,.17,.18),mix(vec3(.75,.88,1.),vec3(.22,.42,.75),smoothstep(0.,.8,R.y)),smoothstep(-.05,.05,R.y));dd+=vec3(2.6,2.4,2.0)*bx(R,normalize(vec3(-.45,.8,.55)),vec3(1,0,0),vec2(.25,.25),k);
 return mix(c,dd*.66,day*.8);}
float sh(vec3 N){vec3 q=lp.xyz*.5+.5;if(q.z>1.||any(lessThan(q.xy,vec2(0)))||any(greaterThan(q.xy,vec2(1))))return 1.;float b=.0012+.003*(1.-max(dot(N,L),0.));float s=0.;
 const float k=1.3/2048.;s=texture(sm,vec3(q.xy+vec2(-k,-k),q.z-b))+texture(sm,vec3(q.xy+vec2(k,-k),q.z-b))+texture(sm,vec3(q.xy+vec2(-k,k),q.z-b))+texture(sm,vec3(q.xy+k,q.z-b));return s*.25;}
float hexe(vec2 p,out vec2 id){vec2 r=vec2(1.,1.7320508),h=r*.5;vec2 a=mod(p,r)-h,b=mod(p-h,r)-h;vec2 g=dot(a,a)<dot(b,b)?a:b;id=p-g;g=abs(g);return .5-max(g.x,dot(g,r*.5));}
void main(){
 clipit(op);vec3 N=normalize(wn),V=normalize(eye-wp);
 if(mt==7){float nv=abs(dot(N,V)),t=clamp(-op.z,0.,1.);float e=pow(nv,1.6)*pow(1.-t,1.25)*smoothstep(0.,.02,t+.012);
  float d=.72+.5*pow(.5+.5*cos(t*rough*6.283),3.)*(1.-t);float n=.75+.5*ns(vec2(atan(op.y,op.x)*3.,t*9.-tm*13.));
  vec3 c=mix(col,hic,smoothstep(.05,.75,t));o=vec4(c*e*d*n*alpha,1);return;}
 if(mt==8){float w=max(dot(N,L*0.+normalize(hic)),0.);float n=.6+.7*ns(vec2(op.x*.6+op.z*.35,op.z*.5-tm*9.));o=vec4(col*pow(w,.9)*n*alpha*(.35+.9*pow(1.-abs(dot(N,V)),1.4)),1);return;}
 if(mt==9){o=vec4(col*alpha,1);return;}
 if(dot(N,V)<0.)N=-N;
 float nv=max(dot(N,V),.001),s=sh(N);vec3 c;
 if(mt==6){float n=ns(op.xy*3.+rough*7.)*.5+ns(op.yz*6.+rough*3.)*.5;float l=.45+.55*max(dot(N,L),0.)+.25*N.y;c=col*(l+.25*n)+hic*glow*max(0.,-N.y+.4);o=vec4(c,alpha*smoothstep(.05,.75,nv)*(.65+.5*n));return;}
 if(mt==5){vec2 m=wp.xz/S+org.xz;float d=length(wp.xz)/20.,dm=length(m);vec2 fw=fwidth(m);vec3 st=vec3(.022,.055,.105),dy=vec3(.23,.25,.22)*(.85+.3*ns(m*.05))*(.9+.2*ns(m*.9));dy=mix(vec3(.32,.33,.34)*(.9+.15*ns(m*.4)),dy,smoothstep(60.,75.,dm));
  for(int i=0;i<2;i++){float gs=i==0?10.:2.;vec2 g=abs(fract(m/gs-.5)-.5)*gs;float ln=max(1.-smoothstep(0.,fw.x*1.2+.02,g.x),1.-smoothstep(0.,fw.y*1.2+.02,g.y));ln*=1.-smoothstep(.12,.5,max(fw.x,fw.y)/gs*2.);st+=ln*vec3(.03,.075,.12)*exp(-d*1.)*(i==0?1.:.4);}
  st+=vec3(.02,.045,.08)*exp(-d*d*2.4);st*=mix(.42,1.,s);dy*=mix(.45,1.,s)*vec3(1.05,1.,.92);dy+=hic*glow*exp(-dm*dm*.0012);
  vec2 q=(gl_FragCoord.xy/res*2.-1.)*kk;vec3 sk=fogc*(1.+1.3*exp(-dot(q,q)*9.))+vec3(.006,.016,.032)*(1.-abs(normalize(wp-eye).y));
  c=mix(mix(sk,st,exp(-d*d*.75)),mix(vec3(.42,.60,.83),dy,exp(-d*d*.045)),day);o=vec4(c,1);return;}
 vec3 C=col;float ro=rough,me=metal;vec3 em=vec3(0);
 float an=atan(op.y,op.x);vec2 uv=vec2(an*4.5,op.z);float fz=fwidth(op.z);
 if(mt==1||mt==2){float k=floor(op.z/1.83),v=h1(k+3.);C*=.90+.14*v;ro+=.10*(v-.5)+.05*ns(vec2(uv.x*1.5,op.z*.7));float g=abs(fract(op.z/1.83+.5)-.5)*1.83;float ln=(1.-smoothstep(.015,.03+fz*1.3,g))*clamp(.10/max(fz,.02),.0,1.);C*=1.-.45*ln;}
 if(mt==2&&op.y<.25){vec2 id;float e=hexe(uv/.42,id),w=length(fwidth(uv))/.42;float q=smoothstep(.02,.05+w,e);q=mix(q,.93,smoothstep(.35,1.2,w));float r=h2(floor(id*4.+.5));
  C=vec3(.044,.047,.056)*(.75+.6*r)*q;ro=.42+.2*r;me=.15;}
 if(mt==3){float f=fract(op.z/per+tm*.9);em=col*smoothstep(.35,.5,f)*smoothstep(.95,.6,f)*.9*glow;}
 if(mt==10){float a=an*cnt/6.2831853,fw=fwidth(a);fw=min(fw,1.);float s=fract(a)-.5,w=1.-smoothstep(.22,.75,fw);C*=mix(.90,.12+.92*sqrt(max(0.,1.-3.7*s*s)),w);N=normalize(N+vec3(-sin(an),0.,-cos(an))*s*1.5*w*(dot(wn,V)<0.?-1.:1.));nv=max(dot(N,V),.001);float f=fract(op.z/per-tm*.55);em=hic*glow*smoothstep(.2,.5,f)*smoothstep(.95,.6,f);}
 if(mt==12){float q=exp(-max(op.x,0.)/per);em=mix(vec3(1.5,.22,.03),vec3(2.6,1.25,.45),clamp(glow-1.,0.,1.))*min(glow,1.6)*q*(.85+.3*ns(op.yz*1.3+vec2(0.,tm*1.2)));C=mix(C,C*vec3(1.,.55,.4),q*min(glow,1.));}
 if(mt==13){float q=1.-clamp((length(op.xy)-cnt)/(per-cnt),0.,1.);vec3 hc=mix(vec3(.05,.35,.9),mix(vec3(.95,.75,.10),vec3(1.5,.12,.03),smoothstep(.45,.95,q*glow)),smoothstep(.05,.5,q*glow));C=mix(C,hc,min(1.,glow*1.5)*.85);em=hc*.35*min(1.,glow);me=mix(me,.2,min(1.,glow));}
 if(mt==14){float q=clamp((op.z-per)/(cnt-per),0.,1.);vec3 hc=mix(vec3(.05,.55,1.),mix(vec3(.55,.5,.5),vec3(1.4,.30,.04),smoothstep(.4,.9,q)),smoothstep(.1,.5,q));C=mix(C,hc,min(1.,glow)*.8);em=hc*.45*min(1.,glow);}
 if(mt==15){float q=smoothstep(per,cnt,op.z)*min(1.,glow);C=mix(C,vec3(.22,.02,.01),q*.95);em=vec3(.42,.02,.0)*q*(.5+.5*q);me=mix(me,.0,q);ro=mix(ro,.75,q);}
    if(mt==4){vec2 g=vec2(abs(N.x)>.5?op.z:op.x,op.y);g=vec2((abs(wn.x)>.5*length(wn)?op.y:op.x)/2.6,op.z/3.1);vec2 f=abs(fract(g)-.5);float w=length(fwidth(g));float q=(1.-smoothstep(.30,.36+w,f.x))*(1.-smoothstep(.26,.32+w,f.y))*step(abs(N.y),.5);C=mix(C,vec3(.10,.16,.24)+.12*step(.75,h2(floor(g)))*vec3(1.,.8,.5),q);ro=mix(ro,.15,q);}
 vec3 F0=mix(vec3(.045),C,me);vec3 R=reflect(-V,N);
 vec3 F=F0+(max(vec3(1.-ro),F0)-F0)*pow(1.-nv,5.);
 vec3 sp=env(R,ro)*F*mix(.55,1.,s);
 vec3 irr=mix(mix(vec3(.05,.07,.11),vec3(.24,.29,.37),N.y*.5+.5),mix(vec3(.20,.20,.20),vec3(.45,.55,.7),N.y*.5+.5),day)+max(dot(N,L),0.)*s*vec3(1.25,1.18,1.05)+max(dot(N,normalize(vec3(.9,.2,.6))),0.)*vec3(.14,.2,.3);
 vec3 H=normalize(L+V);float a2=pow(ro,4.)+.002;float nh=max(dot(N,H),0.);float D=a2/(3.14*pow(nh*nh*(a2-1.)+1.,2.));
 c=C*(1.-me*.80)*irr+sp*1.08+F*min(D,12.)*max(dot(N,L),0.)*s*.22+em;
 if(glow>0.&&mt!=3&&mt!=10&&mt!=12&&mt!=13&&mt!=14&&mt!=15)c+=vec3(1.6,.42,.08)*glow;
 float gl=dot(c,vec3(.3,.6,.1));c=mix(c,mix(vec3(gl),vec3(.10,.17,.27),.6)*.36,dim);
 c+=hic*hi*(.10+.9*pow(1.-nv,2.2));
 float al=mix(alpha,min(1.,alpha+.75*pow(1.-nv,2.)),step(alpha,.985));o=vec4(c,al);}'''
SKY='''#version 330
in vec2 u;out vec4 o;uniform vec3 X,Y,Z;uniform vec2 k;uniform float day,spc,tm,grd;uniform vec3 fogc;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){return ns(p)*.5+ns(p*2.1+3.)*.27+ns(p*4.3+7.)*.15+ns(p*9.+1.)*.08;}
void main(){vec2 q=(u*2.-1.)*k;vec3 d=normalize(X*q.x+Y*q.y-Z);
 vec3 st=fogc*(1.+1.3*exp(-dot(q,q)*9.))+vec3(.006,.016,.032)*(1.-abs(d.y));
 float y=d.y;vec3 dy=mix(vec3(.42,.60,.83),vec3(.07,.20,.50),smoothstep(-.02,.50,y));
 if(y>.0){vec2 c=d.xz/(y+.12)*1.2;float f=smoothstep(.52,.8,fb(c+tm*.004));dy=mix(dy,vec3(.92,.95,1.),f*.5*smoothstep(.04,.3,y));}
 if(y<0.){vec2 c=d.xz/(-y+.10)*1.5;float f=smoothstep(.45,.75,fb(c));vec3 g=mix(vec3(.08,.22,.38),vec3(.85,.9,.95),f*.7);dy=mix(dy,g,smoothstep(.0,-.25,y)*(1.-grd));}
 float hz=-.30;vec3 sp=vec3(.002,.005,.012);vec2 a=vec2(atan(d.z,d.x)*70.,y*75.);vec2 i=floor(a);float r=h(i);vec2 f=fract(a)-.5-.6*(vec2(h(i+7.),h(i+9.))-.5);if(r>.955)sp+=vec3(.9,.95,1.)*smoothstep(.14,.0,length(f))*(.3+.9*h(i+3.));
 float e=y-hz;if(e<0.){vec2 c=d.xz/(-y-.12)*1.1;c.x+=tm*.02;float cl=smoothstep(.42,.75,fb(c*1.6));sp=mix(vec3(.02,.09,.22),vec3(.55,.62,.70),cl)*(.35+.65*smoothstep(0.,-.3,e));sp=mix(vec3(.25,.55,1.),sp,smoothstep(0.,-.09,e));}
 else sp+=vec3(.18,.45,1.)*exp(-e*28.)*.9;
 o=vec4(mix(mix(st,dy,day),sp,spc),1);}'''
CP='''#version 330
in vec2 u;out vec4 o;uniform sampler2D t;void main(){o=vec4(texture(t,u).rgb,1);}'''
AB='''#version 330
in vec2 u;out float o;uniform sampler2D ao;uniform vec2 px;void main(){float a=0.;for(int i=-1;i<=2;i++)for(int j=-1;j<=2;j++)a+=texture(ao,u+(vec2(i,j)-.5)*px).r;o=a/16.;}'''
FN2=FN.replace("float a=0.;for(int i=-1;i<=2;i++)for(int j=-1;j<=2;j++)a+=texture(ao,u+(vec2(i,j)-.5)*px).r;a/=16.;","float a=texture(ao,u).r;")
assert FN2!=FN
FOG=(.012,.032,.066)
def nmat(m):
    if abs(np.linalg.det(m[:3,:3]))<1e-12:return np.eye(3)
    q=np.linalg.inv(m[:3,:3]).T;return q/abs(np.linalg.det(q))**(1/3)
class R:
    def __init__(s,W=1920,H=1080,ms=4):
        s.W,s.H=W,H;c=s.c=moderngl.create_context(standalone=True,backend='egl');s.pz=c.program(vertex_shader='#version 330\nin vec3 p;uniform mat4 VP,Mo;out vec3 op;'+BOW+'void main(){vec4 w=Mo*vec4(bend(p),1);op=p;gl_Position=VP*w;}',fragment_shader='#version 330\nin vec3 op;out vec4 o;'+CUTF+'void main(){clipit(op);o=vec4(0);}');s.pc={}
        s.sp=c.program(vertex_shader='#version 330\nin vec3 p;uniform mat4 M;out vec3 op;'+BOW+'void main(){op=p;gl_Position=M*vec4(bend(p),1);}',fragment_shader='#version 330\nin vec3 op;'+CUTF+'void main(){clipit(op);}')
        s.st=c.depth_texture((2048,2048));s.st.compare_func='<=';s.st.filter=(c.LINEAR,c.LINEAR);s.sf=c.framebuffer(depth_attachment=s.st)
        s.mf=c.framebuffer([c.renderbuffer((W,H),4,samples=ms,dtype='f2')],c.depth_renderbuffer((W,H),samples=ms))
        s.ct=c.texture((W,H),4,dtype='f2');s.dt=c.depth_texture((W,H));s.dt.compare_func='';s.rf=c.framebuffer([s.ct],s.dt)
        def tex(w,h,k,d):t=c.texture((w,h),k,dtype=d);t.repeat_x=t.repeat_y=False;return t,c.framebuffer([t])
        s.at,s.af=tex(W//2,H//2,1,'f1');s.at2,s.af2=tex(W//2,H//2,1,'f1');s.kt,s.kf=tex(W//2,H//2,4,'f2');s.b1,s.bf1=tex(W//4,H//4,4,'f2');s.b2,s.bf2=tex(W//4,H//4,4,'f2');s.ot,s.of=tex(W,H,4,'f1')
        q=c.buffer(np.array([-1,-1,3,-1,-1,3],'f4').tobytes());s.q={k:c.vertex_array(c.program(vertex_shader=QV,fragment_shader=f),[(q,'2f','p')]) for k,f in dict(ao=AO,bl=BL,fn=FN2,sky=SKY,cp=CP,ab=AB).items()}
        s.m={};s.L=norm((-.45,.8,.55));s.add('_floor',np.array([[-140,0,-140,0,1,0],[-140,0,140,0,1,0],[140,0,140,0,1,0],[-140,0,-140,0,1,0],[140,0,140,0,1,0],[140,0,-140,0,1,0]],'f4'))
    def add(s,n,v):
        u,ix=np.unique(np.round(v.astype('f4'),5),axis=0,return_inverse=True);b=s.c.buffer(u.astype('f4').tobytes());e=s.c.buffer(ix.reshape(-1).astype('u4').tobytes());s.vb=getattr(s,'vb',{});s.vb[n]=(b,e);s.va=getattr(s,'va',{});s.m[n]=(None,s.c.vertex_array(s.sp,[(b,'3f 12x','p')],e),None,s.c.vertex_array(s.pz,[(b,'3f 12x','p')],e))
    def set(s,p,**k):
        for a,b in k.items():
            if a in p:p[a].value=tuple(b) if hasattr(b,'__len__') else b
    def mat(s,p,n,m):
        if n in p:p[n].write(m.T.astype('f4').tobytes())
    def draw(s,items,eye,tgt,fov=30,up=(0,1,0),floor=None,day=0.,spc=0.,tm=0.,fade=1.,rad=11.,pad=0.,noao=False):
        c=s.c;eye=np.asarray(eye,'f8');tgt=np.asarray(tgt,'f8');S=20/np.linalg.norm(eye-tgt);Q=np.diag([S,S,S,1.]);Q[:3,3]=-S*tgt;s.Q=Q
        e=S*(eye-tgt);V=look(e,(0,0,0),up);a=s.W/s.H;P=persp(fov,a);VP=P@V;L=s.L;LV=ortho(rad,1,70)@look(L*32,(0,0,0),(0,1,.01));s.VP=VP;t=math.tan(math.radians(fov)/2)
        items=[(n,Q@m,k) for n,m,k in items if k.get('alpha',1)>.01];op=[i for i in items if i[2].get('alpha',1)>.985 and i[2].get('mt',0) not in(6,7,8,9)]
        c.enable(c.DEPTH_TEST);c.disable(c.BLEND);s.sf.use();s.sf.clear(depth=1.)
        for n,m,k in items:
            if k.get('alpha',1)>.6 and k.get('mt',0) not in(6,7,8,9) and not k.get('nosh'):s.mat(s.sp,'M',LV@m);s.set(s.sp,cut=k.get('cut',0.),ca=k.get('ca',-math.pi/2),lvl=k.get('lvl',1e6),bow=k.get('bow',(0,0,0,1)));s.m[n][1].render()
        half=spc<.01;c.disable(c.DEPTH_TEST);s.mf.use();s.mf.clear(*FOG,1,depth=1.);q=s.q['sky']
        if half:s.kf.use()
        s.set(q.program,X=V[0,:3],Y=V[1,:3],Z=V[2,:3],k=(t*a,t),day=day,spc=spc,tm=tm,fogc=FOG,grd=0. if floor is None else 1.);q.render()
        if half:s.mf.use();s.kt.use(0);q=s.q['cp'];s.set(q.program,t=0);q.render()
        c.enable(c.DEPTH_TEST)
        s.st.use(0)
        s.fr=getattr(s,'fr',0)+1
        def prog(mt,cc):
            if (mt,cc) not in s.pc:
                f=FS.replace('uniform int mt;','const int mt=%d;'%mt);f=f if cc else f.replace(CUTF,'\nvoid clipit(vec3 q){}');s.pc[mt,cc]=[s.c.program(vertex_shader=VS,fragment_shader=f),0]
            q=s.pc[mt,cc];p=q[0]
            if q[1]==s.fr:return p
            q[1]=s.fr
            s.set(p,eye=e,L=L,sm=0,tm=tm,day=day,S=S,org=tgt,fogc=FOG,kk=(t*a,t),res=(s.W,s.H));s.mat(p,'VP',VP);s.mat(p,'LVP',LV)
            return p
        def go(n,m,k):
            cc=k.get('cut',0.)>.001 or k.get('lvl',1e6)<1e5;mt=k.get('mt',0);p=prog(mt,cc);s.mat(p,'Mo',m);s.mat(p,'NM',nmat(m))
            s.set(p,col=k.get('col',(1,1,1)),rough=k.get('rough',.3),metal=k.get('metal',1.),hi=k.get('hi',0.),hic=k.get('hic',(1,.6,.2)),dim=k.get('dim',0.),alpha=k.get('alpha',1.),glow=k.get('glow',0.),per=k.get('per',3.),cnt=k.get('cnt',1080.),mt=k.get('mt',0),cut=k.get('cut',0.),ca=k.get('ca',-math.pi/2),lvl=k.get('lvl',1e6),bow=k.get('bow',(0,0,0,1)));
            if (n,mt,cc) not in s.va:s.va[n,mt,cc]=s.c.vertex_array(p,[(s.vb[n][0],'3f 3f' if 'n' in p else '3f 12x',*(('p','n') if 'n' in p else ('p',)))],s.vb[n][1])
            s.va[n,mt,cc].render()
        s.mat(s.pz,'VP',VP)
        def pre(n,m,k):
            s.mat(s.pz,'Mo',m);s.set(s.pz,cut=k.get('cut',0.),ca=k.get('ca',-math.pi/2),lvl=k.get('lvl',1e6),bow=k.get('bow',(0,0,0,1)));s.m[n][3].render()
        if floor is not None:
            m=np.eye(4);m[1,3]=S*(floor-tgt[1]);go('_floor',m,dict(mt=5,glow=pad,hic=(1.,.45,.12)))
        ds=lambda i:np.linalg.norm(i[1][:3,3]-e)
        for i in sorted(op,key=lambda i:(i[2].get('cut',0.)>.001,ds(i))):go(*i)
        dist=lambda i:-np.linalg.norm(i[1][:3,3]-e)
        tr=sorted([i for i in items if i[2].get('mt',0)==6 or (i[2].get('alpha',1)<=.985 and i[2].get('mt',0) not in(7,8,9))],key=dist);ad=[i for i in items if i[2].get('mt',0) in(7,8,9)]
        c.enable(c.BLEND)
        for i in tr:
            if i[2].get('mt',0)==6:
                c.blend_func=c.SRC_ALPHA,c.ONE_MINUS_SRC_ALPHA;s.mf.depth_mask=False;c.enable(c.CULL_FACE);go(*i);c.disable(c.CULL_FACE);s.mf.depth_mask=True;continue
            pre(*i);c.blend_func=c.SRC_ALPHA,c.ONE_MINUS_SRC_ALPHA;c.depth_func='<=';go(*i);c.depth_func='<'
        c.blend_func=c.ONE,c.ONE;s.mf.depth_mask=False
        for i in ad:go(*i)
        s.mf.depth_mask=True;c.disable(c.BLEND)
        c.copy_framebuffer(s.rf,s.mf);c.disable(c.DEPTH_TEST)
        s.dt.use(0);s.af.use();q=s.q['ao'];s.set(q.program,dep=0,px=(1/s.W,1/s.H),n=.5,f=140.,kx=t*a,ky=t);q.render();s.at.use(0);s.af2.use();q=s.q['ab'];s.set(q.program,ao=0,px=(2/s.W,2/s.H));q.render()
        q=s.q['bl'];s.ct.use(0);s.bf1.use();s.set(q.program,t=0,d=(4/s.W,0),th=1.1);q.render();s.b1.use(0);s.bf2.use();s.set(q.program,d=(0,4/s.H),th=0.);q.render()
        s.of.use();f=s.q['fn'];s.ct.use(0);s.at2.use(1);s.b2.use(2);s.set(f.program,c=0,ao=1,bl=2,px=(2/s.W,2/s.H),fade=fade);f.render()
        d=np.frombuffer(s.of.read(components=4),'u1').reshape(s.H,s.W,4)[::-1];return d[...,[2,1,0,3]].copy()
    def proj(s,p):
        q=s.VP@s.Q@np.append(np.asarray(p,'f8'),1);return ((q[0]/q[3]*.5+.5)*s.W,(.5-q[1]/q[3]*.5)*s.H,q[3])

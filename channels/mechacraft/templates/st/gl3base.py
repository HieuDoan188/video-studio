import moderngl,numpy as np,math
def norm(v):v=np.asarray(v,'f8');return v/np.linalg.norm(v)
def look(e,t,up=(0,1,0)):
    f=norm(np.subtract(t,e));s=norm(np.cross(f,up));u=np.cross(s,f);m=np.eye(4);m[0,:3]=s;m[1,:3]=u;m[2,:3]=-f;m[:3,3]=-m[:3,:3]@np.asarray(e,'f8');return m
def persp(fov,a,n=.5,f=140):
    t=1/math.tan(math.radians(fov)/2);m=np.zeros((4,4));m[0,0]=t/a;m[1,1]=t;m[2,2]=(f+n)/(n-f);m[2,3]=2*f*n/(n-f);m[3,2]=-1;return m
def ortho(r,n,f):m=np.eye(4);m[0,0]=m[1,1]=1/r;m[2,2]=-2/(f-n);m[2,3]=-(f+n)/(f-n);return m
VS='''#version 330
in vec3 p;in vec3 n;uniform mat4 VP,Mo,LVP;out vec3 wp,wn;out vec4 lp;out vec3 op;
void main(){vec4 w=Mo*vec4(p,1);wp=w.xyz;wn=mat3(Mo)*n;lp=LVP*w;op=p;gl_Position=VP*w;}'''
FS='''#version 330
in vec3 wp,wn;in vec4 lp;in vec3 op;out vec4 o;
uniform vec3 eye,col,L,hic;uniform float rough,metal,hi,dim,alpha,isfloor;uniform sampler2DShadow sm;uniform vec3 fogc;
float box(vec3 R,vec3 D,vec3 U,vec2 s,float k){float d=dot(R,D);if(d<=0.02)return 0.;vec3 V=cross(D,U);vec2 q=abs(vec2(dot(R,U),dot(R,V))/d)-s;return (1.-smoothstep(-k,k,q.x))*(1.-smoothstep(-k,k,q.y));}
vec3 env(vec3 R,float r){float k=.06+r*.9;float g=smoothstep(-.7,.9,R.y);vec3 c=mix(vec3(.02,.035,.07),vec3(.20,.26,.36),g);
 float a=1./(1.+2.2*r);
 c+=a*vec3(3.3,3.1,2.8)*box(R,normalize(vec3(-.55,.75,.55)),normalize(vec3(.8,.1,.6)),vec2(.55,.3),k);
 c+=a*vec3(1.3,1.7,2.3)*box(R,normalize(vec3(.95,.25,.25)),vec3(0,1,0),vec2(.9,.14),k);
 c+=a*vec3(1.1,1.4,1.8)*box(R,normalize(vec3(-.9,.1,.5)),vec3(0,1,0),vec2(.9,.10),k);
 c+=a*vec3(1.2,1.25,1.3)*box(R,normalize(vec3(.1,.25,1.)),vec3(1,0,0),vec2(1.3,.12),k);
 c+=a*vec3(.9,1.2,1.7)*box(R,normalize(vec3(.2,.5,-1.)),vec3(1,0,0),vec2(.9,.2),k);return c;}
float sh(vec3 N){vec3 q=lp.xyz*.5+.5;if(q.z>1.||any(lessThan(q.xy,vec2(0)))||any(greaterThan(q.xy,vec2(1))))return 1.;float b=.0012+.003*(1.-max(dot(N,L),0.));float s=0.;
 for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)s+=texture(sm,vec3(q.xy+vec2(i,j)*1.6/2048.,q.z-b));return s/9.;}
void main(){vec3 N=normalize(wn),V=normalize(eye-wp);if(dot(N,V)<0.)N=-N;
 float nv=max(dot(N,V),.001),s=sh(N);vec3 c;
 if(isfloor>.5){float d=length(wp.xz);vec2 g=abs(fract(wp.xz/1.5-.5)-.5)*1.5;vec2 w=fwidth(wp.xz)*1.0;float ln=max(1.-smoothstep(0.,w.x+.012,g.x),1.-smoothstep(0.,w.y+.012,g.y));
  vec3 b=vec3(.022,.055,.105);b+=ln*vec3(.03,.075,.12)*exp(-d*.05);b*=mix(.42,1.,s);b+=vec3(.02,.045,.08)*exp(-d*d*.006);c=mix(fogc,b,exp(-d*d*.0014));o=vec4(c,1);return;}
 vec3 F0=mix(vec3(.045),col,metal);vec3 R=reflect(-V,N);
 vec3 F=F0+(max(vec3(1.-rough),F0)-F0)*pow(1.-nv,5.);
 vec3 sp=env(R,rough)*F*mix(.55,1.,s);
 vec3 irr=mix(vec3(.05,.07,.11),vec3(.24,.29,.37),N.y*.5+.5)+max(dot(N,L),0.)*s*vec3(1.25,1.18,1.05)+max(dot(N,normalize(vec3(.9,.2,.6))),0.)*vec3(.14,.2,.3);
 vec3 H=normalize(L+V);float a2=pow(rough,4.)+.002;float nh=max(dot(N,H),0.);float D=a2/(3.14*pow(nh*nh*(a2-1.)+1.,2.));
 c=col*(1.-metal*.80)*irr+sp*1.08+F*min(D,12.)*max(dot(N,L),0.)*s*.22;
 float gl=dot(c,vec3(.3,.6,.1));c=mix(c,mix(vec3(gl),vec3(.10,.17,.27),.6)*.36,dim);
 c+=hic*hi*(.10+.9*pow(1.-nv,2.2));
 float al=mix(alpha,min(1.,alpha+.75*pow(1.-nv,2.)),step(alpha,.985));o=vec4(c,al);}'''
QV='''#version 330
in vec2 p;out vec2 u;void main(){u=p*.5+.5;gl_Position=vec4(p,0,1);}'''
AO='''#version 330
in vec2 u;out float o;uniform sampler2D dep;uniform vec2 px;uniform float n,f,kx,ky;
float z(vec2 q){float d=texture(dep,q).r*2.-1.;return 2.*n*f/(f+n-d*(f-n));}
vec3 pos(vec2 q){float d=z(q);return vec3((q*2.-1.)*vec2(kx,ky)*d,d);}
void main(){vec3 P=pos(u);if(P.z>70.){o=1.;return;}vec3 a=pos(u+vec2(px.x,0))-P,a2=P-pos(u-vec2(px.x,0)),b=pos(u+vec2(0,px.y))-P,b2=P-pos(u-vec2(0,px.y));
 if(abs(a2.z)<abs(a.z))a=a2;if(abs(b2.z)<abs(b.z))b=b2;vec3 N=normalize(cross(b,a));if(N.z>0.)N=-N;
 float r=.55,s=0.;float ph=fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))))*6.28;
 for(int i=0;i<12;i++){float t=(float(i)+.5)/12.;float an=ph+float(i)*2.4;vec2 of=vec2(cos(an),sin(an))*sqrt(t)*r/P.z/vec2(kx,ky)*.5;vec3 v=pos(u+of)-P;float l=length(v);s+=max(0.,dot(v/l,N)-.12)*smoothstep(1.6*r,.3*r,l);}
 o=clamp(1.-s/12.*2.3,0.,1.);}'''
BL='''#version 330
in vec2 u;out vec4 o;uniform sampler2D t;uniform vec2 d;uniform float th;void main(){vec3 s=vec3(0);float w=0.;for(int i=-6;i<=6;i++){float g=exp(-float(i*i)/14.);vec3 c=texture(t,u+d*float(i)).rgb;s+=g*max(c-th,0.);w+=g;}o=vec4(s/w,1);}'''
FN='''#version 330
in vec2 u;out vec4 o;uniform sampler2D c,ao,bl;uniform vec2 px;uniform float fade;
vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
void main(){float a=0.;for(int i=-1;i<=2;i++)for(int j=-1;j<=2;j++)a+=texture(ao,u+(vec2(i,j)-.5)*px).r;a/=16.;vec3 x=texture(c,u).rgb*mix(.25,1.,a)+texture(bl,u).rgb*.35;
 x=aces(x*1.02);x=pow(x,vec3(1./2.2));vec2 q=u-.5;x*=1.-dot(q,q)*.55;x+=(fract(sin(dot(gl_FragCoord.xy,vec2(12.9,78.2)))*43758.5)-.5)/255.;o=vec4(x*fade,1);}'''
FOG=(.012,.032,.066)
class R:
    def __init__(s,W=1920,H=1080,ms=4):
        s.W,s.H=W,H;c=s.c=moderngl.create_context(standalone=True,backend='egl');s.pr=c.program(vertex_shader=VS,fragment_shader=FS);s.sp=c.program(vertex_shader='#version 330\nin vec3 p;uniform mat4 M;void main(){gl_Position=M*vec4(p,1);}',fragment_shader='#version 330\nvoid main(){}')
        s.st=c.depth_texture((2048,2048));s.st.compare_func='<=';s.st.filter=(c.LINEAR,c.LINEAR);s.sf=c.framebuffer(depth_attachment=s.st)
        s.mf=c.framebuffer([c.renderbuffer((W,H),4,samples=ms,dtype='f2')],c.depth_renderbuffer((W,H),samples=ms))
        s.ct=c.texture((W,H),4,dtype='f2');s.dt=c.depth_texture((W,H));s.dt.compare_func='';s.rf=c.framebuffer([s.ct],s.dt)
        def tex(w,h,k,d):t=c.texture((w,h),k,dtype=d);t.repeat_x=t.repeat_y=False;return t,c.framebuffer([t])
        s.at,s.af=tex(W//2,H//2,1,'f1');s.b1,s.bf1=tex(W//4,H//4,4,'f2');s.b2,s.bf2=tex(W//4,H//4,4,'f2');s.ot,s.of=tex(W,H,4,'f1')
        q=c.buffer(np.array([-1,-1,3,-1,-1,3],'f4').tobytes());s.q={k:c.vertex_array(c.program(vertex_shader=QV,fragment_shader=f),[(q,'2f','p')]) for k,f in dict(ao=AO,bl=BL,fn=FN).items()}
        s.m={};s.L=norm((-.45,.8,.55))
    def add(s,n,v):
        b=s.c.buffer(v.astype('f4').tobytes());s.m[n]=(s.c.vertex_array(s.pr,[(b,'3f 3f','p','n')]),s.c.vertex_array(s.sp,[(b,'3f 12x','p')]))
    def set(s,p,**k):
        for a,b in k.items():
            if a in p:p[a].value=tuple(b) if hasattr(b,'__len__') else b
    def mat(s,p,n,m):
        if n in p:p[n].write(m.T.astype('f4').tobytes())
    def draw(s,items,eye,tgt,up,fov,center=(0,0,0),rad=7,floor=-5.2,fade=1.):
        """items: (mesh,Model4x4,dict(col,rough,metal,hi,hic,dim,alpha))"""
        c=s.c;V=look(eye,tgt,up);P=persp(fov,s.W/s.H);VP=P@V;L=s.L;LV=ortho(rad,1,70)@look(np.add(center,L*32),center,(0,1,.01))
        s.VP=VP;c.enable(c.DEPTH_TEST);c.disable(c.BLEND);s.sf.use();s.sf.clear(depth=1.)
        for n,m,k in items:
            if k.get('alpha',1)>.6:s.mat(s.sp,'M',LV@m);s.m[n][1].render()
        s.mf.use();s.mf.clear(*FOG,1,depth=1.);s.st.use(0);p=s.pr;s.set(p,eye=eye,L=L,fogc=FOG,sm=0);s.mat(p,'VP',VP);s.mat(p,'LVP',LV)
        if floor is not None:
            m=np.eye(4);m[1,3]=floor;s.mat(p,'Mo',m);s.set(p,isfloor=1.);s.m['floor'][0].render();s.set(p,isfloor=0.)
        op=[i for i in items if i[2].get('alpha',1)>.985];tr=sorted([i for i in items if .01<i[2].get('alpha',1)<=.985],key=lambda i:-np.linalg.norm(i[1][:3,3]-eye))
        def go(n,m,k):
            s.mat(p,'Mo',m);s.set(p,col=k['col'],rough=k.get('rough',.3),metal=k.get('metal',1.),hi=k.get('hi',0.),hic=k.get('hic',(1,.6,.2)),dim=k.get('dim',0.),alpha=k.get('alpha',1.));s.m[n][0].render()
        for i in op:go(*i)
        if tr:
            c.enable(c.BLEND);c.blend_func=c.SRC_ALPHA,c.ONE_MINUS_SRC_ALPHA
            for i in tr:
                c.blend_func=c.ZERO,c.ONE;go(*i);c.blend_func=c.SRC_ALPHA,c.ONE_MINUS_SRC_ALPHA;c.depth_func='<=';go(*i);c.depth_func='<'
            c.disable(c.BLEND)
        c.copy_framebuffer(s.rf,s.mf);c.disable(c.DEPTH_TEST)
        s.dt.use(0);s.af.use();a=s.q['ao'];t=math.tan(math.radians(fov)/2);s.set(a.program,dep=0,px=(1/s.W,1/s.H),n=.5,f=140.,kx=t*s.W/s.H,ky=t);a.render()
        b=s.q['bl'];s.ct.use(0);s.bf1.use();s.set(b.program,t=0,d=(4/s.W,0),th=1.1);b.render();s.b1.use(0);s.bf2.use();s.set(b.program,d=(0,4/s.H),th=0.);b.render()
        s.of.use();f=s.q['fn'];s.ct.use(0);s.at.use(1);s.b2.use(2);s.set(f.program,c=0,ao=1,bl=2,px=(2/s.W,2/s.H),fade=fade);f.render()
        d=np.frombuffer(s.of.read(components=4),'u1').reshape(s.H,s.W,4)[::-1];return d[...,[2,1,0,3]].copy()
    def proj(s,p):
        q=s.VP@np.append(np.asarray(p,'f8'),1);return ((q[0]/q[3]*.5+.5)*s.W,(.5-q[1]/q[3]*.5)*s.H,q[3])

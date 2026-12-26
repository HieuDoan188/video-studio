// lib3.js — phong cách "mô hình giấy 3D" (chủ kênh chốt 26/12/2026). Gọi await kit3() đầu setup().
import {THREE,T,OFF,scene,camera,sun,hemi,cl,lerp,ss,pop,M,mesh,box,cyl,sph,group,tex,sky,shadowBox,rnd,seed} from '/engine.js';
import {V,limb} from '/lib.js';
import {TTFLoader} from 'three/addons/loaders/TTFLoader.js';
import {Font} from 'three/addons/loaders/FontLoader.js';
import {TextGeometry} from 'three/addons/geometries/TextGeometry.js';
const PI=Math.PI;let font,paper;export const K={};
export const P=(c,x={})=>M(c,{roughness:.85,bumpMap:paper,bumpScale:.6,...x});
export const ext=(s,d,b=.04)=>new THREE.ExtrudeGeometry(s,{depth:d,bevelEnabled:true,bevelSize:b,bevelThickness:b,bevelSegments:3,curveSegments:16});
export function rr(w,h,r){const s=new THREE.Shape(),x=-w/2,y=-h/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.absarc(x+w-r,y+r,r,-Math.PI/2,0);s.lineTo(x+w,y+h-r);s.absarc(x+w-r,y+h-r,r,0,Math.PI/2);s.lineTo(x+r,y+h);s.absarc(x+r,y+h-r,r,Math.PI/2,Math.PI);s.lineTo(x,y+r);s.absarc(x+r,y+r,r,Math.PI,Math.PI*1.5);return s}
export const slab=(w,h,d,c,p,par,r=.35)=>mesh(ext(rr(w,h,r),d),P(c),p,par);
export function txt(s,size,c,p,par,d=.1,fit=99){const g=new TextGeometry(s,{font,size,depth:d,curveSegments:6,bevelEnabled:true,bevelSize:.012,bevelThickness:.02,bevelSegments:2});g.computeBoundingBox();const b=g.boundingBox;g.translate(-(b.min.x+b.max.x)/2,-size*.36,0);const m=mesh(g,M(c,{roughness:.6}),p,par);const k=Math.min(1,fit/(b.max.x-b.min.x));m.scale.set(k,k,1);return m}
export function leaf(l,w,c,par){const s=new THREE.Shape();s.moveTo(0,0);s.quadraticCurveTo(w,l*.45,0,l);s.quadraticCurveTo(-w,l*.45,0,0);const m=mesh(ext(s,.05,.03),P(c),null,par);return m}

// thanh nối hai điểm, cập nhật mỗi khung (tay, dây); mesh trụ cao 1
export const setL=(m,a,b)=>{const d=b.clone().sub(a),l=d.length();m.position.copy(a).addScaledVector(d,.5);m.quaternion.setFromUnitVectors(V(0,1,0),d.normalize());m.scale.set(1,l,1)};
function featherGeo(){const s=new THREE.Shape();s.moveTo(0,-.12);s.bezierCurveTo(.2,.08,.27,.6,.03,1.08);s.bezierCurveTo(-.2,.8,-.25,.2,0,-.12);const g=new THREE.ExtrudeGeometry(s,{depth:.015,bevelEnabled:true,bevelSize:.012,bevelThickness:.012,bevelSegments:1,curveSegments:10});const p=g.attributes.position;for(let i=0;i<p.count;i++)p.setZ(i,p.getZ(i)+.22*p.getY(i)**2);g.computeVertexNormals();return g}
export function feather(par){const g=group(null,par);mesh(K.fg,K.wm,null,g);const q=limb([0,-.38,.01],[0,.45,.075],.016,.012,M('#d9b25c'),g);return g}

// nét mặt: vui | lo | buon | ngac ; f.set('lo'), f.blink(t), f.talk(độ há 0..1)
export function face(b,{y=0,z=.54,k=1,x=0,mood='vui',brow=1,mouth=1}={}){const g=group([x,y,z],b),dk=M('#201a18',{roughness:.2}),f={g,eyes:[],br:[],mo:{}};
 for(const s of [-1,1]){const e=sph(.075*k,dk,[s*.22*k,0,0],g);e.scale.set(1,1.3,.6);f.eyes.push(e);sph(.024*k,M('#fff',{emissive:'#fff',emissiveIntensity:.6}),[s*.22*k+.025*k,.04*k,.045*k],g);const c=sph(.1*k,M('#f0957f'),[s*.37*k,-.15*k,-.07*k],g);c.scale.set(1,.65,.35);
  if(brow){const q=group([s*.22*k,.17*k,.01*k],g);limb([-.075*k,0,0],[.075*k,0,0],.017*k,.017*k,dk,q);q.s=s;f.br.push(q)}}
 if(mouth){const r=M('#a8332f');const arc=(R,up)=>{const a=mesh(new THREE.TorusGeometry(R*k,.02*k,8,18,PI),r,[0,(up?-.15:-.21)*k,.02*k],g);if(up)a.rotation.z=PI;return a};f.mo.vui=arc(.085,1);f.mo.lo=arc(.06,0);f.mo.buon=arc(.085,0);const n=sph(.06*k,M('#6b1f1f'),[0,-.18*k,.01*k],g);n.scale.set(.85,1.1,.4);f.mo.ngac=n;const t=sph(.075*k,M('#6b1f1f'),[0,-.18*k,.01*k],g);t.scale.z=.4;f.mo.noi=t}
 f.set=m=>{f.m=m;for(const q in f.mo)f.mo[q].visible=q==m;const h={vui:[0,0],lo:[.42,.03],buon:[.3,0],ngac:[0,.07]}[m]||[0,0];f.br.forEach(q=>{q.rotation.z=-q.s*h[0];q.position.y=(.17+h[1])*k})};
 f.blink=(t,p=2.6)=>{const c=t%p;f.eyes.forEach(e=>e.scale.y=c>p-.13?.12:f.m=='ngac'?1.55:1.3)};
 f.talk=v=>{if(!f.mo.noi)return;const on=v>.02;f.mo.noi.visible=on;if(f.mo[f.m])f.mo[f.m].visible=!on;f.mo.noi.scale.set(.9+.2*(1-v),.25+.85*v,.4)};f.set(mood);return f}
// độ há miệng theo mốc từng chữ của câu i (nhép miệng gần đúng, không theo âm)
export function mouth(t,i){const w=T.raw.lines[i]?.words.find(w=>t>=w.t+OFF&&t<w.t+w.d+OFF);if(!w)return 0;const u=(t-OFF-w.t)/w.d;return .35+.65*Math.sin(PI*u)}
// ---- nhân vật: g.o giữ các bộ phận cử động
export function horse(par){const g=group([0,3,0],par),o=g.o={},c=P('#a8623a'),d=P('#8c4d2c'),mn=P('#3a2520');
 const b=mesh(new THREE.SphereGeometry(1,40,28),c,null,g);b.scale.set(1.95,.98,.86);const ch=sph(.95,c,[1.15,.1,0],g);ch.scale.set(.95,1.02,.86);const rp=sph(.98,c,[-1.15,.1,0],g);rp.scale.set(.95,1,.88);
 const nk=group([1.6,.45,0],g);o.nk=nk;limb([0,-.2,0],[.95,1.45,0],.68,.4,c,nk);sph(.42,c,[.95,1.45,0],nk);limb([.9,1.5,0],[1.85,.95,0],.42,.29,c,nk);const mz=sph(.32,P('#e9c9a2'),[1.88,.92,0],nk);mz.scale.set(1.05,.9,.95);
 for(const s of [-1,1]){const e=group([.78,1.8,s*.2],nk);const l=leaf(.52,.2,'#a8623a',e);l.rotation.set(s*.2,PI/2,0);e.rotation.z=.1;const ey=sph(.085,M('#1b1412',{roughness:.15}),[1.27,1.42,s*.33],nk);ey.scale.set(1,1.3,.6);sph(.03,M('#fff',{emissive:'#fff',emissiveIntensity:.5}),[1.3,1.47,s*.385],nk);sph(.04,M('#6b3a2a'),[2.1,.98,s*.18],nk);
  limb([1.62,1.12,s*.35],[-.1,1.0,s*.55],.03,.03,M('#c8322b'),nk)}
 const br=mesh(new THREE.TorusGeometry(.35,.045,8,28),M('#c8322b'),[1.6,1.1,0],nk);br.rotation.set(0,PI/2,0);br.rotation.order='ZYX';br.rotation.z=-.52;
 o.mane=[];for(let i=0;i<8;i++){const u=i/7,e=group([lerp(-.35,.72,u),lerp(.45,1.95,u),0],nk);for(const z of [-.1,.1]){const l=leaf(.95,.28,'#3a2520',e);l.position.z=z;l.rotation.y=.2*Math.sign(z)}o.mane.push(e)}
 o.tail=[];for(let i=0;i<5;i++){const e=group([-2.0,.4,(i-2)*.09],g);const l=leaf(2.1-.12*Math.abs(i-2),.36,'#3a2520',e);o.tail.push(e)}
 o.legs=[];for(const [x,z,ph] of [[1.25,.42,0],[1.25,-.42,.7],[-1.25,.42,3.3],[-1.25,-.42,4.0]]){const h=group([x,-.35,z],g);limb([0,.1,0],[0,-1.15,0],.4,.2,z>0?c:d,h);const k=group([0,-1.15,0],h);sph(.2,z>0?c:d,[0,0,0],k);limb([0,0,0],[0,-1.05,0],.18,.14,z>0?c:d,k);cyl(.17,.23,.26,mn,[0,-1.15,0],k);o.legs.push([h,k,ph,x>0])}
 // yên
 const y=mesh(new THREE.SphereGeometry(1,36,20,0,PI*2,0,PI*.42),P('#c8322b'),[-.05,.12,0],g);y.scale.set(1.35,1.0,.95);const y2=mesh(new THREE.SphereGeometry(1,36,20,0,PI*2,0,PI*.47),P('#e8b53c'),[-.05,.07,0],g);y2.scale.set(1.42,1.0,.92);return g}

// phi ngựa: st = quãng đường đã đi, trả về pha bước
export function gallop(h,st,y0=3.12){const o=h.o,ph=st/4.3*PI*2;h.position.y=y0+.2*Math.sin(ph+.6);h.rotation.z=.07*Math.sin(ph-.5);o.legs.forEach(([a,k,p])=>{const q=ph+p;a.rotation.z=.12+.82*Math.sin(q);k.rotation.z=-(.15+.75*Math.max(0,Math.cos(q)))});o.nk.rotation.z=-.12+.09*Math.sin(ph+1.6);o.mane.forEach((e,i)=>e.rotation.z=1.15+.22*Math.sin(ph-i*.5));o.tail.forEach((e,i)=>e.rotation.z=1.75+(i-2)*.07+.22*Math.sin(ph-i*.35));return ph}
export function robe(par,c,h,r0,r1){const p=[];for(let i=0;i<=14;i++){const u=i/14;p.push(new THREE.Vector2(lerp(r1,r0,Math.pow(u,.7)),u*h))}p.push(new THREE.Vector2(0,h+.05));return mesh(new THREE.LatheGeometry(p,36),P(c,{side:2}),null,par)}
export function king(par){const g=group([.72,.72,0],par),o=g.o={};g.rotation.y=.72;const sk=P('#e2b084');robe(g,'#b5442c',1.55,.36,.82);const bt=mesh(new THREE.TorusGeometry(.5,.07,8,32),M('#e8b53c'),[0,.72,0],g);bt.rotation.x=PI/2;
 const h=group([0,2.02,0],g);o.kh=h;sph(.6,sk,null,h);o.face=face(h,{y:.03,z:.53,brow:0,mouth:0});const hr=mesh(new THREE.SphereGeometry(.64,30,20,0,PI*2,0,PI*.5),M('#241a18'),[0,.04,-.05],h);hr.rotation.x=-.45;
 const bd=leaf(.62,.2,'#241a18',h);bd.position.set(0,-.24,.5);bd.rotation.x=PI-.12;for(const s of [-1,1]){const m=leaf(.28,.07,'#241a18',h);m.position.set(s*.03,-.17,.57);m.rotation.z=-s*1.9;const br=limb([s*.12,.2,.57],[s*.34,.24,.5],.03,.02,M('#241a18'),h)}
 const cr=mesh(new THREE.CylinderGeometry(.62,.6,.2,36,1,true),M('#e8b53c',{side:2,roughness:.4}),[0,.3,0],h);cr.rotation.x=-.12;for(let i=-3;i<=3;i++){const e=group([Math.sin(i*.35)*.6,.36,Math.cos(i*.35)*.6-.02],h);const l=leaf(.75-.07*Math.abs(i),.13,i%2?'#e8b53c':'#c8322b',e);e.rotation.set(-.1,i*.35,-i*.13)}
 for(const s of [-1,1]){limb([s*.4,1.3,0],[s*.62,.75,.5],.2,.16,P('#b5442c'),g);limb([s*.62,.75,.5],[s*.25,.6,.98],.12,.1,sk,g);sph(.14,sk,[s*.22,.6,1.02],g)}return g}
export function mychau(par,mood='lo'){const g=group([-.78,.7,.06],par);const o=g.o={};g.rotation.y=-.42;const sk=o.sk=P('#f4cfa6');robe(g,'#e88a9a',1.5,.32,.86);
 // áo lông ngỗng: từng hàng lông trắng
 const ck=group(null,g);o.ck=ck;const L=[];for(let r=0;r<6;r++){const u=r/5,R=lerp(.93,.4,u),y=lerp(.5,1.5,u),n=Math.round(lerp(19,11,u));for(let i=0;i<n;i++){const a=(i+(r%2)/2)/n*PI*2;if(Math.abs(Math.atan2(Math.sin(a),Math.cos(a)))<.3-.02*r)continue;L.push([Math.sin(a)*R,y,Math.cos(a)*R,a,u])}}
 const I=new THREE.InstancedMesh(K.fg,K.wm,L.length),m=new THREE.Matrix4(),e=new THREE.Euler(),q=new THREE.Quaternion();L.forEach(([x,y,z,a,u],i)=>{e.set(PI-.5+.1*rnd(),a+(rnd()-.5)*.2,(rnd()-.5)*.25,'YXZ');q.setFromEuler(e);const k=.66+.1*rnd();m.compose(V(x,y,z),q,V(k*1.05,k,k));I.setMatrixAt(i,m)});I.castShadow=I.receiveShadow=true;I.frustumCulled=false;ck.add(I);
 const cl2=mesh(new THREE.TorusGeometry(.36,.09,10,30),K.wm,[0,1.5,0],ck);cl2.rotation.x=PI/2;sph(.09,M('#e8b53c',{roughness:.35}),[0,1.43,.42],g);
 const h=group([0,2.05,0],g);o.mh=h;sph(.61,sk,null,h);o.face=face(h,{y:0,z:.545,k:1.08,mood});
 const hm=M('#1d1618',{roughness:.4});const cap=mesh(new THREE.SphereGeometry(.67,36,24,0,PI*2,0,PI*.52),hm,[0,.03,-.06],h);cap.rotation.x=-.5;const bk=sph(.62,hm,[0,-.05,-.17],h);bk.scale.set(1.02,1.05,.9);for(const s of [-1,1]){const l=limb([s*.52,.18,.22],[s*.57,-.5,.06],.12,.07,hm,h)}
 o.hair=[];for(let i=0;i<5;i++){const p=group([(i-2)*.17,-.2,-.55],h);const l=leaf(1.75,.3,'#1d1618',p);o.hair.push(p)}
 const bn=mesh(new THREE.TorusGeometry(.655,.05,8,44),M('#c8322b'),[0,.2,-.03],h);bn.rotation.x=PI/2-.32;sph(.085,M('#ffd766',{roughness:.3}),[0,.4,.58],h);sph(.27,hm,[0,.72,-.18],h);
 const cy=new THREE.CylinderGeometry(1,1,1,14);const md=(r,mt)=>{const x=mesh(cy.clone().scale(r,1,r),mt,null,g);return x};
 o.a1=md(.15,P('#e88a9a'));o.a2=md(.095,sk);o.el=sph(.15,P('#e88a9a'),null,g);o.hd=sph(.15,sk,null,g);
 limb([.42,1.25,.1],[.75,.8,.5],.16,.12,P('#e88a9a'),g);limb([.75,.8,.5],[.62,.55,.75],.1,.09,sk,g);sph(.13,sk,[.6,.52,.78],g);
 o.hf=feather(g);o.hf.scale.setScalar(.95);o.hf.visible=false;
 // tay phải đưa tới điểm p (toạ độ của g); tóc bay theo pha ph
 g.reach=p=>{const A=V(-.4,1.28,.12),e=A.clone().lerp(p,.5).add(V(-.3,-.12,.1));setL(o.a1,A,e);setL(o.a2,e,p);o.el.position.copy(e);o.hd.position.copy(p)};
 g.wind=(ph=0)=>o.hair.forEach((e,i)=>e.rotation.set(-2.35+.16*Math.sin(ph-i*.6),0,.55+(i-2)*.08));g.reach(V(-.62,.72,.85));g.wind();return g}
export function hatMam(par,mood='vui'){const g=group(null,par),o=g.o={};const b=group([0,0,1.1],g);o.b=b;const sk=P('#f3d9a4');
 const body=mesh(new THREE.SphereGeometry(1.5,40,30),sk,[0,0,0],b);body.scale.set(1,1.16,.85);
 const shirt=mesh(new THREE.SphereGeometry(1.53,40,20,0,Math.PI*2,Math.PI*.6,Math.PI*.4),P('#2b7a78'),null,b);shirt.scale.set(1,1.16,.87);
 o.face=face(b,{y:.32,z:1.2,k:2,mood});const hat=group([0,1.02,.05],b);const straw=tex(512,256,(c,w,h)=>{c.fillStyle='#e9d08d';c.fillRect(0,0,w,h);for(let y=0;y<h;y+=16){c.fillStyle='#c9a659';c.fillRect(0,y,w,3)}for(let x=0;x<w;x+=16){c.fillStyle='rgba(150,115,50,.28)';c.fillRect(x,0,2,h)}});
 mesh(new THREE.ConeGeometry(2.05,1.35,56,1,true),M('#fff',{map:straw,side:2,roughness:.9}),[0,.62,0],hat);hat.rotation.set(.24,0,.1);o.hat=hat;
 for(const s of [-1,1]){const p=group([0,1.22,0],hat);const l=leaf(1.05,.52,s>0?'#58a83f':'#77c052',p);p.rotation.z=s*-.75;(o.lv??=[]).push(p)}
 const mk=(s)=>{const a=group([s*1.3,-.35,.45],b);limb([0,0,0],[s*.55,.55,.2],.24,.2,P('#2b7a78'),a);limb([s*.55,.55,.2],[s*.75,1.25,.35],.17,.15,sk,a);sph(.25,sk,[s*.78,1.42,.38],a);return a};o.aL=mk(-1);o.aR=mk(1);
 limb([-.78,1.5,.38],[-.98,1.95,.45],.09,.075,sk,o.aL);return g}
export function stamp(s,c,w,p,rot,par){const g=group(p,par);slab(w,1.16,.12,c,[0,0,0],g,.24);slab(w-.22,.94,.05,'#fffaf0',[0,0,.14],g,.16);txt(s,.44,c,[0,0,.24],g,.06,w-.75);g.rotation.z=rot;return g}
export function hills(z,h,c,n,sd0,par,dir){seed(sd0);const s=new THREE.Shape(),A=rnd()*6,B=rnd()*6;s.moveTo(-130,-3);for(let x=-130;x<=130;x+=2)s.lineTo(x,h*(1-.98*ss(x,dir?120:45,dir?130:100))*(.62+.3*Math.sin(x*n+A)+.2*Math.sin(x*n*2.3+B)));s.lineTo(130,-3);const m=mesh(ext(s,.5,.1),P(c),null,par,false);if(dir){m.rotation.y=-PI/2;m.position.set(z,0,0)}else m.position.set(0,0,z);return m}

// ---- cảnh vật
export function palm(par,k=1){const g=group(null,par);limb([0,-.1,0],[.12,4.2,0],.16,.1,P('#8a6a48'),g);for(let j=0;j<9;j++){const q=group([.12,4.2,0],g);q.rotation.y=j/9*PI*2;const l=leaf(1.9,.3,j%2?'#5a9a48':'#478a44',q);l.rotation.x=j%3==0?.75:j%3==1?1.35:1.8}g.scale.setScalar(k);return g}
export function roundTree(par,k=1,c='#5f9a4a'){const g=group(null,par);limb([0,0,0],[0,2.2,0],.2,.13,P('#7a4e30'),g);for(const [x,y,q,R] of [[0,3.1,0,1.25],[-.95,2.6,.2,.85],[.95,2.7,-.1,.9]]){const l=mesh(new THREE.IcosahedronGeometry(R,2),P(c,{flatShading:true}),[x,y,q],g);l.scale.y=.85}g.scale.setScalar(k);return g}
export function tuft(par,k=1){const g=group(null,par);for(let j=0;j<5;j++){const p=group([(j-2)*.2,0,0],g);leaf(1+rnd()*.7,.2,['#5d8a3c','#7dab4a','#4a7a3a'][j%3],p);p.rotation.z=-(j-2)*.28}g.scale.setScalar(k);return g}
export function cloud(par,p,k=1,ry=0){const g=group(p,par);g.rotation.y=ry;g.scale.setScalar(k);const s=new THREE.Shape();s.moveTo(-2.4,0);s.absarc(-1.5,.35,.75,PI*1.1,PI*.35,true);s.absarc(0,.9,1.05,PI*.9,PI*.12,true);s.absarc(1.5,.4,.7,PI*.6,-PI*.2,true);s.lineTo(-2.4,0);mesh(ext(s,.12,.05),P('#fff4e2'),null,g,false);return g}
export function paperSun(par,p,k=6,ry=0,c1='#ffdca6',c2='#fff3cf'){const g=group(p,par);g.rotation.y=ry;for(const [r,c,d] of [[1.35,c1,0],[1,c2,.3]]){const m=mesh(new THREE.CylinderGeometry(r*k,r*k,.3,60),M(c,{emissive:c,emissiveIntensity:.45,fog:false}),[0,0,d],g,false);m.rotation.x=PI/2}return g}
// chữ nổi 3D gắn trước máy quay. L=[[chữ,cỡ,màu],...]; bật/tắt bằng show(g,t,a,b)
export function title3(L,y=2.6,fit=4.1,tag){const g=group([0,y,-12],camera);g.y0=y;let yy=(L.length-1)*.42;for(const [s,z,c] of L){txt(s,z,c,[0,yy,0],g,.17,fit);yy-=.84}if(tag){const q=group([0,(L.length-1)*.42+.66,0],g);slab(Math.max(1.7,tag.length*.2+.45),.42,.08,'#2b7a78',[0,0,0],q,.21);txt(tag,.21,'#fff6e2',[0,0,.12],q,.04)}g.traverse(m=>{m.castShadow=m.receiveShadow=false;if(m.material&&m.material.color)m.material.fog=false});return g}
export function show(g,t,a,b=1e9){const k=a<=0&&t<.3?1:pop(t,a,.42),f=1-ss(t,b-.25,b);g.visible=t>=a&&t<b;g.scale.setScalar(Math.max(.01,k*lerp(.6,1,f)));g.position.y=g.y0+(1-f)*2.5}
// ánh sáng + trời; gọi một lần trong setup() sau kit3()
export function stage({top='#3f6f9e',mid='#ffcf9e',bot='#d98f5e',fog=[60,190],r=19,ground='#7fa05a'}={}){sky(top,mid,bot,...fog)();scene.environmentIntensity=.55;sun.position.set(-9,17,15);sun.intensity=2.9;sun.color.set('#ffe6c4');sun.shadow.radius=5;shadowBox(r);hemi.intensity=.4;if(ground){const G=mesh(new THREE.PlaneGeometry(300,300),P(ground),[0,-.12,0],null,false);G.rotation.x=-PI/2}}
export async function kit3(){font=new Font(await new Promise((r,j)=>new TTFLoader().load('/m8.ttf',r,0,j)));
 paper=tex(256,256,(c,w,h)=>{c.fillStyle='#888';c.fillRect(0,0,w,h);for(let i=0;i<9000;i++){const v=100+rnd()*70|0;c.fillStyle=`rgb(${v},${v},${v})`;c.fillRect(rnd()*w,rnd()*h,1+rnd()*2,1+rnd()*2)}},[.35,.35]);paper.colorSpace=THREE.NoColorSpace;
 K.wm=M('#fffdf6',{roughness:.7,side:2,emissive:'#fff6e6',emissiveIntensity:.12});K.fg=featherGeo();scene.add(camera)}
export function strawberry(par){const g=group([0,0,0],par),pr=[[0,-1.75],[.22,-1.7],[.55,-1.42],[.95,-.85],[1.25,-.2],[1.36,.35],[1.25,.8],[.9,1.08],[.4,1.16],[0,1.15]];
 const cv=new THREE.SplineCurve(pr.map(p=>new THREE.Vector2(...p))).getPoints(50).map(p=>new THREE.Vector2(Math.max(0,p.x),p.y));
 mesh(new THREE.LatheGeometry(cv,56),new THREE.MeshPhysicalMaterial({color:'#dd2230',roughness:.38,clearcoat:.35,clearcoatRoughness:.4}),null,g);
 const N=[];for(let r=0;r<9;r++){const y=-1.4+r*.28;let i=cv.findIndex(p=>p.y>=y);const R=cv[i].x,n=Math.max(5,Math.round(R*11)),q=cv[Math.min(i+2,cv.length-1)],z=cv[i-2];const nx=q.y-z.y,ny=-(q.x-z.x);for(let k=0;k<n;k++)N.push([R,y,(k+r*.382)/n*Math.PI*2,nx,ny])}
 const I=new THREE.InstancedMesh(new THREE.SphereGeometry(1,10,8),M('#f6cf62',{roughness:.5}),N.length),m=new THREE.Matrix4(),qt=new THREE.Quaternion();N.forEach(([R,y,a,nx,ny],i)=>{const n=V(Math.cos(a)*nx,ny,Math.sin(a)*nx).normalize();qt.setFromUnitVectors(V(0,0,1),n);m.compose(V(Math.cos(a)*R,y,Math.sin(a)*R),qt,V(.045,.085,.03));I.setMatrixAt(i,m)});I.castShadow=true;g.add(I);
 for(let k=0;k<9;k++){const a=group([0,1.2,0],g);a.rotation.y=k/9*Math.PI*2;const l=leaf(1.45,.5,k%2?'#4f9a3a':'#3f8632',a);l.rotation.x=Math.PI/2-.02+(k%3)*.09}
 limb([0,1.1,0],[.15,1.75,0],.09,.07,M('#5fa544'),g);return g}
export function banana(par){const g=group([0,0,0],par),n=60,k=20,pos=[],idx=[],col=[];const C=new THREE.Color();
 for(let i=0;i<=n;i++){const u=i/n,a=lerp(-1.18,1.12,u),R=2.05,cx=Math.sin(a)*R,cy=-Math.cos(a)*R+1.35;let r=.56*Math.pow(Math.sin(Math.PI*cl(.06+u*.88)),.42);if(u>.87)r=lerp(r,.15,ss(u,.87,.95));if(u<.05)r=lerp(.13,r,ss(u,0,.05));
  for(let j=0;j<k;j++){const t=j/k*Math.PI*2,f=1+.055*Math.cos(5*t);const nx=Math.sin(a),ny=-Math.cos(a);pos.push(cx+nx*Math.cos(t)*r*f,cy+ny*Math.cos(t)*r*f,Math.sin(t)*r*f);C.set(u<.035?'#4a3520':'#f7c92c');if(u>.86)C.lerp(new THREE.Color('#a9b53a'),ss(u,.86,.97));if(u>.985)C.set('#5b4526');if(u>.05&&u<.86)C.lerp(new THREE.Color('#dba318'),.45*Math.pow(.5+.5*Math.cos(5*t),8));col.push(C.r,C.g,C.b)}}
 for(let i=0;i<n;i++)for(let j=0;j<k;j++){const a=i*k+j,b=i*k+(j+1)%k,c=a+k,d=b+k;idx.push(a,b,c,b,d,c)}
 const s=pos.length/3;for(const [r,u] of [[0,0],[n,1]]){const q=lerp(-1.18,1.12,u);pos.push(Math.sin(q)*2.05,-Math.cos(q)*2.05+1.35,0);col.push(.2,.13,.06);const e=pos.length/3-1;for(let j=0;j<k;j++)idx.push(e,r*k+j,r*k+(j+1)%k)}
 const G=new THREE.BufferGeometry();G.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));G.setAttribute('color',new THREE.Float32BufferAttribute(col,3));G.setIndex(idx);G.computeVertexNormals();mesh(G,M('#fff',{vertexColors:true,roughness:.5,side:2}),null,g);return g}

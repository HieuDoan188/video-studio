import {THREE,scene,camera,renderer,sun,hemi,cl,lerp,ss,pop,M,mesh,box,cyl,sph,group,tex,cam,sky,shadowBox,rnd,seed} from '/engine.js';
import {V,limb} from '/lib.js';
import {TTFLoader} from 'three/addons/loaders/TTFLoader.js';
import {Font} from 'three/addons/loaders/FontLoader.js';
import {TextGeometry} from 'three/addons/geometries/TextGeometry.js';
let font,paper,o={};
const P=(c,x={})=>M(c,{roughness:.85,bumpMap:paper,bumpScale:.6,...x});
function rr(w,h,r){const s=new THREE.Shape(),x=-w/2,y=-h/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.absarc(x+w-r,y+r,r,-Math.PI/2,0);s.lineTo(x+w,y+h-r);s.absarc(x+w-r,y+h-r,r,0,Math.PI/2);s.lineTo(x+r,y+h);s.absarc(x+r,y+h-r,r,Math.PI/2,Math.PI);s.lineTo(x,y+r);s.absarc(x+r,y+r,r,Math.PI,Math.PI*1.5);return s}
const ext=(s,d,b=.04)=>new THREE.ExtrudeGeometry(s,{depth:d,bevelEnabled:true,bevelSize:b,bevelThickness:b,bevelSegments:3,curveSegments:16});
const slab=(w,h,d,c,p,par,r=.35)=>mesh(ext(rr(w,h,r),d),P(c),p,par);
function txt(s,size,c,p,par,d=.1,fit=99){const g=new TextGeometry(s,{font,size,depth:d,curveSegments:6,bevelEnabled:true,bevelSize:.012,bevelThickness:.02,bevelSegments:2});g.computeBoundingBox();const b=g.boundingBox;g.translate(-(b.min.x+b.max.x)/2,-size*.36,0);const m=mesh(g,M(c,{roughness:.6}),p,par);const k=Math.min(1,fit/(b.max.x-b.min.x));m.scale.set(k,k,1);return m}
function leaf(l,w,c,par){const s=new THREE.Shape();s.moveTo(0,0);s.quadraticCurveTo(w,l*.45,0,l);s.quadraticCurveTo(-w,l*.45,0,0);const m=mesh(ext(s,.05,.03),P(c),null,par);return m}
const PI=Math.PI,VMAX=8.5;
// quãng đường: phi nhanh, chậm lại lúc cận cảnh
const N=600,SS=[0];const vel=t=>VMAX*(1-.72*(ss(t,1.15,1.6)-ss(t,2.55,2.95)));for(let i=1;i<=N;i++)SS.push(SS[i-1]+vel(i/100)*.01);
const S=t=>{const u=cl(t,0,5.99)*100,i=u|0;return lerp(SS[i],SS[i+1],u-i)};
const PL=[[.5,.4],[1.12,.4],[2.42,.95],[3.2,.42],[3.85,.42],[4.5,.42]]; // [lúc buông, thời gian bứt]
const setL=(m,a,b)=>{const d=b.clone().sub(a),l=d.length();m.position.copy(a).addScaledVector(d,.5);m.quaternion.setFromUnitVectors(V(0,1,0),d.normalize());m.scale.set(1,l,1)};
let fg;function featherGeo(){const s=new THREE.Shape();s.moveTo(0,-.12);s.bezierCurveTo(.2,.08,.27,.6,.03,1.08);s.bezierCurveTo(-.2,.8,-.25,.2,0,-.12);const g=new THREE.ExtrudeGeometry(s,{depth:.015,bevelEnabled:true,bevelSize:.012,bevelThickness:.012,bevelSegments:1,curveSegments:10});const p=g.attributes.position;for(let i=0;i<p.count;i++)p.setZ(i,p.getZ(i)+.22*p.getY(i)**2);g.computeVertexNormals();return g}
function feather(par){const g=group(null,par);mesh(fg,o.wm,null,g);const q=limb([0,-.38,.01],[0,.45,.075],.016,.012,M('#d9b25c'),g);return g}
function face(b,y,z,k=1,x=0){for(const s of [-1,1]){const e=sph(.075*k,M('#201a18',{roughness:.2}),[x+s*.22*k,y,z],b);e.scale.set(1,1.3,.6);(o.eyes??=[]).push(e);sph(.024*k,M('#fff',{emissive:'#fff',emissiveIntensity:.6}),[x+s*.22*k+.025,y+.04,z+.045],b);const c=sph(.1*k,M('#f0957f'),[x+s*.37*k,y-.15*k,z-.07],b);c.scale.set(1,.65,.35)}}
function horse(par){const g=group([0,3,0],par),c=P('#a8623a'),d=P('#8c4d2c'),mn=P('#3a2520');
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
function robe(par,c,h,r0,r1){const p=[];for(let i=0;i<=14;i++){const u=i/14;p.push(new THREE.Vector2(lerp(r1,r0,Math.pow(u,.7)),u*h))}p.push(new THREE.Vector2(0,h+.05));return mesh(new THREE.LatheGeometry(p,36),P(c,{side:2}),null,par)}
function king(par){const g=group([.72,.72,0],par);g.rotation.y=.72;const sk=P('#e2b084');robe(g,'#b5442c',1.55,.36,.82);const bt=mesh(new THREE.TorusGeometry(.5,.07,8,32),M('#e8b53c'),[0,.72,0],g);bt.rotation.x=PI/2;
 const h=group([0,2.02,0],g);o.kh=h;sph(.6,sk,null,h);face(h,.03,.53);const hr=mesh(new THREE.SphereGeometry(.64,30,20,0,PI*2,0,PI*.5),M('#241a18'),[0,.04,-.05],h);hr.rotation.x=-.45;
 const bd=leaf(.62,.2,'#241a18',h);bd.position.set(0,-.24,.5);bd.rotation.x=PI-.12;for(const s of [-1,1]){const m=leaf(.28,.07,'#241a18',h);m.position.set(s*.03,-.17,.57);m.rotation.z=-s*1.9;const br=limb([s*.12,.2,.57],[s*.34,.24,.5],.03,.02,M('#241a18'),h)}
 const cr=mesh(new THREE.CylinderGeometry(.62,.6,.2,36,1,true),M('#e8b53c',{side:2,roughness:.4}),[0,.3,0],h);cr.rotation.x=-.12;for(let i=-3;i<=3;i++){const e=group([Math.sin(i*.35)*.6,.36,Math.cos(i*.35)*.6-.02],h);const l=leaf(.75-.07*Math.abs(i),.13,i%2?'#e8b53c':'#c8322b',e);e.rotation.set(-.1,i*.35,-i*.13)}
 for(const s of [-1,1]){limb([s*.4,1.3,0],[s*.62,.75,.5],.2,.16,P('#b5442c'),g);limb([s*.62,.75,.5],[s*.25,.6,.98],.12,.1,sk,g);sph(.14,sk,[s*.22,.6,1.02],g)}return g}
function mychau(par){const g=group([-.78,.7,.06],par);g.rotation.y=-.42;o.mc=g;const sk=o.sk=P('#f4cfa6');robe(g,'#e88a9a',1.5,.32,.86);
 // áo lông ngỗng: từng hàng lông trắng
 const ck=group(null,g);o.ck=ck;const L=[];for(let r=0;r<6;r++){const u=r/5,R=lerp(.93,.4,u),y=lerp(.5,1.5,u),n=Math.round(lerp(19,11,u));for(let i=0;i<n;i++){const a=(i+(r%2)/2)/n*PI*2;if(Math.abs(Math.atan2(Math.sin(a),Math.cos(a)))<.3-.02*r)continue;L.push([Math.sin(a)*R,y,Math.cos(a)*R,a,u])}}
 const I=new THREE.InstancedMesh(fg,o.wm,L.length),m=new THREE.Matrix4(),e=new THREE.Euler(),q=new THREE.Quaternion();L.forEach(([x,y,z,a,u],i)=>{e.set(PI-.5+.1*rnd(),a+(rnd()-.5)*.2,(rnd()-.5)*.25,'YXZ');q.setFromEuler(e);const k=.66+.1*rnd();m.compose(V(x,y,z),q,V(k*1.05,k,k));I.setMatrixAt(i,m)});I.castShadow=I.receiveShadow=true;I.frustumCulled=false;ck.add(I);
 const cl2=mesh(new THREE.TorusGeometry(.36,.09,10,30),o.wm,[0,1.5,0],ck);cl2.rotation.x=PI/2;sph(.09,M('#e8b53c',{roughness:.35}),[0,1.43,.42],g);
 const h=group([0,2.05,0],g);o.mh=h;sph(.61,sk,null,h);face(h,0,.545,1.08);const mo=mesh(new THREE.TorusGeometry(.085,.022,8,18,PI),M('#b23b3b'),[0,-.17,.57],h);mo.rotation.z=PI;
 const hm=M('#1d1618',{roughness:.4});const cap=mesh(new THREE.SphereGeometry(.67,36,24,0,PI*2,0,PI*.52),hm,[0,.03,-.06],h);cap.rotation.x=-.5;const bk=sph(.62,hm,[0,-.05,-.17],h);bk.scale.set(1.02,1.05,.9);for(const s of [-1,1]){const l=limb([s*.52,.18,.22],[s*.57,-.5,.06],.12,.07,hm,h)}
 o.hair=[];for(let i=0;i<5;i++){const p=group([(i-2)*.17,-.2,-.55],h);const l=leaf(1.75,.3,'#1d1618',p);o.hair.push(p)}
 const bn=mesh(new THREE.TorusGeometry(.655,.05,8,44),M('#c8322b'),[0,.2,-.03],h);bn.rotation.x=PI/2-.32;sph(.085,M('#ffd766',{roughness:.3}),[0,.4,.58],h);sph(.27,hm,[0,.72,-.18],h);
 const cy=new THREE.CylinderGeometry(1,1,1,14);const md=(r,mt)=>{const x=mesh(cy.clone().scale(r,1,r),mt,null,g);return x};
 o.a1=md(.15,P('#e88a9a'));o.a2=md(.095,sk);o.el=sph(.15,P('#e88a9a'),null,g);o.hd=sph(.15,sk,null,g);
 limb([.42,1.25,.1],[.75,.8,.5],.16,.12,P('#e88a9a'),g);limb([.75,.8,.5],[.62,.55,.75],.1,.09,sk,g);sph(.13,sk,[.6,.52,.78],g);
 o.hf=feather(g);o.hf.scale.setScalar(.95);return g}
function hills(z,h,c,n,sd0,par,dir){seed(sd0);const s=new THREE.Shape(),A=rnd()*6,B=rnd()*6;s.moveTo(-130,-3);for(let x=-130;x<=130;x+=2)s.lineTo(x,h*(1-.98*ss(x,dir?120:45,dir?130:100))*(.62+.3*Math.sin(x*n+A)+.2*Math.sin(x*n*2.3+B)));s.lineTo(130,-3);const m=mesh(ext(s,.5,.1),P(c),null,par,false);if(dir){m.rotation.y=-PI/2;m.position.set(z,0,0)}else m.position.set(0,0,z);return m}
const tm={};
export async function setup(){seed(11);font=new Font(await new Promise((r,j)=>new TTFLoader().load('/m8.ttf',r,0,j)));
 paper=tex(256,256,(c,w,h)=>{c.fillStyle='#888';c.fillRect(0,0,w,h);for(let i=0;i<9000;i++){const v=100+rnd()*70|0;c.fillStyle=`rgb(${v},${v},${v})`;c.fillRect(rnd()*w,rnd()*h,1+rnd()*2,1+rnd()*2)}},[.35,.35]);paper.colorSpace=THREE.NoColorSpace;
 sky('#3f6f9e','#ffcf9e','#d98f5e',60,190)();scene.environmentIntensity=.55;
 sun.position.set(-9,17,15);sun.intensity=2.9;sun.color.set('#ffe6c4');sun.shadow.radius=5;shadowBox(19);hemi.intensity=.4;
 o.wm=M('#fffdf6',{roughness:.7,side:2,emissive:'#fff6e6',emissiveIntensity:.12});fg=featherGeo();
 const G=mesh(new THREE.PlaneGeometry(300,300),P('#7fa05a'),[0,-.12,0],null,false);G.rotation.x=-PI/2;
 const rt=tex(1024,256,(c,w,h)=>{c.fillStyle='#dcae78';c.fillRect(0,0,w,h);for(let i=0;i<900;i++){c.fillStyle=rnd()>.5?'rgba(140,90,50,.16)':'rgba(255,230,185,.22)';c.beginPath();c.ellipse(rnd()*w,rnd()*h,3+rnd()*16,1+rnd()*3,0,0,7);c.fill()}for(const y of [.36,.66]){c.fillStyle='rgba(150,98,55,.22)';c.fillRect(0,h*y,w,10)}},[10,1]);o.rt=rt;
 box(300,.12,6.2,M('#fff',{map:rt,roughness:.9}),[0,-.06,0],null,false);for(const s of [-1,1])box(300,.16,.28,P('#f3d9ab'),[0,-.04,s*3.2],null,false);
 hills(-17,5,'#5f8f6a',.11,3,null);hills(-26,9.5,'#4a7a78',.075,5,null);hills(-40,16,'#4d6a8c',.05,9,null);
 hills(66,8,'#5b8c86',.1,4,null,1);hills(84,15,'#5a7396',.07,8,null,1);
 const sn=(x,y,z,k,ry)=>{const g=group([x,y,z],null);g.rotation.y=ry;for(const [r,c,d] of [[1.35,'#ffdca6',0],[1,'#fff3cf',.3]]){const m=mesh(new THREE.CylinderGeometry(r*k,r*k,.3,60),M(c,{emissive:c,emissiveIntensity:.45,fog:false}),[0,0,d],g,false);m.rotation.x=PI/2}};sn(100,25,-14,9,-PI/2);
 const cs=(x,y,z,k,ry)=>{const g=group([x,y,z],null);g.rotation.y=ry;g.scale.setScalar(k);const s=new THREE.Shape();s.moveTo(-2.4,0);s.absarc(-1.5,.35,.75,PI*1.1,PI*.35,true);s.absarc(0,.9,1.05,PI*.9,PI*.12,true);s.absarc(1.5,.4,.7,PI*.6,-PI*.2,true);s.lineTo(-2.4,0);mesh(ext(s,.12,.05),P('#fff4e2'),null,g,false);return g};
 cs(-9,17,-30,1.6,0);cs(8,14,-28,1.2,0);cs(1,22,-34,2,0);cs(62,19,12,2.4,-PI/2);cs(60,27,-24,2.6,-PI/2);
 // cây giấy, bụi cỏ chạy lùi
 o.sc=[];seed(23);for(let i=0;i<46;i++){const s=i%3?-1:1,z=s<0?-(5+rnd()*9):5.5+rnd()*8;const g=group([0,-.1,z],null);const k=s>0&&z<9?.5:.8+rnd()*.7;g.scale.setScalar(k);
  if(k<.6||i%4==0){for(let j=0;j<5;j++){const p=group([(j-2)*.2,0,0],g);const l=leaf(1+rnd()*.7,.2,['#5d8a3c','#7dab4a','#4a7a3a'][j%3],p);p.rotation.z=-(j-2)*.28}}
  else{limb([0,0,0],[0,2.2,0],.2,.13,P('#7a4e30'),g);if(i%2){limb([0,2.1,0],[.12,4.2,0],.13,.1,P('#8a6a48'),g);for(let j=0;j<9;j++){const q=group([.12,4.2,0],g);q.rotation.y=j/9*PI*2;const l=leaf(1.9,.3,j%2?'#5a9a48':'#478a44',q);l.rotation.x=j%3==0?.75:j%3==1?1.35:1.8}}
   else{const c=['#5f9a4a','#79ab4c','#4a8a56'][rnd()*3|0];for(const [x,y,q,R] of [[0,3.1,0,1.25],[-.95,2.6,.2,.85],[.95,2.7,-.1,.9]]){const l=mesh(new THREE.IcosahedronGeometry(R,2),P(c,{flatShading:true}),[x,y,q],g);l.scale.y=.85}}}
  o.sc.push([g,rnd()*110])}
 o.r=group(null,null);o.h=horse(o.r);king(o.h);mychau(o.h);
 // lông đã rơi sẵn trên đường + lông đang bay
 seed(5);o.old=[];for(let i=0;i<62;i++){const f=feather(null);f.scale.setScalar(.95+rnd()*.35);f.rotation.set(-PI/2+.05,0,rnd()*6.3,'XYZ');f.position.y=.05;o.old.push([f,44-i*.95-rnd()*.6,(rnd()-.5)*3.6,rnd()*6])}
 o.fly=[];PL.forEach(([a],i)=>{for(let j=0;j<4;j++){const f=feather(null);f.scale.setScalar(j?.7+rnd()*.35:1.05);o.fly.push({f,a:a+j*.045,p:i,dx:j?-rnd()*1.3:-.2,z:(rnd()-.35)*2.6,ry:rnd()*6,d:1.05+rnd()*.55,s:rnd()*6})}});
 o.du=[];for(let i=0;i<14;i++){const m=sph(.3,M('#f3dcb6',{transparent:true,opacity:.8}),null,null,false);o.du.push([m,i/14,rnd()])}
 scene.add(camera);const T1=o.T1=group([0,3.35,-12],camera);const tg=group([0,1.02,0],T1);slab(1.7,.42,.08,'#2b7a78',[0,0,0],tg,.25);txt('CỔ TÍCH',.21,'#fff6e2',[0,0,.12],tg,.04);txt('Bứt lông ngỗng',.62,'#2a2228',[0,.38,0],T1,.16,4);txt('rắc dọc đường',.66,'#d42b2b',[0,-.42,0],T1,.18,4.1);
 const T2=o.T2=group([0,3.2,-12],camera);txt('Ai sẽ lần theo',.62,'#2a2228',[0,.4,0],T2,.16,3.9);txt('dấu lông này?',.72,'#d42b2b',[0,-.42,0],T2,.2,4.1);for(const g of [T1,T2])g.traverse(m=>{m.castShadow=m.receiveShadow=false;if(m.material&&m.material.color){m.material.fog=false}})}
const A=V(-.4,1.28,.12),C0=V(-.34,.78,.98),C1=V(-.62,1.0,1.2),C2=V(-1.45,1.75,.55),RS=V(-.62,.72,.85);
const hand=t=>{let p=RS.clone(),held=0;for(const [r,d] of PL){const a=r-d,b=r+.26;if(t<a||t>b)continue;const u=(t-a)/d;if(u<.3)p=RS.clone().lerp(C0,ss(u,0,.3));else if(u<.66){const q=ss(u,.3,.66);p=C0.clone().lerp(C1,q*.55+.06*Math.sin(u*70)*(d>.6?1:0));held=u>.6?1:.001}else if(u<=1){p=C0.clone().lerp(C1,.55).lerp(C2,ss(u,.66,1));held=1}else p=C2.clone().lerp(RS,ss(t,r+.02,b))}return [p,held]};
const mcW=(p)=>{o.r.updateMatrixWorld(true);return o.mc.localToWorld(p.clone())};
function pose(t){const st=S(t),ph=st/4.3*PI*2;o.h.position.y=3.12+.2*Math.sin(ph+.6);o.h.rotation.z=.07*Math.sin(ph-.5);
 o.legs.forEach(([h,k,p,f])=>{const q=ph+p;h.rotation.z=.12+.82*Math.sin(q);k.rotation.z=(f?-1:-1)*(.15+.75*Math.max(0,Math.cos(q)))});
 o.nk.rotation.z=-.12+.09*Math.sin(ph+1.6);o.mane.forEach((e,i)=>e.rotation.z=1.15+.22*Math.sin(ph*1.0-i*.5));o.tail.forEach((e,i)=>e.rotation.z=1.75+(i-2)*.07+.22*Math.sin(ph-i*.35));
 o.kh.rotation.x=.05*Math.sin(ph+1);const [p,held]=hand(t);const tug=held===.001?1:0;
 o.mh.rotation.set(.06+.05*Math.sin(ph+1.2)+.22*(ss(t,1.4,1.75)-ss(t,2.25,2.45)),-.12-.35*ss(t,2.4,2.65),.05*Math.sin(ph));o.hair.forEach((e,i)=>e.rotation.set(-2.35+.16*Math.sin(ph-i*.6),0,.55+(i-2)*.08));
 o.ck.rotation.z=.02*Math.sin(ph)+tug*.035*Math.sin(t*75);o.ck.scale.setScalar(1+tug*.012*Math.sin(t*75));
 const e=A.clone().lerp(p,.5).add(V(-.3,-.12,.1));setL(o.a1,A,e);setL(o.a2,e,p);o.el.position.copy(e);o.hd.position.copy(p);o.hf.visible=held>0;o.hf.position.copy(p).add(V(-.02,-.1,.1));o.hf.rotation.set(.1,.2,held==1?.7:2.7+.0);if(held!=1)o.hf.rotation.set(PI-.4,.1,0);
 return st}
export function frame(t){
 for(const q of o.fly)q.p0??=(pose(q.a),mcW(hand(q.a-1e-3)[0]));
 const st=pose(t);o.rt.offset.x=st/30;
 for(const [g,x] of o.sc)g.position.x=((x-st+45)%110+110)%110-45;
 for(const [f,x,z,q] of o.old){const d=-1.7-(x-st);f.visible=d>0;const u=cl(d/6.5),w=1-ss(u,.75,1);f.position.set(x-st,lerp(4.1,.06,u*u*(1.6-.6*u))+.5*Math.sin(u*PI),lerp(.2,z,ss(u,0,1))+.3*Math.sin(d*.8+q)*w);f.rotation.set(lerp(-PI/2,Math.sin(d*.7+q)*1.1,w),Math.sin(d*.5+q)*.9*w,q+d*.3*w)}
 for(const q of o.fly){const k=t-q.a;q.f.visible=k>=0;if(k<0)continue;const u=cl(k/q.d),y=lerp(q.p0.y,.06,u*u*(1.6-.6*u))+Math.sin(u*PI)*.55,w=1-ss(u,.8,1);q.f.position.set(q.p0.x+q.dx*ss(u,0,.5)-(st-S(q.a))*lerp(.8,1,u),y,lerp(q.p0.z,q.z,ss(u,0,1))+Math.sin(k*5+q.s)*.35*w);q.f.rotation.set(lerp(-PI/2,Math.sin(k*4+q.s)*1.1,w),Math.sin(k*3.3+q.s)*.9*w,q.ry+k*2.2*w)}
 for(const [m,a,b] of o.du){const u=((st/9+a)%1+1)%1;m.position.set(-1.2-u*4.6,.15+u*.9*b+.1,(b-.5)*1.6);m.scale.setScalar(.35+u*1.3);m.material.opacity=.75*(1-u)*Math.min(1,vel(t)/VMAX)}
 const bl=Math.abs(t-1.5)<.06||Math.abs(t-3.0)<.06?.12:1.3;o.eyes.forEach(e=>e.scale.y=bl);
 cam(t,[[0,0,4.4,19,.45,5.2,0,41],[1.05,-.6,4.8,18.4,.4,5.1,0,41],[1.7,-2.6,6.5,7.6,-1.15,5.2,.2,39],[2.5,-3.1,6.6,7.4,-1.35,5.2,.2,39],[3.5,-15.5,9,4.6,-1,3.7,-.3,46],[5,-17.5,8.2,3.2,-.6,3.8,-.3,46]]);
 const k1=1-ss(t,1.05,1.3);o.T1.visible=k1>0;o.T1.position.y=lerp(6,2.6,k1);const k2=pop(t,3.4,.45);o.T2.visible=t>3.4;o.T2.scale.setScalar(Math.max(.01,k2));o.T2.position.y=3.75}
export function over(t){}

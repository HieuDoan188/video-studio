import {THREE,scene,renderer,sun,hemi,cl,lerp,ss,pop,M,mesh,box,cyl,sph,group,tex,cam,sky,shadowBox,rnd,seed} from '/engine.js';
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
function strawberry(par){const g=group([0,0,0],par),pr=[[0,-1.75],[.22,-1.7],[.55,-1.42],[.95,-.85],[1.25,-.2],[1.36,.35],[1.25,.8],[.9,1.08],[.4,1.16],[0,1.15]];
 const cv=new THREE.SplineCurve(pr.map(p=>new THREE.Vector2(...p))).getPoints(50).map(p=>new THREE.Vector2(Math.max(0,p.x),p.y));
 mesh(new THREE.LatheGeometry(cv,56),new THREE.MeshPhysicalMaterial({color:'#dd2230',roughness:.38,clearcoat:.35,clearcoatRoughness:.4}),null,g);
 const N=[];for(let r=0;r<9;r++){const y=-1.4+r*.28;let i=cv.findIndex(p=>p.y>=y);const R=cv[i].x,n=Math.max(5,Math.round(R*11)),q=cv[Math.min(i+2,cv.length-1)],z=cv[i-2];const nx=q.y-z.y,ny=-(q.x-z.x);for(let k=0;k<n;k++)N.push([R,y,(k+r*.382)/n*Math.PI*2,nx,ny])}
 const I=new THREE.InstancedMesh(new THREE.SphereGeometry(1,10,8),M('#f6cf62',{roughness:.5}),N.length),m=new THREE.Matrix4(),qt=new THREE.Quaternion();N.forEach(([R,y,a,nx,ny],i)=>{const n=V(Math.cos(a)*nx,ny,Math.sin(a)*nx).normalize();qt.setFromUnitVectors(V(0,0,1),n);m.compose(V(Math.cos(a)*R,y,Math.sin(a)*R),qt,V(.045,.085,.03));I.setMatrixAt(i,m)});I.castShadow=true;g.add(I);
 for(let k=0;k<9;k++){const a=group([0,1.2,0],g);a.rotation.y=k/9*Math.PI*2;const l=leaf(1.45,.5,k%2?'#4f9a3a':'#3f8632',a);l.rotation.x=Math.PI/2-.02+(k%3)*.09}
 limb([0,1.1,0],[.15,1.75,0],.09,.07,M('#5fa544'),g);return g}
function banana(par){const g=group([0,0,0],par),n=60,k=20,pos=[],idx=[],col=[];const C=new THREE.Color();
 for(let i=0;i<=n;i++){const u=i/n,a=lerp(-1.18,1.12,u),R=2.05,cx=Math.sin(a)*R,cy=-Math.cos(a)*R+1.35;let r=.56*Math.pow(Math.sin(Math.PI*cl(.06+u*.88)),.42);if(u>.87)r=lerp(r,.15,ss(u,.87,.95));if(u<.05)r=lerp(.13,r,ss(u,0,.05));
  for(let j=0;j<k;j++){const t=j/k*Math.PI*2,f=1+.055*Math.cos(5*t);const nx=Math.sin(a),ny=-Math.cos(a);pos.push(cx+nx*Math.cos(t)*r*f,cy+ny*Math.cos(t)*r*f,Math.sin(t)*r*f);C.set(u<.035?'#4a3520':'#f7c92c');if(u>.86)C.lerp(new THREE.Color('#a9b53a'),ss(u,.86,.97));if(u>.985)C.set('#5b4526');if(u>.05&&u<.86)C.lerp(new THREE.Color('#dba318'),.45*Math.pow(.5+.5*Math.cos(5*t),8));col.push(C.r,C.g,C.b)}}
 for(let i=0;i<n;i++)for(let j=0;j<k;j++){const a=i*k+j,b=i*k+(j+1)%k,c=a+k,d=b+k;idx.push(a,b,c,b,d,c)}
 const s=pos.length/3;for(const [r,u] of [[0,0],[n,1]]){const q=lerp(-1.18,1.12,u);pos.push(Math.sin(q)*2.05,-Math.cos(q)*2.05+1.35,0);col.push(.2,.13,.06);const e=pos.length/3-1;for(let j=0;j<k;j++)idx.push(e,r*k+j,r*k+(j+1)%k)}
 const G=new THREE.BufferGeometry();G.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));G.setAttribute('color',new THREE.Float32BufferAttribute(col,3));G.setIndex(idx);G.computeVertexNormals();mesh(G,M('#fff',{vertexColors:true,roughness:.5,side:2}),null,g);return g}
function card(x,label,stripe){const g=group([x,.65,0],null);slab(4.85,6.3,.16,'#fff8ea',[0,0,.04],g);slab(4.4,5.85,.03,stripe,[0,0,.2],g,.22);
 const l=group([0,3.15,.3],g);slab(2.9,.72,.1,'#23212b',[0,0,0],l,.36);txt(label,.36,'#fff6e2',[0,0,.14],l,.05);return g}
function stamp(s,c,w,p,rot,par){const g=group(p,par);slab(w,1.16,.12,c,[0,0,0],g,.24);slab(w-.22,.94,.05,'#fffaf0',[0,0,.14],g,.16);txt(s,.44,c,[0,0,.24],g,.06,w-.75);g.rotation.z=rot;return g}
function mam(par){const g=group([3,-6.8,.2],par);const b=group([0,0,1.1],g);o.b=b;const sk=P('#f3d9a4');
 const body=mesh(new THREE.SphereGeometry(1.5,40,30),sk,[0,0,0],b);body.scale.set(1,1.16,.85);
 const shirt=mesh(new THREE.SphereGeometry(1.53,40,20,0,Math.PI*2,Math.PI*.6,Math.PI*.4),P('#2b7a78'),null,b);shirt.scale.set(1,1.16,.87);
 for(const s of [-1,1]){const e=sph(.15,M('#201a18',{roughness:.2}),[s*.5,.32,1.2],b);e.scale.set(1,1.25,.6);sph(.045,M('#fff',{emissive:'#fff',emissiveIntensity:.5}),[s*.5+.05,.4,1.29],b);const c=sph(.2,M('#f0a08a'),[s*.86,-.05,1.0],b);c.scale.set(1,.65,.3);(o.eyes??=[]).push(e)}
 const sm=mesh(new THREE.TorusGeometry(.24,.045,10,24,Math.PI),M('#5b2b22'),[0,.02,1.27],b);sm.rotation.z=Math.PI;
 const hat=group([0,1.02,.05],b);const straw=tex(512,256,(c,w,h)=>{c.fillStyle='#e9d08d';c.fillRect(0,0,w,h);for(let y=0;y<h;y+=16){c.fillStyle='#c9a659';c.fillRect(0,y,w,3)}for(let x=0;x<w;x+=16){c.fillStyle='rgba(150,115,50,.28)';c.fillRect(x,0,2,h)}});
 mesh(new THREE.ConeGeometry(2.05,1.35,56,1,true),M('#fff',{map:straw,side:2,roughness:.9}),[0,.62,0],hat);hat.rotation.set(.24,0,.1);o.hat=hat;
 for(const s of [-1,1]){const p=group([0,1.22,0],hat);const l=leaf(1.05,.52,s>0?'#58a83f':'#77c052',p);p.rotation.z=s*-.75;(o.lv??=[]).push(p)}
 const mk=(s)=>{const a=group([s*1.3,-.35,.45],b);limb([0,0,0],[s*.55,.55,.2],.24,.2,P('#2b7a78'),a);limb([s*.55,.55,.2],[s*.75,1.25,.35],.17,.15,sk,a);sph(.25,sk,[s*.78,1.42,.38],a);return a};o.aL=mk(-1);o.aR=mk(1);
 limb([-.78,1.5,.38],[-.98,1.95,.45],.09,.075,sk,o.aL);return g}
export async function setup(){seed(11);font=new Font(await new Promise((r,j)=>new TTFLoader().load('/m8.ttf',r,0,j)));
 paper=tex(256,256,(c,w,h)=>{c.fillStyle='#888';c.fillRect(0,0,w,h);for(let i=0;i<9000;i++){const v=100+rnd()*70|0;c.fillStyle=`rgb(${v},${v},${v})`;c.fillRect(rnd()*w,rnd()*h,1+rnd()*2,1+rnd()*2)}},[.35,.35]);paper.colorSpace=THREE.NoColorSpace;
 sky('#fff3df','#ffe3bd','#b98a5c')();scene.background=null;scene.environmentIntensity=.6;
 sun.position.set(-11,15,20);sun.intensity=3.1;sun.color.set('#fff0d8');sun.shadow.radius=5;renderer.shadowMap.type=THREE.PCFShadowMap;shadowBox(15);hemi.intensity=.35;
 // mặt bàn gỗ: từng tấm ván có khe thật
 const wood=k=>tex(256,2048,(c,w,h)=>{c.fillStyle=['#d7a86e','#cf9d62','#dcb07a','#c9965b'][k%4];c.fillRect(0,0,w,h);for(let i=0;i<70;i++){const x=rnd()*w,a=3+rnd()*9,f=rnd()*6;c.strokeStyle=rnd()>.35?`rgba(120,72,30,${.06+rnd()*.16})`:'rgba(255,225,175,.13)';c.lineWidth=1+rnd()*3;c.beginPath();for(let y=0;y<=h;y+=32)c.lineTo(x+Math.sin(y/260+f)*a,y);c.stroke()}if(k%3==0){const y=300+rnd()*1400;for(let r=26;r>2;r-=4){c.strokeStyle='rgba(105,60,25,.35)';c.lineWidth=2;c.beginPath();c.ellipse(128,y,r*.7,r*1.5,0,0,7);c.stroke()}}});
 for(let i=-7;i<=7;i++){const m=box(2.14,46,.5,M('#fff',{map:wood(i+7),roughness:.7}),[i*2.2,0,-.27-(i&1)*.03],null);m.castShadow=false}
 box(40,50,.1,'#5a3a1f',[0,0,-.6],null,false);
 o.tag=group([0,8.1,.05],null);slab(4.9,.66,.1,'#2b7a78',[0,0,0],o.tag,.33);txt('THỰC VẬT HỌC',.32,'#fff6e2',[0,0,.14],o.tag,.05);
 o.t1=txt('Quả nào mới là',.86,'#2a2228',[0,6.95,.06],null,.2);o.t2=txt('quả mọng?',1.12,'#d42b2b',[0,5.45,.06],null,.28);
 o.c1=card(-2.6,'DÂU TÂY','#ffd9d3');o.c2=card(2.6,'CHUỐI','#fdeeb2');
 o.s=strawberry(o.c1);o.n=banana(o.c2);
 o.s1=stamp('KHÔNG PHẢI','#d42b2b',4.3,[-2.6,-1.75,.45],.09,null);o.s2=stamp('QUẢ MỌNG','#2c8a3e',3.9,[2.6,-1.75,.45],-.07,null);
 o.m=mam(null);
 o.note=group([-2.6,-5.2,.1],null);slab(5.1,2.6,.08,'#fff3b8',[0,0,0],o.note,.12);['Phần đỏ của dâu tây','là đế hoa phình to,','không phải quả thật'].forEach((s,i)=>txt(s,.36,i==1?'#d42b2b':'#2a2228',[0,.5-i*.66,.13],o.note,.04,4.5));
 cyl(.17,.17,.16,M('#d42b2b',{roughness:.3}),[0,1.05,.25],o.note).rotation.x=Math.PI/2;
}
const drop=(t,a)=>{const k=t-a;if(k<0)return 12;if(k<.3)return 12*(1-(k/.3)**2);const q=k-.3;return q<.24?1.1*Math.sin(q/.24*Math.PI):q<.38?.25*Math.sin((q-.24)/.14*Math.PI):0};
const slam=(g,t,a)=>{g.visible=t>=a;const k=cl((t-a)/.13);g.position.z=lerp(7,.45,k*k);g.scale.setScalar(lerp(1.7,1,k))};
export function frame(t){
 const sh=[1.55,2.45].reduce((s,a)=>s+(t>a+.13?Math.exp(-(t-a-.13)*11)*Math.sin((t-a)*85)*.13:0),0);
 cam(t,[[0,-4,-8,25,-.3,1.5,.4,36],[1.35,-2.4,-6,29.5,0,.1,0,36],[2.35,1.8,-5.5,30,0,0,0,36],[3.4,3,-8,29,0,-.3,0,36],[5,-2.2,-9.5,28.6,0,-.35,0,36]]);
 scene.position.set(sh,sh*.7,0);
 o.s.position.set(0,.62,1.7+drop(t,-.2));o.s.rotation.set(.55,t*.9-.4,.1);const sq=t>.12&&t<.36?1-.1*Math.sin((t-.12)/.24*Math.PI):1;o.s.scale.set(.98/sq,.98*sq,.98);
 o.n.visible=t>.3;o.n.position.set(.05,.15,.95+drop(t,.3));o.n.rotation.set(.1,.32*Math.sin(t*1.5),.2+.05*Math.sin(t*2));o.n.scale.setScalar(1.02);
 slam(o.s1,t,1.55);slam(o.s2,t,2.45);
 o.c1.rotation.z=.03+(t>1.68?-.04*Math.exp(-(t-1.68)*6)*Math.sin((t-1.68)*30):0);o.c2.rotation.z=-.03+(t>2.58?.04*Math.exp(-(t-2.58)*6)*Math.sin((t-2.58)*30):0);
 const h=t>2.6?Math.abs(Math.sin((t-2.6)*7.5))*Math.exp(-(t-2.6)*1.6)*.9:0;
 o.m.position.y=lerp(-13,-6.8,pop(t,.65,.55))+h;o.b.rotation.z=.05*Math.sin(t*3);o.b.rotation.y=-.18+.12*Math.sin(t*1.7);
 const pt=ss(t,1.2,1.5);o.aL.rotation.z=lerp(1.2,-.05,pt)+.07*Math.sin(t*9);o.aR.rotation.z=-1.1+1.1*ss(t,2.5,2.7)+.12*Math.sin(t*10)*ss(t,2.5,2.7);
 o.lv.forEach((p,i)=>p.rotation.z=(i?-.75:.75)+.12*Math.sin(t*6+i));const bl=Math.abs(t-2.1)<.07||Math.abs(t-3.9)<.07?.12:1.25;o.eyes.forEach(e=>e.scale.y=bl);
 const nk=pop(t,3.15,.5);o.note.visible=t>3.15;o.note.position.x=lerp(-9,-2.35,nk);o.note.rotation.z=lerp(-.6,.04,nk)}
export function over(t){}

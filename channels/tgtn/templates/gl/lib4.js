// lib4.js — nhân vật và đồ vật thêm cho phong cách mô hình giấy 3D (27/12/2026)
import {THREE,T,OFF,scene,camera,cl,lerp,ss,pop,M,mesh,box,cyl,sph,group,tex,rnd,seed} from '/engine.js';
import {V,limb} from '/lib.js';
import {P,K,ext,rr,slab,txt,leaf,setL,face,robe} from '/lib3.js';
const PI=Math.PI;let hd;
export const hud=()=>{if(!hd){hd=group([0,0,0],camera);hd.scale.setScalar(.22)}return hd};
// bảng giấy gắn trước máy quay: L=[[chữ,cỡ,màu]]
export function board(L,y=2.7,w=4.3,c='#fff6df',e='#2b7a78'){const g=group([0,y,-12],hud());g.y0=y;const H=L.reduce((s,l)=>s+l[1]*1.42,0)+.3;slab(w+.16,H+.16,.05,e,[0,0,-.14],g,.3);slab(w,H,.06,c,[0,0,-.05],g,.24);let yy=H/2-.15;for(const [s,z,k] of L){yy-=z*.71;txt(s,z,k||'#2a2228',[0,yy,.08],g,.05,w-.4);yy-=z*.71}g.traverse(m=>{m.castShadow=m.receiveShadow=false;if(m.material&&m.material.color)m.material.fog=false});g.visible=false;return g}
export const toHud=g=>{hud().add(g);return g};
export function nguoi(par,{ao='#8a5a3a',quan='#4a3a34',khan='#5a3a2a',toc='#231a18',da='#eab98c',mood='vui',fat=1,rau}={}){const g=group(null,par),o=g.o={},sk=P(da),A=P(ao);
 for(const s of [-1,1]){limb([s*.24,.12,0],[s*.24,.8,0],.17,.2,P(quan),g);const f=sph(.2,sk,[s*.25,.1,.1],g);f.scale.set(.9,.55,1.35)}
 const b=group([0,.55,0],g);o.b=b;const rb=robe(b,ao,1.45,.36,.66);rb.scale.set(fat,1,fat*.95);const bt=mesh(new THREE.TorusGeometry(.53*fat,.06,8,32),P(khan),[0,.62,0],b);bt.rotation.x=PI/2;
 const h=group([0,1.95,0],b);o.h=h;sph(.6,sk,null,h);for(const s of [-1,1])sph(.13,sk,[s*.6,-.02,0],h);o.face=face(h,{y:.02,z:.54,k:1.08,mood});
 const hr=mesh(new THREE.SphereGeometry(.65,32,22,0,PI*2,0,PI*.5),P(toc),[0,.05,-.06],h);hr.rotation.x=-.5;sph(.2,P(toc),[0,.62,-.25],h);
 const kn=mesh(new THREE.TorusGeometry(.61,.085,10,40),P(khan),[0,.24,-.03],h);kn.rotation.x=PI/2-.3;for(const s of [-1,1]){const l=leaf(.42,.14,khan,h);l.position.set(.3,.42,.45);l.rotation.z=s*.6-.3}
 if(rau)for(const s of [-1,1]){const m=leaf(.36,.08,toc,h);m.position.set(s*.02,-.12,.6);m.rotation.z=-s*1.75}
 const cy=new THREE.CylinderGeometry(1,1,1,14),md=(r,m)=>mesh(cy.clone().scale(r,1,r),m,null,b);o.arm=[-1,1].map(s=>({s,a1:md(.15,A),a2:md(.1,sk),el:sph(.15,A,null,b),hd:sph(.15,sk,null,b)}));
 g.reach=(s,p)=>{const q=o.arm[s<0?0:1],a=V(s*.4*fat,1.22,.05),e=a.clone().lerp(p,.5).add(V(s*.2,-.12,-.02));setL(q.a1,a,e);setL(q.a2,e,p);q.el.position.copy(e);q.hd.position.copy(p)};
 g.rest=()=>{g.reach(-1,V(-.72*fat,.5,.25));g.reach(1,V(.72*fat,.5,.25))};g.rest();return g}
export function chim(par,{c='#d8472f',c2='#f0a23a',c3='#2f8f8c',bung='#ffe2a8',mo='#f0b429',crest=1,tail=1,dau}={}){const g=group(null,par),o=g.o={},B=P(c);
 const b=sph(1,B,null,g);b.scale.set(1.55,1,1);const bl=sph(.9,P(bung),[.35,-.18,0],g);bl.scale.set(1.35,.93,.93);
 const nk=group([1.05,.35,0],g);o.nk=nk;limb([0,-.1,0],[.62,.95,0],.62,.42,dau?P(dau):B,nk);const h=group([.75,1.15,0],nk);o.h=h;sph(.62,dau?P(dau):B,null,h);
 const bk=mesh(new THREE.ConeGeometry(.24,.75,20),P(mo),[.78,-.02,0],h);bk.rotation.z=-PI/2-.12;o.jaw=group([.5,-.14,0],h);const jw=mesh(new THREE.ConeGeometry(.17,.5,16),P('#d9902a'),[.24,0,0],o.jaw);jw.rotation.z=-PI/2+.1;
 o.eye=[];o.brow=[];for(const s of [-1,1]){const w=sph(.21,M('#fffdf5',{roughness:.4}),[.33,.14,s*.43],h);w.scale.set(.9,1.1,.65);const p=sph(.105,M('#1b1412',{roughness:.15}),[.42,.13,s*.54],h);o.eye.push([w,p]);sph(.035,M('#fff',{emissive:'#fff',emissiveIntensity:.6}),[.46,.18,s*.63],h);const ck=sph(.12,P('#ff9b7a'),[.22,-.16,s*.5],h);ck.scale.set(1,.7,.4);
  const q=group([.35,.41,s*.5],h);limb([-.17,0,0],[.17,0,0],.035,.03,M('#3a1a14'),q);o.brow.push(q)}
 if(crest)for(let i=0;i<4;i++){const l=leaf(.95-.12*i,.2,[c2,c3,c2,c3][i],h);l.position.set(.05-.13*i,.45-.04*i,0);l.rotation.z=.15+.32*i}
 o.tail=[];const n=tail?7:5;for(let i=0;i<n;i++){const q=group([-1.35,.1,(i-(n-1)/2)*.12],g);const l=leaf((tail?3.1:1.5)-.16*Math.abs(i-(n-1)/2),tail?.36:.3,dau?'#fbf3e2':[c,c2,c3][i%3],q);l.rotation.y=.5;q.a=(i-(n-1)/2);o.tail.push(q)}
 o.w=[-1,1].map(s=>{const w=group([.15,.45,s*.72],g),mk=(par,n,L,W,cc,x0,dx,fan,y)=>{for(let i=0;i<n;i++){const q=group([x0-dx*i,y,0],par);q.rotation.y=s*(fan*(i/(n-1)));const l=leaf(L*(1-.06*i),W,cc[i%cc.length],q);l.rotation.x=s*PI/2}};
  const a=sph(.42,B,[-.1,.05,s*.7],w);a.scale.set(1.25,.35,2.2);mk(w,6,1.75,.42,[c2],.45,.26,-.25,-.02);const w2=group([-.05,.02,s*1.35],w);const a2=sph(.3,B,[-.05,.05,s*.5],w2);a2.scale.set(1.2,.4,2.2);mk(w2,7,2.35,.4,[c3],.32,.13,-1.05,-.03);mk(w2,5,1.3,.34,[c2],.3,.15,-.8,.09);return [w,w2,s]});
 o.leg=[-1,1].map(s=>{const l=group([-.1,-.75,s*.35],g);limb([0,0,0],[0,-.6,0],.13,.09,P(mo),l);for(const a of [-.6,0,.6])limb([0,-.6,0],[.36*Math.cos(a),-.72,.36*Math.sin(a)],.075,.05,P(mo),l);limb([0,-.6,0],[-.25,-.72,0],.07,.05,P(mo),l);return l});
 g.flap=(ph,k=1,base=.1)=>{for(const [w,w2,s] of o.w){w.rotation.x=-s*(base+k*.75*Math.sin(ph));w2.rotation.x=-s*(k*.6*Math.sin(ph-1.1))}o.tail.forEach(q=>q.rotation.z=PI/2+.12+q.a*.05+.1*k*Math.sin(ph-1.6));};
 g.mood=m=>{const a={vui:[-.12,.03],lo:[.5,.02],gian:[-.55,-.05]}[m]||[0,0];o.brow.forEach(q=>{q.rotation.z=a[0];q.position.y=.41+a[1]})};
 g.talk=v=>o.jaw.rotation.z=-.05-.5*v;g.blink=(t,p=2.4)=>{const c=t%p>p-.13;o.eye.forEach(([w,q])=>{w.scale.y=c?.15:1.1;q.scale.y=c?.12:1})};g.flap(0);g.mood('vui');g.talk(0);return g}
let gm;export const GOLD=()=>gm=gm||new THREE.MeshStandardMaterial({color:'#ffc02e',metalness:.45,roughness:.32,emissive:'#a85f00',emissiveIntensity:.35,flatShading:true});
export function nuggets(par,pos,k=.2){const I=new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1,0),GOLD(),pos.length),m=new THREE.Matrix4(),e=new THREE.Euler(),q=new THREE.Quaternion();I.R=pos.map(()=>[rnd()*6,rnd()*6,rnd()*6,k*(.75+rnd()*.5)]);I.put=(i,x,y,z,sp=0,sc=1)=>{const r=I.R[i];e.set(r[0]+sp,r[1]+sp*.7,r[2]);q.setFromEuler(e);const s=r[3]*sc;m.compose(V(x,y,z),q,V(s*1.15,s*.85,s));I.setMatrixAt(i,m)};pos.forEach((p,i)=>I.put(i,...p));I.castShadow=I.receiveShadow=true;I.frustumCulled=false;par.add(I);return I}
// túi vải: gốc ở đáy, cao h, bán kính r; đống vàng ở miệng
export function sack(par,{r=1,h=2.2,c='#c9a06a',day='#8a4b2a',gold=1,n=46,open=1}={}){const g=group(null,par);const pr=[[0,0],[.62,.0],[.9,.1],[1.02,.3],[1.0,.52],[.86,.74],[.7,.87],[.74,.96],[.84,1.03],[.8,1.05],[.68,.94]].map(a=>new THREE.Vector2(a[0]*r,a[1]*h));
 const cv=new THREE.SplineCurve(pr).getPoints(46).map(p=>new THREE.Vector2(Math.max(0,p.x),p.y));const L=new THREE.LatheGeometry(cv,48),q=L.attributes.position;for(let i=0;i<q.count;i++){const x=q.getX(i),y=q.getY(i),z=q.getZ(i),a=Math.atan2(z,x),u=y/h,k=1+.028*Math.sin(a*9)*u+.035*Math.sin(a*3+u*5);q.setXYZ(i,x*k,y,z*k)}L.computeVertexNormals();mesh(L,P(c,{side:2}),null,g);
 const t=mesh(new THREE.TorusGeometry(.72*r,.05*r+.02,8,40),P(day),[0,.87*h,0],g);t.rotation.x=PI/2;const pt=slab(.62*r,.62*r,.03,'#b5502f',[.1*r,.32*h,1.045*r],g,.08*r);pt.rotation.z=.12;pt.rotation.x=-.02;pt.rotation.y=.1;
 if(gold){const A=[];for(let i=0;i<n;i++){const a=i*2.4,u=Math.sqrt(i/n);A.push([Math.cos(a)*u*.7*r,.98*h+.32*r*(1-u*u)+rnd()*.05*r,Math.sin(a)*u*.7*r])}g.gd=nuggets(g,A,.17*r)}return g}
export function khe(par,k=1){const g=group(null,par);const s=new THREE.Shape();for(let i=0;i<10;i++){const a=i/10*2*PI+PI/2,r=i%2?.26:.6;i?s.lineTo(Math.cos(a)*r,Math.sin(a)*r):s.moveTo(Math.cos(a)*r,Math.sin(a)*r)}s.closePath();const m=mesh(new THREE.ExtrudeGeometry(s,{depth:1.1,bevelEnabled:true,bevelSize:.13,bevelThickness:.35,bevelSegments:4}),P('#e9c62f'),[0,0,-.55],g);m.rotation.x=0;g.scale.setScalar(k);return g}

import * as THREE from 'three';
export {THREE};
export const W=1080,H=1920,OFF=.35,GS=+(new URLSearchParams(location.search).get('gs')||1);
export const T={};export let scene,camera,renderer,sun,hemi,ctx;let mod,pages=[];
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const lerp=(a,b,k)=>a+(b-a)*k;
export const ss=(t,a,b)=>{const k=cl((t-a)/(b-a||1e-6));return k*k*(3-2*k)};
export const pop=(t,a,d=.45)=>{const k=cl((t-a)/d);return k<=0?0:k>=1?1:1+2.2*Math.pow(k-1,3)+1.2*Math.pow(k-1,2)};
let sd=7;export const seed=s=>{sd=s};export const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
export const M=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.75,...o});
export function mesh(g,m,p,parent,cast=true){const x=new THREE.Mesh(g,Array.isArray(m)||(typeof m=='object'&&m.isMaterial)?m:M(m));if(p)x.position.set(...p);x.castShadow=cast;x.receiveShadow=true;(parent||scene).add(x);return x}
export const box=(w,h,d,m,p,par,c)=>mesh(new THREE.BoxGeometry(w,h,d),m,p,par,c);
export const cyl=(a,b,h,m,p,par,n=20,c)=>mesh(new THREE.CylinderGeometry(a,b,h,n),m,p,par,c);
export const sph=(r,m,p,par,c)=>mesh(new THREE.SphereGeometry(r,28,20),m,p,par,c);
export const group=(p,par)=>{const g=new THREE.Group();if(p)g.position.set(...p);(par||scene).add(g);return g};
export function tex(w,h,f,rep){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;if(rep)t.repeat.set(...rep);t.anisotropy=8;return t}
// máy quay: khoá [t, x,y,z, tx,ty,tz, fov]
export function cam(t,K){let i=0;while(i<K.length-1&&t>=K[i+1][0])i++;const a=K[i],b=K[Math.min(i+1,K.length-1)];const k=ss(t,a[0],b[0]||a[0]+1),v=[...Array(7)].map((_,j)=>lerp(a[j+1],b[j+1],a===b?0:k));
 camera.position.set(v[0],v[1],v[2]);camera.lookAt(v[3],v[4],v[5]);camera.fov=v[6]||45;camera.updateProjectionMatrix()}
export function sky(top,mid,bot,fogN,fogF){const t=tex(16,512,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,top);g.addColorStop(.48,mid);g.addColorStop(.52,mid);g.addColorStop(1,bot);c.fillStyle=g;c.fillRect(0,0,w,h)});t.mapping=THREE.EquirectangularReflectionMapping;const p=new THREE.PMREMGenerator(renderer);const env=p.fromEquirectangular(t).texture;const f=fogF?new THREE.Fog(mid,fogN,fogF):null;return ()=>{scene.background=t;scene.environment=env;scene.fog=f}}
export function water(size,color,o={}){const n=tex(256,256,(c,w,h)=>{const im=c.createImageData(w,h);const f=(x,y)=>{let s=0;for(const [a,b,k,p] of [[1,2,1,.3],[3,-1,.7,1],[-2,5,.45,2],[6,3,.3,.7],[-7,4,.25,4],[9,-8,.16,3],[4,12,.14,1.2]])s+=k*Math.sin(2*Math.PI*(a*x+b*y)/w+p*2);return s};
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){const dx=f(x+1,y)-f(x-1,y),dy=f(x,y+1)-f(x,y-1),i=4*(y*w+x),l=1/Math.hypot(dx*3,dy*3,1);im.data[i]=127-127*dx*3*l;im.data[i+1]=127-127*dy*3*l;im.data[i+2]=127+127*l;im.data[i+3]=255}c.putImageData(im,0,0)},[size/(o.s||30),size/(o.s||30)]);n.colorSpace=THREE.NoColorSpace;
 const m=new THREE.MeshStandardMaterial({color,roughness:.16,metalness:.15,normalMap:n,normalScale:new THREE.Vector2(o.n||.5,o.n||.5),transparent:!!o.op,opacity:o.op||1,side:2});m.onBeforeCompile=sh=>{sh.uniforms.uT=m.userData.uT={value:0};sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nuniform float uT;').replace('#include <normal_fragment_maps>',`
 vec2 wu=vNormalMapUv;vec3 n1=texture2D(normalMap,wu+vec2(uT*.02,uT*.013)).xyz*2.-1.;vec3 n2=texture2D(normalMap,mat2(.8,.6,-.6,.8)*wu*.37-vec2(uT*.007,uT*.011)).xyz*2.-1.;vec3 n3=texture2D(normalMap,mat2(.5,-.87,.87,.5)*wu*2.7+vec2(uT*.03,-uT*.02)).xyz*2.-1.;
 float fd=1./(1.+length(vViewPosition)*float(${o.fd||.006}));vec3 mapN=normalize(vec3((n1.xy*.5+n2.xy*.7+n3.xy*.35)*normalScale*fd,1.));normal=normalize(tbn*mapN);`)};const w=mesh(new THREE.PlaneGeometry(size,size),m,[0,0,0],o.par,false);w.rotation.x=-Math.PI/2;w.tick=t=>{if(m.userData.uT)m.userData.uT.value=t};return w}
export async function init(tm,m){mod=m;T.raw=tm;T.dur=tm.duration+OFF+.5;T.L=i=>tm.lines[i].start+OFF;T.E=i=>tm.lines[i].end+OFF;T.S=i=>i>=tm.scenes.length?T.dur:i?tm.scenes[i].start+OFF:0;
 T.W=(i,s,n=0)=>{const q=s.toLowerCase().split(' ').pop().replace(/[.,!?:;]/g,'');const w=tm.lines[i].words.filter(w=>w.w.toLowerCase().replace(/[.,!?:;]/g,'')===q);if(!w[n])throw Error('không thấy chữ '+s+' ở câu '+i);return w[n].t+OFF};
 T.scene=t=>{let s=0;while(s<tm.scenes.length-1&&t>=T.S(s+1)-.12)s++;return s};
 renderer=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});renderer.setSize(W*GS,H*GS);renderer.shadowMap.enabled=true;renderer.shadowMap.type=THREE.PCFShadowMap;renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.localClippingEnabled=true;
 scene=new THREE.Scene();camera=new THREE.PerspectiveCamera(45,W/H,.1,3000);
 sun=new THREE.DirectionalLight('#fff1d8',3.2);sun.position.set(80,120,60);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);sun.shadow.bias=-.0006;sun.shadow.normalBias=.05;scene.add(sun,sun.target);shadowBox(110);
 hemi=new THREE.HemisphereLight('#cfe6ff','#8a7a5c',.5);scene.add(hemi);ctx=document.getElementById('o').getContext('2d');
 for(const l of tm.lines){let p=[];const fl=()=>{if(p.length)pages.push(p);p=[]};l.words.forEach((w,i)=>{p.push(w);const n=p.reduce((a,x)=>a+x.w.length+1,0),rest=l.words.length-i-1;if((n>=34&&rest>1)||(/[.!?]$/.test(w.w)&&n>14)||(/[,:]$/.test(w.w)&&n>24&&rest>2))fl()});fl()}
 await m.setup()}
export function shadowBox(r){const c=sun.shadow.camera;c.left=c.bottom=-r;c.right=c.top=r;c.near=1;c.far=r*6;c.updateProjectionMatrix()}
const F=(w,s)=>`${w} ${s}px M`;
export function text(s,x,y,size,o={}){const c=ctx;if(size<44&&!o.panel)o={...o,panel:'rgba(6,16,32,.66)'};c.save();c.globalAlpha=o.a??1;c.font=F(o.w||800,size);c.textAlign=o.al||'center';c.textBaseline='middle';const L=s.split('\n');c.translate(x,y);c.scale(o.k||1,o.k||1);
 if(o.panel){const w=Math.max(...L.map(l=>c.measureText(l).width))+size*1.0,h=L.length*size*1.22+size*.55;c.fillStyle=o.panel;c.beginPath();c.roundRect(o.al=='left'?-size*.5:-w/2,-h/2,w,h,size*.32);c.fill()}else{c.shadowColor='rgba(0,0,0,.65)';c.shadowBlur=size*.28;c.shadowOffsetY=size*.05}
 L.forEach((l,i)=>{const yy=(i-(L.length-1)/2)*size*1.22;if(!o.panel){c.lineWidth=size*.09;c.strokeStyle='rgba(5,14,28,.75)';c.lineJoin='round';c.strokeText(l,0,yy)}c.fillStyle=(o.hl&&o.hl.includes(i))?(o.hc||'#ffd23f'):(o.c||'#fff');c.fillText(l,0,yy)});c.restore()}
// chữ lớn bật lên rồi tắt
export function big(t,a,b,s,y=430,size=92,o={}){if(t<a||t>b)return;const k=pop(t,a),f=1-ss(t,b-.25,b);text(s,o.x||W/2,y,size,{...o,k:lerp(.7,1,k),a:Math.min(1,k*1.4)*f})}
export function proj(x,y,z){const v=new THREE.Vector3(x,y,z).project(camera);return [(v.x*.5+.5)*W,(-v.y*.5+.5)*H,v.z<1]}
export function line(pts,c='#ffd23f',w=7,a=1,dash){ctx.save();ctx.globalAlpha=a;ctx.strokeStyle=c;ctx.lineWidth=w;ctx.lineCap='round';if(dash)ctx.setLineDash(dash);ctx.shadowColor='rgba(0,0,0,.5)';ctx.shadowBlur=8;ctx.beginPath();pts.forEach((p,i)=>i?ctx.lineTo(p[0],p[1]):ctx.moveTo(p[0],p[1]));ctx.stroke();ctx.restore()}
export function arrow(p,q,c='#ffd23f',w=12,a=1){line([p,q],c,w,a);const g=Math.atan2(q[1]-p[1],q[0]-p[0]),r=w*3;ctx.save();ctx.globalAlpha=a;ctx.fillStyle=c;ctx.translate(...q);ctx.rotate(g);ctx.beginPath();ctx.moveTo(r,0);ctx.lineTo(-r*.5,-r*.75);ctx.lineTo(-r*.5,r*.75);ctx.fill();ctx.restore()}
function caps(t){const p=pages.filter(p=>t>=p[0].t+OFF-.05).pop();if(!p)return;const e=p[p.length-1];if(t>e.t+e.d+OFF+.45)return;const c=ctx,S=52;c.save();c.font=F(800,S);c.textBaseline='middle';const ww=p.map(w=>c.measureText(w.w).width),sp=c.measureText(' ').width+2,tot=ww.reduce((a,b)=>a+b+sp,-sp);let R=[p.map((_,i)=>i)];if(tot>880){let best=1e9;for(let k=1;k<p.length;k++){const f=(a,b)=>ww.slice(a,b).reduce((q,v)=>q+v+sp,-sp),m=Math.max(f(0,k),f(k,p.length));if(m<best){best=m;R=[p.map((_,i)=>i).slice(0,k),p.map((_,i)=>i).slice(k)]}}}
 const wd=R.map(r=>r.reduce((a,i)=>a+ww[i]+sp,-sp)),bw=Math.max(...wd)+64,bh=R.length*68+34,y0=1400;c.fillStyle='rgba(6,16,32,.72)';c.beginPath();c.roundRect(W/2-bw/2,y0-bh/2,bw,bh,26);c.fill();
 R.forEach((r,j)=>{let x=W/2-wd[j]/2;const y=y0+(j-(R.length-1)/2)*68;for(const i of r){const on=t>=p[i].t+OFF-.03&&t<p[i].t+p[i].d+OFF+.03;c.fillStyle=on?'#ffd23f':'#fff';c.fillText(p[i].w,x,y);x+=ww[i]+sp}});c.restore()}
export function title(t,L,tag,o={}){const a=Math.max(1-ss(t,1.15,1.5),ss(t,T.dur-.3,T.dur-.05));if(a>0){ctx.save();ctx.globalAlpha=a*.5;ctx.fillStyle='#04101f';ctx.fillRect(0,0,W,H);ctx.restore();text(L,W/2,720,o.size||104,{a,hl:o.hl})}
 text(tag,W/2,205,32,{w:700,panel:'rgba(6,16,32,.62)',c:'#ffe9a8'})}
export function render(t){mod.frame(t);renderer.render(scene,camera);ctx.setTransform(1,0,0,1,0,0);ctx.globalAlpha=1;ctx.imageSmoothingQuality='high';ctx.drawImage(renderer.domElement,0,0,W,H);
 let g=ctx.createRadialGradient(W/2,H*.46,H*.32,W/2,H*.5,H*.72);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,8,20,.42)');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
 mod.over(t);caps(t);
 let d=1;for(let s=1;s<T.raw.scenes.length;s++)d=Math.min(d,Math.abs(t-T.S(s)+.12)/.14);if(d<1){ctx.fillStyle=`rgba(255,255,255,${.35*(1-d)})`;ctx.fillRect(0,0,W,H)}}

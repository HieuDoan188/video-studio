// Mẫu 5 giây — bản vẽ kỹ thuật: hầm xuyên núi đào từ hai đầu. Không có lời.
import {T,c,cl,lerp,ss,pop,sin,cos,PI,G,E,R,L,P,tx,cam,lay,ve,nenBV,gach,kichthuoc,nhan,boardBV,BV} from '/e2.js';
const NUI='M-40 1180L150 1010L250 1050L420 700L520 780L640 560L760 760L850 700L980 1000L1120 1180',DAT=NUI+'V1320H-40Z',H0=1130,H1=1190;
const may=(t,d)=>G(0,0,()=>{c.scale(d,1);ve('M-130 -26H20V26H-130Z',1,5,BV.net,{fill:'#1d5792'});ve('M-150 34H30',1,8);for(const x of [-120,-60,0])ve(`M${x} 34a9 9 0 1 0 .1 0`,1,5);G(24,0,()=>{for(let i=0;i<5;i++){const y=26*sin(t*9+i*1.26);L([[0,y],[26,y*.8]],6,BV.cam)}ve('M0 -30V30',1,6,BV.cam);ve('M26 -24V24',1,6,BV.cam)})});
export function setup(){}
export function frame(t){const k=ss(t,1.5,3.7),x=lerp(0,1,k),gap=t>3.75;cam(t,[[0,540,960,1.0],[1.3,540,960,1.0],[3.3,540,1100,1.75],[4.3,540,1090,1.9],[4.9,540,960,1.0]]);
 lay(1,()=>{nenBV();ve(NUI,ss(t,-.4,.8),9);gach(DAT,ss(t,.3,1.3));
  P(`M-40 ${H0}H${lerp(-40,540,x)}V${H1}H-40Z`,'#0f3059');P(`M1120 ${H0}H${lerp(1120,540,x)}V${H1}H1120Z`,'#0f3059');ve(`M-40 ${H0}H1120M-40 ${H1}H1120`,ss(t,.5,1.2),4,BV.mo,{net:[18,14]});ve(`M-40 ${H0}H${lerp(-39,540,x)}`,1,8,BV.cam);ve(`M-40 ${H1}H${lerp(-39,540,x)}`,1,8,BV.cam);ve(`M1120 ${H0}H${lerp(1119,540,x)}`,1,8,BV.cam);ve(`M1120 ${H1}H${lerp(1119,540,x)}`,1,8,BV.cam);
  if(!gap){G(lerp(60,500,x),1160,{k:.8},()=>may(t,1));G(lerp(1020,580,x),1160,{k:.8},()=>may(t+1,-1))}else{const q=pop(t,3.75,.5);for(let i=0;i<14;i++)G(540,1160,{r:i*PI/7},()=>L([[60*q,0],[(100+30*sin(i*3))*q,0]],7,BV.cam))}
  kichthuoc(20,1400,1060,1400,'6,28 km',ss(t,.8,1.6)*(1-ss(t,2,2.6))+ss(t,4.6,5.2));nhan(640,640,300,560,'đèo Hải Vân',ss(t,.7,1.4)*(1-ss(t,2.2,2.6))+0)});
 c.setTransform(1,0,0,1,0,0);boardBV(t,-1,2.1,300,[['Đào từ hai đầu',92],['mà gặp nhau?',92,BV.cam]]);boardBV(t,3.8,9,300,[['GẶP NHAU!',112,BV.cam]]);
 ve('M36 36H1044V1884H36Z',1,5,BV.mo);ve('M700 1884V1790H1044',1,4,BV.mo);tx('TỈ LỆ: KHÔNG ĐÚNG THỰC TẾ',872,1846,19,BV.mo,{w:800})}

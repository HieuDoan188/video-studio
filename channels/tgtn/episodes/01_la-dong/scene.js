// Tập 01_la-dong — Luộc cả chục tiếng, sao bánh chưng vẫn xanh? (Khắc gỗ cảm hứng Đông Hồ — Bản 10)
import {T,c,cl,lerp,ss,pop,sin,cos,PI,P,E,R,L,G,tx,cam,lay,K,Net,Kt,khac,giayDiep,khung,boardDH,DH} from '/e2.js';

const XANH='#4a8b42',NGOC='#6ca958',UA='#8e7139',DONG='#4b7c69';
let W,S,N;

export const cap={bg:'rgba(35,26,22,.88)',on:'#ffd166',tag:'#b8432d'};
export function setup(){W=T.W;S=T.S;N=T.L}

// Chuyển cảnh bằng tàu lá dong khắc gỗ lướt ngang
export function wipe(k,s){
 const cols=[XANH,DH.son,DH.hoe,DONG,DH.cham][s%5],x=lerp(1480,-1480,(k+1)/2);
 G(x,0,()=>khac('wp'+s,[-160,-40,1240,1960],()=>{
  K('M-120 -20H1200L1140 960L1200 1940H-120L-60 960Z',cols,12);
  Net('M-40 960H1120M180 960L40 420M180 960L40 1500M520 960L380 420M520 960L380 1500M860 960L720 420M860 960L720 1500',8);
 },{s:.75}));
}

// Cành đào Tết khắc gỗ góc trên
function canhDao(t,flip=1){
 G(flip>0?0:1080,0,{kx:flip},()=>G(40,440,{r:.025*sin(t*1.6)},()=>{
  khac('cdao',[-60,-180,360,110],()=>{
   Net('M-40 60C60 10 170 -50 320 -110M110 -12C160 -70 210 -110 260 -150M170 -44C220 -20 270 -6 330 -14',11);
  });
  for(const [x,y,k,i] of [[120,-24,.9,0],[235,-130,.78,1],[295,-98,.95,2],[280,-16,.72,3]]){
   G(x,y,{k:k*(1+.04*sin(t*2.4+i)),r:.08*sin(t*1.9+i)},()=>khac('hoa'+i,[-55,-55,55,55],()=>{
    for(let j=0;j<5;j++){const a=j*2*PI/5-PI/2,px=cos(a)*24,py=sin(a)*24;Kt(px,py,19,i%2?DH.hong:DH.son,6)}
    Kt(0,0,10,DH.hoe,5);
   }));
  }
 }));
}

// Tàu lá dong có gân xương cá
function tauLa(key,col,k=1){
 G(0,0,{k},()=>khac('tla_'+key,[-210,-120,210,120],()=>{
  K('M-190 0C-150 -86 -40 -106 80 -92C150 -82 192 -38 198 0C192 38 150 82 80 92C-40 106 -150 86 -190 0Z',col,9);
  Net('M-182 0H188M-110 0L-55 -68M-40 0L15 -78M30 0L85 -74M100 0L145 -54M-110 0L-55 68M-40 0L15 78M30 0L85 74M100 0L145 54',5);
 }));
}

// Nhân vật Bánh Chưng vuông vức, bóc lá ngoài lộ áo nếp xanh ngọc
function banhChung(t,o={}){
 const boc=cl(o.boc??0),m=o.m||0,vui=o.vui??1,bl=(t+1.1)%3.1>2.96?.12:1;
 G(0,6*sin(t*2.4+(o.ph||0)),{r:(o.r||0)+.02*sin(t*1.9)},()=>{
  // Tay nhỏ hai bên
  for(const s of [-1,1]){
   G(s*156,-10,{r:s*(.35+.22*sin(t*3.6+s)+(m>.05?.35:0))},()=>khac('tayB'+(s>0?'R':'L'),[-30,-26,92,30],()=>{
    K('M-10 -14L68 -8C82 -6 82 14 68 16L-10 14Z',XANH,7);
   }));
  }
  // Thân bánh lớp trong (xanh ngọc rền)
  khac('thanNgoc',[-168,-168,168,168],()=>{
   K('M-148 -148H148V148H-148Z',NGOC,11);
   Net('M-148 -148L148 148M148 -148L-148 148',4);
   // Hạt nếp bóng tròn lấp ló
   for(const [x,y] of [[-96,-92],[92,-96],[-98,94],[96,92],[0,-112]])Kt(x,y,13,'#9fd07c',4);
   // Lạt giang buộc chữ thập
   K('M-154 -22H154V22H-154Z',DH.hoe,7);
   K('M-22 -154H22V154H-22Z',DH.hoe,7);
  });
  // Lớp lá ngoài nâu úa (khi chưa bóc hoặc đang bóc mở sang hai bên)
  if(boc<.98){
   const d=boc*145,ang=boc*.58;
   G(-d,-boc*18,{r:-ang,a:1-boc*.25},()=>khac('voTrai',[-165,-165,18,165],()=>{
    K('M-152 -152H4V152H-152Z',UA,10);
    Net('M-140 -95L-10 -35M-140 -20L-10 40M-140 55L-10 115',5);
    K('M-156 -20H4V20H-156Z','#c89232',6);
   }));
   G(d,-boc*18,{r:ang,a:1-boc*.25},()=>khac('voPhai',[-18,-165,165,165],()=>{
    K('M-4 -152H152V152H-4Z',UA,10);
    Net('M140 -95L10 -35M140 -20L10 40M140 55L10 115',5);
    K('M-4 -20H156V20H-4Z','#c89232',6);
   }));
  }
  // Khuôn mặt Đông Hồ lém lỉnh
  G(0,-12,()=>{
   for(const s of [-1,1]){
    G(s*54,-18,{ky:bl},()=>khac('matB',[-24,-24,24,24],()=>{
     Kt(0,0,18,DH.diep,6);
     Net('M0 -7a7 7 0 1 0 .1 0Z',4,1);
    }));
    E(s*74,16,16,10,'rgba(184,67,45,.55)');
   }
   khac('mayB',[-86,-62,86,-30],()=>Net('M-74 -42Q-52 -58 -30 -44M30 -44Q52 -58 74 -42',7));
   if(m>.06){
    G(0,34,{ky:.55+m*.95},()=>khac('miengMo',[-38,-26,38,28],()=>K('M-28 -10Q0 -18 28 -10Q24 22 0 22Q-24 22 -28 -10Z',DH.son,7)));
   }else if(vui){
    khac('miengCuoi',[-40,14,40,54],()=>Net('M-28 24Q0 48 28 24',8));
   }
  });
 });
}

// Người trông bếp ngày Tết (áo chàm khăn đóng kiểu tranh khắc)
function nguoiTet(t,o={}){
 const v=sin(t*2.2);
 G(0,3*v,()=>{
  khac('chanNg',[-95,-150,95,12],()=>{
   K('M-64 -140H-12L-18 0H-70Z',DH.diep,8);
   K('M12 -140H64L70 0H18Z',DH.diep,8);
  });
  khac('aoNg',[-135,-410,135,-120],()=>{
   K('M-76 -395H76C106 -310 118 -215 122 -130H-122C-118 -215 -106 -310 -76 -395Z',DH.cham,10);
   K('M-26 -395L20 -310V-130H-8V-310Z',DH.hoe,6);
  });
  // Tay cầm cời lửa / ép bánh
  G(68,-355,{r:(o.tay??.35)+.09*sin(t*3)},()=>khac('tayNg',[-26,-26,155,44],()=>{
   K('M-10 -18L118 2L112 30L-14 14Z',DH.cham,8);
   Kt(126,16,20,DH.hong,6);
  }));
  // Đầu & khăn đóng
  G(0,-476,{r:.04*sin(t*1.6)},()=>{
   khac('dauNg',[-105,-125,105,95],()=>{
    Kt(0,0,76,'#ecc39c',9);
    K('M-84 -32C-88 -96 88 -96 84 -32C40 -48 -40 -48 -84 -32Z',DH.den,9);
    K('M-78 -48C-60 -86 60 -86 78 -48C34 -58 -34 -58 -78 -48Z',DH.son,7);
    Net('M-34 -4a6 6 0 1 0 .1 0ZM30 -4a6 6 0 1 0 .1 0ZM-44 -24Q-30 -34 -16 -24M16 -24Q30 -34 44 -24M-18 32Q0 48 20 32',6);
   });
  });
 });
}

// Bếp củi & nồi bánh chưng sùng sục
function noiBanh(t,o={}){
 const soi=o.soi??1;
 // Củi & ông đầu rau
 khac('bep',[-260,-70,260,70],()=>{
  K('M-220 12L40 -26L52 10L-208 48Z',DH.nau,8);
  K('M220 12L-40 -26L-52 10L208 48Z',DH.nau,8);
  K('M-185 -46H-125L-112 52H-198Z','#7a6b5d',9);
  K('M125 -46H185L198 52H112Z','#7a6b5d',9);
 });
 // Lửa bập bùng
 for(let i=0;i<5;i++){
  const x=-104+i*52,k=(.78+.24*sin(t*11+i*1.7))*soi;
  G(x,-14,{kx:.9+.12*sin(t*9+i),ky:k,r:.08*sin(t*8+i)},()=>khac('lua'+(i%2),[-42,-125,42,16],()=>{
   K('M0 -116C32 -72 38 -20 20 8C6 16 -6 16 -20 8C-38 -20 -32 -72 0 -116Z',i%2?DH.hoe:DH.son,6);
  }));
 }
 // Thân nồi gang / đồng lớn
 G(0,-92,{r:.012*soi*sin(t*14)},()=>{
  khac('thanNoi',[-245,-280,245,35],()=>{
   K('M-205 -255H205L182 -10C176 18 140 26 0 26C-140 26 -176 18 -182 -10Z','#4e585c',11);
   K('M-225 -272H225V-238H-225Z','#687378',9);
   Net('M-165 -180H165M-152 -90H152',5);
  });
  // Vung nồi nhấp nhô hơi nước
  G(0,-276-6*soi*Math.abs(sin(t*12)),{r:.022*soi*sin(t*10)},()=>khac('vungNoi',[-230,-68,230,18],()=>{
   K('M-218 0C-150 -52 150 -52 218 0Z','#7b868b',9);
   K('M-34 -44H34V-22H-34Z',DH.nau,7);
  }));
 });
 // Khói hơi nước xoắn kiểu mây Đông Hồ
 for(let i=0;i<4;i++){
  const q=(t*.38+i*.25)%1,y=lerp(-390,-640,q),x=-90+i*62+22*sin(t*2.5+i);
  G(x,y,{k:.65+q*.55,a:sin(q*PI)*.85},()=>khac('hoi',[-62,-44,62,44],()=>{
   K('M-48 12C-54 -18 -22 -34 2 -20C22 -38 56 -18 46 12C34 28 -32 28 -48 12Z',DH.diep,5);
  }));
 }
}

// Nền đất sân gạch khắc gỗ
function sanGach(y=1490,col='#c98d48'){
 khac('san_'+col,[-100,y-30,1180,1960],()=>{
  K(`M-90 ${y}C210 ${y-24} 840 ${y+18} 1170 ${y-8}V1950H-90Z`,col,10);
  for(let i=0;i<9;i++)Net(`M${30+i*125} ${y+65+(i%2)*55}h72`,5);
 },{s:1});
}

export function frame(t){
 const s=T.scene(t);

 // ===== CẢNH 0: Nồi rau 10 phút úa vàng vs Bánh chưng 10 tiếng xanh ngọc + bằng chứng bóc lá =====
 if(s==0){
  const t1=N(1)-.12,tNgoc=W(1,'sát')-.15;
  cam(t,[
   [0,540,960,1.0],
   [1.7,540,975,1.04],
   [W(0,'bánh')-.15,575,1005,1.12],
   [t1,645,1035,1.28],
   [tNgoc,665,1040,1.38],
   [S(1),665,1040,1.42]
  ]);
  giayDiep('#ecc27a');
  lay(.35,()=>canhDao(t,1));
  lay(1,()=>{
   sanGach(1475,'#c78a44');
   // Bên trái: người trông bếp + nồi luộc lớn (phía trên có đĩa rau muống úa nhỏ khi câu 0 nhắc tới rau)
   G(195,1470,{k:.82},()=>nguoiTet(t,{tay:.25}));
   G(400,1475,{k:.88},()=>noiBanh(t,{soi:1}));
   if(t<t1+.2){
    const u=pop(t,.15,.35)*(1-ss(t,t1-.2,t1+.15));
    if(u>.02)G(335,715,{k:.78*u,a:u},()=>{
     khac('diaRau',[-175,-95,175,95],()=>{
      K('M-160 15C-120 75 120 75 160 15C120 -25 -120 -25 -160 15Z',DH.diep,8);
      K('M-115 8C-70 -45 65 -48 112 6C65 38 -75 36 -115 8Z',UA,7);
      Net('M-85 4Q-10 -24 78 6M-60 18Q10 -4 84 16',5);
     });
     tx('Rau 10 phút: ÚA',0,-72,33,DH.den);
    });
   }
   // Bên phải: trên mâm gỗ, nhân vật Bánh Chưng tự mở lớp vỏ lá ngoài nâu úa lộ áo nếp xanh ngọc
   G(740,1195,()=>{
    khac('mamGo',[-220,125,220,205],()=>K('M-205 152C-140 192 140 192 205 152C150 130 -150 130 -205 152Z',DH.nau,9));
    const boc=t<W(0,'bóc')-.1?0:t<t1?lerp(0,.55,ss(t,W(0,'bóc')-.1,W(0,'Xanh')+.2)):lerp(.55,1,ss(t,t1+.2,tNgoc+.25));
    const spk=t>=W(0,'Xanh')-.08&&t<N(1)-.08?T.mouth(t,0):0;
    G(0,-10,{k:.94},()=>banhChung(t,{boc,m:spk}));
    // Nhãn chỉ rõ bằng chứng trước giây 12: Lá ngoài NÂU vs Mặt sát nếp XANH NGỌC
    if(t>=W(1,'ngoài')-.15){
     const a1=pop(t,W(1,'ngoài')-.15,.3);
     G(-195,-175,{k:a1,a:Math.min(1,a1)},()=>{
      khac('nhNgoai',[-140,-46,140,46],()=>K('M-128 -36H128V36H-128Z',DH.diep,7));
      tx('Lá ngoài: NÂU',0,11,30,UA);
     });
    }
    if(t>=tNgoc){
     const a2=pop(t,tNgoc,.3);
     G(-48,-260,{k:a2,a:Math.min(1,a2)},()=>{
      khac('nhTrong',[-162,-48,162,48],()=>K('M-150 -38H150V38H-150Z',DH.diep,7));
      tx('Sát nếp: XANH NGỌC',0,11,29,XANH);
     });
    }
   });
  });
  khung();
  return;
 }

 // ===== CẢNH 1: Phân tử diệp lục & hạt MA GIÊ ở tâm bị A XÍT + nhiệt hất văng =====
 if(s==1){
  const tVo=W(3,'vỡ')-.15,tVang=W(3,'văng')-.12,tNau=W(3,'nâu')-.2;
  const kNau=ss(t,tVang+.1,tNau+.35),kFly=ss(t,tVang-.05,tVang+.75);
  cam(t,[
   [S(1)-.15,540,960,1.0],
   [N(3)-.1,540,930,1.12],
   [tVang,540,900,1.22],
   [S(2),540,950,1.06]
  ]);
  giayDiep('#f2e6cb');
  lay(1,()=>{
   // Tàu lá dong lớn dưới kính lúp phóng đại, chuyển dần từ xanh tươi sang nâu úa khi mất Mg
   G(540,1155,{r:.03*sin(t*1.4)},()=>{
    G(0,0,{a:1-kNau},()=>tauLa('xanh1',XANH,1.85));
    if(kNau>.01)G(0,0,{a:kNau},()=>tauLa('ua1',UA,1.85));
   });
   // Vòng phân tử Diệp lục khắc gỗ ở giữa màn hình
   G(540,790,{r:t*.18},()=>{
    for(let i=0;i<4;i++){
     G(0,0,{r:i*PI/2},()=>khac('canhDL'+(kNau>.5?'U':'X'),[-85,-225,85,-55],()=>{
      K('M0 -68C-68 -105 -72 -198 0 -212C72 -198 68 -105 0 -68Z',kNau>.5?UA:NGOC,9);
      Net('M0 -86V-186',5);
     }));
    }
    khac('vongTam',[-95,-95,95,95],()=>Kt(0,0,76,DH.diep,10));
   });
   // Hạt MA GIÊ (Mg) ở chính giữa — bị hất văng ra theo đường parabol khi a xít đập vào!
   const mx=lerp(540,905,kFly),my=lerp(790,540,kFly)-130*sin(kFly*PI);
   G(mx,my,{k:pop(t,W(2,'ma')-.25,.35)*(1-.15*kFly),r:kFly*2.4},()=>{
    khac('hatMg',[-82,-82,82,82],()=>Kt(0,0,66,DH.hoe,9));
    tx('Mg',0,18,50,DH.den);
   });
   // Các giọt A XÍT đỏ lao vào từ khi tế bào lá vỡ ra
   if(t>=tVo){
    for(let i=0;i<4;i++){
     const p=cl((t-tVo-i*.14)/.55),ax=lerp(130+i*40,485+(i%2)*70,p),ay=lerp(520+i*120,785+(i-1.5)*28,p);
     G(ax,ay,{k:pop(t,tVo+i*.1,.25),a:p<.98?1:.85},()=>{
      khac('axit',[-56,-56,56,56],()=>Kt(0,0,42,DH.son,7));
      tx('H+',0,13,32,DH.diep);
     });
    }
   }
  });
  khung();
  boardDH(t,S(1)+.18,N(3)-.08,295,[['Diệp lục xanh tươi',54,DH.den],['nhờ hạt MA GIÊ ở tâm',56,XANH]]);
  boardDH(t,tVang-.1,S(2)-.08,295,[['A xít hất văng Ma giê',54,DH.son],['→ Lá ngoài NÂU ÚA',58,UA]]);
  return;
 }

 // ===== CẢNH 2: Mặt cắt 4–6 lớp lá dong + lớp hồ tinh bột nếp nở đặc khóa chặt màu xanh =====
 if(s==2){
  const tHo=W(5,'tứa')-.15,tAo=W(5,'Áo')-.1,kHo=ss(t,tHo,W(5,'ôm')+.3);
  cam(t,[
   [S(2)-.15,540,960,1.0],
   [tHo,560,970,1.12],
   [tAo,620,990,1.22],
   [S(3),580,970,1.15]
  ]);
  giayDiep('#ebd09a');
  lay(1,()=>{
   // Bên trái: sóng nước sôi & mũi tên a xít bị 5 lớp lá dong cản lại
   for(let i=0;i<3;i++){
    const bx=135+22*sin(t*5+i*2),by=680+i*180;
    G(bx,by,{r:.08*sin(t*4+i)},()=>khac('muiTenS',[-75,-38,75,38],()=>{
     K('M-64 -16H18V-32L64 0L18 32V16H-64Z',DH.son,7);
    }));
   }
   // 5 lớp lá dong xếp chồng (từ nâu úa ngoài cùng tới xanh mướt trong cùng)
   const cols=[UA,'#82793c','#6d833f','#598841',XANH];
   cols.forEach((col,i)=>{
    const u=pop(t,S(2)+.1+i*.11,.35),x=250+i*44;
    G(x,865,{k:u},()=>khac('lopLa'+i,[-26,-330,26,330],()=>{
     K('M-17 -310Q10 0 -17 310H17Q44 0 17 -310Z',col,7);
     for(let y=-240;y<=240;y+=80)Net(`M-10 ${y}L14 ${y+26}`,4);
    }));
   });
   // Khối gạo nếp bên phải nở đặc thành lớp HỒ NẾP dẻo quánh ôm lấy giọt diệp lục xanh
   G(715,865,()=>{
    khac('khoiNep',[-225,-305,225,305],()=>{
     K('M-205 -285H205V285H-205Z','#f7f0dc',10);
     // Nhân đậu xanh vàng & thịt mỡ hồng ở tâm phải
     K('M35 -170H202V170H35Q-15 0 35 -170Z',DH.hoe,8);
     K('M105 -95H202V95H105Z',DH.hong,8);
    });
    // Dải hồ nếp xanh ngọc lan thấm và khóa kín mặt áp lá
    if(kHo>.02){
     G(-205,0,{kx:kHo},()=>khac('daiHoXanh',[0,-290,195,290],()=>{
      K('M0 -282H168Q192 0 168 282H0Z',NGOC,8);
      for(const [x,y] of [[46,-190],[112,-120],[54,-35],[122,55],[52,145],[116,215]])Kt(x,y,22,'#a4d683',5);
     }));
    }
    // Các hạt diệp lục xanh từ lớp lá thứ 5 thấm vào hồ nếp
    if(t>=tHo){
     for(let i=0;i<5;i++){
      const q=((t-tHo)*.55+i*.2)%1;
      G(lerp(-235,-75,q),-200+i*100+10*sin(t*3+i),{k:.85},()=>khac('giotDL',[-22,-22,22,22],()=>Kt(0,0,15,XANH,5)));
     }
    }
   });
   // Nhân vật Bánh Chưng ló lên góc dưới phải cười hớn hở đáp lời
   if(t>=tAo-.25){
    const u=pop(t,tAo-.2,.35),m=t>=tAo-.05?T.mouth(t,5):0;
    G(815,1175,{k:.62*u},()=>banhChung(t,{boc:1,m}));
   }
  });
  khung();
  boardDH(t,W(4,'bốn')-.1,tHo-.08,290,[['4–6 lớp lá dong dày',56,XANH],['chắn nước sôi bên ngoài',50,DH.den]]);
  boardDH(t,W(5,'hồ')-.15,S(3)-.08,290,[['Hồ tinh bột nếp nở đặc',52,DH.den],['ôm chặt sắc xanh!',60,XANH]]);
  return;
 }

 // ===== CẢNH 3: Cú bẻ lái! Không phải chất bảo quản thần kỳ, mà là luộc 100°C suốt 8–12 tiếng =====
 if(s==3){
  const b=N(7)-.12,tDiet=W(7,'diệt')-.15;
  cam(t,[
   [S(3)-.15,540,960,1.04],
   [b,540,960,1.0],
   [tDiet,540,1020,1.18],
   [S(4),540,1000,1.12]
  ]);
  giayDiep('#e8b86b');
  if(t<b){
   // Nửa đầu cảnh 3: Lật tẩy ngộ nhận "lọ thuốc bảo quản thần kỳ"
   lay(1,()=>{
    G(540,930,{k:pop(t,S(3)+.05,.4),r:.04*sin(t*2.5)},()=>{
     khac('loThuoc',[-190,-250,190,250],()=>{
      K('M-65 -225H65V-165H-65Z',DH.nau,9);
      K('M-48 -165H48L135 -60V195C135 225 95 235 0 235C-95 235 -135 225 -135 195V-60Z',DH.diep,11);
      K('M-118 20H118V195H-118Z',NGOC,7);
     });
     tx('?',0,145,118,DH.den);
     if(t>=W(6,'tưởng')-.1){
      const kX=pop(t,W(6,'tưởng')-.1,.3);
      G(0,10,{k:kX},()=>khac('gachCheo',[-220,-220,220,220],()=>{
       K('M-185 -155L-155 -185L185 155L155 185Z',DH.son,8);
       K('M155 -185L185 -155L-155 185L-185 155Z',DH.son,8);
      }));
     }
    });
   });
   khung();
   boardDH(t,W(6,'lái')-.15,b-.06,305,[['CÚ BẺ LÁI:',64,DH.son],['Chất bảo quản thần kỳ?',50,DH.den]]);
   return;
  }
  // Nửa sau cảnh 3: Nồi luộc 100°C hầm rền 8–12 tiếng thanh trùng tận lõi
  lay(1,()=>{
   sanGach(1485,'#c4833d');
   G(540,1455,{k:1.06},()=>noiBanh(t,{soi:1.25}));
   // Đồng hồ khắc gỗ 8–12 tiếng bên trái + Nhiệt kế 100°C bên phải
   G(215,735,{k:pop(t,W(7,'tám')-.2,.35)},()=>{
    khac('dongHo',[-135,-135,135,135],()=>{
     Kt(0,0,115,DH.diep,10);
     Net('M0 -92V-74M92 0H74M0 92V74M-92 0H-74M0 0L0 -68M0 0L54 32',8);
    });
    tx('8–12h',0,74,38,DH.son);
   });
   G(865,735,{k:pop(t,W(7,'trăm')-.2,.35)},()=>{
    khac('nhietKe',[-95,-165,95,165],()=>{
     K('M-28 -145H28V65H-28Z',DH.diep,9);
     Kt(0,95,52,DH.son,9);
     K('M-14 -115H14V65H-14Z',DH.son,5);
    });
    tx('100°C',0,-168,38,DH.son,{st:DH.diep,sw:8});
   });
   // Vi khuẩn & nấm mốc bị nhiệt quét bay và gạch chéo
   if(t>=tDiet){
    const pos=[[350,960],[730,950],[540,835],[420,760],[665,775]];
    pos.forEach(([x,y],i)=>{
     const q=cl((t-tDiet-i*.12)/.8),fade=1-q*.75;
     G(x+(x-540)*q*.45,y-90*q,{k:pop(t,tDiet+i*.08,.25)*(1-.25*q),a:fade,r:q*1.5},()=>khac('viKhuan'+(i%2),[-58,-58,58,58],()=>{
      Kt(0,0,32,i%2?'#7d6386':'#6c7f4e',7);
      Net('M-44 0H-32M32 0H44M0 -44V-32M0 32V44M-32 -32L-22 -22M22 22L32 32M32 -32L22 -22M-22 22L-32 32',5);
      Net('M-34 -34L34 34M34 -34L-34 34',7);
     }));
    });
   }
  });
  khung();
  boardDH(t,b+.08,S(4)-.08,295,[['100°C · 8–12 tiếng',64,DH.son],['diệt sạch khuẩn từ lõi!',52,DH.den]]);
  return;
 }

 // ===== CẢNH 4: Ép nặng ráo nước (hộp kín 3–4 ngày) + Nồi đồng Đông Sơn ~2.000 năm ở Thanh Hóa =====
 if(s==4){
  const b=N(9)-.12;
  if(t<b){
   const kEp=ss(t,W(8,'ép')-.1,W(8,'ép')+.85);
   cam(t,[
    [S(4)-.15,540,960,1.0],
    [W(8,'hộp')-.1,540,1010,1.14],
    [b,540,980,1.08]
   ]);
   giayDiep('#f0d8a8');
   lay(1,()=>{
    sanGach(1450,'#c98d48');
    // Mâm gỗ + Bánh chưng bọc kín lá xanh rền bị thớt gỗ & cối đá đè ép ráo nước
    G(540,1245,()=>{
     khac('banEp',[-300,90,300,155],()=>K('M-280 105H280V142H-280Z',DH.nau,9));
     G(0,18*kEp,{kx:1+.05*kEp,ky:1-.09*kEp},()=>banhChung(t,{boc:0,vui:1}));
     // Thớt gỗ và đá nặng hạ xuống từ trên
     const yDa=lerp(-350,-175,kEp);
     G(0,yDa,()=>{
      khac('thotEp',[-240,-24,240,28],()=>K('M-225 -16H225V20H-225Z',DH.nau,9));
      khac('coiDa',[-145,-145,145,-12],()=>K('M-115 -18L-95 -132H95L115 -18Z','#767d82',10));
      tx('ÉP RÁO',0,-60,36,DH.diep);
     });
     // Giọt nước thừa bắn ra hai bên khi ép
     if(kEp>.15){
      for(const s of [-1,1])for(let i=0;i<3;i++){
       const q=((t*1.4)+i*.33)%1;
       G(s*(175+q*115),65+q*45,{k:.8*(1-q*.4),a:1-q},()=>khac('giotNc',[-18,-18,18,18],()=>Kt(0,0,12,DH.cham,5)));
      }
     }
    });
    // Mũi tên vi khuẩn bên ngoài bật ngược khỏi lớp giáp lá kín
    if(t>=W(8,'hộp')-.2){
     for(const s of [-1,1]){
      G(540+s*330,960+14*sin(t*3+s),{kx:s},()=>khac('chanK',[-85,-55,85,55],()=>{
       K('M-70 -14H15L-10 -42L45 0L-10 42L15 14H-70Z',DH.son,6);
       Net('M58 -48V48',10);
      }));
     }
    }
   });
   khung();
   boardDH(t,S(4)+.12,W(8,'ba')-.15,290,[['Ép ráo + Giáp lá kín',56,XANH],['= Hộp thanh trùng tự nhiên',48,DH.den]]);
   boardDH(t,W(8,'ba')-.1,b-.06,290,[['Chỗ khô mát: 3–4 ngày',58,DH.son],['vẫn thơm ngon!',52,DH.den]]);
   return;
  }
  // Nửa sau cảnh 4: Nồi đồng Đông Sơn ~2.000 năm tuổi ở Thanh Hóa có vết lá họ dong lót đáy
  const tVet=W(9,'vết')-.15,tCac=W(9,'Các')-.1;
  cam(t,[
   [b,540,960,1.0],
   [tVet,500,940,1.22],
   [tCac,540,980,1.14],
   [S(5),540,960,1.06]
  ]);
  giayDiep('#e6c68a');
  lay(1,()=>{
   sanGach(1475,'#b87c3c');
   // Nồi đồng Đông Sơn 4 quai có hoa văn răng cưa, nghiêng miệng lộ vết lá họ dong xanh rỉ đồng dưới đáy
   G(465,945,{k:pop(t,b+.05,.4)},()=>{
    khac('noiDS',[-285,-250,285,260],()=>{
     // Quai nồi đồng
     for(const s of [-1,1])K(`M${s*215} -125C${s*275} -125 ${s*275} -25 ${s*210} -25`,null,12);
     // Thân nồi đồng rỉ xanh cổ kính
     K('M-225 -95H225L188 185C170 232 -170 232 -188 185Z',DONG,11);
     // Miệng nồi nghiêng nhìn vào lòng trong
     K('M-238 -95C-238 -188 238 -188 238 -95C238 -2 238 -2 0 -2C-238 -2 -238 -2 -238 -95Z','#35584a',11);
     K('M-212 -95C-212 -168 212 -168 212 -95C212 -22 -212 -22 -212 -95Z','#284237',8);
     // Hoa văn Đông Sơn trên thân nồi
     Net('M-198 18H198M-192 78H192',6);
     for(let i=-4;i<=4;i++)Net(`M${i*42-18} 72L${i*42} 24L${i*42+18} 72`,5);
    });
    // Vết lá họ dong màu xanh gỉ đồng in nguyên dưới lòng nồi
    const kLa=pop(t,W(9,'Đông')-.1,.45);
    G(0,-92,{k:.72*kLa,r:-.15},()=>tauLa('dongSon','#68b07a',1));
   });
   // Nhân vật Bánh Chưng đứng cạnh chắp tay ngưỡng mộ các cụ
   if(t>=tCac-.3){
    const u=pop(t,tCac-.25,.35),m=t>=tCac-.05?T.mouth(t,9):0;
    G(830,1175,{k:.66*u},()=>banhChung(t,{boc:1,m}));
   }
  });
  khung();
  boardDH(t,b+.1,S(5)-.08,290,[['Nồi đồng Đông Sơn',56,DONG],['~2.000 năm: vết lá họ dong!',50,DH.son]]);
  return;
 }

 // ===== CẢNH 5: Hỏi khán giả luộc mấy tiếng + Follow đón Tết =====
 cam(t,[
  [S(5)-.15,540,960,1.0],
  [N(11),540,940,1.06]
 ]);
 giayDiep('#ecc27a');
 lay(.4,()=>{canhDao(t,1);canhDao(t,-1)});
 lay(1,()=>{
  sanGach(1480,'#c78a44');
  G(310,1455,{k:.82},()=>noiBanh(t,{soi:.9}));
  G(715,1215,{k:.98},()=>banhChung(t,{boc:1,vui:1}));
  // Ba thẻ hỏi giờ luộc nhảy pop vui mắt: 8h? 10h? 12h?
  for(const [txt,x,y,i] of [['8h?',255,660,0],['10h?',540,585,1],['12h?',825,660,2]]){
   const u=pop(t,S(5)+.15+i*.18,.35);
   G(x,y+10*sin(t*2.4+i),{k:u,r:.06*sin(t*1.8+i)},()=>{
    khac('hoiGio'+i,[-115,-68,115,68],()=>K('M-102 -54H102V54H-102Z',i==1?DH.son:DH.diep,9));
    tx(txt,0,18,52,i==1?DH.diep:DH.den);
   });
  }
 });
 khung();
 boardDH(t,S(5)+.12,N(11)-.08,300,[['Nhà bạn luộc mấy tiếng?',56,DH.son]]);
}

export function over(t){
 // Bảng tiêu đề khắc gỗ Đông Hồ đầu tập (0..1.75s) và cuối tập (cuối 0.38s)
 const a=Math.max(1-ss(t,1.45,1.75),ss(t,T.dur-.38,T.dur-.12));
 if(a>0){
  c.save();c.globalAlpha=a;c.translate(0,(1-a)*-50);
  khac('biaTieuDe',[70,96,1010,435],()=>{
   K('M96 116H984V412H96Z',DH.diep,12);
   Net('M114 134H966V394H114Z',5);
   K('M285 100H795V162H285Z',DH.son,8);
  });
  tx('KHOA HỌC NGÀY TẾT',540,142,32,DH.diep);
  tx('Luộc 10 tiếng',540,260,82,DH.den);
  tx('sao bánh vẫn xanh?',540,356,76,XANH);
  c.restore();
 }
 if(T.scene(t)==0){
  boardDH(t,Math.max(1.85,W(0,'mười')-.1),N(1)-.1,295,[['Rau 10 phút: ÚA VÀNG',50,UA],['Bánh 10 tiếng: XANH NGỌC!',54,XANH]]);
 }
 boardDH(t,N(11)+.05,T.dur-.4,295,[['Follow để soi thêm chuyện hay',46,DH.den],['quanh mâm cỗ Tết nhé!',52,DH.son]]);
}

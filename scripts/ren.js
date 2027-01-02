// 人物库：大圆头、粗黑边、平涂。坐标：y 是脚底，s 是大小（1 = 全身约 560 高；近景用 1.7~2.2，把 y 放到画面外）
const K='#17131a',HEI='#0d0509',JIN='#ffb547';let uid=0;
const sui=s=>{s=(s*9301+49297)%2147483646+1;return()=>(s=s*16807%2147483647)/2147483647};
const ya=(a,b,x)=>{x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x)},hunhe=(a,b,k)=>a+(b-a)*k;
const tan=x=>x<=0?0:x>=1?1:1-Math.pow(2,-9*x)*Math.cos(x*9);                     // 弹出来
// 手绘抖边：同一条线每帧抖得一样，不闪
const dou=(d,n=1.5)=>/[AaZz]?[A]/.test(d)?d:(()=>{let i=0;return d.replace(/-?\d+(\.\d+)?/g,v=>{i++;return(+v+Math.sin(i*12.9898+d.length*.37)*n).toFixed(1)})})();
const P=(d,f,sw=7,ex='')=>`<path d="${dou(d)}" fill="${f}" stroke="${K}" stroke-width="${sw}" stroke-linejoin="round" stroke-linecap="round" ${ex}/>`;
const L=(d,c,w,ex='')=>`<path d="${dou(d,.9)}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${ex}/>`;
const at=(x,y,s,i,r=0,ex='')=>`<g transform="translate(${x.toFixed(2)},${y.toFixed(2)}) rotate(${r.toFixed(2)}) scale(${Array.isArray(s)?s.map(v=>v.toFixed(4)):s.toFixed(4)})" ${ex}>${i}</g>`;
const TOU='M0,-104 C64,-106 108,-58 107,4 C106,66 62,102 2,103 C-60,104 -106,66 -107,5 C-108,-58 -64,-103 0,-104Z';
const liang=(d,a=.25,w=9)=>L(d,`rgba(255,255,255,${a})`,w);
// 发型：hou 在头后面，qian 在脸前面
const FA={
 碎发:{hou:c=>P('M-112,20 C-136,-60 -96,-146 -6,-150 C92,-154 134,-70 112,18 C100,46 -96,50 -112,20Z',c),
  qian:c=>P('M-116,14 C-132,-40 -116,-104 -74,-128 L-88,-152 L-40,-140 L-22,-170 L4,-142 L46,-160 L52,-132 L96,-132 L92,-102 C122,-70 124,-20 114,16 L98,-34 L86,-4 L66,-50 L44,-16 L18,-56 L-8,-6 L-32,-52 L-56,-10 L-72,-46 L-92,6 L-100,-22Z',c)+liang('M-60,-112 C-34,-130 10,-134 40,-124')},
 长发:{hou:c=>P('M-118,-10 C-140,-96 -74,-150 4,-148 C88,-146 138,-84 124,0 C120,70 156,140 134,216 C112,236 80,214 74,190 L-74,190 C-84,222 -116,236 -138,210 C-152,140 -114,70 -118,-10Z',c),
  qian:c=>P('M-112,58 C-134,-50 -96,-134 -2,-136 C92,-136 134,-52 114,62 C106,22 100,-22 76,-60 C40,-50 0,-58 -30,-86 C-48,-52 -98,-28 -112,58Z',c)+liang('M-66,-92 C-40,-112 10,-116 46,-104',.35,10)},
 背头:{hou:c=>'',qian:c=>P('M-108,-18 C-126,-90 -84,-150 -14,-152 C30,-178 112,-142 116,-82 C118,-52 112,-30 106,-16 C100,-52 84,-76 58,-84 C10,-92 -50,-88 -80,-66 C-96,-52 -102,-36 -108,-18Z',c)+liang('M-66,-112 C-30,-134 30,-140 72,-118',.4)+L('M-40,-92 C-20,-120 20,-136 60,-134 M4,-92 C24,-112 54,-118 84,-106',K,4)},
 偏分:{hou:c=>'',qian:c=>P('M-110,-6 C-120,-50 -104,-88 -84,-96 C-90,-136 -20,-168 50,-148 C104,-140 130,-90 110,-6 C100,-30 94,-50 80,-60 C20,-44 -40,-62 -78,-62 C-96,-46 -102,-30 -110,-6Z',c)+liang('M-50,-112 C-10,-134 40,-130 72,-112',.3)},
 短直:{hou:c=>P('M-122,60 C-140,-70 -90,-142 0,-142 C92,-142 140,-70 122,60 C110,84 -110,84 -122,60Z',c),qian:c=>P('M-110,10 C-120,-70 -76,-128 0,-130 C78,-130 120,-70 110,10 C100,-24 92,-36 84,-44 L-84,-44 C-94,-34 -102,-20 -110,10Z',c)},
 寸头:{hou:c=>'',qian:c=>P('M-104,-24 C-106,-80 -60,-122 0,-122 C62,-122 106,-80 104,-24 C84,-62 50,-74 0,-74 C-50,-74 -84,-62 -104,-24Z',c)},
 卷发:{hou:c=>'',qian:c=>P('M-112,-14 C-142,-30 -136,-76 -108,-80 C-116,-118 -70,-142 -48,-122 C-34,-158 24,-156 34,-126 C66,-146 108,-118 100,-84 C134,-74 138,-30 110,-14 C98,-34 90,-50 70,-52 C50,-34 30,-60 10,-50 C-14,-36 -30,-62 -50,-50 C-74,-54 -98,-40 -112,-14Z',c)},
 双马尾:{hou:c=>P('M-100,-40 C-176,-60 -190,40 -158,92 C-140,70 -120,40 -98,10Z',c)+P('M100,-40 C176,-60 190,40 158,92 C140,70 120,40 98,10Z',c),qian:c=>P('M-108,0 C-122,-74 -70,-130 0,-130 C72,-130 122,-74 108,0 C90,-50 50,-66 6,-84 C-40,-62 -88,-44 -108,0Z',c)},
 光头:{hou:c=>'',qian:c=>liang('M-50,-78 C-30,-94 0,-96 20,-90',.6,10)}};
// 表情：biao=名字；kou=0~1 嘴张多大（说话用 shuo() 给）；zha=true 闭眼；look=-1~1 往左右看
function lian(c,o){const l=o.look||0,q=l*34,g=42,a=q-g*(1-Math.max(0,-l)*.25),b=q+g*(1-Math.max(0,l)*.25),B=o.biao||'发呆',sk=c.skin,k=o.kou||0,sg=Math.sign(l)||1;let s='';
 const mei=(x,d,w=8)=>L(`M${x-24},${d[0]} Q${x},${d[1]} ${x+24},${d[2]}`,K,w);
 const bi=x=>L(`M${x-25},8 Q${x},20 ${x+25},8`,K,7.5),mi=x=>L(`M${x-24},8 Q${x},-28 ${x+24},8`,K,8.5);
 const yan=(x,px,py,r=11,w=25,h=32,ir)=>o.zha?bi(x):`<ellipse cx="${x}" cy="2" rx="${w}" ry="${h}" fill="#fff" stroke="${K}" stroke-width="5.5"/>${ir?`<circle cx="${x+px}" cy="${2+py}" r="${r+5}" fill="${ir}"/>`:''}<circle cx="${x+px}" cy="${2+py}" r="${r}" fill="${K}"/><circle cx="${x+px+3}" cy="${-2+py}" r="${Math.max(2.4,r*.33)}" fill="#fff"/>`;
 const pi=(x,f,y,t)=>{if(o.zha)return'';const i='p'+uid++;return`<clipPath id="${i}"><ellipse cx="${x}" cy="2" rx="26" ry="33"/></clipPath><path clip-path="url(#${i})" d="M${x-30},-38 L${x+30},-38 L${x+29},${y+t} L${x-29},${y-t}Z" fill="${f}"/>`+L(`M${x-22},-15 Q${x},-50 ${x+22},-15`,K,5.5)+L(`M${x-28},${y-t} L${x+28},${y+t}`,K,8)};
 const daku=(y0,y1,w,ya_=1)=>{const i='k'+uid++,d=`M${q-w},${y0} Q${q},${y0+8} ${q+w},${y0} Q${q+w-4},${y1} ${q},${y1} Q${q-w+4},${y1} ${q-w},${y0}Z`;return`<clipPath id="${i}"><path d="${d}"/></clipPath><path d="${d}" fill="#6b1524"/><g clip-path="url(#${i})">${ya_?`<rect x="${q-w-4}" y="${y0-6}" width="${2*w+8}" height="${Math.min(20,(y1-y0)*.34)}" fill="#fff"/>`:''}<ellipse cx="${q}" cy="${y1}" rx="${w*.6}" ry="${(y1-y0)*.34}" fill="#f0616d"/></g><path d="${d}" fill="none" stroke="${K}" stroke-width="6.5" stroke-linejoin="round"/>`};
 const zui=(d,x=q)=>k>.12?`<ellipse cx="${x}" cy="60" rx="${15+k*7}" ry="${4+k*19}" fill="#6b1524" stroke="${K}" stroke-width="6.5"/><ellipse cx="${x}" cy="${64+k*12}" rx="${8+k*4}" ry="${k*7}" fill="#f0616d"/>`:L(d,K,8);
 const ir=c.tong;
 switch(B){
 case'大笑':s=mi(a)+mi(b)+mei(a,[-42,-52,-50])+mei(b,[-50,-52,-42])+daku(30,60+28*(.55+k*.6),46)+`<path d="M${a-34},12 q-14,18 -2,26 q14,-6 2,-26Z" fill="#8fdcff" stroke="${K}" stroke-width="4"/>`;break;
 case'坏笑':s=yan(a,l*9,6)+yan(b,l*9,6)+pi(a,sk,-6,3)+pi(b,sk,-6,-3)+L(`M${a-24},-34 L${a+22},-30`,K,9)+mei(b,[-46,-64,-50],9)+(k>.12?daku(44,58+k*26,30):L(`M${q-28},60 Q${q+8},76 ${q+32},52`,K,8)+L(`M${q+27},45 Q${q+38},47 ${q+38},57`,K,6));break;
 case'冷脸':s=yan(a,l*13,4,9,25,32,ir)+yan(b,l*13,4,9,25,32,ir)+pi(a,sk,-9,4*sg)+pi(b,sk,-9,4*sg)+L(`M${a-27},-40 L${a+24},-31`,K,c.nv?7:11)+L(`M${b-24},-31 L${b+27},-40`,K,c.nv?7:11)+zui(`M${q-20},58 Q${q},54 ${q+18},60`)+L(`M${a-14},40 h18`,'rgba(80,50,90,.28)',5)+L(`M${b-6},40 h18`,'rgba(80,50,90,.28)',5);break;
 case'翻眼':for(const x of[a,b])s+=yan(x,l*12,6,11,25,30)+pi(x,c.yanying||(c.nv?'#d79bb0':sk),-3,0)+(c.nv?L(`M${x+(x==a?-26:26)},-4 l${x==a?-13:13},-9 M${x+(x==a?-22:22)},-10 l${x==a?-9:9},-13`,K,6):'');
  s+=mei(a,[-46,-60,-46],7)+mei(b,[-50,-66,-50],7)+(k>.12||!c.nv?zui(`M${q-18},60 Q${q},50 ${q+18},60`):`<path d="M${q-20},60 Q${q-6},48 ${q},53 Q${q+8},48 ${q+20},56 Q${q+2},72 ${q-20},60Z" fill="#d8344f" stroke="${K}" stroke-width="5"/>`);break;
 case'震惊':s=yan(a,l*5,0,5,30,38)+yan(b,l*5,0,5,30,38)+mei(a,[-58,-74,-60])+mei(b,[-60,-74,-58])+`<ellipse cx="${q}" cy="${66}" rx="${17+k*4}" ry="${22+k*7}" fill="#6b1524" stroke="${K}" stroke-width="6.5"/><ellipse cx="${q}" cy="79" rx="10" ry="7" fill="#f0616d"/>`+`<path d="M${b+40},-52 q16,22 0,32 q-16,-10 0,-32Z" fill="#8fdcff" stroke="${K}" stroke-width="4"/>`;break;
 case'暴怒':s=yan(a,l*8,4,8)+yan(b,l*8,4,8)+pi(a,sk,-10,9)+pi(b,sk,-10,-9)+L(`M${a-28},-46 L${a+26},-22`,K,12)+L(`M${b-26},-22 L${b+28},-46`,K,12)+(()=>{const h=18+20*k,d=`M${q-34},${78+k*8} Q${q-30},${52-k*6} ${q},${50-k*6} Q${q+30},${52-k*6} ${q+34},${78+k*8} Q${q},${70+h*.5} ${q-34},${78+k*8}Z`;return`<path d="${d}" fill="#fff" stroke="${K}" stroke-width="7" stroke-linejoin="round"/>`+L(`M${q-28},${68+k*3} Q${q},${60+k*3} ${q+28},${68+k*3} M${q-13},${54-k*4} V${76+k*5} M${q+13},${54-k*4} V${76+k*5}`,K,4)})()+L('M70,-74 l12,12 m0,-16 l-14,20 M88,-84 l-4,16','#d8344f',6);break;
 case'燃':s=yan(a,l*9,3,9,26,31,ir||'#ffb52e')+yan(b,l*9,3,9,26,31,ir||'#ffb52e')+pi(a,sk,-12,7)+pi(b,sk,-12,-7)+L(`M${a-28},-46 L${a+26},-26`,K,12)+L(`M${b-26},-26 L${b+28},-46`,K,12)+zui(`M${q-22},58 Q${q+8},64 ${q+28},48`);break;
 case'难过':s=yan(a,l*6,8,10)+yan(b,l*6,8,10)+pi(a,sk,-10,-5)+pi(b,sk,-10,5)+mei(a,[-34,-50,-52])+mei(b,[-52,-50,-34])+zui(`M${q-20},64 Q${q},48 ${q+20},64`);break;
 case'慌':s=yan(a,l*6,2,7,27,34)+yan(b,l*6,2,7,27,34)+mei(a,[-46,-62,-60])+mei(b,[-60,-62,-46])+(k>.12?zui(''):L(`M${q-24},60 q8,-10 16,0 q8,10 16,0 q8,-10 16,0`,K,7))+`<path d="M${b+40},-50 q16,22 0,32 q-16,-10 0,-32Z" fill="#8fdcff" stroke="${K}" stroke-width="4"/>`;break;
 default:s=yan(a,l*7,3,7.5)+yan(b,l*7,3,7.5)+L(`M${a-22},-43 L${a+20},-43`,K,8)+L(`M${b-20},-43 L${b+22},-43`,K,8)+zui(`M${q-15},58 L${q+15},58`)}
 if(c.nv&&B!='翻眼'&&B!='大笑'&&!o.zha)s+=L(`M${a-24},-12 l-12,-8 M${b+24},-12 l12,-8`,K,6);
 if(c.hong)s+=`<ellipse cx="${a-20}" cy="42" rx="17" ry="9" fill="#ff8d8d" opacity=".5"/><ellipse cx="${b+20}" cy="42" rx="17" ry="9" fill="#ff8d8d" opacity=".5"/>`;
 return s}
function tou(c,o){const id='h'+uid++,h=FA[c.fa];if(o.jian)return P(TOU,HEI,7.5)+h.qian(HEI).replace(/<path[^>]*rgba\(255[^>]*>/g,'')+`<path d="M-66,16 Q-40,-4 -16,14 Q-40,28 -66,16Z M66,16 Q40,-4 16,14 Q40,28 66,16Z" fill="#ffe08a" opacity="${o.yanliang??1}"/>`;
 const g=o.guang??1;   // 1 光从右上来，-1 从左上来
 return`<clipPath id="${id}"><path d="${TOU}"/></clipPath><path d="${TOU}" fill="${c.skin}"/><g clip-path="url(#${id})"><path d="${TOU}" fill="none" stroke="${c.sh||'#dcb9a6'}" stroke-width="58" transform="translate(${26*g},-26) scale(1.16)" opacity=".75"/></g>`+P(TOU,'none',7.5)+(o.hui?`<g clip-path="url(#${id})" opacity="${o.hui}"><path d="M-110,30 q30,-34 62,-8 q40,-20 54,18 q50,-26 70,4 q30,-10 40,10 V110 H-110Z" fill="#4a444e" opacity=".75"/><path d="M-90,-40 q34,-22 58,4 q-10,26 -50,20Z M40,-60 q40,-10 52,18 q-20,22 -50,6Z" fill="#4a444e" opacity=".6"/></g>`:'')+lian(c,o)+h.qian(c.hc)+(c.jing?`<g fill="rgba(190,230,255,.25)" stroke="${K}" stroke-width="7"><circle cx="${(o.look||0)*34-42}" cy="2" r="34"/><circle cx="${(o.look||0)*34+42}" cy="2" r="34"/></g>`:'')}
// 手势：手的位置（右手 x 为正）。自己写 zs/ys=[x,y] 也行
const SHI={垂:[[-92,204],[92,204]],叉腰:[[-62,166],[62,166]],指:[[-92,204],[196,2]],举:[[-92,204],[168,-120]],双举:[[-168,-120],[168,-120]],摊:[[-168,84],[168,84]],握拳:[[-80,130],[80,130]],插兜:[[-52,190],[52,190]],捂嘴:[[-92,204],[30,-50]]};
function bi_(sx,sy,h,out,c,cu=25){let dx=h[0]-sx,dy=h[1]-sy,d=Math.hypot(dx,dy),R=186;if(d>R){dx*=R/d;dy*=R/d;d=R}const hx=sx+dx,hy=sy+dy,b=Math.sqrt(Math.max(0,93*93-d*d/4)),shu=Math.abs(dy)>Math.abs(dx),n=shu?-out*Math.sign(dy):out,ex=sx+dx/2+dy/d*b*n,ey=sy+dy/2-dx/d*b*n,p=`M${sx},${sy} Q${hunhe((sx+hx)/2,ex,1.25)},${hunhe((sy+hy)/2,ey,1.25)} ${hx},${hy}`;return[L(p,K,39)+L(p,c.xiu||c.yi,cu),`<circle cx="${hx}" cy="${hy}" r="21" fill="${c.skin}" stroke="${K}" stroke-width="6.5"/>`,hx,hy]}
// 画一个人。o: x,y,s,fan(左右翻),shi,zs,ys,zou(走路相位,一步=π),qing(歪身子度),wai(歪头度),ya(压扁 -.2~.2),di(头往下沉)，hui(脸熏黑 0~1)，ban(坐车里：脖子往下多少就切掉，150 左右)
function ren(c0,o){const c=o.jian?{...c0,skin:HEI,yi:HEI,xiu:HEI,ku:HEI,hc:HEI,deco:'',xie:HEI}:c0,sh=SHI[o.shi]||SHI.垂,w=o.zou,zs=o.zs||sh[0],ys=o.ys||sh[1];
 const sw=w==null?0:Math.sin(w),bob=w==null?0:-Math.abs(Math.cos(w))*12;let s='';
 const tui=(x,p)=>{const f=w==null?x*1.15:x+Math.sin(w+p)*50,lf=w==null?0:Math.max(0,Math.cos(w+p))*34,y=314-lf-bob;return L(`M${x},208 Q${(x+f)/2+6},${262-lf*.6} ${f},${y-6}`,K,38)+L(`M${x},208 Q${(x+f)/2+6},${262-lf*.6} ${f},${y-8}`,c.ku||'#2a3148',25)+P(`M${f-26},${y+20} Q${f-26},${y-6} ${f},${y-6} Q${f+30},${y-4} ${f+32},${y+20}Z`,c.xie||'#f4f1ea',6)};
 const T='M-46,-6 C-76,6 -86,60 -84,230 C-40,244 40,244 84,230 C86,60 76,6 46,-6 C20,10 -20,10 -46,-6Z',id='b'+uid++;
 const A=w==null?[zs,ys]:[[-86-sw*44,186],[86-sw*44,186]],za=bi_(-66,40,A[0],1,c),yb=bi_(66,40,A[1],-1,c);
 let zhi='';if(o.shi=='指'&&w==null)zhi=L(`M${yb[2]+10},${yb[3]} l34,-6`,K,22)+L(`M${yb[2]+8},${yb[3]} l34,-6`,c.skin,10);
 const shen=`<clipPath id="${id}"><path d="${T}"/></clipPath><path d="${dou(T)}" fill="${c.yi}"/><g clip-path="url(#${id})">${c.deco||''}<path d="M30,-20 C70,40 60,160 50,260 L120,260 L120,-20Z" fill="#000" opacity=".16"/></g>`+P(T,'none',7.5);
 const hy=(c.nv?-134:-114)+(o.di||0),qian=o.shi=='抱臂'?(()=>{const m=c.xiu||c.yi,d1='M-78,46 Q-104,128 -40,136 L58,122',d2='M78,46 Q106,140 40,146 L-48,118';return L(d1,K,39)+L(d1,m,26)+L(d2,K,39)+L(d2,m,26)+`<circle cx="-52" cy="114" r="20" fill="${c.skin}" stroke="${K}" stroke-width="6"/>`})():'';
 const shouqian=A[1][1]<20||A[0][1]<20||A[1][1]<150;
 const hb=at(0,hy,1.29,FA[c.fa].hou(c.hc),o.wai||0),hd=at(0,hy,1.29,tou(c,o),o.wai||0);
 s=(c.pi&&!o.jian?c.pi:'')+(o.pifeng||'')+hb+(o.ban?'':tui(-26,0)+tui(26,Math.PI))+(qian?'':za[0]+za[1]+(shouqian?'':yb[0]+yb[1]))+shen+(c.qianjia&&!o.jian?c.qianjia:'')+qian+hd+(!qian&&shouqian?yb[0]+zhi+yb[1]:'');
 if(o.ban){const i='n'+uid++;s=`<clipPath id="${i}"><rect x="-400" y="-500" width="800" height="${500+o.ban}"/></clipPath><g clip-path="url(#${i})">${s}</g>`}
 if(o.jian)s=s.replaceAll(K,JIN);
 const y_=o.ya||0,S=o.s||1;
 return(o.ying===false||o.jian?'':`<ellipse cx="${o.x}" cy="${o.y+2}" rx="${104*S}" ry="${15*S}" fill="#1a0a18" opacity=".4"/>`)+at(o.x,o.y+bob*S,[S*(1+y_*.6)*(o.fan?-1:1),S*(1-y_)],at(0,-334,1,s),o.qing||0)}
// 现成人物
const xiaofu=(z='#f3f0e6')=>`<path d="M-100,-20 L100,-20 L100,44 Q0,70 -100,44Z" fill="${z}"/><path d="M-100,50 Q0,76 100,50" stroke="#e9b949" stroke-width="8" fill="none"/>`+L('M0,0 V250',K,5)+`<path d="M-30,-10 L0,34 L30,-10" fill="#fff" stroke="${K}" stroke-width="6"/>`;
const XF={yi:'#33497f',deco:xiaofu(),ku:'#2a3148'},SK='#fbe6d4';
const REN={
 江澈:{fa:'碎发',hc:'#23222e',skin:'#fdecdc',sh:'#c9a7b4',...XF},
 江澈便装:{fa:'碎发',hc:'#23222e',skin:'#fdecdc',sh:'#b79ab4',yi:'#4a5470',ku:'#2b2d3a',deco:`<path d="M-44,-16 Q0,70 44,-16Z" fill="#e8e4dc" stroke="${K}" stroke-width="6"/>`+L('M-26,40 V104 M26,40 V104','#e8e4dc',7)},
 林薇:{fa:'长发',hc:'#8a4630',skin:'#ffe7d8',sh:'#e2a99c',yi:'#d9485c',xiu:'#ffe7d8',ku:'#ffe7d8',xie:'#d9485c',nv:1,deco:`<path d="M-62,-20 H62 L44,24 Q0,104 -44,24Z" fill="#ffe7d8" stroke="${K}" stroke-width="6"/>`,
  qianjia:`<path d="M-42,-4 Q0,112 42,-4" stroke="#8a6a1c" stroke-width="10" fill="none"/><path d="M-42,-4 Q0,112 42,-4" stroke="#ffe27a" stroke-width="5" fill="none"/><path d="M0,50 l12,14 -12,20 -12,-20Z" fill="#8ff0ff" stroke="${K}" stroke-width="3.5"/>`},
 赵峥:{fa:'背头',hc:'#c9a24a',skin:'#f6d9bd',sh:'#d3a283',yi:'#e9e6e0',ku:'#30303a',xie:'#8a3a2a',deco:`<path d="M-34,-16 L0,92 L34,-16Z" fill="#26222c" stroke="${K}" stroke-width="6"/><path d="M-60,-14 L-14,96 L-40,112 L-96,20Z M60,-14 L14,96 L40,112 L96,20Z" fill="#fff" stroke="${K}" stroke-width="6"/>`+L('M0,96 V250',K,5),qianjia:L('M-24,0 Q0,66 24,0','#ffd24a',7)},
 同学甲:{fa:'卷发',hc:'#8a4a2c',skin:SK,...XF},同学乙:{fa:'短直',hc:'#3b2740',skin:SK,hong:1,...XF},同学丙:{fa:'寸头',hc:'#2d2a32',skin:'#e9bf98',sh:'#c08f6b',...XF},同学丁:{fa:'偏分',hc:'#4a2f28',skin:'#f7d9bf',...XF},同学戊:{fa:'双马尾',hc:'#6c3424',skin:SK,hong:1,nv:1,...XF},同学己:{fa:'短直',hc:'#20242f',skin:SK,jing:1,...XF}};
// 说话时嘴怎么动：a~b 秒在说；眨眼：自动，每 3 秒多一次
const shuo=(t,a,b)=>t<a||t>b?0:Math.max(0,.55+.45*Math.sin(t*29.5)+.25*Math.sin(t*13.1))*Math.min(1,(b-t)*8);
const zhayan=(t,s=0)=>{const p=(t+s*1.37)%3.3;return p>3.18};
// 大笑时身子一颠一颠
const xiaodou=(t,s=0)=>({ya:.022*Math.sin(t*17+s*2),di:4*Math.sin(t*17+s*2),kou:.5+.5*Math.sin(t*17+s*2)});

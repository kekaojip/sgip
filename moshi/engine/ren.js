// 圆头小人：大圆头、细胳膊细腿、黑粗边。脸贴在球面上，转头五官会跟着滑过去。
import * as T from 'three';
import {V,v3,clamp,lerp,rng,wob,ss} from './core.js';
import {Sweep,bend,ik,flat,outline,ink,quan} from './mian.js';
import {zhou} from './liao.js';
// ───────── 脸 ─────────
const S=512,cache={};
/* face: {eye:'dian|bi|xiao|deng|kong|mi', brow:'ping|chou|nu|tiao|jing|wu', mouth:'ping|bie|lang|o|da|xiao|yao|ya|wai|huai', han:汗, lei:泪, hong:脸红, look:[x,y], zombie} */
export function faceTex(f,skin){const key=JSON.stringify([f,skin]);if(cache[key])return cache[key];const c=document.createElement('canvas');c.width=c.height=S;const g=c.getContext('2d');g.translate(S/2,S/2);const R=S/2;g.lineCap=g.lineJoin='round';g.strokeStyle=g.fillStyle='#0d0a09';
  const el=(x,y,a,b,r=0)=>{g.beginPath();g.ellipse(x*R,y*R,a*R,b*R,r,0,7);g.fill()},ln=(w,...p)=>{g.lineWidth=w*R;g.beginPath();g.moveTo(p[0]*R,p[1]*R);for(let i=2;i<p.length;i+=2)g.lineTo(p[i]*R,p[i+1]*R);g.stroke()},cv=(w,x0,y0,x1,y1,x2,y2)=>{g.lineWidth=w*R;g.beginPath();g.moveTo(x0*R,y0*R);g.quadraticCurveTo(x1*R,y1*R,x2*R,y2*R);g.stroke()};
  const [lx,ly]=f.look||[0,0],X=.315,Y=.12,eye=f.eye||'dian';
  if(f.hong){g.fillStyle='rgba(235,96,80,.32)';el(-.5,.4,.14,.08);el(.5,.4,.14,.08);g.fillStyle='#0d0a09'}
  if(f.hui){const r=rng(9);for(const[x,y,a,b,q]of[[-.5,.32,.2,.13,.5],[.56,.1,.13,.2,-.3],[.1,-.42,.3,.11,.15],[.34,.62,.17,.1,-.4],[-.62,-.12,.1,.16,.2],[-.12,.8,.2,.08,0]]){for(let i=0;i<9;i++){g.fillStyle=`rgba(34,28,26,${.10+r()*.14})`;el(x+(r()-.5)*a*.9,y+(r()-.5)*b*.9,a*(.45+r()*.6),b*(.45+r()*.6),q+(r()-.5)*.6)}}g.fillStyle='#0d0a09'}
  if(f.heiyan){g.fillStyle='rgba(60,40,60,.28)';el(-X,Y+.09,.17,.13);el(X,Y+.09,.17,.13);g.fillStyle='#0d0a09'}
  for(const s of[-1,1]){const x=s*X+lx*.09,y=Y+ly*.08;
    if(eye=='dian')el(x,y,.098,.126);
    else if(eye=='mi'){el(x,y+.02,.1,.055);ln(.045,x-.13,y-.03,x+.13,y-.03)}
    else if(eye=='bi')cv(.05,s*X-.13,Y-.01,s*X,Y+.13,s*X+.13,Y-.01);
    else if(eye=='xiao')cv(.055,s*X-.13,Y+.07,s*X,Y-.13,s*X+.13,Y+.07);
    else if(eye=='jin'){ln(.05,s*X+s*.11,Y-.09,s*X-s*.08,Y);ln(.05,s*X-s*.08,Y,s*X+s*.11,Y+.09)}
    else if(eye=='deng'||eye=='kong'){const z=eye=='kong';g.fillStyle=z?'#f3efcf':'#fffdf6';el(s*X,Y,.165,.175);g.lineWidth=.038*R;g.beginPath();g.ellipse(s*X*R,Y*R,.165*R,.175*R,0,0,7);g.stroke();g.fillStyle='#0d0a09';el(s*X+lx*.07,Y+ly*.07,z?.042:.06,z?.046:.07)}}
  const br=f.brow||'wu',bw=.062,by=-.19;
  for(const s of[-1,1]){const a=s*X,B={ping:[0,0],chou:[-.09,.045],nu:[.11,-.05],tiao:[s>0?-.09:0,s>0?-.05:0],jing:[-.13,-.1]}[br];if(B)ln(bw,a-s*.14,by+B[0],a+s*.14,by+B[1])}
  const mo=f.mouth||'ping',my=.52;const mx=lx*.05;g.save();g.translate(mx*R,0);
  if(mo=='ping')ln(.042,-.12,my,.12,my);else if(mo=='bie')cv(.045,-.12,my+.05,0,my-.08,.12,my+.05);else if(mo=='xiao')cv(.045,-.17,my-.04,0,my+.13,.17,my-.04);
  else if(mo=='lang'){g.lineWidth=.042*R;g.beginPath();for(let i=0;i<=24;i++)g.lineTo((-.16+i/24*.32)*R,(my+Math.sin(i/24*Math.PI*6)*.028)*R);g.stroke()}
  else if(mo=='wai')cv(.045,-.1,my+.02,.05,my+.03,.13,my-.06);
  else if(['o','da','yao','a'].includes(mo)){const [a,b]={o:[.068,.088],a:[.1,.075],da:[.135,.165],yao:[.2,.13]}[mo];el(0,my+.02,a,b);g.fillStyle='#7c2a24';el(0,my+.02+b*.35,a*.62,b*.42)}
  else if(mo=='huai'){g.beginPath();g.moveTo(-.2*R,(my-.04)*R);g.quadraticCurveTo(0,(my+.02)*R,.2*R,(my-.04)*R);g.quadraticCurveTo(0,(my+.26)*R,-.2*R,(my-.04)*R);g.fill();g.fillStyle='#7c2a24';el(0,my+.1,.07,.03)}
  else if(mo=='ya'){g.fillStyle='#e9e4c4';g.lineWidth=.036*R;g.beginPath();g.roundRect(-.2*R,(my-.075)*R,.4*R,.16*R,.05*R);g.fill();g.stroke();for(const x of[-.1,0,.1])ln(.026,x,my-.07,x,my+.08);ln(.026,-.2,my,.2,my)}
  g.restore();
  const drop=(x,y,r)=>{g.fillStyle='#8fd0f2';g.strokeStyle='#2b6f97';g.lineWidth=.016*R;g.beginPath();g.moveTo(x*R,(y-r*1.7)*R);g.bezierCurveTo((x+r*1.2)*R,(y-r*.1)*R,(x+r)*R,(y+r)*R,x*R,(y+r)*R);g.bezierCurveTo((x-r)*R,(y+r)*R,(x-r*1.2)*R,(y-r*.1)*R,x*R,(y-r*1.7)*R);g.fill();g.stroke()};
  if(f.han)drop(.66,.2+(f.han>1?.14:0),.064);if(f.lei){drop(-X-.02,.36,.05);drop(X+.02,.42,.05)}
  if(f.xie){g.fillStyle='#8c1f1a';for(const[x,y,a,b]of[[.16,.66,.05,.1],[-.12,.68,.035,.07],[.06,.7,.09,.03],[-.55,.2,.05,.03]])el(x,y,a,b)}
  const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return cache[key]=t}
// 球的一块，正投影贴脸
export function facePatch(r){const g=new T.SphereGeometry(r,40,30,Math.PI*0,Math.PI,.12*Math.PI,.82*Math.PI),p=g.attributes.position,uv=g.attributes.uv;for(let i=0;i<p.count;i++)uv.setXY(i,.5+p.getX(i)/r/2,.5+p.getY(i)/r/2);return g}
// ───────── 头发 ─────────
// edge(a)：a=0 正前、±π 正后，返回发际线高度（-1 下巴~1 头顶）
// jian：一撮一撮大小不一的发尖，n 越大越密
const jian=(a,n,amp,sd=1)=>{const x=a*n+40,i=Math.floor(x),f=x-i,r=rng(i*17+sd*131),p=.25+r()*.5,g=.45+r()*.75,h=f<p?f/p:(1-f)/(1-p);return -amp*g*h**1.2};
export const FA={
  suifa:{edge:a=>{const b=Math.abs(a);return b<1.3?.54+jian(a,2.3,.5,2)+jian(a,7,.05,4):b<1.7?.06+jian(a,4,.24,3):-.3+jian(a,4.6,.26,5)},zuan:[[.5,.2,.085],[-1.0,.42,.07],[2.5,.5,.08],[1.5,.55,.06]]},       // 碎刘海短发，头顶炸毛
  cuntou:{edge:a=>{const b=Math.abs(a);return b<1.25?.52+jian(a,6.5,.1,2):b<1.65?.2+jian(a,8,.08,3):-.1+jian(a,9,.07,5)}},                                  // 寸头
  guotou:{edge:a=>{const b=Math.abs(a);return b<1.3?.32+jian(a,6,.11,2):b<1.6?-.08+jian(a,6,.1,3):-.4+jian(a,7,.1,5)}},                                  // 锅盖头
  piantou:{edge:a=>{const b=Math.abs(a);return b<1.3?.46+.2*Math.sin(a*1.1+.5)+jian(a,2.7,.36,7):b<1.7?.06+jian(a,5,.2,3):-.32+jian(a,5,.18,5)},zuan:[[-.8,.3,.07],[2.4,.5,.06]]},        // 偏分
  mawei:{edge:a=>{const b=Math.abs(a);return b<.95?.5+jian(a,2.4,.4,9):b<1.45?-.12+jian(a,4.4,.3,3):-.16+jian(a,8,.05,5)},tail:1},                        // 马尾，两边留鬓角
  duanfa:{edge:a=>{const b=Math.abs(a);return b<1.0?.36+jian(a,5,.16,2):b<1.3?-.46+jian(a,6,.14,3):-.78+jian(a,6,.12,5)},fat:1.05},         // 齐耳短发
  juan:{edge:a=>{const b=Math.abs(a);return b<1.35?.42+jian(a,4,.1,2):b<1.7?0:-.3},tuan:26},                    // 卷毛
  shufa:{edge:a=>{const b=Math.abs(a);return b<1.2?.56+.05*Math.cos(a*2)+jian(a,9,.03,4):b<1.65?.12+jian(a,8,.05,3):-.34+jian(a,8,.05,5)},ji:1},                 // 束发，头顶一个髻
  nufa:{edge:a=>{const b=Math.abs(a);return b<1.2?.5+jian(a,3.4,.22,6):b<1.65?.08+jian(a,5,.2,3):-.3+jian(a,5,.16,5)},zuan:[[.2,.12,.13],[-.9,.42,.11],[.95,.45,.12],[2.2,.5,.12],[-2.3,.5,.11],[3.1,.35,.13],[-.25,.5,.07],[1.6,.8,.09],[-1.6,.8,.09]]},   // 怒发冲冠
  baifa:{edge:a=>{const b=Math.abs(a);return b<1.2?.9:b<1.6?.1+jian(a,6,.12,3):-.33+jian(a,7,.1,5)}},                                                   // 秃顶一圈，老人
};
function hairGeo(R,h){const nA=220,nB=14,P=[],I=[],U=[];for(let i=0;i<=nA;i++){const a=(-Math.PI-.06)+i/nA*(2*Math.PI+.12),ye=clamp(h.edge(a),-.95,.96),th1=Math.acos(ye);
    for(let j=0;j<=nB;j++){const k=j/nB,th=th1*k;let r=R*(h.fat||1)*(1.035+.035*Math.sin(k*2.6));const top=Math.exp(-((th-.42)**2)/.09);if(h.zuan)r+=R*.035*Math.abs(Math.sin(a*4.5+.6))*top;
      P.push(Math.sin(th)*Math.sin(a)*r,Math.cos(th)*r,Math.sin(th)*Math.cos(a)*r);U.push(i/nA,k);if(i<nA&&j<nB){const q=i*(nB+1)+j;I.push(q,q+1,q+nB+1,q+1,q+nB+2,q+nB+1)}}}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('uv',new T.Float32BufferAttribute(U,2));g.setIndex(I);g.computeVertexNormals();return g}
// ───────── 衣服上的线 ─────────
function cloth(kind,color,o){const c=document.createElement('canvas');c.width=1024;c.height=768;const g=c.getContext('2d'),W=1024,H=768,hex='#'+new T.Color(color).getHexString();g.fillStyle=hex;g.fillRect(0,0,W,H);const r=rng(7+(o.seed||0));
  // 布面：竖着的软褶、织纹、下摆和腋下发暗
  for(let i=0;i<34;i++){const x=r()*W,y=160+r()*300,h=140+r()*380,w=10+r()*34,a=r()<.6;const q=g.createLinearGradient(x-w,0,x+w,0);q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(.5,a?`rgba(0,0,0,${.05+r()*.07})`:`rgba(255,250,235,${.03+r()*.05})`);q.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=q;g.save();g.translate(x,y);g.rotate((r()-.5)*.35);g.translate(-x,-y);g.fillRect(x-w,y,w*2,h);g.restore()}
  g.globalAlpha=.05;for(let i=0;i<5200;i++){g.fillStyle=r()<.5?'#000':'#fff';g.fillRect(r()*W,r()*H,3+r()*7,1.4)}g.globalAlpha=1;
  let q=g.createLinearGradient(0,H*.72,0,H);q.addColorStop(0,'rgba(20,14,16,0)');q.addColorStop(1,'rgba(20,14,16,.26)');g.fillStyle=q;g.fillRect(0,0,W,H);for(const x of[W*.25,W*.75]){q=g.createRadialGradient(x,190,10,x,250,150);q.addColorStop(0,'rgba(14,10,14,.36)');q.addColorStop(1,'rgba(14,10,14,0)');g.fillStyle=q;g.fillRect(0,0,W,H)}
  g.lineCap=g.lineJoin='round';const M=W/2,L=(w,a,...p)=>{g.strokeStyle=`rgba(12,9,10,${a})`;g.lineWidth=w;g.beginPath();g.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)g.lineTo(p[i],p[i+1]);g.stroke()},
   feng=(...p)=>{g.setLineDash([9,8]);L(2.4,.38,...p);g.setLineDash([])},hou=(x,y,w,h)=>{const q=g.createLinearGradient(0,y,0,y+h);q.addColorStop(0,'rgba(255,248,230,.13)');q.addColorStop(1,'rgba(0,0,0,.15)');g.fillStyle=q;g.fillRect(x,y,w,h)},kou=(x,y)=>{g.fillStyle='rgba(8,6,8,.5)';g.beginPath();g.arc(x+1.5,y+2.5,9,0,7);g.fill();g.fillStyle='#d5c7a2';if(kind=='dayi'||kind=='jiake')g.fillStyle='#2a2320';g.beginPath();g.arc(x,y,7.5,0,7);g.fill();g.fillStyle='rgba(255,255,255,.35)';g.beginPath();g.arc(x-2,y-2.5,2.4,0,7);g.fill()},
   dai=(x,y,w,h,gai)=>{hou(x,y,w,h);L(5,.85,x,y,x,y+h-8,x+8,y+h,x+w-8,y+h,x+w,y+h-8,x+w,y);feng(x+8,y+8,x+8,y+h-10,x+w-8,y+h-10,x+w-8,y+8);if(gai){hou(x-4,y-6,w+8,gai);L(5,.95,x-4,y-6,x+w+4,y-6,x+w+4,y+gai-10,x+w/2,y+gai,x-4,y+gai-10,x-4,y-6)}else L(5,.95,x,y,x+w,y)},
   lian=(y0,y1)=>{g.fillStyle='rgba(20,18,20,.55)';g.fillRect(M-6,y0,12,y1-y0);g.fillStyle='rgba(222,214,196,.75)';for(let y=y0;y<y1;y+=9)g.fillRect(M-4+(y/9%2|0)*3,y,5,5);L(3,.7,M-9,y0,M-9,y1);L(3,.7,M+9,y0,M+9,y1);feng(M-22,y0+10,M-22,y1);feng(M+22,y0+10,M+22,y1)};
  if(kind=='dayi'){L(5,.9,M+6,110,M+6,H);feng(M+20,120,M+20,H-14);for(const y of[215,315,415,515])kou(M-14,y);dai(M-190,450,110,130,40);dai(M+80,450,110,130,40);L(4,.5,0,H-22,W,H-22);L(4.5,.55,0,350,W,350);feng(0,362,W,362)}
  if(kind=='maoyi'||kind=='weiyi'){lian(120,H);L(5,.85,M-150,640,M-108,470,M-22,470);L(5,.85,M+150,640,M+108,470,M+22,470);feng(M-138,640,M-98,482,M-26,482);feng(M+138,640,M+98,482,M+26,482);hou(0,H-64,W,64);L(5,.9,0,H-64,W,H-64);for(let x=0;x<W;x+=13)L(2.5,.22,x,H-60,x,H)}
  if(kind=='jiake'){L(5,.9,M+6,104,M+6,H);feng(M+20,110,M+20,H-60);dai(M-170,215,100,110,36);dai(M+70,215,100,110,36);for(const y of[190,300,410,520,630])kou(M-12,y);hou(0,H-78,W,78);L(5,.95,0,H-78,W,H-78);feng(0,H-66,W,H-66);L(4,.5,M-130,350,M-150,H-80);L(4,.5,M+130,350,M+150,H-80)}
  if(kind=='chenshan'){L(4,.8,M+8,96,M+8,H);feng(M+20,110,M+20,H);for(let y=170;y<700;y+=98)kou(M-6,y);dai(M+62,240,92,100);g.globalAlpha=.09;g.fillStyle='#fff';for(let x=0;x<W;x+=46)g.fillRect(x,0,9,H);g.globalAlpha=1}
  if(kind=='weiyi'){g.fillStyle='rgba(240,232,212,.75)';g.fillRect(0,300,W,34);g.fillRect(0,352,W,14);lian(290,380)}
  if(kind=='yurong'){for(let y=196,k=0;y<H-30;y+=92,k++){const q=g.createLinearGradient(0,y-92,0,y);q.addColorStop(0,'rgba(0,0,0,.24)');q.addColorStop(.3,'rgba(255,240,215,.13)');q.addColorStop(.6,'rgba(255,240,215,.04)');q.addColorStop(1,'rgba(0,0,0,.2)');g.fillStyle=q;g.fillRect(0,y-92,W,92);g.strokeStyle='rgba(12,8,8,.8)';g.lineWidth=5;g.beginPath();for(let x=0;x<=W;x+=16)g.lineTo(x,y+Math.sin(x*.05+k)*2.6);g.stroke();for(let x=8;x<W;x+=24+r()*30){L(2.4,.28,x,y-4,x+(r()-.5)*12,y-18-r()*16);L(2.4,.28,x+6,y+4,x+(r()-.5)*12,y+16+r()*14)}}lian(100,H);L(5,.8,M-170,520,M-120,600);L(5,.8,M+170,520,M+120,600);hou(0,H-34,W,34)}
  if(kind=='shenyi'){const B='#'+new T.Color(o.bian??0x8c2a22).getHexString(),yd=(o.yao??.4)*H,band=(w,...p)=>{g.lineCap='butt';g.strokeStyle='rgba(8,6,8,.9)';g.lineWidth=w+9;g.beginPath();g.moveTo(p[0],p[1]);g.quadraticCurveTo(p[2],p[3],p[4],p[5]);g.stroke();g.strokeStyle=B;g.lineWidth=w;g.stroke();g.strokeStyle='rgba(230,190,110,.5)';g.lineWidth=3;g.stroke();g.lineCap='round'};
    band(34,M-120,70,M-60,yd*.45,M+6,yd*.62);band(38,M+124,70,M+40,yd*.6,M-170,yd+8);L(4.5,.7,M-150,yd+50,M-190,H);band(26,M-168,yd+60,M-205,H*.8,M-214,H);
    g.fillStyle=B;g.fillRect(0,H-52,W,52);g.fillStyle='rgba(8,6,8,.9)';g.fillRect(0,H-57,W,6);g.strokeStyle='rgba(230,190,110,.42)';g.lineWidth=3.5;for(let x=0;x<W;x+=40){g.strokeRect(x+7,H-40,24,24);g.strokeRect(x+14,H-33,10,10)}
    const D='#'+new T.Color(o.dai??0x1a1618).getHexString();g.fillStyle='rgba(8,6,8,.95)';g.fillRect(0,yd-7,W,62);g.fillStyle=D;g.fillRect(0,yd,W,48);g.fillStyle='rgba(255,240,210,.12)';g.fillRect(0,yd+4,W,8);g.fillStyle='#c9a24a';g.beginPath();g.roundRect(M-26,yd+6,52,36,8);g.fill();L(4,.9,M-26,yd+6,M+26,yd+6,M+26,yd+42,M-26,yd+42,M-26,yd+6);
    for(const x of[M-44,M-14]){g.fillStyle=D;g.fillRect(x,yd+50,20,H*.24);L(4,.85,x,yd+50,x,yd+50+H*.24,x+20,yd+50+H*.24,x+20,yd+50)}}
  if(o?.fanguang)for(const y of[H*.36,H*.62]){g.fillStyle='#d8d23a';g.fillRect(0,y-10,W,54);g.fillStyle='#dfe4e4';g.fillRect(0,y+4,W,26);g.fillStyle='rgba(20,20,20,.4)';g.fillRect(0,y-12,W,3);g.fillRect(0,y+44,W,3);for(let x=0;x<W;x+=9){g.fillStyle='rgba(90,100,104,.25)';g.fillRect(x,y+4,2,26)}}
  if(o?.zang){const r=rng(o.zang);for(let i=0;i<60;i++){g.fillStyle=`rgba(45,28,16,${.05+r()*.1})`;g.beginPath();g.ellipse(r()*W,240+r()*528,10+r()*70,6+r()*36,r()*3,0,7);g.fill()}for(let i=0;i<9;i++){const x=r()*W,y=300+r()*400;L(4,.8,x,y,x+20+r()*30,y+8,x+40+r()*30,y-6);g.fillStyle='rgba(16,11,11,.75)';g.beginPath();g.ellipse(x+30,y+3,18,5,.1,0,7);g.fill()}}
  const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t}
const wen=c=>new T.Color(c).multiplyScalar(.8);
// 护臂：旧书本裹一圈，两头和中间缠胶带
function padTex(seed,mid=1){const c=document.createElement('canvas');c.width=768;c.height=256;const g=c.getContext('2d'),r=rng(seed*7+1);g.fillStyle='#d9cba8';g.fillRect(0,0,768,256);for(let i=0;i<5;i++){const x=i*154;g.fillStyle=['#cdbf9c','#e0d4b6','#d2c5a4'][i%3];g.fillRect(x,0,150,256);g.fillStyle='rgba(60,46,34,.5)';g.fillRect(x+150,0,4,256);if(i%2==seed%2){g.fillStyle=['#9e3527','#2f5577','#b5762c'][(seed+i)%3];g.fillRect(x+10,40,130,26);g.fillRect(x+10,186,44,34)}g.fillStyle='rgba(52,44,40,.62)';for(let y=78;y<180;y+=11)g.fillRect(x+12,y,60+r()*66,4)}
  const T1=(y,h)=>{const q=g.createLinearGradient(0,y,0,y+h);q.addColorStop(0,'#7d858a');q.addColorStop(.35,'#6a7277');q.addColorStop(1,'#4c5358');g.fillStyle=q;g.fillRect(0,y,768,h);g.fillStyle='rgba(20,22,26,.75)';g.fillRect(0,y-3,768,4);g.fillRect(0,y+h-1,768,4);for(let i=0;i<26;i++){g.fillStyle=r()<.5?'rgba(255,255,255,.1)':'rgba(0,0,0,.14)';g.fillRect(r()*768,y+r()*h*.8,20+r()*80,2.5)}g.fillStyle='rgba(16,18,22,.5)';g.fillRect(r()*700,y,4,h)};T1(0,48);T1(208,48);if(mid)T1(106,42);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t}
const dai=(u,...c)=>c.reduce((s,[a,b])=>s+ss(a-.035,a+.02,u)*(1-ss(b-.02,b+.035,u)),0);
// ───────── 人 ─────────
export const D={R:.2,hip:.78,neck:1.285,up:.255,fore:.25,thigh:.355,shin:.355};
/* o: {skin, hair:'suifa', hairColor, top:'dayi|maoyi|jiake|chenshan|yurong|weiyi', color, len 衣服下摆离地, pants, shoes, scale, hujian 护臂, toudeng 头灯, maozi 帽子颜色, weijin 围巾颜色, bao 背包颜色, zang 脏的种子, jiangshi 丧尸} */
export class Ren{
  constructor(o={}){this.o=o={skin:o.jiangshi?0xa9bd9c:0xfbc79a,hair:'suifa',hairColor:0x080606,top:'maoyi',color:0x8d95a0,pants:0x2f3040,shoes:0xe9e8e4,scale:1,...o};const G=this.obj=new T.Group();G.rotation.order='YXZ';G.scale.setScalar(o.scale);
    const len=this.len=o.len??({dayi:.42,yurong:.66,jiake:.7,shenyi:.13}[o.top]??.64);const sk=flat(o.skin,{e:.13}),zt=(a,b)=>{const q=zhou().clone();q.repeat.set(a,b);q.offset.set((o.seed||0)*.37,.2);q.needsUpdate=true;return q},cl=flat(0,{map:cloth(o.top,o.color,{...o,yao:clamp(.40/(D.neck-.02-(o.len??.13)),.2,.62)}),zhou:zt(2,1),zs:.42}),sl=flat(o.sleeve??o.color,{zhou:zt(1,1),zs:.6}),pt=flat(o.pants,{zhou:zt(1,1.4),zs:.6}),sh=flat(o.shoes);this.fat=o.fat??1;
    const mk=(r,s,m,w)=>{const q=new Sweep(r,s,m,{ink:w??1});G.add(q.mesh);return q};
    this.torso=mk(30,40,cl);this.arm=[mk(26,18,sl),mk(26,18,sl)];this.leg=[mk(28,18,pt),mk(28,18,pt)];this.hand=[mk(14,16,sk),mk(14,16,sk)];this.shoe=[mk(14,18,sh),mk(14,18,sh)];
    // 领子、帽兜是真做出来的，跟着脖子走
    const N=this.neck=new T.Group();G.add(N);const nc=flat(new T.Color(o.color).multiplyScalar(.93),{zhou:zt(2,1),zs:.7}),nd=flat(new T.Color(o.color).multiplyScalar(.5)),t=o.top;
    if(t=='shenyi'){const bc=flat(o.bian??0x8c2a22),f=a=>(1+Math.cos(a))/2;N.add(quan(a=>V(Math.sin(a)*.09,lerp(.006,-.036,f(a)**2),Math.cos(a)*lerp(.084,.094,f(a))),a=>[.011,lerp(.026,.02,f(a)),-.35],bc),quan(a=>V(Math.sin(a)*.072,.008,Math.cos(a)*.07),a=>[.009,.02,-.1],flat(0xe6dcc6),{ink:.5}));
      const xm=flat(o.sleeve??o.color,{zhou:zt(1.4,1),zs:.8,p:{side:T.DoubleSide}});this.xiu=[0,1].map(()=>[mk(18,26,xm),mk(10,26,flat(o.bian??0x8c2a22,{p:{side:T.DoubleSide}}))])}
    else if(t=='maoyi'||t=='weiyi'){const f=a=>(1+Math.cos(a))/2;N.add(quan(a=>{const k=f(a);return V(Math.sin(a)*lerp(.098,.085,k),lerp(.012,-.052,k**2)+.006*Math.sin(a*5),Math.cos(a)*lerp(.098,.082,k))},a=>{const k=f(a);return[lerp(.052,.025,k)+.004*Math.sin(a*7+1),lerp(.042,.03,k)+.004*Math.sin(a*9),.35]},nc),quan(a=>V(Math.sin(a)*.074,lerp(.018,-.022,f(a)**2),Math.cos(a)*.072),a=>[.014,.026,.2],nd,{ink:0}));const bag=new Sweep(16,26,nc,{ink:.8});bag.set(u=>V(0,lerp(.02,-.17,u),-.098-.034*Math.sin(u*2.6)),u=>[lerp(.1,.05,u*u),.036+.02*Math.sin(u*3)],{front:V(0,0,-1),capA:.5,capB:.9});N.add(bag.mesh);
      for(const s of[-1,1]){const w=flat(0xd8d0bd),q=new Sweep(12,8,w,{ink:.5});q.set(bend(V(s*.026,-.075,.106),V(s*.031,-.11,.124),V(s*.029,-.175,.113)),u=>[.0042,.0042]);N.add(q.mesh);const e=new T.Mesh(new T.CylinderGeometry(.0052,.0052,.018,10),flat(0x4a4d52));e.position.set(s*.029,-.183,.113);outline(e,.4);N.add(e)}}
    else if(t=='yurong'){if(o.weijin==null)N.add(quan(a=>V(Math.sin(a)*.088,-.008+.004*Math.sin(a*6),Math.cos(a)*.086),a=>[.022,.036+.003*Math.sin(a*11),.1],nc),quan(a=>V(Math.sin(a)*.07,.014,Math.cos(a)*.068),a=>[.012,.018,.1],nd,{ink:0}))}
    else if(o.weijin==null){const sm=t=='chenshan'?.75:1,hi=t=='dayi'?1.2:1;N.add(quan(a=>{const d=Math.min(a,2*Math.PI-a),k=1-ss(.25,1.0,d);return V(Math.sin(a)*(.089+.012*k),lerp(-.012,-.034*hi,k),Math.cos(a)*(.082+.016*k))},a=>{const d=Math.min(a,2*Math.PI-a),k=1-ss(.2,.95,d);return[.0085,lerp(.026,.05*hi,k)*sm,-.42]},nc,{gap:.36}),quan(a=>V(Math.sin(a)*.07,.004,Math.cos(a)*.066),a=>[.01,.026,.05],nd,{ink:0}))}
    this.cuff=[mk(10,18,t=='shenyi'?sk:nc,.8),mk(10,18,t=='shenyi'?sk:nc,.8)];
    this.scarf=o.weijin!=null?mk(14,30,flat(o.weijin)):null;this.scarfTail=o.weijin!=null?mk(16,14,flat(o.weijin)):null;
    if(o.hujian){this.pad=[0,1].map(i=>[mk(30,26,flat(0,{map:padTex(i+3)})),mk(24,26,flat(0,{map:padTex(i+8,0)}))])}
    if(o.bao!=null){this.pack=mk(18,26,flat(o.bao));this.strap=[mk(18,10,flat(new T.Color(o.bao).multiplyScalar(.7))),mk(18,10,flat(new T.Color(o.bao).multiplyScalar(.7)))]}
    const H=this.head=new T.Group();H.rotation.order='YXZ';G.add(H);const R=D.R;const ball=new T.Mesh(new T.SphereGeometry(R,48,36),sk);ball.castShadow=ball.receiveShadow=true;outline(ball);H.add(ball);
    this.face=new T.Mesh(facePatch(R*1.006),new T.MeshStandardMaterial({transparent:true,roughness:1,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2}));H.add(this.face);
    const h=FA[o.hair];if(h){const m=o.hairColor===0x080606?new T.MeshBasicMaterial({color:0x080606,side:T.DoubleSide}):flat(o.hairColor,{e:.05,p:{side:T.DoubleSide}}),q=new T.Mesh(hairGeo(R,h),m);q.castShadow=true;outline(q,.8);H.add(q);const bu=(g,p,e)=>{const x=new T.Mesh(g,m);x.position.copy(p);if(e)x.quaternion.setFromUnitVectors(V(0,1,0),e);x.castShadow=true;outline(x,.8);H.add(x);return x};
      for(const[az,el,len]of h.zuan||[]){const d=V(Math.sin(az)*Math.sin(el),Math.cos(el),Math.cos(az)*Math.sin(el)),e=d.clone().add(V(Math.sin(az)*.55,.1,Math.cos(az)*.55)).normalize();bu(new T.ConeGeometry(R*.34,R*(.35+len*3.6),12),d.multiplyScalar(R*1.02).addScaledVector(e,R*len*.6),e)}
      if(h.tuan){const r=rng(5);for(let i=0;i<h.tuan;i++){const y=lerp(.98,.2,(i/h.tuan)),a=i*2.4,q=Math.sqrt(1-y*y);if(Math.cos(a)>.55&&y<.55)continue;bu(new T.SphereGeometry(R*(.2+r()*.07),14,10),V(Math.sin(a)*q,y,Math.cos(a)*q).multiplyScalar(R*1.02))}}
      if(h.ji&&!o.guan){bu(new T.SphereGeometry(R*.3,20,14),V(0,R*1.22,-R*.12));const p=new T.Mesh(new T.CylinderGeometry(.007,.007,.2,8),flat(0xc9a24a));p.rotation.z=1.5;p.position.set(0,R*1.2,-R*.12);H.add(p)}
      if(h.tail){this.tail=new Sweep(18,14,m);H.add(this.tail.mesh)}}
    if(o.toudeng){const c=o.toudeng===true||o.toudeng===1?0xd98f3e:o.toudeng,b=new T.Mesh(new T.TorusGeometry(R*1.115,.012,12,64),flat(c));b.rotation.x=Math.PI/2-.16;b.position.y=R*.42;b.scale.set(.95,.95,1.9);outline(b,.6);H.add(b);const g=new T.Group();g.position.set(0,R*.6,R*1.0);g.rotation.x=-.25;H.add(g);const cy=(r,h,z,m)=>{const q=new T.Mesh(new T.CylinderGeometry(r,r,h,28),m);q.rotation.x=Math.PI/2;q.position.z=z;g.add(q);return q};outline(cy(.047,.03,.0,flat(0x2a2f36)),.7);outline(cy(.041,.03,.022,flat(0x1b1f25)),.5);cy(.033,.004,.039,flat(0x9aa2a8));this.lens=cy(.029,.004,.041,new T.MeshBasicMaterial({color:o.deng?0xfff4d0:0xb9ccd6}))}
    if(o.guan){const g=new T.Group();H.add(g);const ad=(geo,m,x,y,z,rx=0,w=.8)=>{const q=new T.Mesh(geo,m);q.position.set(x,y,z);q.rotation.x=rx;q.castShadow=true;if(w)outline(q,w);g.add(q);return q},hei=flat(0x1d1a20),jin=flat(0xc9a24a),hong=flat(0x9a2a20);
      if(o.guan=='mian'){ad(new T.CylinderGeometry(R*.62,R*.72,R*.62,30),hei,0,R*1.02,-R*.06);ad(new T.CylinderGeometry(R*.74,R*.75,R*.14,30),jin,0,R*.8,-R*.06,0,.5);ad(new T.BoxGeometry(R*1.5,.014,R*2.5),hei,0,R*1.4,R*.02,.1);ad(new T.BoxGeometry(R*1.42,.006,R*2.4),hong,0,R*1.4-.011,R*.02,.1,0);const zu=new T.InstancedMesh(new T.SphereGeometry(.0105,10,8),flat(0xf0e6cc,{e:.3}),9*5*2),xc=new T.InstancedMesh(new T.CylinderGeometry(.0018,.0018,.12,5),jin,18),O=new T.Object3D();let n=0,k=0;for(const s of[1,-1])for(let i=0;i<9;i++){const x=(i/8-.5)*R*1.36,z=R*.02+s*R*1.2,y=R*1.4-s*R*1.2*.1;O.position.set(x,y-.062,z);O.scale.setScalar(1);O.updateMatrix();xc.setMatrixAt(k++,O.matrix);for(let j=0;j<5;j++){O.position.set(x,y-.022-j*.024,z);O.updateMatrix();zu.setMatrixAt(n++,O.matrix)}}g.add(zu,xc);for(const s of[-1,1]){const q=ad(new T.CylinderGeometry(.004,.004,R*1.6,6),hong,s*R*.98,R*.35,R*.1,0,0)}}
      else{ad(new T.CylinderGeometry(R*.5,R*.66,R*.46,26),hei,0,R*1.02,-R*.08);ad(new T.CylinderGeometry(R*.68,R*.69,R*.12,26),flat(o.bian??0x8c2a22),0,R*.84,-R*.08,0,.5);ad(new T.BoxGeometry(R*.62,.016,R*1.5),hei,0,R*1.42,-R*.3,.42);ad(new T.BoxGeometry(R*.62,R*.34,.016),hei,0,R*1.22,R*.36,-.25);for(const s of[-1,1])ad(new T.CylinderGeometry(.0045,.0045,R*1.35,6),hei,s*R*.97,R*.1,R*.12,0,0)}
      this.guan=g}
    if(o.maozi!=null){const m=flat(o.maozi),q=new T.Mesh(new T.SphereGeometry(R*1.1,40,20,0,7,0,1.18),m);q.castShadow=true;outline(q);H.add(q);const b=new T.Mesh(new T.TorusGeometry(R*1.03,.024,12,50),flat(new T.Color(o.maozi).multiplyScalar(.82)));b.rotation.x=Math.PI/2;b.position.y=R*.42;outline(b);H.add(b);q.rotation.x=b.rotation.x-Math.PI/2}
    this.seed=o.seed??1;this.hp=[V(),V()];this.held=[];this.base=[]}
  chong(){if(this.dirty){this.na(...this.base);this.dirty=0}}                 // 每帧先回到默认拿的东西，不会把上一镜的带过来
  at(x,z,yaw=0,y=0){this.obj.position.set(x,y,z);this.obj.rotation.set(0,yaw,0);return this}
  look(f,t=0){const o=this.o,r=rng(Math.floor(t/3.1)+this.seed*97),b=r()*2.4+.3,ph=t%3.1;let F={...f};if(o.jiangshi)F={eye:'kong',brow:'nu',mouth:'ya',...F};if((F.eye||'dian')=='dian'&&ph>b&&ph<b+.12)F.eye='bi';
    if(F.talk){const k=Math.floor(t*8.5),q=rng(k*13+this.seed)();F.mouth=q<.28?'ping':q<.6?'o':q<.85?'a':'da';if(F.brow===undefined)F.brow='ping'}delete F.talk;
    const m=this.face.material,x=faceTex(F,0);if(m.map!==x){m.map=x;m.needsUpdate=true}}
  /* 姿势 p（单位米，站着时脚底 y=0；+z 是他面朝的方向，+x 是他的左手边；数组顺序都是 [左,右]）：
     hip:[x,y,z] 胯，lean 前倾，side 侧歪，twist 上身拧，hand:[[x,y,z],[..]]，pole 胳膊肘方向，foot:[[x,y,z],..]，toe 脚尖朝向，knee 膝盖方向，head:[左右转,低头,歪头]，face:{}，lie 整个人放倒，puff 吸气 */
  set(p,t=0){const o=this.o,G=this.obj;G.visible=true;p={hip:[0,D.hip,0],lean:0,side:0,twist:0,hand:[[.2,.72,.05],[-.2,.72,.05]],foot:[[.085,0,0],[-.085,0,0]],toe:[.2,-.2],head:[0,0,0],...p};
    G.rotation.x=p.lie||0;G.rotation.z=p.roll||0;const hip=v3(p.hip),b=wob(t,.27,this.seed)*.004*(p.puff??1),up=V(-Math.sin(p.side),Math.cos(p.lean)*Math.cos(p.side),Math.sin(p.lean)).normalize(),neck=hip.clone().addScaledVector(up,D.neck-D.hip+b),tw=p.twist,fr=V(Math.sin(tw),0,Math.cos(tw)).addScaledVector(up,-(Math.sin(tw)*up.x+Math.cos(tw)*up.z)).normalize(),sd=V().crossVectors(up,fr).normalize();
    // 下摆跟着大腿走，跪下、迈步时衣服会搭在腿上
    const F=p.foot.map(v3),hj=[1,-1].map(s=>hip.clone().add(V(s*.062*this.fat,-.03,0))),ank=F.map(f=>f.clone().add(V(0,.05,0))),kn=[0,1].map(i=>{const po=p.knee?.[i]?v3(p.knee[i]):V((i?-1:1)*.12,0,1);return ik(hj[i],ank[i],D.thigh,D.shin,po)});
    const drop=D.hip-this.len,kk=clamp(drop/D.thigh*1.0,0,1.02),k2=o.top=='shenyi'?clamp((drop-D.thigh)/D.shin,0,1):0,tm=[0,1].map(i=>k2>0?kn[i].B.clone().lerp(kn[i].C,k2):hj[i].clone().lerp(kn[i].B,kk)),hem=tm[0].clone().add(tm[1]).multiplyScalar(.5);hem.y=Math.min(hem.y,hip.y-.05);const spread=tm[0].distanceTo(tm[1]);
    const ch=neck.clone().addScaledVector(up,-.02),mid=V().lerpVectors(ch,hip,.55).addScaledVector(fr,-.02*p.lean-(p.bow||0));const path=bend(ch,mid.lerp(hip,.35),hem,.42),f=this.fat,co=o.top=='dayi',pu=o.top=='yurong';
    const dz=Math.abs(tm[0].z-tm[1].z),dx=Math.abs(tm[0].x-tm[1].x);
    this.torso.set(path,u=>{const s=1-(1-clamp(u/.2))**2.2,w=lerp(.056,.108,s)+(co?.036:o.top=='shenyi'?-.004+.085*ss(.38,1,u):.012)*ss(.2,1,u)+(pu?.018+.007*Math.sin(u*46):0),e=ss(.42,.86,u);return[(w+e*Math.max(0,dx/2-.01))*f,(w*.82+e*(dz>.05?dz/2+.055:0))*f]},{front:fr,capA:.5,capB:.12});
    this.neck.position.copy(neck);this.neck.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(sd,up,V().crossVectors(sd,up)));this.neck.scale.set(f,1,f);
    if(this.scarf){this.scarf.set(u=>neck.clone().addScaledVector(up,lerp(-.035,.032,u)),u=>[.105+.018*Math.sin(u*3.1),.1+.018*Math.sin(u*3.1)],{front:fr,capA:.4,capB:.3});const w=(p.wind||0)+wob(t,.5,this.seed)*.02;const a=neck.clone().addScaledVector(sd,.045).addScaledVector(fr,.095),c=a.clone().add(V(.02+w,-.24,.045+Math.abs(w)*.3)),m=a.clone().lerp(c,.5).addScaledVector(fr,.03);this.scarfTail.set(bend(a,m,c),u=>[.036+.008*u,.014],{front:fr,capB:.2})}
    // 胳膊
    for(let i=0;i<2;i++){const s=i?-1:1,S0=neck.clone().addScaledVector(up,-.098).addScaledVector(sd,s*.084*f),target=v3(p.hand[i]),po=p.pole?.[i]?v3(p.pole[i]):V(s*.55,-.7,-.55).applyAxisAngle(V(0,1,0),tw),k=ik(S0,target,D.up,D.fore,po),W=k.C,B=k.B,d=V().subVectors(W,B).normalize();
      this.arm[i].set(bend(S0,B,W,.3),u=>{const r=lerp(.0445,.038,u)*(pu?1.2+.08*Math.sin(u*40):1);return[r,r]},{capB:.12});this.hand[i].set(u=>W.clone().addScaledVector(d,lerp(-.004,.042,u)),u=>[.0335,.0335],{capA:.1,capB:1});this.hp[i].copy(W).addScaledVector(d,.045);const ru=pu?.0445:.0405;this.cuff[i].set(u=>W.clone().addScaledVector(d,lerp(-.034,.004,u)),u=>[ru+.002*Math.sin(u*3.1),ru+.002*Math.sin(u*3.1)],{capA:.2,capB:.25});
      if(this.xiu){const v=Math.abs(d.y),fx=V(0,1,0).multiplyScalar(1-v*.85).addScaledVector(fr,v+.05).normalize(),q0=V().lerpVectors(S0,B,.72),pa=u=>(u<.3?V().lerpVectors(q0,B,u/.3):V().lerpVectors(B,W,(u-.3)/.7*.97)).add(V(0,-.085*(1-v)*u**1.6,0)),ra=u=>[lerp(.05,.064,u),lerp(.052,.135,u**1.25)];this.xiu[i][0].set(pa,ra,{front:fx,capA:.3,capB:0});this.xiu[i][1].set(u=>pa(lerp(.84,1.02,u)),u=>ra(lerp(.84,1.02,u)).map(x=>x+.013),{front:fx,capA:0,capB:0,caps:2})}
      if(this.pad){[[B,W,.24,.86,1],[S0,B,.36,.8,0]].forEach(([x,y,a,b,md],j)=>this.pad[i][j].set(u=>V().lerpVectors(x,y,lerp(a,b,u)),u=>{const r=(md?.0585:.0555)+.0055*dai(u,[0,.19],[.81,1],...(md?[[.41,.58]]:[]))+.0025*Math.sin(u*3.14);return[r,r]},{front:fr,capA:.4,capB:.4,caps:3}))}
      const T0=p.toe[i],K=kn[i];this.leg[i].set(bend(hj[i],K.B,K.C,.26),u=>{const r=lerp(.057,.046,u)*lerp(1,f,.4);return[r,r]},{capB:.1});
      const lift=p.foot[i][3]||0,sf=V(Math.sin(T0),-lift,Math.cos(T0)).normalize(),A=K.C;this.shoe[i].set(u=>A.clone().add(V(0,-.024,0)).addScaledVector(sf,lerp(-.022,.062,u)),u=>[.041+.007*u,.0265+.004*Math.sin(u*3)],{front:V(0,1,0),capB:.8,capA:.8})}
    if(this.pack){const c=V().lerpVectors(neck,hip,.42).addScaledVector(fr,-.17);this.pack.set(u=>c.clone().addScaledVector(up,lerp(.14,-.17,u)),u=>[.125+.012*u,.085+.02*u],{front:fr,capA:.45,capB:.3});[1,-1].forEach((s,i)=>{const a=neck.clone().addScaledVector(up,-.06).addScaledVector(sd,s*.075).addScaledVector(fr,-.08),m=neck.clone().addScaledVector(up,-.02).addScaledVector(sd,s*.088).addScaledVector(fr,.09),e=hip.clone().addScaledVector(up,.17).addScaledVector(sd,s*.115).addScaledVector(fr,.055);this.strap[i].set(bend(a,m,e,.45),u=>[.017,.012],{front:fr})})}
    // 头
    const H=this.head,[hy,hx,hr]=p.head;H.position.copy(neck).addScaledVector(up,.015).add(V(0,.17,0)).addScaledVector(fr,.012+.07*Math.max(0,p.lean)*.5+hx*.06);H.rotation.set(hx+(p.lie?0:p.lean*.25),tw*.7+hy,hr||0);
    if(this.tail){const R=D.R,w=wob(t,.6,this.seed)*.03+(p.wind||0);const a=V(0,R*.35,-R*.95),m=V(w*.3,R*.25,-R*1.7),c=V(w,-R*.95,-R*1.55);this.tail.set(bend(a,m,c,.45),u=>{const r=.022+.036*Math.sin(Math.min(1,u*1.15)*2.75);return[r,r]},{capB:.6})}
    this.look(p.face||{},t);
    // 手里的东西：东西自己的 +y 是柄的方向，原点是右手握的地方
    for(const h of this.held){const i=h.hand,A=this.hp[i],q=h.obj;if(q.parent!==G)G.add(q);q.position.copy(A);let d=h.two?V().subVectors(this.hp[1-i],A).normalize():v3(p.dir?.[i]||h.dir||[0,1,.2]).normalize();if(h.flip)d.negate();const y=d,z0=fr.clone().addScaledVector(y,-fr.dot(y));if(z0.lengthSq()<1e-4)z0.copy(up);z0.normalize();const x=V().crossVectors(y,z0);q.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,z0));if(h.spin)q.rotateY(h.spin)}
    return this}
  // hold(东西,{hand:0左/1右, two:另一只手也握着, dir:柄朝哪, spin:绕柄转, flip:掉头})
  hold(obj,o={}){this.held.push({obj,hand:1,...o});(this.base=this.base||[]).push([obj,o]);return this}
  // na([东西,{...}],...) 这一镜手里换成这些，其余收起来；na() 空手
  na(...a){this.dirty=1;for(const h of this.held)h.obj.visible=false;this.held=a.map(([obj,o])=>({obj,hand:1,...o}));for(const h of this.held)h.obj.visible=true;return this}
}
// ───────── 动作库：都返回姿势，能用 mix/keys 混 ─────────
export const P={
  zhan:(t=0,s=0)=>({hip:[wob(t,.13,s)*.006,D.hip,0],hand:[[.2,.74+wob(t,.27,s)*.004,.04],[-.2,.74+wob(t,.27,s)*.004,.04]],head:[0,wob(t,.2,s)*.015,wob(t,.17,s)*.02],lean:.02}),
  // 走路：dist 是走过的路程（米），脚不打滑；v 大于 1.8 就是跑
  zou:(dist,{v=1.1,arms=1}={})=>{const run=clamp((v-1.6)/1.4),L=lerp(.62,1.25,run),ph=dist/L*Math.PI,st=lerp(.6,.38,run);const leg=q=>{const c=((q/(2*Math.PI))%1+1)%1,A=L*st;if(c<st)return[A*(.5-c/st),0,0];const k=(c-st)/(1-st);return[lerp(-A/2,A/2,ss(0,1,k)),Math.sin(k*Math.PI)*lerp(.075,.24,run)+run*.12*Math.sin(k*3.14)**2,k<.5?.7*(1-k*2):-.3*(k*2-1)]};const a=leg(ph),b=leg(ph+Math.PI),sw=Math.cos(ph)*arms,bo=Math.abs(Math.sin(ph));
    return{hip:[Math.sin(ph)*.012,D.hip-.016-run*.05+bo*lerp(.018,.05,run),0],lean:lerp(.05,.3,run),side:Math.sin(ph)*.02,twist:sw*lerp(.08,.2,run),hand:[[.19,lerp(.76,.98,run)+Math.abs(sw)*.03,lerp(.04,.12,run)-sw*lerp(.16,.24,run)],[-.19,lerp(.76,.98,run)+Math.abs(sw)*.03,lerp(.04,.12,run)+sw*lerp(.16,.24,run)]],foot:[[.075,a[1],a[0]-run*.1,a[2]],[-.075,b[1],b[0]-run*.1,b[2]]],toe:[.08,-.08],head:[0,-.04+bo*.03,Math.sin(ph)*.02],wind:run*.1}},
  // 单膝跪：右膝着地
  gui:(t=0)=>({hip:[0,.42,-.05],lean:.18,foot:[[.1,0,.27],[-.1,.03,-.36,.9]],toe:[.1,-.1],knee:[[.1,.5,1],[-.05,-1,.35]],hand:[[.12,.52,.3],[-.2,.45,.22]],head:[0,.18,0]}),
  dun:(t=0)=>({hip:[0,.3,-.12],lean:.42,foot:[[.13,0,.04],[-.13,0,.04]],knee:[[.35,.3,1],[-.35,.3,1]],hand:[[.14,.45,.34],[-.14,.45,.34]],head:[0,-.05,0]}),
  zuo:(h=.45)=>({hip:[0,h+.07,0],lean:.08,foot:[[.1,0,.4],[-.1,0,.42]],knee:[[.1,.6,1],[-.1,.6,1]],hand:[[.11,h+.16,.3],[-.11,h+.16,.3]],head:[0,.05,0]}),
  tang:()=>({lie:-Math.PI/2,foot:[[.13,0,0],[-.13,0,0]],toe:[.7,-.7],hand:[[.36,.85,-.02],[-.4,1.0,-.02]],head:[.5,0,0]}),
  // 双手把家伙横在胸前（右手低、左手高）
  duan:(t=0)=>({...P.zhan(t),hand:[[.13,1.02+wob(t,.27)*.004,.2],[-.13,.8+wob(t,.27)*.004,.18]],pole:[[.5,-.9,-.2],[-.6,-.6,-.5]]}),
  ju:()=>({hand:[[-.16,1.6,-.13],[-.3,1.42,-.09]],pole:[[.4,.2,1],[-1,-.2,.3]],twist:-.35,lean:-.12,foot:[[.1,0,.14],[-.1,0,-.12]],head:[0,-.05,0]}),
  pi:()=>({twist:.15,pole:[[.6,-.7,-.2],[-.6,-.7,-.4]],hand:[[.05,.62,.42],[-.05,.78,.32]],lean:.55,hip:[0,.68,.05],foot:[[.1,0,.3],[-.1,0,-.2]],head:[0,.1,0]}),
  zhi:(x=0,y=1.1)=>({...P.zhan(),hand:[[.2,.74,.04],[-.1+x,y,.5]],pole:[null,[-.4,-1,0]]}),
  // 丧尸：身子歪着，胳膊往前够，一条腿拖着
  shi:(dist,t,s=1)=>{const q=P.zou(dist,{v:.9,arms:.2}),j=wob(t,1.7,s)*.03;return{...q,lean:.22+.05*wob(t,.6,s),side:.12*wob(dist,.4,s)+.06,hand:[[.12,1.06+j,.42],[-.16,.98-j,.36+.06*wob(t,.8,s)]],pole:[[.6,-.7,0],[-.6,-.7,0]],head:[.15*wob(t,.5,s),-.1,.24*Math.sin(s*5)+.1*wob(t,.9,s)],foot:[q.foot[0],[q.foot[1][0]-.03,q.foot[1][1]*.25,q.foot[1][2]*.8,q.foot[1][3]*.4]],toe:[.1,-.7]}},
  dou:(p,t,a=.012)=>({...p,hip:[(p.hip?.[0]||0)+Math.sin(t*75)*a*.4,p.hip?.[1]??D.hip,p.hip?.[2]||0],head:[(p.head?.[0]||0)+Math.sin(t*68)*a*1.5,p.head?.[1]||0,p.head?.[2]||0]}),
};

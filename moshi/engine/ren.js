// 圆头小人：大圆头、细胳膊细腿、黑粗边。脸贴在球面上，转头五官会跟着滑过去。
import * as T from 'three';
import {V,v3,clamp,lerp,rng,wob,ss,mix,mixA,HUA} from './core.js';
import {lianX,buX} from './xian.js';
import {Sweep,bend,ik,flat,outline,ink,quan} from './mian.js';
import {zhou} from './liao.js';
import {DZ} from './dongzuo.js';
// ───────── 脸 ─────────
const S=512,cache={};
/* face: {eye:'dian|bi|xiao|deng|kong|mi', brow:'ping|chou|nu|tiao|jing|wu', mouth:'ping|bie|lang|o|da|xiao|yao|ya|wai|huai', han:汗, lei:泪, hong:脸红, look:[x,y], zombie} */
export function faceTex(f,skin){const key=JSON.stringify([f,skin,HUA.k]);if(cache[key])return cache[key];if(HUA.k)return cache[key]=lianX(f);const c=document.createElement('canvas');c.width=c.height=S;const g=c.getContext('2d');g.translate(S/2,S/2);const R=S/2;g.lineCap=g.lineJoin='round';g.strokeStyle=g.fillStyle='#0d0a09';
  const el=(x,y,a,b,r=0)=>{g.beginPath();g.ellipse(x*R,y*R,a*R,b*R,r,0,7);g.fill()},ln=(w,...p)=>{g.lineWidth=w*R;g.beginPath();g.moveTo(p[0]*R,p[1]*R);for(let i=2;i<p.length;i+=2)g.lineTo(p[i]*R,p[i+1]*R);g.stroke()},cv=(w,x0,y0,x1,y1,x2,y2)=>{g.lineWidth=w*R;g.beginPath();g.moveTo(x0*R,y0*R);g.quadraticCurveTo(x1*R,y1*R,x2*R,y2*R);g.stroke()};
  const [lx,ly]=f.look||[0,0],X=.315,Y=.12,eye=f.eye||'dian';
  if(f.hong){g.fillStyle='rgba(235,96,80,.32)';el(-.5,.4,.14,.08);el(.5,.4,.14,.08);g.fillStyle='#0d0a09'}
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
function facePatch(r){const g=new T.SphereGeometry(r,40,30,Math.PI*0,Math.PI,.12*Math.PI,.82*Math.PI),p=g.attributes.position,uv=g.attributes.uv;for(let i=0;i<p.count;i++)uv.setXY(i,.5+p.getX(i)/r/2,.5+p.getY(i)/r/2);return g}
// ───────── 头发 ─────────
// edge(a)：a=0 正前、±π 正后，返回发际线高度（-1 下巴~1 头顶）
// jian：一撮一撮大小不一的发尖，n 越大越密
const jian=(a,n,amp,sd=1)=>{const x=a*n+40,i=Math.floor(x),f=x-i,r=rng(i*17+sd*131),p=.25+r()*.5,g=.45+r()*.75,h=f<p?f/p:(1-f)/(1-p);return -amp*g*h**1.2};
export const FA={
  suifa:{edge:a=>{const b=Math.abs(a);return b<1.3?.54+jian(a,2.3,.5,2)+jian(a,7,.05,4):b<1.7?.06+jian(a,4,.24,3):-.3+jian(a,4.6,.26,5)},zuan:[[.5,.2,.085],[-1.0,.42,.07],[2.5,.5,.08],[1.5,.55,.06]]},       // 碎刘海短发，头顶炸毛
  cuntou:{edge:a=>{const b=Math.abs(a);return b<1.25?.52+jian(a,6.5,.1,2):b<1.65?.2+jian(a,8,.08,3):-.1+jian(a,9,.07,5)}},                                  // 寸头
  guotou:{edge:a=>{const b=Math.abs(a);return b<1.3?.32+jian(a,6,.11,2):b<1.6?-.08+jian(a,6,.1,3):-.4+jian(a,7,.1,5)}},                                  // 锅盖头
  piantou:{edge:a=>{const b=Math.abs(a);return b<1.3?.46+.2*Math.sin(a*1.1+.5)+jian(a,2.7,.36,7):b<1.7?.06+jian(a,5,.2,3):-.32+jian(a,5,.18,5)},zuan:[[-.8,.3,.07],[2.4,.5,.06]]},        // 偏分
  maozitou:{edge:a=>{const b=Math.abs(a);return b<1.3?.46+.2*Math.sin(a*1.1+.5)+jian(a,2.7,.36,7):b<1.7?.06+jian(a,5,.2,3):-.32+jian(a,5,.18,5)}},
  mawei:{edge:a=>{const b=Math.abs(a);return b<.95?.5+jian(a,2.4,.4,9):b<1.45?-.12+jian(a,4.4,.3,3):-.16+jian(a,8,.05,5)},tail:1},                        // 马尾，两边留鬓角
  duanfa:{edge:a=>{const b=Math.abs(a);return b<1.0?.36+jian(a,5,.16,2):b<1.3?-.46+jian(a,6,.14,3):-.78+jian(a,6,.12,5)},fat:1.05},         // 齐耳短发
  juan:{edge:a=>{const b=Math.abs(a);return b<1.35?.42+jian(a,4,.1,2):b<1.7?0:-.3},tuan:26},                    // 卷毛
  faji:{edge:a=>{const b=Math.abs(a);return b<1.25?.56+jian(a,2.5,.42,2)+jian(a,7,.05,4):b<1.7?-.02+jian(a,4,.24,3):-.34+jian(a,8,.08,5)},ji:1},
  luanfa:{edge:a=>{const b=Math.abs(a);return b<1.05?.36+jian(a,2.6,.52,11)+jian(a,8,.06,4):b<1.5?-.42+jian(a,4.4,.4,3):-.5+jian(a,5,.3,5)},zuan:[[.7,.35,.06],[-1.3,.5,.07],[2.2,.6,.06]],tail:1},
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
  if(kind=='gu'){const B=(pts,c,w)=>{for(const[lw,cc]of[[w+13,'rgba(10,8,8,.95)'],[w,c]]){g.strokeStyle=cc;g.lineWidth=lw;g.lineCap='butt';g.beginPath();g.moveTo(pts[0],pts[1]);g.quadraticCurveTo(pts[2],pts[3],pts[4],pts[5]);g.stroke()}g.lineCap='round'};const lc=o.ling||'#cfc6b0';
    B([M-128,40,M-70,150,M+40,300],lc,38);g.save();g.beginPath();g.moveTo(M+150,40);g.quadraticCurveTo(M+70,190,M-150,392);g.lineTo(M-150,420);g.lineTo(M+40,420);g.lineTo(M+220,40);g.fillStyle=hex;g.fill();g.restore();B([M+128,40,M+62,190,M-168,392],lc,40);
    L(5,.9,M-120,430,M-104,600,M-122,H);feng(M-106,440,M-90,600,M-108,H);feng(0,H-26,W,H-26);if(o.bu)for(const[x,y,w,h,c,a]of o.bu){g.save();g.translate(x,y);g.rotate(a||0);g.fillStyle=c;g.fillRect(0,0,w,h);hou(0,0,w,h);L(4.5,.85,0,0,w,0,w,h,0,h,0,0);g.strokeStyle='rgba(230,220,190,.7)';g.lineWidth=3;for(let i=8;i<w;i+=20){g.beginPath();g.moveTo(i,-8);g.lineTo(i+4,10);g.moveTo(i,h-10);g.lineTo(i+4,h+8);g.stroke()}g.restore()}}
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
  constructor(o={}){const X=HUA.k;this.o=o={skin:o.jiangshi?(X?0x8fa9a0:0xa9bd9c):X?0xf3c69c:0xfbc79a,hair:'suifa',hairColor:X?0x231a1d:0x080606,top:'maoyi',color:0x8d95a0,pants:0x2f3040,shoes:0xe9e8e4,scale:1,...o};const G=this.obj=new T.Group();G.rotation.order='YXZ';G.scale.setScalar(o.scale);
    const len=this.len=o.len??(X?.5:null)??({gu:.47,dayi:.42,yurong:.66,jiake:.7}[o.top]??.64);const sk=flat(o.skin,{e:.13}),zt=(a,b)=>{const q=zhou().clone();q.repeat.set(a,b);q.offset.set((o.seed||0)*.37,.2);q.needsUpdate=true;return q},cl=flat(0,{map:X?buX(o.top,o.color,o):cloth(o.top,o.color,o),zhou:zt(2,1),zs:X?.22:.42}),sl=flat(o.sleeve??o.color,{zhou:zt(1,1),zs:.6}),pt=flat(o.pants,{zhou:zt(1,1.4),zs:.6}),sh=flat(o.shoes);this.fat=o.fat??1;
    const mk=(r,s,m,w)=>{const q=new Sweep(r,s,m,{ink:w??1});G.add(q.mesh);return q};
    this.torso=mk(30,40,cl);this.arm=[mk(26,18,sl),mk(26,18,sl)];this.leg=[mk(28,18,pt),mk(28,18,pt)];this.hand=[mk(14,16,sk),mk(14,16,sk)];this.shoe=[mk(14,18,sh),mk(14,18,sh)];
    // 领子、帽兜是真做出来的，跟着脖子走
    if(X)this.tong=[mk(10,18,sh),mk(10,18,sh)];
    const N=this.neck=new T.Group();G.add(N);const nc=flat(new T.Color(o.color).multiplyScalar(.93),{zhou:zt(2,1),zs:.7}),nd=flat(new T.Color(o.color).multiplyScalar(.5)),t=o.top;
    if(X);else if(t=='maoyi'||t=='weiyi'){const f=a=>(1+Math.cos(a))/2;N.add(quan(a=>{const k=f(a);return V(Math.sin(a)*lerp(.098,.085,k),lerp(.012,-.052,k**2)+.006*Math.sin(a*5),Math.cos(a)*lerp(.098,.082,k))},a=>{const k=f(a);return[lerp(.052,.025,k)+.004*Math.sin(a*7+1),lerp(.042,.03,k)+.004*Math.sin(a*9),.35]},nc),quan(a=>V(Math.sin(a)*.074,lerp(.018,-.022,f(a)**2),Math.cos(a)*.072),a=>[.014,.026,.2],nd,{ink:0}));const bag=new Sweep(16,26,nc,{ink:.8});bag.set(u=>V(0,lerp(.02,-.17,u),-.098-.034*Math.sin(u*2.6)),u=>[lerp(.1,.05,u*u),.036+.02*Math.sin(u*3)],{front:V(0,0,-1),capA:.5,capB:.9});N.add(bag.mesh);
      for(const s of[-1,1]){const w=flat(0xd8d0bd),q=new Sweep(12,8,w,{ink:.5});q.set(bend(V(s*.026,-.075,.106),V(s*.031,-.11,.124),V(s*.029,-.175,.113)),u=>[.0042,.0042]);N.add(q.mesh);const e=new T.Mesh(new T.CylinderGeometry(.0052,.0052,.018,10),flat(0x4a4d52));e.position.set(s*.029,-.183,.113);outline(e,.4);N.add(e)}}
    else if(t=='yurong'){if(o.weijin==null)N.add(quan(a=>V(Math.sin(a)*.088,-.008+.004*Math.sin(a*6),Math.cos(a)*.086),a=>[.022,.036+.003*Math.sin(a*11),.1],nc),quan(a=>V(Math.sin(a)*.07,.014,Math.cos(a)*.068),a=>[.012,.018,.1],nd,{ink:0}))}
    else if(t=='gu'){N.add(quan(a=>{const d=Math.min(a,2*Math.PI-a),k=1-ss(.2,1.5,d);return V(Math.sin(a)*.082,lerp(.004,-.022,k),Math.cos(a)*.08)},a=>[.013,.034,-.12],flat(new T.Color(o.ling||'#cfc6b0'))),quan(a=>V(Math.sin(a)*.068,.0,Math.cos(a)*.066),a=>[.01,.028,.05],nd,{ink:0}));this.belt=mk(12,34,flat(o.yaodai??0x3a2f2b));if(o.pai){const g=this.pai=new T.Group();G.add(g);const c=document.createElement('canvas');c.width=128;c.height=192;const x=c.getContext('2d'),q=rng(3);x.fillStyle='#4a3526';x.fillRect(0,0,128,192);for(let i=0;i<60;i++){x.fillStyle=`rgba(${q()<.5?'12,8,6':'130,90,60'},.25)`;x.fillRect(q()*128,0,1+q()*4,192)}x.strokeStyle='#1a110c';x.lineWidth=7;x.strokeRect(12,12,104,168);x.fillStyle='#e6cf9a';x.font='900 84px "Noto Serif CJK SC",serif';x.textAlign='center';x.textBaseline='middle';x.fillText('杂',64,104);const tx=new T.CanvasTexture(c);tx.colorSpace=T.SRGBColorSpace;this.paiM=new T.MeshStandardMaterial({map:tx,roughness:.8,emissive:0xff5a1c,emissiveMap:tx,emissiveIntensity:0});const sh=new T.Mesh(new T.BoxGeometry(.078,.118,.016),flat(0x3c2a1e));this.paiB=sh.material;outline(sh,.8);sh.position.y=-.1;const fa=new T.Mesh(new T.PlaneGeometry(.076,.114),this.paiM);fa.position.set(0,-.1,.0092);const s=new T.Mesh(new T.CylinderGeometry(.005,.005,.06,8),flat(0x9c2f22));s.position.y=-.018;outline(s,.5);g.add(sh,fa,s);this.paiL=new T.PointLight(0xff4a14,0,1.6,2);this.paiL.position.set(0,-.1,.12);g.add(this.paiL)}}
    else if(o.weijin==null){const sm=t=='chenshan'?.75:1,hi=t=='dayi'?1.2:1;N.add(quan(a=>{const d=Math.min(a,2*Math.PI-a),k=1-ss(.25,1.0,d);return V(Math.sin(a)*(.089+.012*k),lerp(-.012,-.034*hi,k),Math.cos(a)*(.082+.016*k))},a=>{const d=Math.min(a,2*Math.PI-a),k=1-ss(.2,.95,d);return[.0085,lerp(.026,.05*hi,k)*sm,-.42]},nc,{gap:.36}),quan(a=>V(Math.sin(a)*.07,.004,Math.cos(a)*.066),a=>[.01,.026,.05],nd,{ink:0}))}
    this.cuff=[mk(10,18,nc,.8),mk(10,18,nc,.8)];
    this.scarf=o.weijin!=null?mk(14,30,flat(o.weijin)):null;this.scarfTail=o.weijin!=null?mk(16,14,flat(o.weijin)):null;
    if(o.hujian){this.pad=[0,1].map(i=>[mk(30,26,flat(0,{map:padTex(i+3)})),mk(24,26,flat(0,{map:padTex(i+8,0)}))])}
    if(o.bao!=null){this.pack=mk(18,26,flat(o.bao));this.strap=[mk(18,10,flat(new T.Color(o.bao).multiplyScalar(.7))),mk(18,10,flat(new T.Color(o.bao).multiplyScalar(.7)))]}
    const H=this.head=new T.Group();H.rotation.order='YXZ';G.add(H);const R=D.R;if(X){H.scale.setScalar(1.3);for(const s of[-1,1]){const e=new T.Mesh(new T.SphereGeometry(R*.2,20,14),sk);e.scale.set(.7,1,.8);e.position.set(s*R*1.0,-R*.1,-R*.02);e.castShadow=true;outline(e,.8);H.add(e)}}const ball=new T.Mesh(new T.SphereGeometry(R,48,36),sk);ball.castShadow=ball.receiveShadow=true;outline(ball);H.add(ball);
    this.face=new T.Mesh(facePatch(R*1.006),new T.MeshStandardMaterial({transparent:true,roughness:1,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2}));H.add(this.face);
    const h=FA[o.hair];if(h){const m=o.hairColor===0x080606?new T.MeshBasicMaterial({color:0x080606,side:T.DoubleSide}):flat(o.hairColor,{e:.05,p:{side:T.DoubleSide}}),q=new T.Mesh(hairGeo(R,h),m);q.castShadow=true;outline(q,.8);H.add(q);const bu=(g,p,e)=>{const x=new T.Mesh(g,m);x.position.copy(p);if(e)x.quaternion.setFromUnitVectors(V(0,1,0),e);x.castShadow=true;outline(x,.8);H.add(x);return x};
      for(const[az,el,len]of X?[]:h.zuan||[]){const d=V(Math.sin(az)*Math.sin(el),Math.cos(el),Math.cos(az)*Math.sin(el)),e=d.clone().add(V(Math.sin(az)*.55,.1,Math.cos(az)*.55)).normalize();bu(new T.ConeGeometry(R*.34,R*(.35+len*3.6),12),d.multiplyScalar(R*1.02).addScaledVector(e,R*len*.6),e)}
      if(h.tuan){const r=rng(5);for(let i=0;i<h.tuan;i++){const y=lerp(.98,.2,(i/h.tuan)),a=i*2.4,q=Math.sqrt(1-y*y);if(Math.cos(a)>.55&&y<.55)continue;bu(new T.SphereGeometry(R*(.2+r()*.07),14,10),V(Math.sin(a)*q,y,Math.cos(a)*q).multiplyScalar(R*1.02))}}
      if(h.ji){const k=new T.Mesh(new T.SphereGeometry(R*.36,24,18),m);k.position.set(0,R*1.27,-R*.12);k.scale.set(1.08,.92,1);outline(k,.8);H.add(k);const b=new T.Mesh(new T.TorusGeometry(R*.21,R*.07,10,30),flat(o.sheng??0x8a3a2c));b.rotation.x=Math.PI/2-.1;b.position.set(0,R*1.0,-R*.09);outline(b,.5);H.add(b);const z=new T.Mesh(new T.CylinderGeometry(R*.045,R*.03,R*1.25,10),flat(0xb98a4e));z.rotation.z=Math.PI/2-.12;z.position.set(0,R*1.24,-R*.1);outline(z,.55);H.add(z)}
      if(h.tail){this.tail=new Sweep(18,14,m);H.add(this.tail.mesh)}}
    if(o.toudeng){const c=o.toudeng===true||o.toudeng===1?0xd98f3e:o.toudeng,b=new T.Mesh(new T.TorusGeometry(R*1.115,.012,12,64),flat(c));b.rotation.x=Math.PI/2-.16;b.position.y=R*.42;b.scale.set(.95,.95,1.9);outline(b,.6);H.add(b);const g=new T.Group();g.position.set(0,R*.6,R*1.0);g.rotation.x=-.25;H.add(g);const cy=(r,h,z,m)=>{const q=new T.Mesh(new T.CylinderGeometry(r,r,h,28),m);q.rotation.x=Math.PI/2;q.position.z=z;g.add(q);return q};outline(cy(.047,.03,.0,flat(0x2a2f36)),.7);outline(cy(.041,.03,.022,flat(0x1b1f25)),.5);cy(.033,.004,.039,flat(0x9aa2a8));this.lens=cy(.029,.004,.041,new T.MeshBasicMaterial({color:o.deng?0xfff4d0:0xb9ccd6}))}
    if(o.maozi!=null){const m=flat(o.maozi),q=new T.Mesh(new T.SphereGeometry(R*1.1,40,20,0,7,0,1.18),m);q.castShadow=true;outline(q);H.add(q);const b=new T.Mesh(new T.TorusGeometry(R*1.03,.024,12,50),flat(new T.Color(o.maozi).multiplyScalar(.82)));b.rotation.x=Math.PI/2;b.position.y=R*.42;outline(b);H.add(b);q.rotation.x=b.rotation.x-Math.PI/2;if(X){b.scale.set(1.0,1.0,1.5);q.scale.set(1.07,1.08,1.07);const y=new T.Mesh(new T.SphereGeometry(R*.72,30,16),b.material);y.scale.set(1,.11,.72);y.position.set(0,R*.42,R*.86);y.rotation.x=.22;y.castShadow=true;outline(y,.9);H.add(y)}}
    this.X=X;this.seed=o.seed??1;this.hp=[V(),V()];this.held=[];this.base=[]}
  chong(){if(this.dirty){this.na(...this.base);this.dirty=0}}                 // 每帧先回到默认拿的东西，不会把上一镜的带过来
  at(x,z,yaw=0,y=0){this.obj.position.set(x,y,z);this.obj.rotation.set(0,yaw,0);return this}
  look(f,t=0){const o=this.o,r=rng(Math.floor(t/3.1)+this.seed*97),b=r()*2.4+.3,ph=t%3.1;let F={...f};if(o.jiangshi)F={eye:'kong',brow:'nu',mouth:'ya',...F};if((F.eye||'dian')=='dian'&&ph>b&&ph<b+.12)F.eye='bi';
    if(F.talk){const k=Math.floor(t*8.5),q=rng(k*13+this.seed)();F.mouth=q<.28?'ping':q<.6?'o':q<.85?'a':'da';if(F.brow===undefined)F.brow='ping'}delete F.talk;
    const m=this.face.material,x=faceTex(F,0);if(m.map!==x){m.map=x;m.needsUpdate=true}}
  /* 姿势 p（单位米，站着时脚底 y=0；+z 是他面朝的方向，+x 是他的左手边；数组顺序都是 [左,右]）：
     hip:[x,y,z] 胯，lean 前倾，side 侧歪，twist 上身拧，hand:[[x,y,z],[..]]，pole 胳膊肘方向，foot:[[x,y,z],..]，toe 脚尖朝向，knee 膝盖方向，head:[左右转,低头,歪头]，face:{}，lie 整个人放倒，puff 吸气 */
  // 惯性：舞台会先把前一秒的姿势按帧录进 lu，这里跑一遍弹簧。手、头、腰慢半拍跟上、到位后轻轻回一下。只看时间不存状态，跳到哪一帧都一样
  guan(p){const L=this.lu;if(!L||L.length<2||p.ying===0)return p;const CH={hand:[p.ying||24,.62],head:[13,.5],hip:[22,.7],lean:[15,.55],side:[15,.55],twist:[16,.55]},dt=1/24,sub=4,out={...p};const fl=q=>q===undefined?[0]:typeof q=='number'?[q]:q.flat();
    for(const c in CH){if(p[c]===undefined)continue;const[w,z]=CH[c];let x=fl(L[0][c]),v=x.map(()=>0);for(let i=1;i<=L.length;i++){const a=fl(L[i-1][c]),b=fl((L[i]||p)[c]);if(b.length!=x.length)return p;for(let j=1;j<=sub;j++)for(let k=0;k<x.length;k++){const g=a[k]+(b[k]-a[k])*j/sub;v[k]+=((g-x[k])*w*w-2*z*w*v[k])*dt/sub;x[k]+=v[k]*dt/sub}}
      out[c]=c=='hand'?[x.slice(0,3),x.slice(3,6)]:typeof p[c]=='number'?x[0]:x}return out}
  // ── 贴住：手脚直接写世界坐标，身子自己凑过去 ──
  // zhua:[[X,Y,Z]|null,[..]] 手抓在哪（左、右）；cai:[[X,Y,Z]|null,[..]] 脚踩在哪；di:(X,Z)=>地面高度，两脚自动贴地、胯跟着沉；fei:1 这一刻本来就腾空（跳、被打飞），检查不报悬空
  // 手够不着的时候先挪胯、再挪人，绝不让手停在半空；检查时会核对抓的那一点是不是真有东西
  shi2(v){const w=v3(v).sub(this.obj.position);return w.applyQuaternion(this.obj.quaternion.clone().invert()).divideScalar(this.o.scale)}      // 世界 → 他自己
  jie2(v){return v3(v).multiplyScalar(this.o.scale).applyQuaternion(this.obj.quaternion).add(this.obj.position)}                              // 他自己 → 世界
  tie(p){this.jc={zr:p.zr&&(p.zr.w||p.hand.some((h,i)=>p.zr.h?.[i]&&!p.zhua?.[i]&&v3(h).distanceTo(v3(p.zr.h[i]))<.12)||(p.zhua&&p.zr))?p.zr.n:null,zhua:p.zhua,kong:p.kong,cai:p.cai,fei:p.fei,pao:p.pao,lie:p.lie||p.roll};const zd=p.di===undefined&&this.st&&!p.fei&&!p.lie&&!p.roll;if(!p.zhua&&!p.cai&&!p.di&&!zd)return p;const G=this.obj;G.rotation.x=p.lie||0;G.rotation.z=p.roll||0;G.updateMatrix();p={...p,hip:[...(p.hip.toArray?p.hip.toArray():p.hip)],hand:p.hand.map(h=>v3(h).toArray()),foot:p.foot.map(f=>f.toArray?f.toArray():[...f])};
    // 自动贴地：两只脚各自找脚下的地，胯跟着低的那只走
    if(p.di||zd){const gs=[];p.foot=p.foot.map((f,i)=>{if(p.cai?.[i])return f;const w=this.jie2([f[0],0,f[2]]),y=p.di?p.di(w.x,w.z):this.st.di(w.x,w.z,G.position.y);if(y==null)return f;const g=(y-G.position.y)/this.o.scale;gs.push(g);return[f[0],g+Math.max(0,f[1]),f[2],f[3]||0]});if(gs.length==2)p.hip[1]+=Math.min(...gs)}
    (p.cai||[]).forEach((c,i)=>{if(!c)return;const q=this.shi2(c);p.foot[i]=[q.x,q.y,q.z,p.foot[i][3]||0]});const hs=(p.zhua||[]).map(z=>z&&this.shi2(z));
    const f=this.fat,tw=p.twist,S0=i=>{const s=i?-1:1,up=V(-Math.sin(p.side),Math.cos(p.lean)*Math.cos(p.side),Math.sin(p.lean)).normalize(),fr=V(Math.sin(tw),0,Math.cos(tw)).addScaledVector(up,-(Math.sin(tw)*up.x+Math.cos(tw)*up.z)).normalize(),sd=V().crossVectors(up,fr).normalize();return v3(p.hip).addScaledVector(up,D.neck-D.hip-.098).addScaledVector(sd,s*.084*f)},H=v3(p.hip),RA=(D.up+D.fore)*.975+.045,RL=(D.thigh+D.shin)*.985;
    for(let k=0;k<14;k++){hs.forEach((h,i)=>{if(!h)return;const d=h.clone().sub(S0(i)),L=d.length();if(L>RA){H.addScaledVector(d,(L-RA)/L*.9)}p.hip=H.toArray()});p.foot.forEach((q,i)=>{if(!p.cai?.[i]&&!p.di&&!zd)return;const j=H.clone().add(V((i?-1:1)*.062*f,-.03,0)),d=V(q[0],q[1]+.05,q[2]).sub(j),L=d.length();if(L>RL)H.addScaledVector(d,(L-RL)/L*.9);p.hip=H.toArray()})}
    hs.forEach((h,i)=>{if(!h)return;const d=h.clone().sub(S0(i)).normalize();p.hand[i]=h.clone().addScaledVector(d,-.045).toArray()});p.ding=hs.map(h=>!!h);return p}
  set(p,t=0){const o=this.o,G=this.obj;G.visible=true;p={hip:[0,D.hip,0],lean:0,side:0,twist:0,hand:[[.2,.72,.05],[-.2,.72,.05]],foot:[[.085,0,0],[-.085,0,0]],toe:[.2,-.2],head:[0,0,0],...p};if(this.luzhi){this.luzhi.push(p);return this}p=this.tie(this.guan(p));
    G.rotation.x=p.lie||0;G.rotation.z=p.roll||0;const hip=v3(p.hip),b=wob(t,.27,this.seed)*.004*(p.puff??1),up=V(-Math.sin(p.side),Math.cos(p.lean)*Math.cos(p.side),Math.sin(p.lean)).normalize(),neck=hip.clone().addScaledVector(up,D.neck-D.hip+b),tw=p.twist,fr=V(Math.sin(tw),0,Math.cos(tw)).addScaledVector(up,-(Math.sin(tw)*up.x+Math.cos(tw)*up.z)).normalize(),sd=V().crossVectors(up,fr).normalize();
    // 下摆跟着大腿走，跪下、迈步时衣服会搭在腿上
    const F=p.foot.map(v3),hj=[1,-1].map(s=>hip.clone().add(V(s*.062*this.fat,-.03,0))),ank=F.map(f=>f.clone().add(V(0,.05,0))),kn=[0,1].map(i=>{const po=p.knee?.[i]?v3(p.knee[i]):V((i?-1:1)*.12,0,1);return ik(hj[i],ank[i],D.thigh,D.shin,po)});
    const drop=D.hip-this.len,kk=clamp(drop/D.thigh*1.0,0,1.02),tm=[0,1].map(i=>hj[i].clone().lerp(kn[i].B,kk)),hem=tm[0].clone().add(tm[1]).multiplyScalar(.5);hem.y=Math.min(hem.y,hip.y-.05);const spread=tm[0].distanceTo(tm[1]);
    const ch=neck.clone().addScaledVector(up,-.02),mid=V().lerpVectors(ch,hip,.55).addScaledVector(fr,-.02*p.lean-(p.bow||0));const wan=clamp(1-up.dot(V().subVectors(hip,hem).normalize())),gu=Math.min(1,wan*2.2);const path=bend(ch,mid.lerp(hip,.35+.6*gu).addScaledVector(fr,-.012*gu),hem,.42-.16*gu),f=this.fat,X=this.X,co=!X&&(o.top=='dayi'||o.top=='gu'),pu=!X&&o.top=='yurong';
    const dz=Math.abs(tm[0].z-tm[1].z),dx=Math.abs(tm[0].x-tm[1].x);
    this.torso.set(path,X?u=>{const s=1-(1-clamp(u/.16))**2.4,w=lerp(.075,.128,s)+.05*ss(.1,.85,u)+.014*gu,e=ss(.55,1,u);return[(w+e*Math.max(0,dx/2-.05))*f,(w*.84+e*Math.max(0,dz/2-.03))*f]}:u=>{const s=1-(1-clamp(u/.2))**2.2,w=lerp(.056,.108,s)+.016*gu*ss(.3,.6,u)+(co?.036:.012)*ss(.2,1,u)+(pu?.018+.007*Math.sin(u*46):0),e=ss(.62,1,u);return[(w+e*Math.max(0,dx/2-.03))*f,(w*.82+e*Math.max(0,dz/2-.0))*f]},{front:fr,capA:.5,capB:X?.75:.12});
    if(this.belt){const wr=u=>{const s=1-(1-clamp(u/.2))**2.2,w=lerp(.056,.108,s)+.036*ss(.2,1,u),e=ss(.62,1,u);return[(w+e*Math.max(0,dx/2-.03))*f+.007,(w*.82+e*Math.max(0,dz/2))*f+.007]},b0=.5,b1=.585;this.belt.set(u=>path(lerp(b0,b1,u)),u=>wr(lerp(b0,b1,u)),{front:fr,capA:.15,capB:.15});
      if(this.pai){const u=.56,c=path(u),ww=wr(u),a=p.paiA??.42,sw=p.paiS||0;this.pai.position.copy(c).addScaledVector(sd,Math.sin(a)*ww[0]*1.03).addScaledVector(fr,Math.cos(a)*ww[1]*1.06+.012);this.pai.rotation.set(-.06-(p.lie?0:0)+(p.paiF||0),tw+a*.8,sw+wob(t,.5,this.seed)*.03);const h=p.shao||0;this.paiM.emissiveIntensity=h*2.2;this.paiB.emissive.setRGB(h*.85,h*.14,.02*h);this.paiB.emissiveIntensity=h>0?1.2:.1;this.paiL.intensity=h*.5;this.paiL.visible=true}}
    this.neck.position.copy(neck);this.neck.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(sd,up,V().crossVectors(sd,up)));this.neck.scale.set(f,1,f);
    if(this.scarf){this.scarf.set(u=>neck.clone().addScaledVector(up,lerp(-.035,.032,u)),u=>{const k=(X?.135:.105)+.018*Math.sin(u*3.1);return[k,k-.005]},{front:fr,capA:.4,capB:.3});const w=(p.wind||0)+wob(t,.5,this.seed)*.02;const a=neck.clone().addScaledVector(sd,.045).addScaledVector(fr,.095),c=a.clone().add(V(.02+w,X?-.42:-.24,(X?.075:.045)+Math.abs(w)*.3)),m=a.clone().lerp(c,.5).addScaledVector(fr,.03);this.scarfTail.set(bend(a,m,c),u=>X?[.046+.012*u,.02]:[.036+.008*u,.014],{front:fr,capB:.2})}
    // 胳膊。手先让开自己的脑袋（戴围巾更胖）和身子，不会插进去
    {const hc=neck.clone().addScaledVector(up,.015).add(V(0,.17,0)).addScaledVector(fr,.012),R1=X?.315:(this.scarf||o.maozi?.285:.255);if(X)hc.y+=.04;p.hand=p.hand.map((h,i)=>{if(p.ding?.[i])return v3(h);const q=v3(h),e=q.clone().sub(hc);if(e.length()<R1)q.copy(hc).addScaledVector(e.lengthSq()<1e-6?fr:e.normalize(),R1);const ax=neck.clone().sub(hip),u=clamp(q.clone().sub(hip).dot(ax)/ax.lengthSq(),0,1),c=hip.clone().addScaledVector(ax,u),d=q.clone().sub(c),m=(X?lerp(.215,.175,u):pu?.165:co?.16:.14)*f;if(u<1&&d.length()<m){if(d.dot(fr)<-.02&&d.length()<.05)d.copy(sd).multiplyScalar(i?-1:1);q.copy(c).addScaledVector(d.lengthSq()<1e-6?fr:d.normalize(),m)}return q})}
    for(let i=0;i<2;i++){const s=i?-1:1,S0=neck.clone().addScaledVector(up,-.098).addScaledVector(sd,s*.084*f),target=v3(p.hand[i]),po=p.pole?.[i]?v3(p.pole[i]):V(s*.55,-.7,-.55).applyAxisAngle(V(0,1,0),tw),k=ik(S0,target,D.up,D.fore,po),W=k.C,B=k.B,d=V().subVectors(W,B).normalize();
      this.arm[i].set(bend(S0,B,W,.3),u=>{const r=X?lerp(.056,.054,u):(o.top=='gu'?lerp(.047,.064,u*u):lerp(.0445,.038,u))*(pu?1.2+.08*Math.sin(u*40):1);return[r,r]},{capB:.12});if(X)this.hand[i].set(u=>W.clone().addScaledVector(d,lerp(.022,.05,u)),u=>[.062,.062],{capA:1,capB:1});else this.hand[i].set(u=>W.clone().addScaledVector(d,lerp(-.004,.042,u)),u=>[.0335,.0335],{capA:.1,capB:1});this.hp[i].copy(W).addScaledVector(d,.045);const ru=X?.061:pu?.0445:o.top=='gu'?.066:.0405;this.cuff[i].set(u=>W.clone().addScaledVector(d,lerp(-.034,.004,u)),u=>[ru+.002*Math.sin(u*3.1),ru+.002*Math.sin(u*3.1)],{capA:.2,capB:.25});
      if(this.pad){[[B,W,.24,.86,1],[S0,B,.36,.8,0]].forEach(([x,y,a,b,md],j)=>this.pad[i][j].set(u=>V().lerpVectors(x,y,lerp(a,b,u)),u=>{const r=(md?.0585:.0555)+.0055*dai(u,[0,.19],[.81,1],...(md?[[.41,.58]]:[]))+.0025*Math.sin(u*3.14);return[r,r]},{front:fr,capA:.4,capB:.4,caps:3}))}
      const T0=p.toe[i],K=kn[i];this.leg[i].set(bend(hj[i],K.B,K.C,.26),u=>{const r=(X?.058:lerp(.057,.046,u))*lerp(1,f,.4);return[r,r]},{capB:.1});if(X){const up2=V().subVectors(K.B,K.C).normalize();this.tong[i].set(u=>K.C.clone().addScaledVector(up2,lerp(.13,-.02,u)),u=>[.065,.065],{capA:.15,capB:.4})}
      const lift=p.foot[i][3]||0,sf=V(Math.sin(T0),-lift,Math.cos(T0)).normalize(),A=K.C;this.shoe[i].set(u=>A.clone().add(V(0,-.024,0)).addScaledVector(sf,X?lerp(-.025,.088,u):lerp(-.022,.062,u)),u=>X?[.056+.006*u,.03+.01*Math.sin(u*3)]:[.041+.007*u,.0265+.004*Math.sin(u*3)],{front:V(0,1,0),capB:.8,capA:.8})}
    if(this.pack){const c=V().lerpVectors(neck,hip,.42).addScaledVector(fr,-.17);this.pack.set(u=>c.clone().addScaledVector(up,lerp(.14,-.17,u)),u=>[.125+.012*u,.085+.02*u],{front:fr,capA:.45,capB:.3});[1,-1].forEach((s,i)=>{const a=neck.clone().addScaledVector(up,-.06).addScaledVector(sd,s*.075).addScaledVector(fr,-.08),m=neck.clone().addScaledVector(up,-.02).addScaledVector(sd,s*.088).addScaledVector(fr,.09),e=hip.clone().addScaledVector(up,.17).addScaledVector(sd,s*.115).addScaledVector(fr,.055);this.strap[i].set(bend(a,m,e,.45),u=>[.017,.012],{front:fr})})}
    this.jc.hp=this.hp;this.jc.sole=this.p0=p.foot.map(q=>V(q[0],q[1],q[2]));this.jc.hip=hip.clone();
    // 头
    const H=this.head,[hy,hx,hr]=p.head;H.position.copy(neck).addScaledVector(up,.015).add(V(0,this.X?.215:.17,0)).addScaledVector(fr,.012+.07*Math.max(0,p.lean)*.5+hx*.06);H.rotation.set(hx+(p.lie?0:p.lean*.25),tw*.7+hy,hr||0);
    if(this.tail){const R=D.R,w=wob(t,.6,this.seed)*.03+(p.wind||0);const a=V(0,R*.35,-R*.95),m=V(w*.3,R*.25,-R*1.7),c=V(w,-R*.95,-R*1.55);this.tail.set(bend(a,m,c,.45),u=>{const r=.022+.036*Math.sin(Math.min(1,u*1.15)*2.75);return[r,r]},{capB:.6})}
    this.look(p.face||{},t);
    // 手里的东西：东西自己的 +y 是柄的方向，原点是右手握的地方
    for(const h of this.held){const i=h.hand,A=this.hp[i],q=h.obj;if(q.parent!==G)G.add(q);q.position.copy(A);let d=h.two?V().subVectors(this.hp[1-i],A).normalize():v3(p.dir?.[i]||h.dir||[0,1,.2]).normalize();if(h.flip)d.negate();const y=d,z0=fr.clone().addScaledVector(y,-fr.dot(y));if(z0.lengthSq()<1e-4)z0.copy(up);z0.normalize();const x=V().crossVectors(y,z0);q.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,z0));if(h.spin)q.rotateY(h.spin)}
    return this}
  // 演一段真人动作：yan('劈柴',t,{x,z,yaw,y,su,qi,jing,you,yuan},{face:{...},再盖掉哪几项},T)。位置、转身、脚步都跟着录像走，不打滑
  yan(n,t,o={},more={},T=t){const q=dz(n,t,o),a=o.yaw||0,c=Math.cos(a),s=Math.sin(a);this.at((o.x||0)+c*q.x+s*q.z,(o.z||0)-s*q.x+c*q.z,a+q.yaw,o.y||0);return this.set({...q.p,...more},T)}
  // ti(st,东西,左0右1,提手离底多高)：挂在手底下跟着人走。要在 set() 之后调
  ti(st,q,i,h,o={}){const p=this.hp[i].clone().multiplyScalar(this.o.scale).applyEuler(this.obj.rotation).add(this.obj.position);q.scale.setScalar(o.s||1);q.rotation.set(o.bai||0,this.obj.rotation.y+(o.yaw||0),0,'YXZ');q.position.set(p.x,Math.max(o.di??0,p.y-h*(o.s||1)),p.z);st.show(q);return this}
  // hold(东西,{hand:0左/1右, two:另一只手也握着, dir:柄朝哪, spin:绕柄转, flip:掉头})
  hold(obj,o={}){this.held.push({obj,hand:1,...o});(this.base=this.base||[]).push([obj,o]);return this}
  // na([东西,{...}],...) 这一镜手里换成这些，其余收起来；na() 空手
  na(...a){this.dirty=1;for(const h of this.held)h.obj.visible=false;this.held=a.map(([obj,o])=>({obj,hand:1,...o}));for(const h of this.held){h.obj.visible=true;if(h.obj.parent!==this.obj)this.obj.add(h.obj)}return this}
}
// ───────── 真人动作 ─────────
const JX={};function qudz(n){if(JX[n])return JX[n];const d=DZ[n];if(!d)throw Error('没有这个动作：'+n+'。有：'+Object.keys(DZ).join('、'));const u=Uint8Array.from(atob(d[2]),c=>c.charCodeAt(0));return JX[n]={n:d[0],xun:d[1],a:new Int16Array(u.buffer),w:u.length/2/d[0]}}
export const DT=n=>(qudz(n).n-1)/24;          // 这段多少秒
/* 取一段真人动作在第 t 秒的样子 → {p 姿势, x, z, yaw}（从原点面朝 +z 出发走到哪了）。
   o: su 快慢倍数，qi 从第几秒开始，jing 左右镜像，you 幅度（1 原样，.6 收一点，1.2 夸张一点），yuan 1=原地不走 */
// 每段录像哪一截动得最厉害：很多段开头一两秒是站着等，直接从头取等于没动。不写 qi 就自动从最带劲的地方前 .25 秒起
const RD={};export function redian(n,len=1.5){const k=n+len;if(RD[k]!==undefined)return RD[k];const c=qudz(n),g=(i,j)=>c.a[i*c.w+j]/1000,N=c.n,E=[0];for(let i=1;i<N;i++){let e=0;for(const j of[7,13])e+=Math.hypot(g(i,j)-g(i-1,j),g(i,j+1)-g(i-1,j+1),g(i,j+2)-g(i-1,j+2));e+=Math.abs(g(i,4)-g(i-1,4))*.8+Math.abs(g(i,3)-g(i-1,3))*2+Math.hypot(g(i,29)-g(i-1,29),g(i,30)-g(i-1,30))*.15;E.push(E[i-1]+e)}const L=Math.min(N-1,Math.round(len*24));let b=-1,q=0;for(let i=0;i+L<N;i++){const v=E[i+L]-E[i];if(v>b){b=v;q=i}}return RD[k]=Math.max(0,q/24-.25)}
// 原样的录像带着真人的小哆嗦，套在大头短手的小人身上就像手抖。手、头、腰取前后一小段的加权平均，脚不动。rou:0 不抹
const PJ=['lean','side','twist','hand','pole','head'];
export function dz(n,t,o={}){const r=o.rou??(qudz(n).xun?.05:.15),Q=dz0(n,t,o);if(!r)return Q;const W=[[-1,.5],[-.66,.8],[-.33,.95],[.33,.95],[.66,.8],[1,.5]],L=W.map(([k,w])=>[dz0(n,Math.max(0,t+k*r/(o.su||1)),{...o,xian:1}).p,w]),S=1+W.reduce((a,b)=>a+b[1],0),av=(a,b)=>typeof a=='number'?(a+b.reduce((x,[v,w])=>x+v*w,0))/S:a.map((v,i)=>av(v,b.map(([q,w])=>[q[i],w])));const p={...Q.p};for(const k of PJ)p[k]=av(p[k],L.map(([q,w])=>[q[k],w]));if(p.zr)p.zr={...p.zr,h:p.hand};return{...Q,p}}
function dz0(n,t,o={}){const c=qudz(n),D=(c.n-1)/24;let u=(o.qi||0)+Math.max(0,t)*(o.su||1),lap=0;if(c.xun){lap=Math.floor(u/D);u-=lap*D}else u=Math.min(u,D);const f=u*24,i=Math.min(c.n-2,Math.floor(f)),k=f-i,g=(r,j)=>c.a[r*c.w+j]/1000,v=j=>lerp(g(i,j),g(i+1,j),k);
  let x=v(0),z=v(1),y=v(2);const st=(o.qi||0)*24%(c.n-1),i0=Math.min(c.n-2,Math.floor(st)),k0=st-i0,g0=j=>lerp(g(i0,j),g(i0+1,j),k0);
  if(c.xun&&lap){const E=[g(c.n-1,0)-g(0,0),g(c.n-1,1)-g(0,1)];x+=E[0]*lap;z+=E[1]*lap}
  {const a=-g0(2),X=x-g0(0),Z=z-g0(1);x=Math.cos(a)*X+Math.sin(a)*Z;z=-Math.sin(a)*X+Math.cos(a)*Z;y-=g0(2)}
  const A=o.you??1,h=j=>[v(j),v(j+1),v(j+2)];let p={ying:0,hip:[0,v(3),0],lean:v(4),side:v(5)*A,twist:v(6)*A,hand:[h(7),h(13)],pole:[h(10),h(16)],foot:[0,1].map(q=>[v(19+q*5),v(20+q*5),v(21+q*5),v(22+q*5)]),toe:[v(23),v(28)],head:[v(29),v(30),v(31)],knee:[h(32),h(35)]};
  if(A!=1){const R=[[.2,.74,.05],[-.2,.74,.05]];p.hand=p.hand.map((q,i)=>q.map((w,j)=>lerp(R[i][j],w,A)))}
  if(o.jing){const m=q=>[-q[0],...q.slice(1)],w=q=>[m(q[1]),m(q[0])];p={...p,side:-p.side,twist:-p.twist,hand:w(p.hand),pole:w(p.pole),foot:w(p.foot),knee:w(p.knee),toe:[-p.toe[1],-p.toe[0]],head:[-p.head[0],p.head[1],-p.head[2]]};x=-x;y=-y}
  if(o.yuan){x=z=0}
  if(!o.xian)p.zr={n,h:p.hand};                       // 记着这姿势是哪段录像来的，检查会核对手是不是真跟着它
  return{p,x,z,yaw:y}}
// 按走过的路程取真人走路、跑步：人沿直线走 dist 米，脚步跟着路程，踩下去就不动
const LZ={};function luzi(n){if(LZ[n])return LZ[n];const c=qudz(n),N=c.n-1,g=(i,j)=>c.a[i*c.w+j]/1000,ex=g(N,0)-g(0,0),ez=g(N,1)-g(0,1),E=Math.hypot(ex,ez),f=Math.atan2(ex,ez),dy=g(N,2)-g(0,2),S=[],X=[],Y=[];let m=-1;for(let i=0;i<=N;i++){const x=g(i,0)-g(0,0),z=g(i,1)-g(0,1);m=Math.max(m+1e-5,x*Math.sin(f)+z*Math.cos(f));S.push(m);X.push(x*Math.cos(f)-z*Math.sin(f));Y.push(g(i,2)-f-dy*i/N)}let b=9,bi=0;for(let i=0;i<N;i++){const q=Math.abs(g(i,21)-g(i,26))+g(i,20)+g(i,25);if(q<b){b=q;bi=i}}return LZ[n]={E,S,X,Y,N,k:S[N]/1,bing:S[bi]}}
export function zoulu(n,dist,o={}){const L=luzi(n),s=((dist+(o.cuo||0))%L.E+L.E)%L.E*(L.S[L.N]/L.E);let i=0,j=L.N;while(j-i>1){const m=(i+j)>>1;L.S[m]<=s?i=m:j=m}const k=clamp((s-L.S[i])/(L.S[i+1]-L.S[i]||1)),p=dz(n,(i+k)/24-1e-7,{you:o.you,yuan:1}).p,a=lerp(L.Y[i],L.Y[i+1],k),x=lerp(L.X[i],L.X[i+1],k),C=Math.cos(a),Z=Math.sin(a),R=v=>[v[0]*C+v[2]*Z+x,v[1],-v[0]*Z+v[2]*C,...v.slice(3)],Q=v=>[v[0]*C+v[2]*Z,v[1],-v[0]*Z+v[2]*C];
  return{...p,zr:{n,w:1},hip:R(p.hip),hand:p.hand.map(R),foot:p.foot.map(R),pole:p.pole.map(Q),knee:p.knee.map(Q),toe:p.toe.map(v=>v+a),twist:p.twist+a,head:[p.head[0]+a*.3,p.head[1],p.head[2]]}}
// 姿势词典：每个都是从真人录像里挑出来、缩到手机大小也看得懂的那一刻 [录像, 第几成]。P.yixia、P.pai、P.bai 写名字就行
export const ZS={摊手:['解释',.955],解释:['解释',.955],耸肩:['解释',.955],指那边:['解释',.227],张开手:['发火',.045],大惊:['发火',.136],吓一跳:['发火',.136],发火:['发火',.136],捂嘴:['发火',.864],笑:['发火',.864],叉腰:['高兴',.318],神气走:['高兴',.318],生气:['高兴',.318],高兴:['高兴',.5],欢呼:['高兴',.5],背手:['等人',.227],听人说:['等人',.227],等人:['等人',.227],伸手:['等人',.591],安慰:['等人',.591],挂东西:['等人',.591],手搭额头:['等人',.682],张望:['等人',.682],缩手:['害怕',.682],害怕:['害怕',.682],躲开:['害怕',.682],抱手:['躲开',.318],攥拳:['生气',.864],举拳:['生气',.5],合手:['哭',.136],哭:['哭',.5],难过:['难过',.409],捂肚子:['捂肚子走',.773],捂肚子走:['捂肚子走',.773],护住:['护住',.409],挥手:['挥手',.227],吵架:['吵架',.773],伸懒腰:['伸懒腰',.318],够高处:['够高处',.5],喝水:['喝水',.5],喝汤:['喝汤',.5],推重物:['推重物',.5],放下:['放下',.5],冷:['冷',.591],穿外套:['穿外套',.5]};
// 一段录像里最有样子的一刻：手伸得最开、身子摆得最明显，而且那会儿正好快停住
const JZ={};export function jianke(n){if(JZ[n]!==undefined)return JZ[n];const c=qudz(n),N=c.n,g=(i,j)=>c.a[clamp(i,0,N-1)*c.w+j]/1000,R0=[.2,.74,.05,-.2,.74,.05];let b=-9,q=0;for(let i=Math.min(6,N>>2);i<N-Math.min(5,N>>2);i++){let d=0,v=0;for(const[k,j]of[[0,7],[3,13]]){d+=Math.hypot(g(i,j)-g(i,0)*0-R0[k],g(i,j+1)-R0[k+1],g(i,j+2)-R0[k+2]);v+=Math.hypot(g(i+3,j)-g(i-3,j),g(i+3,j+1)-g(i-3,j+1),g(i+3,j+2)-g(i-3,j+2))}d+=Math.abs(g(i,4))*.9+Math.abs(g(i,6))*.3+Math.abs(g(i,30))*.4;const z=d-v*1.1;if(z>b){b=z;q=i}}return JZ[n]=q/24}
const ZI=(base,n,o)=>{const z=o.qi===undefined&&ZS[n],c=z?z[0]:n;return P.shang(base,c,0,{...o,qi:o.qi??(z?z[1]*DT(c):jianke(c)),rou:.2})};
const lai=(t,D)=>{const u=((t%(2*D))+2*D)%(2*D);return u<D?u:2*D-u};          // 来回放，站多久都不断
// ───────── 动作库：都返回姿势，能用 mix/keys 混 ─────────
export const P={
zhan:(t=0,s=0)=>{const w=s%2?-1:1,n=['听人说','等人'][s%2],q=dz(n,lai(s*2.3+1,DT(n)),{yuan:1,xian:1}).p,h=q.hip,k=.9;return{hip:[w*.02+h[0]*.0,D.hip-.012,0],lean:clamp(q.lean*k,-.1,.16),side:clamp(q.side*k,-.12,.12)-w*.02,twist:clamp(q.twist*k,-.35,.35),hand:q.hand.map((v,i)=>mixA([i?-.205:.205,.735,.05],[v[0]-h[0],v[1]-h[1]+D.hip-.012,v[2]-h[2]],.8)),foot:[[.085+(w<0?.025:0),0,w<0?.045:0],[-.085-(w>0?.025:0),0,w>0?.045:0]],toe:[w<0?.38:.18,w>0?-.38:-.18],head:q.head.map((v,i)=>clamp(v*.9,i==1?-.2:-.45,i==1?.18:.45))}},
  // 走路：dist 是走过的路程（米），脚不打滑；v 大于 1.8 就是跑
zou:(dist,{v=1.1,arms=1,to=0,n,you}={})=>{const m=n||(v<1.25?'走':v<1.7?'快走':v<2.7?'慢跑':'跑'),L=luzi(m);let d=dist,cuo=0;if(to){const h=L.E/2,c=Math.max(1,Math.round(to/h));d=dist/to*c*h;cuo=L.bing}const p=zoulu(m,d,{cuo,you});if(to&&d!==dist)p.foot=p.foot.map(f=>[f[0],f[1],f[2]*(to/(Math.max(1,Math.round(to/(L.E/2)))*L.E/2)),f[3]]);
    if(arms!=1)p.hand=p.hand.map((h,i)=>mixA([i?-.2:.2,.75,.05],h,arms));if(v>1.7)p.pao=1;return p},
  // 走到 S 米停住：t 秒时走了多远 + 收步到站稳。返回 {s, p}，p 直接给 set，脚落在并拢的地方，不会一帧切成站姿
  ting:(t,S,v=1.1,o={})=>{const d=Math.min(.5,S/v*.8),t1=(S-v*d/2)/v,x=Math.max(0,t-t1),s=Math.min(S,t<t1?v*Math.max(0,t):v*t1+v*x-v*x*x/2/d),e=x>d?S:s,T1=t1+d*.5,T2=t1+d+.42,k=ss(T1,T2,t),q=P.zou(e,{v,to:S,...o});if(k<=0)return{s:e,dao:T2,p:q};const z=P.zhan(t,o.seed||0),p=mix(q,z,k);delete p.zr;
    // 收步：先落下抬着的那只，再把后面那只挪过来并拢，一只一只来，不贴地蹭
    if(q.foot&&z.foot){const a=q.foot[0][1]>=q.foot[1][1]?0:1;p.foot=q.foot.map((f,j)=>{const g=z.foot[j],u=j==a?ss(T1,lerp(T1,T2,.5),t):ss(lerp(T1,T2,.5),T2,t),m=Math.hypot(f[0]-g[0],f[2]-g[2]);return[0,1,2,3].map(n=>lerp(f[n]||0,g[n]||0,u)+(n==1&&m>.03?Math.sin(u*Math.PI)*Math.min(.09,m*.35):0))})}return{s:e,dao:T2,p}},
  // 两手各拎一件重东西走：身子往下坠、左右晃，手不甩。东西用 tixie 摆
  ling:(dist,{v=1.1,to=0,z=1}={})=>{const q=zoulu('拎箱走',dist),sw=q.side*6;return{...q,lean:.1,side:q.side*2.2,hip:[q.hip[0]*1.6,q.hip[1]-.03*z,0],hand:[[.3,.64+.012*sw,.03],[-.3,.64-.012*sw,.03]],pole:null,head:[0,.08,q.head[2]*1.5]}},
  // 上下台阶、踩坑洼：gao(x,z) 给地面高低（都是这个人自己的坐标，z 朝前），脚不会插进台阶
  cai:(p,gao)=>({...p,foot:p.foot.map(f=>{const g=Math.max(gao(f[0],f[2]-.03),gao(f[0],f[2]+.07));return[f[0],Math.max(f[1],g+Math.min(f[1],.1)),f[2],f[3]||0]})}),
  // 弯腰拿地上的东西 k 0→1：先沉胯屈膝再伸手，起来时先抬胯
  wan:(k=1,o={})=>{const a=ss(0,.75,k),b=ss(.15,1,k);return{hip:[0,lerp(D.hip,o.hip??.56,a),-.11*a],lean:lerp(.02,o.lean??.72,b),foot:[[.13,0,.06],[-.13,0,-.06]],toe:[.25,-.25],knee:[[.3,.3,1],[-.3,.3,1]],hand:[mixA([.2,.74,.05],o.hand?.[0]||[.2,.42,.28],b),mixA([-.2,.74,.05],o.hand?.[1]||[-.2,.42,.28],b)],head:[0,lerp(0,-.15,b),0]}},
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
  shi:(dist,t,s=1)=>{const n=['丧尸走','丧尸走2','拖腿走','瘸走'][s%4],q=zoulu(n,dist+s*.37,{you:1.15}),j=wob(t,.35,s)*.06,u=wob(t,.25,s+2)*.06;return{...q,lean:Math.max(.12,q.lean+.08),hand:[mixA(q.hand[0],[.13+u*.5,1.08+j,.42],.72),mixA(q.hand[1],[-.16+u*.5,1.0-j,.38+u],.72)],pole:[[.6,-.7,0],[-.6,-.7,0]],head:[clamp(q.head[0]+.16*wob(t,.25,s),-.5,.5),-.08,.24*Math.sin(s*5)+.08*wob(t,.3,s)]}},
  // 呼吸：安静待着的时候只有这点起伏。p 是底下的姿势
  xi:(p,t,z=1)=>({...p,hip:[p.hip?.[0]||0,(p.hip?.[1]??D.hip)+.006*z*Math.sin(t*2.1),p.hip?.[2]||0],lean:(p.lean||0)+.014*z*Math.sin(t*2.1+.5)}),
  // 说到那句才动一下：从录像里挑「最有样子」的那个姿势，先往回收一点点，再利落地摆过去，停住，只剩呼吸。
  // at 第几秒起手，kuai 摆过去用几秒；默认停到镜头结束，写了 hui 才在 jiu 秒以后收回来；qi 自己指定取录像第几秒
  yixia:(base,n,t,{at=.2,jiu=.9,hui=0,ding=0,kuai=.26,qi,...o}={})=>{const B=P.xi(base,t),x=clamp((t-at)/kuai);let w=1-(1-x)**3;if(t<at)w=-.07*ss(at-.14,at-.03,t);else if(x<.3)w=Math.max(w,-.07*(1-x/.3)+w);if(hui&&!ding)w*=1-ss(at+jiu,at+jiu+hui,t);if(Math.abs(w)<1e-4)return B;const K=P.xi(ZI(base,n,{you:1.2,...o,qi}),t);delete K.ying;const r=mix(B,K,w);if(K.zr)r.zr={...K.zr,h:r.hand};return r},
  // 一镜里要换两三个姿势（边说边比划）：[[第几秒,'动作名',{选项}],...]，每个都停住再换下一个，中间至少隔 .9 秒
  pai:(base,L,t)=>{let p=P.xi(base,t);for(const[at,n,o={}]of L){if(t<at-.14)break;const x=clamp((t-at)/(o.kuai||.26)),w=1-(1-x)**3,K=P.xi(ZI(base,n,{you:1.2,...o}),t);delete K.ying;if(w>0){p=mix(p,K,w);if(K.zr)p.zr={...K.zr,h:p.hand}}}return p},
  // 一开镜就已经摆好这个姿势，不动，只呼吸。旁边的人都用它
  bai:(base,n,t,o={})=>{const K=P.xi(ZI(base,n,{you:1.1,...o}),t);delete K.ying;return K},
  dou:(p,t,a=.012)=>({...p,hip:[(p.hip?.[0]||0)+Math.sin(t*75)*a*.4,p.hip?.[1]??D.hip,p.hip?.[2]||0],head:[(p.head?.[0]||0)+Math.sin(t*68)*a*1.5,p.head?.[1]||0,p.head?.[2]||0]}),
  // 上半身演一段真人动作，下半身用 base（坐着、跪着、蹲着、站着不挪窝都行）。96 段动作坐着也能用。
  // P.shang(P.zuo(.48),'打电话',t,{you:1.3})；you 幅度，qi 从第几秒取，su 快慢，jing 左右反过来，tou:0 不要它的头，ping 开头几秒从 base 过渡进去
  shang:(base,n,t,o={})=>{const q=dz(n,t,{you:1.25,qi:qudz(n).xun?0:redian(n),...o,yuan:1}).p,B={hip:[0,D.hip,0],lean:0,side:0,twist:0,head:[0,0,0],hand:[[.2,.72,.05],[-.2,.72,.05]],...base},h=q.hip,y=o.you??1.25,c=x=>clamp(x,-.75,.75),tw=c(q.twist),C=Math.cos(0),dy=B.hip[1]-h[1];
    const r={...B,ying:0,lean:c(lerp(B.lean,q.lean*y+B.lean*.4,1)),side:c(q.side+B.side),twist:c(tw+B.twist),hand:q.hand.map(v=>[v[0]-h[0]+B.hip[0],v[1]+dy,v[2]-h[2]+B.hip[2]]),pole:q.pole,head:o.tou===0?B.head:q.head.map((v,i)=>c(v*Math.max(1,y*.9))+(B.head[i]||0)*.35)};
    // 坐着时手别插进大腿
    if(B.hip[1]<.7)r.hand=r.hand.map(v=>[v[0],Math.max(v[1],B.hip[1]+(v[2]>.08?.1:-.05)),v[2]]);
    r.lean=clamp(r.lean,-.35,.5);r.head[1]=clamp(r.head[1],-.55,Math.max(.05,.42-Math.max(0,r.lean)*.6)); /* 脸要看得见 */
    r.zr={n,h:r.hand};
    return o.ping?mix(B,r,ss(0,o.ping,t)):r},
};

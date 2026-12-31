// 圆头小人：大圆头、细胳膊细腿、黑粗边。脸贴在球面上，转头五官会跟着滑过去。
import * as T from 'three';
import {V,v3,clamp,lerp,rng,wob,ss} from './core.js';
import {Sweep,bend,ik,flat,outline,ink} from './mian.js';
// ───────── 脸 ─────────
const S=512,cache={};
/* face: {eye:'dian|bi|xiao|deng|kong|mi', brow:'ping|chou|nu|tiao|jing|wu', mouth:'ping|bie|lang|o|da|xiao|yao|ya|wai|huai', han:汗, lei:泪, hong:脸红, look:[x,y], zombie} */
export function faceTex(f,skin){const key=JSON.stringify([f,skin]);if(cache[key])return cache[key];const c=document.createElement('canvas');c.width=c.height=S;const g=c.getContext('2d');g.translate(S/2,S/2);const R=S/2;g.lineCap=g.lineJoin='round';g.strokeStyle=g.fillStyle='#0d0a09';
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
  if(f.han)drop(.62,-.02+(f.han>1?.14:0),.062);if(f.lei){drop(-X-.02,.36,.05);drop(X+.02,.42,.05)}
  if(f.xie){g.fillStyle='#8c1f1a';for(const[x,y,a,b]of[[.16,.66,.05,.1],[-.12,.68,.035,.07],[.06,.7,.09,.03],[-.55,.2,.05,.03]])el(x,y,a,b)}
  const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return cache[key]=t}
// 球的一块，正投影贴脸
function facePatch(r){const g=new T.SphereGeometry(r,40,30,Math.PI*0,Math.PI,.12*Math.PI,.82*Math.PI),p=g.attributes.position,uv=g.attributes.uv;for(let i=0;i<p.count;i++)uv.setXY(i,.5+p.getX(i)/r/2,.5+p.getY(i)/r/2);return g}
// ───────── 头发 ─────────
// edge(a)：a=0 正前、±π 正后，返回发际线高度（-1 下巴~1 头顶）
const tri=x=>Math.abs((x%1+1)%1*2-1);
export const FA={
  suifa:{edge:a=>{const b=Math.abs(a);return b<1.35?.5-.3*tri(a*1.75+.5):b<1.75?.02-.1*tri(a*3):-.36-.1*tri(a*3)},tuft:1},       // 碎刘海短发，头顶炸毛
  cuntou:{edge:a=>{const b=Math.abs(a);return b<1.3?.5-.075*tri(a*3.2):b<1.7?.2:-.12},tuft:0},                                  // 寸头
  guotou:{edge:a=>{const b=Math.abs(a);return b<1.3?.3-.06*tri(a*3.2):b<1.6?-.1:-.42},tuft:0},                                  // 锅盖头
  piantou:{edge:a=>{const b=Math.abs(a);return b<1.35?.4+.2*Math.sin(a*1.1+.5)-.13*tri(a*2.6):b<1.7?.05:-.36},tuft:.5},        // 偏分
  mawei:{edge:a=>{const b=Math.abs(a);return b<1.3?.5-.24*tri(a*.95+.5):b<1.65?-.18:-.2},tuft:.3,tail:1},                        // 马尾
  duanfa:{edge:a=>{const b=Math.abs(a);return b<1.05?.34-.07*tri(a*2.6):b<1.35?-.5:-.82-.05*tri(a*3)},tuft:.2,fat:1.05},         // 齐耳短发
  juan:{edge:a=>{const b=Math.abs(a);return b<1.35?.4-.07*Math.abs(Math.sin(a*5)):b<1.7?0:-.3},tuft:0,curl:1},                    // 卷毛
  baifa:{edge:a=>{const b=Math.abs(a);return b<1.2?.86:b<1.6?.1:-.35},tuft:0},                                                   // 秃顶一圈，老人
};
function hairGeo(R,h){const nA=220,nB=14,P=[],I=[],U=[];for(let i=0;i<=nA;i++){const a=-Math.PI+i/nA*2*Math.PI,ye=clamp(h.edge(a),-.95,.96),th1=Math.acos(ye);
    for(let j=0;j<=nB;j++){const k=j/nB,th=th1*k;let r=R*(h.fat||1)*(1.035+.035*Math.sin(k*2.6));const top=Math.exp(-((th-.42)**2)/.09);if(h.tuft)r+=R*h.tuft*top*(.13*Math.max(0,Math.sin(a*3+1.2))+.09*Math.max(0,Math.sin(a*5.0-.7)))*(k<.98?1:0);if(h.curl)r+=R*.07*Math.abs(Math.sin(a*6)*Math.sin(th*7+.4));
      P.push(Math.sin(th)*Math.sin(a)*r,Math.cos(th)*r,Math.sin(th)*Math.cos(a)*r);U.push(i/nA,k);if(i<nA&&j<nB){const q=i*(nB+1)+j;I.push(q,q+1,q+nB+1,q+1,q+nB+2,q+nB+1)}}}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('uv',new T.Float32BufferAttribute(U,2));g.setIndex(I);g.computeVertexNormals();return g}
// ───────── 衣服上的线 ─────────
function cloth(kind,color,o){const c=document.createElement('canvas');c.width=512;c.height=512;const g=c.getContext('2d'),hex='#'+new T.Color(color).getHexString();g.fillStyle=hex;g.fillRect(0,0,512,512);
  const r=rng(7);for(let i=0;i<26;i++){g.fillStyle=`rgba(${r()<.5?'0,0,0':'255,255,255'},.018)`;g.fillRect(0,r()*512,512,8+r()*50)}
  g.strokeStyle='rgba(10,8,8,.92)';g.lineCap=g.lineJoin='round';const L=(w,a,...p)=>{g.globalAlpha=a;g.lineWidth=w;g.beginPath();g.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)g.lineTo(p[i],p[i+1]);g.stroke();g.globalAlpha=1};
  const M=256; // 正前
  if(kind=='dayi'){L(5,1,M-34,76,M-14,140,M+2,84);L(5,1,M+36,76,M+18,140,M+2,84);L(3,.5,M,140,M,508);g.fillStyle='rgba(10,8,8,.8)';for(const y of[190,250,310,370]){g.beginPath();g.arc(M+14,y,4.5,0,7);g.fill()}L(3.5,.7,M-88,318,M-46,322);L(3.5,.7,M+46,322,M+88,318)}
  if(kind=='maoyi'||kind=='weiyi'){L(5,1,M-52,84,M-20,128,M,136,M+20,128,M+52,84);L(4,.45,M,136,M,508);L(4,.8,M-7,136,M-9,186);L(4,.8,M+7,136,M+10,180);L(3.5,.6,M-70,360,M-52,310,M+52,310,M+70,360)}
  if(kind=='jiake'){L(5,1,M-40,78,M-22,128,M-2,96);L(5,1,M+40,78,M+22,128,M+2,96);L(4,.7,M,110,M,512);g.fillStyle='rgba(0,0,0,.22)';g.fillRect(0,462,512,50);L(4,.8,0,462,512,462);L(3.5,.7,M-84,190,M-40,190,M-40,236,M-84,236,M-84,190);L(3.5,.7,M+40,190,M+84,190,M+84,236,M+40,236,M+40,190)}
  if(kind=='chenshan'){L(4,.9,M-28,78,M-12,116,M,90,M+12,116,M+28,78);g.fillStyle='rgba(10,8,8,.75)';for(let y=140;y<460;y+=62){g.beginPath();g.arc(M,y,4,0,7);g.fill()}}
  if(kind=='weiyi'){g.fillStyle='rgba(255,255,255,.13)';g.fillRect(0,210,512,44)}
  if(kind=='yurong'){for(let y=130;y<500;y+=62){L(4.5,.65,0,y,512,y);g.fillStyle='rgba(255,255,255,.07)';g.fillRect(0,y-46,512,18)}L(5,.8,M,80,M,512)}
  if(o?.zang){const r=rng(o.zang);for(let i=0;i<46;i++){g.fillStyle=`rgba(45,28,16,${.06+r()*.1})`;g.beginPath();g.ellipse(r()*512,200+r()*312,8+r()*44,5+r()*20,r()*3,0,7);g.fill()}}
  const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return t}
function padTex(seed){const c=document.createElement('canvas');c.width=256;c.height=128;const g=c.getContext('2d'),r=rng(seed);g.fillStyle='#d8cdb4';g.fillRect(0,0,256,128);for(let i=0;i<9;i++){g.fillStyle=['#a83a2c','#2d4b6b','#c98b36','#4b4a46'][i%4];g.fillRect(r()*230,r()*128,20+r()*34,5+r()*12)}g.fillStyle='rgba(60,50,40,.5)';for(let y=6;y<128;y+=6)g.fillRect(0,y,256,1);for(const x of[0,50,102])0;g.fillStyle='#5d6266';for(const y of[0,54,108]){g.fillRect(0,y,256,22);g.fillStyle='#666c70'}const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return t}
// ───────── 人 ─────────
export const D={R:.2,hip:.78,neck:1.285,up:.255,fore:.25,thigh:.355,shin:.355};
/* o: {skin, hair:'suifa', hairColor, top:'dayi|maoyi|jiake|chenshan|yurong|weiyi', color, len 衣服下摆离地, pants, shoes, scale, hujian 护臂, toudeng 头灯, maozi 帽子颜色, weijin 围巾颜色, bao 背包颜色, zang 脏的种子, jiangshi 丧尸} */
export class Ren{
  constructor(o={}){this.o=o={skin:o.jiangshi?0xa9bd9c:0xf9c89c,hair:'suifa',hairColor:0x080606,top:'maoyi',color:0x8d95a0,pants:0x2f3040,shoes:0xe9e8e4,scale:1,...o};const G=this.obj=new T.Group();G.rotation.order='YXZ';G.scale.setScalar(o.scale);
    const len=this.len=o.len??({dayi:.42,yurong:.66,jiake:.7}[o.top]??.64);const sk=flat(o.skin,{e:.13}),cl=flat(0,{map:cloth(o.top,o.color,o)}),sl=flat(o.sleeve??o.color),pt=flat(o.pants),sh=flat(o.shoes);this.fat=o.fat??1;
    const mk=(r,s,m,w)=>{const q=new Sweep(r,s,m,{ink:w??1});G.add(q.mesh);return q};
    this.torso=mk(30,40,cl);this.arm=[mk(26,18,sl),mk(26,18,sl)];this.leg=[mk(28,18,pt),mk(28,18,pt)];this.hand=[mk(14,16,sk),mk(14,16,sk)];this.shoe=[mk(14,18,sh),mk(14,18,sh)];
    this.neck=o.top=='maoyi'||o.top=='yurong'||o.top=='weiyi'?mk(14,28,flat(new T.Color(o.color).multiplyScalar(.9))):null;
    this.scarf=o.weijin!=null?mk(14,30,flat(o.weijin)):null;this.scarfTail=o.weijin!=null?mk(16,14,flat(o.weijin)):null;
    if(o.hujian){this.pad=[0,1].map(i=>[mk(12,20,flat(0,{map:padTex(i+3)})),mk(12,20,flat(0,{map:padTex(i+8)}))])}
    if(o.bao!=null){this.pack=mk(18,26,flat(o.bao));this.strap=[mk(18,10,flat(new T.Color(o.bao).multiplyScalar(.7))),mk(18,10,flat(new T.Color(o.bao).multiplyScalar(.7)))]}
    const H=this.head=new T.Group();H.rotation.order='YXZ';G.add(H);const R=D.R;const ball=new T.Mesh(new T.SphereGeometry(R,48,36),sk);ball.castShadow=ball.receiveShadow=true;outline(ball);H.add(ball);
    this.face=new T.Mesh(facePatch(R*1.006),new T.MeshStandardMaterial({transparent:true,roughness:1,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2}));H.add(this.face);
    const h=FA[o.hair];if(h){const m=o.hairColor===0x080606?new T.MeshBasicMaterial({color:0x080606,side:T.DoubleSide}):flat(o.hairColor,{e:.05,p:{side:T.DoubleSide}}),q=new T.Mesh(hairGeo(R,h),m);q.castShadow=true;outline(q,.8);H.add(q);if(h.tail){this.tail=new Sweep(18,14,m);H.add(this.tail.mesh)}}
    if(o.toudeng){const b=new T.Mesh(new T.TorusGeometry(R*1.12,.013,10,60),flat(o.toudeng===true?0xd08a3c:o.toudeng));b.rotation.x=Math.PI/2-.16;b.position.y=R*.42;b.scale.set(.93,.93,2.0);outline(b,.7);H.add(b);const l=new T.Mesh(new T.CylinderGeometry(.04,.046,.045,24),flat(0x23272d));l.rotation.x=Math.PI/2-.25;l.position.set(0,R*.62,R*.99);outline(l,.7);H.add(l);this.lens=new T.Mesh(new T.CircleGeometry(.029,24),new T.MeshBasicMaterial({color:0x7d93a3}));this.lens.position.set(0,R*.62+.006,R*.99+.026);this.lens.rotation.x=-.25;H.add(this.lens)}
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
    const drop=D.hip-this.len,kk=clamp(drop/D.thigh*1.0,0,1.02),tm=[0,1].map(i=>hj[i].clone().lerp(kn[i].B,kk)),hem=tm[0].clone().add(tm[1]).multiplyScalar(.5);hem.y=Math.min(hem.y,hip.y-.05);const spread=tm[0].distanceTo(tm[1]);
    const ch=neck.clone().addScaledVector(up,-.02),mid=V().lerpVectors(ch,hip,.55).addScaledVector(fr,-.02*p.lean-(p.bow||0));const path=bend(ch,mid.lerp(hip,.35),hem,.42),f=this.fat,co=o.top=='dayi',pu=o.top=='yurong';
    const dz=Math.abs(tm[0].z-tm[1].z),dx=Math.abs(tm[0].x-tm[1].x);
    this.torso.set(path,u=>{const s=1-(1-clamp(u/.2))**2.2,w=lerp(.056,.108,s)+(co?.036:.012)*ss(.2,1,u)+(pu?.018+.007*Math.sin(u*46):0),e=ss(.62,1,u);return[(w+e*Math.max(0,dx/2-.03))*f,(w*.82+e*Math.max(0,dz/2-.0))*f]},{front:fr,capA:.5,capB:.12});
    if(this.neck)this.neck.set(u=>neck.clone().addScaledVector(up,lerp(-.045,.018,u)).addScaledVector(fr,-.012+.02*u),u=>[.078+.008*Math.sin(u*3.1),.075],{front:fr,capA:.4,capB:.3});
    if(this.scarf){this.scarf.set(u=>neck.clone().addScaledVector(up,lerp(-.035,.032,u)),u=>[.105+.018*Math.sin(u*3.1),.1+.018*Math.sin(u*3.1)],{front:fr,capA:.4,capB:.3});const w=(p.wind||0)+wob(t,.5,this.seed)*.02;const a=neck.clone().addScaledVector(sd,.045).addScaledVector(fr,.095),c=a.clone().add(V(.02+w,-.24,.045+Math.abs(w)*.3)),m=a.clone().lerp(c,.5).addScaledVector(fr,.03);this.scarfTail.set(bend(a,m,c),u=>[.036+.008*u,.014],{front:fr,capB:.2})}
    // 胳膊
    for(let i=0;i<2;i++){const s=i?-1:1,S0=neck.clone().addScaledVector(up,-.098).addScaledVector(sd,s*.084*f),target=v3(p.hand[i]),po=p.pole?.[i]?v3(p.pole[i]):V(s*.55,-.7,-.55).applyAxisAngle(V(0,1,0),tw),k=ik(S0,target,D.up,D.fore,po),W=k.C,B=k.B,d=V().subVectors(W,B).normalize();
      this.arm[i].set(bend(S0,B,W,.3),u=>{const r=lerp(.0445,.038,u)*(pu?1.2+.08*Math.sin(u*40):1);return[r,r]},{capB:.12});this.hand[i].set(u=>W.clone().addScaledVector(d,lerp(-.004,.042,u)),u=>[.0335,.0335],{capA:.1,capB:1});this.hp[i].copy(W).addScaledVector(d,.045);
      if(this.pad){const A=[[B,W,.3,.92,.066],[S0,B,.42,.86,.062]];A.forEach(([x,y,a,b,r],j)=>this.pad[i][j].set(u=>V().lerpVectors(x,y,lerp(a,b,u)),u=>[r+.003*Math.sin(u*9.4),r+.003*Math.sin(u*9.4)],{capA:.12,capB:.12}))}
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

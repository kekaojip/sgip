// 样片「半夜敲门」：旁白 64–69 句。整集时间 192.4 秒起，长 18.2 秒
import * as T from 'three';import {V,seed,R,fbm,std,add,box,vtube,terrain,render,sun,lamp,flatT,label,beam} from '../engine/lib.js';
import {sc,cam,hemi,m,stone,wood,steel,LUO,XM,goose,at,pines,grass,hut,fence,lantern} from './ku.js';
export const T0=192.4,LEN=20.6,FPS=25;
const cl=x=>Math.min(1,Math.max(0,x)),ss=(t,a,b)=>{const x=cl((t-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,k)=>a+(b-a)*k,mx=(a,b,k)=>a.map((q,i)=>mix(q,b[i],k));
// 弹一下再停稳
const sp=(t,a,d,w=9,z=5)=>{const x=(t-a)/d;return x<=0?0:1-Math.exp(-z*x)*Math.cos(w*x)};
const key=(t,K)=>{if(t<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(t<K[i][0]){const k=ss(t,K[i-1][0],K[i][0]);const a=K[i-1][1],b=K[i][1];return Array.isArray(a)?mx(a,b,k):mix(a,b,k)}return K[K.length-1][1]};
const PAI=[6.0,6.32,6.64,10.0,10.3,10.6]; // 拍门
// 院子
box(sc,26,.1,12,stone('#6f6b60',6.5,3.2),{p:[1,-.05,-3.4]});const G=fence(1.6,-6.2,7.4,.35,{chain:1});
const hy=(x,z)=>z<1.7?-.4:-.06+(fbm(x*.7,z*.7,4)-.45)*.16*(Math.abs(x-.35)>1?1:.2)-(z>7.5?(z-7.5)*.5:0);terrain(sc,46,40,190,hy,std({map:flatT('#57543a',70,8,8)}));
for(let i=0;i<9;i++)box(sc,1.9+R(-.1,.1),.09,.62,m('sl'+i%2,()=>std({map:flatT(i%2?'#8a8475':'#7d786a',60,2,.6)})),{p:[.35+R(-.05,.05),-.02,2.15+i*.68],r:[0,R(-.03,.03),0]});
{const L=[];for(let i=0;i<2600;i++){const x=R(-9,9),z=1.75+Math.pow(R(),.8)*8;if(Math.abs(x-.35)<1.1)continue;L.push([x,hy(x,z),z,R(.16,.46)])}grass(L)}
for(let i=0;i<5;i++)box(sc,.5,.36,.32,m('sw',()=>stone('#7b7668',.5,.4)),{p:[-4.1+R(-.05,.05)+(i%3)*.52,.18+Math.floor(i/3)*.36,.9],r:[0,R(-.1,.1),0]});for(let i=0;i<26;i++)add(sc,new T.CylinderGeometry(.09,.09,.9,12),m('lg',()=>wood('#6a4f37',1,1,2)),{p:[-3.9+(i%7)*.19+Math.floor(i/7)*.09,.09+Math.floor(i/7)*.165,-.2],r:[Math.PI/2,0,0]});
hut([8.7,0,-2.4],-Math.PI/2);[0,1,2,3,4,5,6,7].forEach(i=>box(sc,.35,1.5,1.7,m('sq',()=>stone('#6d685c',.9,.8)),{p:[-6.4,.7,-7.5+i*1.25]}));box(sc,18,1.5,.35,stone('#6d685c',6,.8),{p:[1,.7,-8.6]});
const LP=[-.72,1.62,1.42],lan=lantern(LP);box(sc,.04,.04,.3,steel(),{p:[-.72,2.03,1.45]});
// 木桶，钥匙放上面
const BT=[4.35,0,-1.02];add(sc,new T.CylinderGeometry(.27,.24,.72,24),wood('#6d4c30',3,1,4),{p:[BT[0],.36,BT[2]],ol:2.4});[.14,.56].forEach(y=>add(sc,new T.CylinderGeometry(.272,.262,.05,24),steel(),{p:[BT[0],y,BT[2]]}));
const brass=std({color:0xd9b45a,metalness:.5,roughness:.35});const KEY=new T.Group();add(KEY,new T.TorusGeometry(.04,.007,8,22),brass);[-.5,0,.45].forEach(a=>{const g=new T.Group();add(g,new T.CylinderGeometry(.007,.007,.1,8),brass,{p:[0,-.085,0]});add(g,rboxS(),brass,{p:[.014,-.12,0]});g.rotation.z=a;KEY.add(g)});sc.add(KEY);function rboxS(){return new T.BoxGeometry(.028,.02,.008)}
const PL=lamp(sc,[-.72,1.78,1.22],0xffa24a,17),mo=sun(sc,[.45,.8,-.75],0x8aa8e6,1.35,10,[1.4,0,0]);hemi(0x415a94,0x181820,.8);const WL=lamp(sc,[6.3,1.7,-2.2],0xffb060,5,0,false);
// 屋里漏出来的光只照人脸，不投影
const FL=lamp(sc,[1.2,1.9,-2.4],0xffc890,0,0,false);
let live=[];const kill=()=>{live.forEach(g=>{sc.remove(g);g.traverse(q=>q.geometry&&q.geometry.dispose())});live=[]};const put=(g,p,ry,s)=>{at(g,p,ry,s);live.push(g);return g};
// 世界坐标换到人物自己的坐标
const loc=(w,p,ry,s)=>{const x=(w[0]-p[0])/s,y=(w[1]-p[1])/s,z=(w[2]-p[2])/s,c=Math.cos(-ry),n=Math.sin(-ry);return [x*c+z*n,y,-x*n+z*c]};
const wor=(l,p,ry,s)=>{const c=Math.cos(ry),n=Math.sin(ry);return [p[0]+(l[0]*c+l[2]*n)*s,p[1]+l[1]*s,p[2]+(-l[0]*n+l[2]*c)*s]};
// 脚印钉在地上：每一步 [起,落,哪只脚,x,z]。身子跟着两只脚走，抬脚有高度，脚跟先落
function walk(t,F0,ST,H=.16){const f={L:[...F0.L],R:[...F0.R]},y={L:0,R:0},tl={L:0,R:0};let sink=0;for(const [a,b,s,x,z] of ST){if(t>=b){f[s]=[x,z];const q=(t-b)/.16;if(q<1)sink=Math.max(sink,.03*Math.sin(Math.PI*q))}else if(t>a){const k=(t-a)/(b-a),e=k*k*(3-2*k);f[s]=[mix(f[s][0],x,e),mix(f[s][1],z,e)];y[s]=H*Math.sin(Math.PI*Math.pow(k,.85));tl[s]=k<.45?.75*Math.sin(Math.PI*k/.45*.5+.0)*(1-k*.6):-.45*Math.sin(Math.PI*(k-.45)/.55)}}return {f,y,tl,sink}}
const blink=(t,a)=>a.some(q=>t>q&&t<q+.12);
export const shots=[[0,5.35],[5.35,7.35],[7.35,9.8],[9.8,11.85],[11.85,13.68],[13.68,15.85],[15.85,16.95],[16.95,18.65],[18.65,LEN]];
// ---- 角色 ----
const XY=-Math.PI/2,XS=1,LS=1.08,LZ=.42;
const XST=[[12.62,12.86,'L',3.72,-.27],[12.82,13.05,'R',3.08,-.47],[13.0,13.23,'L',2.5,-.27],[13.18,13.42,'R',1.95,-.47],[13.37,13.62,'L',1.44,-.27],[13.98,14.24,'L',1.98,-.24]];
const LST=[[13.0,13.3,'R',2.02,LZ-.2],[13.62,13.9,'L',2.62,LZ+.17]];
function xm(t){const w=walk(t,{L:[4.22,-.27],R:[4.02,-.47]},XST,.2);let hx=(w.f.L[0]+w.f.R[0])/2;const run=ss(t,12.55,12.85)*(1-ss(t,13.55,13.75)),yk=sp(t,13.62,.55,7,4.2)*(t>13.62?1:0),jerk=t>13.62?Math.exp(-(t-13.62)*4.5)*Math.sin((t-13.62)*11):0;
 hx+=-.12*run*0-.0;const p=[hx,0,(w.f.L[1]+w.f.R[1])/2],br=Math.sin(t*3.1)*.006;const l=q=>loc(q,p,XY,XS);
 const bend=key(t,[[11.95,0],[12.35,1],[12.6,.1],[12.7,0]]),lean=.21*run-.0+(-.17*jerk);
 const hip=[0,.80-.05*run-w.sink-.06*bend-.03*Math.abs(jerk),-.03-.05*bend],neck=[.05*bend,1.29-.03*run-.1*bend+br-w.sink-.02*Math.abs(jerk),.03+lean+.17*bend-.03*ss(t,13.7,14.2)];
 const foot=s=>{const q=l([w.f[s][0],0,w.f[s][1]]);return [q[0],.07+w.y[s],q[2]]};
 const ph=t*13.4,sw=Math.sin(ph)*.24*run;
 // 右手：抓钥匙，一路攥着往门那边伸；左手后来被拽住
 const kw=[BT[0]-.02,.77,BT[2]+.03];let hR=[-.25,.68+br,.08],hL=[.25,.68+br,.07];
 const grab=key(t,[[11.95,0],[12.3,1],[12.42,1],[12.62,0]]),kl=l(kw);hR=mx(hR,[kl[0]*.92,kl[1]+.06,kl[2]],grab);hR=mx(hR,[-.2,1.02+.03*Math.sin(ph),.4+sw*.4],run);hR=mx(hR,[-.17,1.12+.02*jerk,.46-.12*ss(t,14.3,14.9)],ss(t,13.45,13.65));
 hL=mx(hL,[.24,.93+.1*Math.sin(ph+1),.12-sw],run);const gw=grip(t);if(t>13.5)hL=mx(hL,l(gw),ss(t,13.5,13.6));
 const E=t<11.85?key(t,[[9.8,[0,0]],[10.3,[1,0]],[11.0,[1,1]]]):[0,0];
 let yaw=0,pitch=.0,face;
 if(t<11.85){const up=ss(t,10.1,10.35);yaw=key(t,[[9.8,.32],[10.75,.32],[11.05,-.75],[11.85,-.75]]);face=t<10.95?{eye:'wide',brow:-.07*up,by:.36+.06*up,mouth:'open',mo:.35+.4*up}:{eye:blink(t,[11.02])?'shut':undefined,brow:-.05,by:.37,mouth:'open',mo:.72}}
 else if(t<13.62){yaw=key(t,[[11.85,-.35],[12.3,-.4],[12.6,.02]]);pitch=.22*bend;face={eye:blink(t,[12.0])?'shut':undefined,brow:-.03,by:.36,mouth:'open',mo:.6}}
 else{yaw=key(t,[[13.7,0],[14.25,1.0],[15.85,1.0],[16.9,-.3]]);pitch=-.16*jerk-.06*ss(t,14.2,14.6);face={eye:blink(t,[14.18])?'shut':'wide',brow:-.09,by:.43,mouth:'open',mo:t<14.2?1:.55,lx:.1*ss(t,14.3,14.5)}}
 const g=put(XM({hip,neck,footL:foot('L'),footR:foot('R'),tiltL:w.tl.L,tiltR:w.tl.R,handL:hL,handR:hR,poleR:run>.5||t>13.4?[-.7,-.7,-.3]:undefined,poleL:t>13.4?[.3,-.9,.1]:undefined,yaw,pitch,face,belly:[0,0,.012+.02*run],bareR:1}),p,XY,XS);
 // 钥匙
 if(t<12.4){KEY.position.set(BT[0],.765,BT[2]);KEY.rotation.set(-Math.PI/2+.02,0,.6)}else{const q=wor(hR,p,XY,XS);KEY.position.set(q[0]-.05,q[1]-.06,q[2]);KEY.rotation.set(0,Math.PI/2,Math.sin(t*17)*.35*(run+Math.min(1,Math.abs(jerk)*2)))}
 return g}
// 拽住的地方，两个人的手都朝它去
function grip(t){return key(t,[[13.5,[1.78,1.02,.02]],[13.72,[1.72,1.05,.03]],[14.0,[1.93,1.07,.05]],[16,[1.95,1.06,.05]]])}
function luo(t){const w=walk(t,{L:[2.4,LZ+.17],R:[2.34,LZ-.17]},LST,.13);const p=[(w.f.L[0]+w.f.R[0])/2,0,LZ],l=q=>loc(q,p,XY,LS),br=Math.sin(t*2.3+1)*.006,gr=ss(t,13.25,13.52),bk=sp(t,13.66,.5,6,4.5)*(t>13.66);
 const foot=s=>{const q=l([w.f[s][0],0,w.f[s][1]]);return [q[0],.07+w.y[s],q[2]]};
 const neck=[-.03*gr,1.3+br-.02*gr-w.sink,.03+.1*gr*(1-bk)-.09*bk],hip=[0,.8-.035*bk-w.sink,-.02-.03*bk];let hR=[-.25,.7+br,.1],hL=[.25,.7+br,.1];hR=mx(hR,l(grip(t)),ss(t,13.2,13.5));hL=mx(hL,[.3,.98,.22],bk);
 let yaw,pitch=0,f;if(t<11.85){yaw=key(t,[[9.8,.38],[11.1,.38],[11.4,.3],[11.85,.3]]);f={brow:.055,by:.27,squint:t>10.4,eye:blink(t,[10.15])?'shut':undefined}}
 else if(t<15.85){yaw=key(t,[[11.85,.3],[12.7,.25],[13.0,-.35],[13.6,-.2],[14.7,-.2],[15.15,-.62]]);f={brow:.06,by:.26,squint:t<13.1||t>13.9,eye:blink(t,[14.75])?'shut':undefined,mouth:t>13.55&&t<13.95?'open':undefined,mo:.4}}
 else{yaw=key(t,[[15.85,-.28],[16.2,-.42],[18.6,.3]]);f={brow:.07,by:.25,squint:1,eye:blink(t,[16.05])?'shut':undefined}}
 return put(LUO({hip,neck,footL:foot('L'),footR:foot('R'),tiltL:w.tl.L,tiltR:w.tl.R,handL:hL,handR:hR,yaw,pitch,face:{sad:.05,...f}}),p,XY,LS)}
const GP=[-.45,0,-1.0];
function e(t){ // 鹅：缩着睡，忽然站起来，脖子一节一节伸直，之后一动不动
 const st=sp(t,1.55,.42,7,4.6)*(t>1.55),ne=sp(t,1.8,.75,5.2,4.2)*(t>1.8),br=(1-st)*Math.sin(t*2)*.008,ear=ss(t,1.15,1.35);
 const a=[[0,.42,.16],[.05,.55+br,.25],[.12,.6+br,.1],[.13,.53+br+ear*.05,-.05]],b=[[0,.42,.16],[0,.64,.2],[0,.92,.22],[0,1.14,.34]],ov=ne;const n=a.map((q,i)=>mx(q,b[i],i==0?0:ov));const turn=key(t,[[3.6,0],[3.95,.32],[4.6,.32],[4.9,0],[17.2,0],[17.6,.0]]);
 const lk=mx([.55,-.25,-.6],[turn,.0-.04*Math.sin(t*1.1),1],cl(ne*1.05));const tb=t>5.4?.0:0;
 return put(goose({neck:n,look:lk,shut:t<1.2||blink(t,[1.5,3.2,17.9]),wing:.5*Math.exp(-Math.pow((t-1.8)/.17,2))}),[GP[0],-.205*(1-st),GP[2]],.12,1.2)}
// ---- 每一帧 ----
export function frame(t){kill();const i=Math.max(0,shots.findIndex(([a,b])=>t>=a&&t<b)),S=shots[i],u=(t-S[0])/(S[1]-S[0]);let c;
 // 门：拍一下震一下
 let kn=0;PAI.forEach(a=>{const x=t-a;if(x>0)kn+=Math.exp(-x*15)*Math.sin(x*62)});G.rotation.x=-.022*kn;G.position.z=1.6-.018*Math.abs(kn);const ch=G.userData.chain;ch.position.set(.006*kn,-.012*Math.abs(kn),-.014*kn);ch.rotation.z=.0;
 // 灯火
 let fl=1+.05*Math.sin(t*9.1)+.035*Math.sin(t*23.7+1)+.03*Math.sin(t*5.3+2);PAI.forEach(a=>{const x=t-a;if(x>0)fl-=.22*Math.exp(-x*7)});PL.intensity=17*fl;const sw=.03*Math.sin(t*1.7)+.05*kn;lan.rotation.z=sw;PL.position.x=-.72+sw*.3;FL.intensity=0;
 if(i!=5&&i!=6)e(t);if(i>=3){xm(t);luo(t)}else KEY.position.set(BT[0],.765,BT[2]);
 if(i==0)c=cam(mx([-2.35,.62,-2.35],[-2.05,.66,-2.05],ss(u,0,1)),mx([-.12,.52,-.35],[-.02,.92,-.2],ss(t,1.5,2.7)),38);
 else if(i==1)c=cam(mx([1.35,1.18,-1.5],[1.2,1.15,-1.15],u),[.62,.98,1.5],36);
 else if(i==2)c=cam(mx([.28,1.62,-.35],[.33,1.8,.95],ss(u,-.1,1.05)),mx([.35,1.28,4.5],[.35,1.02,5.4],u),50);
 else if(i==3){FL.intensity=3.4;FL.position.set(1.0,1.9,.6);c=cam(mx([-.35,1.4,-.32],[-.12,1.4,-.3],u),[3.2,1.24,.04],27)}
 else if(i==4){FL.intensity=2.6;FL.position.set(1.4,2.1,-2.6);const x=key(t,[[11.85,3.7],[12.5,3.5],[13.5,2.05],[13.7,1.95]]);c=cam([x+.12,1.2,-3.95],[x-.12,.8,.2],38)}
 else if(i==5){FL.intensity=3.6;FL.position.set(.3,1.9,-.9);const j=t<14.3?Math.exp(-(t-13.68)*9)*Math.sin((t-13.68)*40)*.02:0;c=cam(mx([-.75,1.34+j,-.3],[-.4,1.4,-.28],ss(u,0,1)),[2.2,1.13+j,-.0],36)}
 else if(i==6){FL.intensity=4;FL.position.set(.7,1.7,-.2);c=cam(mx([.92,1.55,1.28],[1.06,1.56,1.18],u),[2.5,1.56,.36],30)}
 else if(i==7){FL.intensity=2.4;FL.position.set(.7,1.6,.6);c=cam(mx([1.0,1.5,.75],[.82,1.52,.5],u),[-.40,1.3,-.8],25)}
 else{FL.intensity=3;FL.position.set(.6,2.4,-3.2);c=cam(mx([.75,1.5,-6.1],[.75,1.42,-5.3],ss(u,-.2,1.2)),[.75,.98,1],36)}
 const out=i==2;
 render(sc,c,{ex:1.13,ao:.42,vig:.78,sat:1.08,fog:{level:3.6,amp:1.25,sc:.62,den:1.0,wall:[0,1,7.0,1.3],wind:[t*.22,t*.03,-t*.16],haze:0,far:46,lit:0x5a78b0,shade:0x1a2948,hz:0x16233f,top:0x060b1c,bot:0x131f3a,sun:[.4,.8,-.3],lp:[PL.position.x,1.78,1.42],lc:0xffa24a,lr:.9*fl}});return i}

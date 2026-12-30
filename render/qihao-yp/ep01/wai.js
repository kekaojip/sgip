// 外景：整座七号站，位置固定。院门在 (.35, 1.6)，门外是平地，台阶从 z=7.5 往下；小屋在东边，铁塔在西北角，后墙外是北坡
import {T,sc,cam,hemi,m,stone,wood,steel,goose,tower,hut,fence,lantern,wave,pines,grass,render,sun,lamp,add,box,rbox,vtube,terrain,tex,flatT,std,label,beam,fbm,R,seed} from './ku.js';
import {ss,sunAt} from './dh.js';
seed(41);
export const GX=.35,GZ=1.6,ST0=7.5,BACK=-8.6,TWP=[-3.4,0,-5.7],TH=9,SL=.531;
const cor=(x,z)=>-(z-ST0)*SL;
// 大山
export const far=(x,z)=>{const dx=Math.max(0,Math.abs(x-2)-9.5),dz=z>-3.5?Math.max(0,z-8):Math.max(0,-9.2-z),r=Math.hypot(dx*1.05,dz);let y=-Math.pow(r,.93)*1.04-.5;y+=(fbm(x*.055+4,z*.055,5)-.48)*Math.min(20,r*.5);
 if(z>ST0){const w=Math.abs(x-GX),c=cor(x,z)-.7-Math.max(0,w-3)*.62+(fbm(x*.12,z*.12,4)-.48)*Math.min(5,w*.5);y=Math.max(y,c)}
 [[-120,-150,46,38],[70,-210,60,52],[-230,-190,70,60],[190,-150,38,40],[-20,-330,80,85],[-330,-330,90,120],[170,-380,75,110]].forEach(([a,b,h,q0])=>{const q=Math.hypot(x-a,z-b)/q0;y=Math.max(y,-82+h*1.35*Math.exp(-q*q*.8)+(fbm(x*.05,z*.05,5)-.4)*24)});return Math.max(-95,y)};
// 门外近处的地
export const near=(x,z)=>{const w=Math.abs(x-GX),n=(fbm(x*.7,z*.7,4)-.45);if(z<1.72)return -.35;const flat=-.06+n*.16*(w>1?1:.2);if(z<ST0)return flat;const s=cor(x,z);return s+(w<1.25?-.32:.02+n*.7+Math.min(1.2,(w-1.25)*.12)-Math.max(0,w-7)*.35)};
export const stepY=z=>z<ST0?0:-(Math.floor((z-ST0)/.32)+1)*.17;
{const mt=tex(1024,1024,(c,w,h)=>{const d=c.createImageData(w,h);for(let y=0;y<h;y++)for(let x=0;x<w;x++){const n=fbm(x*.03,y*.03,5),k=fbm(x*.11+5,y*.11,3),i=(y*w+x)*4,s=T.MathUtils.smoothstep(n,.42,.56);d.data.set([64+s*58+k*34,72+s*42+k*30,46+s*46+k*26,255],i)}c.putImageData(d,0,0)},14,14);
terrain(sc,900,900,440,far,std({map:mt,bumpMap:mt,bumpScale:3,roughness:1}));
const nt=terrain(sc,24,40,230,(x,z)=>near(x+GX,z+20.5),std({map:flatT('#5d5a3c',70,6,10),roughness:1}));nt.position.set(GX,0,20.5);
const P=[];for(let i=0;i<5600;i++){const a=R(6.283),r=11+Math.pow(R(),.75)*330,x=2+Math.cos(a)*r,z=Math.sin(a)*r-(r>70?100:0),y=far(x,z);if(y<-60||Math.abs(x-GX)<4.4&&z>0&&z<120)continue;if(fbm(x*.04,z*.04,3)<.36)continue;P.push([x,y-.2,z,R(.6,1.25)*(r>90?1.7:.85)])}pines(P);
const Q=[];for(let i=0;i<46;i++){const z=R(12,40),s=R()<.5?-1:1,x=GX+s*R(4.2,11);Q.push([x,near(x,z)-.3,z,R(.8,1.4)])}pines(Q);
const L=[];for(let i=0;i<5200;i++){const z=1.75+Math.pow(R(),1.1)*16,s=R()<.5?-1:1,x=GX+s*((z<ST0?1.1:1.3)+Math.pow(R(),1.3)*8);L.push([x,near(x,z)-.01,z,R(.16,.48)])}grass(L)}
// 台阶，每十级一个白漆数
{const g=[std({map:flatT('#948e80',60,3,.5),bumpMap:flatT('#888',60),bumpScale:1.4}),std({map:flatT('#827d70',60,3,.5)})];for(let i=0;i<72;i++)box(sc,2.1+R(-.06,.06),.2,.38,g[i%2],{p:[GX+R(-.03,.03),-.1-(i+1)*.17,ST0+i*.32+.16],r:[R(-.012,.012),R(-.012,.012),R(-.012,.012)]});
for(let k=0;k<6;k++){const i=9+k*10,y=-(i+1)*.17;const e=add(sc,new T.PlaneGeometry(.9,.3),std({map:label(1260-(k+1)*10+10,.9,.3,{c:'#f4f1e6',fs:150,worn:1}),transparent:true}),{p:[GX,y+.004,ST0+i*.32+.16],r:[-Math.PI/2,0,Math.PI],cast:false})}
const sm=std({color:0xb9b2a0});for(let i=0;i<260;i++){const z=30.5+i*.62;box(sc,2.1,.4,.64,sm,{p:[GX,cor(0,z)-.12,z]})}}
// 门前石板
for(let i=0;i<10;i++)box(sc,1.9+R(-.1,.1),.09,.56,m('sl'+i%2,()=>std({map:flatT(i%2?'#8a8475':'#7d786a',60,2,.6)})),{p:[GX+R(-.05,.05),-.02,2.1+i*.57],r:[0,R(-.03,.03),0]});
// 院子
add(sc,new T.BoxGeometry(19,3,10.6),stone('#7f7a6c',9,1.6),{p:[2,-1.62,-3.5]});box(sc,18.6,.12,10.4,stone('#6f6b60',5,2.9),{p:[2,-.06,-3.5]});
export const G=fence(GZ,-6.2,7.0,GX,{chain:1});G.scale.y=.80;const wl=()=>m('wl',()=>stone('#7d7768',.9,.8));
for(let i=0;i<8;i++)box(sc,.4,1.5,1.32,wl(),{p:[-6.5,.7,-7.9+i*1.3]});for(let i=0;i<9;i++)box(sc,.4,1.5,1.32,wl(),{p:[11.0,.7,-8.1+i*1.3]});for(let i=0;i<13;i++)box(sc,1.36,1.5,.42,wl(),{p:[-5.9+i*1.36,.7,BACK]});for(let i=0;i<3;i++)box(sc,1.34,1.5,.4,wl(),{p:[7.9+i*1.3,.7,GZ]});
for(let i=0;i<40;i++)add(sc,new T.DodecahedronGeometry(R(.12,.22),1),m('rk',()=>std({map:flatT('#8b8576',50)})),{p:[-6.2+i*.44,1.48+R(.05),BACK+R(-.08,.08)],r:[R(3),R(3),R(3)]});
export const HT=hut([8.7,0,-2.4],-Math.PI/2),TW=tower(TWP,TH);
export const LX=TWP[0],LZ=TWP[2]+1.62;[-.24,.24].forEach(x=>beam(sc,[LX+x,0,LZ],[LX+x,TH+1.1,LZ],.05,steel()));for(let y=.3;y<TH+1;y+=.3)beam(sc,[LX-.24,y,LZ],[LX+.24,y,LZ],.032,steel());
// 石头堆、柴堆、木桶、水窖
for(let i=0;i<5;i++)box(sc,.5,.36,.32,m('sw',()=>stone('#7b7668',.5,.4)),{p:[-4.4+(i%3)*.52,.18+Math.floor(i/3)*.36,.9],r:[0,R(-.1,.1),0]});for(let i=0;i<26;i++)add(sc,new T.CylinderGeometry(.09,.09,.9,12),m('lg',()=>wood('#6a4f37',1,1,2)),{p:[-4.4+(i%7)*.19+Math.floor(i/7)*.09,.09+Math.floor(i/7)*.165,-.2],r:[Math.PI/2,0,0]});
export const BT=[4.35,0,-1.02];add(sc,new T.CylinderGeometry(.27,.24,.72,24),wood('#6d4c30',3,1,4),{p:[BT[0],.36,BT[2]],ol:2.4});[.14,.56].forEach(y=>add(sc,new T.CylinderGeometry(.272,.262,.05,24),steel(),{p:[BT[0],y,BT[2]]}));
export const WELL=[4.6,0,-6.3];{const g=new T.Group();for(let i=0;i<12;i++){const a=i/12*6.283;box(g,.42,.62,.24,wl(),{p:[Math.cos(a)*.7,.3,Math.sin(a)*.7],r:[0,-a+Math.PI/2,0]})}add(g,new T.CircleGeometry(.62,32),new T.MeshBasicMaterial({color:0x07090c}),{p:[0,.3,0],r:[-Math.PI/2,0,0]});g.position.set(...WELL);sc.add(g)}
{const sg=new T.Group();[.42,-.42].forEach(x=>box(sg,.09,1.5,.09,wood('#5b4836',1,1,1),{p:[x,.7,0]}));box(sg,1.15,.42,.05,std({map:label('七号瞭望站',1.15,.42,{bg:'#d9cfb2',c:'#a32a1d',fs:88})}),{p:[0,1.3,.05]});sg.position.set(2.2,-.02,6.9);sg.rotation.y=.2;sc.add(sg)}
// 水塔
{const wt=new T.Group(),c=std({map:flatT('#c9c2b0',40)});add(wt,new T.CylinderGeometry(2.6,3.4,30,20),c,{p:[0,15,0]});add(wt,new T.CylinderGeometry(7,3.2,5,28),c,{p:[0,32,0]});add(wt,new T.CylinderGeometry(7,7,5,28),c,{p:[0,37,0]});add(wt,new T.ConeGeometry(7.6,3,28),std({color:0x9c4a36}),{p:[0,41,0]});add(wt,new T.CylinderGeometry(7.05,7.05,.9,28),std({color:0xb23a28}),{p:[0,37,0]});wt.position.set(-125,-84,95);wt.scale.setScalar(1.42);sc.add(wt)}
export const LTP=[-.72,1.62,1.42],LAN=lantern(LTP);export const LAMP=lamp(sc,[-.72,1.78,1.22],0xffa24a,0);
const SU=sun(sc,[1,1,1],0xffffff,1,60,[0,0,0]),HM=new T.HemisphereLight(0xffffff,0x555555,1);sc.add(HM);export const FI=lamp(sc,[0,2,0],0xffe6c8,0,0,false);
// 天光：清早、上午、傍晚、夜里、第二天早上
const Q={
 zao:{d:[-.75,.32,.45],c:0xffc890,i:4.0,h:[0x9db8dc,0x5a5a55,1.15],ex:.92,f:{level:-46,amp:5.5,sc:.032,den:.45,haze:.0021,far:760,lit:0xfff0dc,shade:0x7f93b4,hz:0xb4c0d2,top:0x4d78b4,bot:0xf0d2b0,sun:[-.75,.16,.55],sunc:0xffb070,sunp:1}},
 wu:{d:[.5,.8,.35],c:0xfff0d8,i:3.3,h:[0xb5c8e0,0x6b6450,1.3],ex:.93,f:{level:-42,amp:5.5,sc:.032,den:.45,haze:.0024,far:760,lit:0xf6f3ee,shade:0x8fa2be,hz:0xbccadb,top:0x5d8cc6,bot:0xd8e2ea,sun:[.5,.8,.35],sunc:0xffe8c8,sunp:.3}},
 wan:{d:[-.8,.24,.3],c:0xff9a58,i:3.6,h:[0xa8acd6,0x7a625c,1.75],ex:1.0,f:{level:-40,amp:5.5,sc:.032,den:.45,haze:.003,far:760,lit:0xffc9a0,shade:0x6f6f9c,hz:0xc79a94,top:0x4a5a94,bot:0xf2a878,sun:[-.8,.12,.4],sunc:0xff8a4a,sunp:1}},
 ye:{d:[.45,.8,-.75],c:0x8aa8e6,i:1.35,h:[0x415a94,0x181820,.8],ex:1.13,sat:1.08,vig:.78,f:{level:3.6,amp:1.25,sc:.62,den:1,wall:[0,1,7,1.3],haze:0,far:46,lit:0x5a78b0,shade:0x1a2948,hz:0x16233f,top:0x060b1c,bot:0x131f3a,sun:[.4,.8,-.3]}},
 er:{d:[.7,.42,-.3],c:0xd9e4ff,i:2.7,h:[0xaec3e4,0x54523f,1.25],ex:.94,f:{level:-38,amp:5.5,sc:.032,den:.45,haze:.004,far:760,lit:0xe6edf6,shade:0x8295b2,hz:0xaebccf,top:0x7f98bf,bot:0xd3dbe4,sun:[.7,.3,-.3],sunc:0xffe9d0,sunp:.3}}};
export function pai(c,q,o={}){const k=Q[q];SU.color.set(k.c);SU.intensity=k.i*(o.sun??1);sunAt(SU,k.d,o.ext||14,o.at||[1,0,-2]);HM.color.set(k.h[0]);HM.groundColor.set(k.h[1]);HM.intensity=k.h[2];render(sc,c,{ex:k.ex,ao:o.ao??.45,vig:o.vig??k.vig??.55,sat:k.sat??1.05,...(o.r||{}),fog:{...k.f,...(o.fog||{})}})}
export const flag=t=>wave(TW,t);TW.userData.flag.material.emissive=new T.Color(0x5a120a);

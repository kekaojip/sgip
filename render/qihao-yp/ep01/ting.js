// 山脚停车场：岗亭、道闸、送货车，雾墙可以往前推
import {T,sc,cam,pines,grass,render,sun,lamp,add,box,rbox,terrain,flatT,std,label,fbm,R,seed} from './ku.js';import {toon} from '../engine/lib.js';import {sunAt} from './dh.js';
seed(51);const gy=(x,z)=>(fbm(x*.6,z*.6,4)-.45)*.06+(Math.abs(x)>5.2?(Math.abs(x)-5.2)*.14:0);
terrain(sc,70,70,140,gy,std({map:flatT('#77756e',50,8,8),roughness:.95}));const L=[];for(let i=0;i<4200;i++){const s=R()<.5?-1:1,x=s*(5.4+Math.pow(R(),1.6)*9),z=R(-16,16);L.push([x,gy(x,z)-.01,z,R(.2,.5)])}grass(L,[.11,.18],[.14,.22]);
for(let i=0;i<6;i++)box(sc,.1,.008,3.4,std({color:0xd8d5c8}),{p:[-4.6+i*1.9,.035,5.2],cast:false});
// 岗亭
export const TG=[-2.9,0,-1.6];{const g=new T.Group(),W=std({map:flatT('#9fb1a5',24)});box(g,1.3,2.0,1.3,W,{p:[0,1.0,0],ol:2.4});box(g,1.65,.13,1.65,std({color:0x7d3b2e}),{p:[0,2.06,0],ol:2.4});box(g,.8,.6,.03,std({color:0x26313a,roughness:.2}),{p:[0,1.35,.66]});box(g,.03,1.6,.6,std({color:0x6f8276}),{p:[.66,.85,0]});box(g,1.15,.27,.03,std({map:label('停车场',1.15,.27,{bg:'#2f5f93',c:'#fff',fs:100})}),{p:[0,1.83,.67]});g.position.set(...TG);sc.add(g)}
export const GAN=new T.Group();box(sc,.32,1.05,.32,std({color:0xd9b23a}),{p:[-1.7,.52,-1.0],ol:2.4});for(let i=0;i<9;i++)box(GAN,.5,.1,.05,std({color:i%2?0xe8e4da:0xc23a2a,roughness:.5}),{p:[.25+i*.5,0,0]});GAN.position.set(-1.7,.95,-1.0);sc.add(GAN);
export const CHE=new T.Group();{const t=CHE,bl=std({color:0x2f6f8f,roughness:.5}),wh=std({map:flatT('#dfe2dc',20)}),k=std({color:0x1d1f20});add(t,rbox(1.7,1.75,2.7,.08),wh,{p:[0,1.55,.6],ol:2.4});add(t,rbox(1.6,1.45,1.2,.16),bl,{p:[0,1.2,-1.35],ol:2.4});box(t,1.36,.55,.03,std({color:0x1c2a33,roughness:.2}),{p:[0,1.5,-1.965]});[.55,-.55].forEach(x=>add(t,new T.SphereGeometry(.11,16,12),new T.MeshBasicMaterial({color:new T.Color(2.2,1.9,1.3)}),{p:[x,.78,-1.94],s:[1,1,.4]}));[[.75,-1.2],[-.75,-1.2],[.75,1.2],[-.75,1.2]].forEach(([x,z])=>add(t,new T.CylinderGeometry(.34,.34,.24,24),k,{p:[x,.34,z],r:[0,0,Math.PI/2]}));box(t,1.0,.3,.03,std({map:label('山货快送',1,.3,{bg:'#dfe2dc',c:'#c8471f',fs:112})}),{p:[0,2.14,-.77]});box(t,.02,.55,1.7,std({map:label('山货快送',1.7,.55,{bg:'#dfe2dc',c:'#c8471f',fs:112})}),{p:[.862,1.75,.6]});t.position.set(3.3,0,4.6);t.rotation.y=.35;sc.add(t)}
const P=[];for(let i=0;i<60;i++){const s=R()<.5?-1:1;P.push([s*R(8,24),R(.3,1.4),R(-6,26),R(1,1.9)])}for(let i=0;i<30;i++)P.push([R(-18,18),R(.2,1.5),R(14,26),R(1,1.9)]);pines(P);
// 台阶口，往山上去
for(let i=0;i<26;i++)box(sc,2.3,.2,.4,std({map:flatT('#948e80',50,3,.5)}),{p:[-1.2,.1+i*.17,10+i*.32]});
const SU=sun(sc,[-.5,.75,.6],0xffead0,2.6,12,[0,0,-1]),HM=new T.HemisphereLight(0xb7c6da,0x6b675c,1.3);sc.add(HM);
// wu: 雾墙位置 z，雾在 z 更小的一边
export function pai(c,o={}){sunAt(SU,[-.5,.75,.6],o.ext||9,o.at||[0,0,0]);render(sc,c,{ex:.95,ao:.45,sat:1,fog:{level:o.lv??4.2,amp:1.3,sc:.7,den:o.den||.7,wall:[0,-1,-(o.wu??-3),.8],wind:o.wind||[0,0,0],haze:.012,far:70,lit:0xf4f2ee,shade:0x93a1b7,hz:0xc9d2dc,top:0xa5b9d2,bot:0xdfe3e6,sun:[-.5,.75,.6]}})}

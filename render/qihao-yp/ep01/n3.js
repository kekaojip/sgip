// 「你」版第三场：老罗讲山下的事 55.2–73.64 秒
import {T,sc,cam} from './ku.js';import {cl,ss,mix,mx,sp,key,kill,wor,cut} from './dh.js';import * as W from './ting.js';import {yan,shi} from './yan.js';import * as D from './dao.js';
const Z=await (await fetch('/ep01/ni.json')).json();export const T0=55.2,LEN=18.44,FPS=25;const a=i=>Z[i][0]-T0,b=i=>Z[i][1]-T0;
const MZ=D.maozi();sc.add(MZ);MZ.scale.setScalar(1.42);
const g0=a(17)+0;const fly=1.35,wk=a(18)+.1; // 帽子飞、走两步
const S=[[0,a(18)-.12],[a(18)-.12,a(19)-.15],[a(19)-.15,a(20)-.12],[a(20)-.12,a(21)-.15],[a(21)-.15,a(22)-.2],[a(22)-.2,LEN]];
const ZW=[[0,-.35,.0],[fly+.55,-.35,.0],[fly+2.0,-.28,-1.35],[wk,-.28,-1.35],[wk+1.55,-.2,-3.0],[99,-.2,-3.001]];const zo={way:ZW,st:.52};
const LW=[[0,1.25,1.35],[fly+.9,1.25,1.35],[fly+1.6,1.05,.75],[99,1.05,.749]],lo={way:LW};
export function frame(t){kill();const [i,u]=cut(S,t);let c,o={};W.GAN.visible=true;W.GAN.rotation.z=1.2;MZ.visible=false;const w=[t*.10,0,0];
 const luo=x=>{Object.assign(lo,x);return yan('man',t,lo)};
 if(i<=1){const k=cl((t-fly)/1.5);const reach=ss(t,fly+.05,fly+.35)*(1-ss(t,fly+1.0,fly+1.5));zo.dry=t<fly?0:0;zo.ry=t<fly+.4?mix(.35,Math.PI-.05,ss(t,fly+.05,fly+.45)):Math.PI-.05;zo.handR=mx([-.25,.68,.08],[-.2,1.72,.30],reach);zo.poleR=reach>.05?[-.9,.1,-.2]:undefined;zo.lean=.05*reach;zo.face={brow:reach>.2?-.06:0,by:.33,eye:reach>.3?'wide':undefined};zo.bl=[.6];
  const h=yan('zhang',t,zo);if(k<=0){const q=shi(h,[0,1.62,.03]);MZ.visible=true;MZ.position.set(...q);MZ.rotation.set(-.08,h.userData.ry,0)}else if(k<1){const p0=[-.35,1.78,.0],p1=[-.05,.13,-4.6];MZ.visible=true;const y=mix(p0[1],p1[1],k)+.75*Math.sin(Math.PI*Math.min(1,k*1.15));MZ.position.set(mix(p0[0],p1[0],k)+.15*Math.sin(k*7),Math.max(.13,y),mix(p0[2],p1[2],k));MZ.rotation.set(k*7,k*5,k*3)}else{MZ.visible=true;MZ.position.set(-.05,.1,-4.6);MZ.rotation.set(.1,-2.4,.1)}
  luo({yaw:key(t,[[fly+.2,-.5],[fly+.6,-.9]]),ry:i==0?-2.2:Math.PI+.55,handR:undefined,face:{brow:0},bl:[.9]});
  if(i==0){c=cam(mx([.95,1.42,4.4],[.7,1.4,3.9],u),mx([-.1,1.05,-.6],[-.15,1.05,-1.4],ss(t,fly,fly+1.6)),40);o={wu:-2.6,ext:7}}else{c=cam(mx([.35,1.35,1.55],[.25,1.3,1.1],u),[-.15,1.0,-2.6],40);o={wu:mix(-2.3,-1.75,u),den:1.5,ext:7}}}
 else if(i==2){luo({yaw:0,ry:Math.PI+.62,face:{brow:0}});c=cam(mx([-.5,1.6,4.9],[-.35,1.5,4.2],u),[.15,1.05,-2.2],38);o={wu:-1.8,den:1.5}}
 else if(i==3){const cp=ss(t,S[3][0]+.05,S[3][0]+.45);luo({ry:Math.PI+.35,yaw:0,lean:.05,handL:mx([.25,.7,.1],[.21,1.26,.34],cp),handR:mx([-.25,.7,.1],[-.21,1.26,.34],cp),poleL:[.9,-.4,0],poleR:[-.9,-.4,0],talk:undefined,face:{brow:-.05,by:.33,eye:t<a(20)+1.2?undefined:'wide',mouth:t>a(20)+1.55&&t<b(20)?'open':undefined,mo:.95}});c=cam(mx([-.35,1.42,-1.35],[-.2,1.42,-1.1],u),[.95,1.38,.75],36);o={wu:-2.3,at:[1,0,.5],ext:5}}
 else if(i==4){luo({ry:Math.PI+.35,yaw:.1,handL:undefined,handR:undefined,poleL:undefined,poleR:undefined,lean:0,face:{brow:0}});c=cam(mx([.25,1.7,2.75],[.3,1.68,2.35],u),[-.05,1.32,-2.4],36);o={wu:mix(-1.6,-1.2,u),den:1.4}}
 else{const st=ss(t,a(22)+.55,a(22)+.8);luo({ry:Math.PI+.35,yaw:-.02,pitch:-.03,lean:-.05*st,handL:[.24,.72,.1],handR:[-.24,.72,.1],bl:[a(22)+.15],face:{brow:-.07*st,by:.31+.05*st,eye:st>.2?'wide':undefined,sweat:st>.5?1:0}});c=cam(mx([.25,1.55,-1.5],[.55,1.56,-.75],ss(u,0,1)),[.99,1.52,.7],31);o={wu:mix(-1.1,-.75,u),at:[1,0,.5],ext:5}}
 W.pai(c,{...o,wind:w})}

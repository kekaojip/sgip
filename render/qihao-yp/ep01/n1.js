// 「你」版第一场：对讲机点名 0–20.6 秒
import {T,sc,cam,ledOn,fbm} from './ku.js';import {cl,ss,mix,mx,sp,key,kill,wor,cut} from './dh.js';import * as N from './nei.js';import {zuo,shi} from './yan.js';
const Z=await (await fetch('/ep01/ni.json')).json(),a=i=>Z[i][0],b=i=>Z[i][1];
export const T0=0,LEN=20.6,FPS=25;const DX=N.DX,S=[[0,2.85],[2.85,6.68],[6.68,15.6],[15.6,LEN]];N.zhuo2(0);
const off=(t,q)=>t<q?1:t<q+.5&&Math.sin(t*50)>0?.7:0;
export function frame(t){kill();const [i,u]=cut(S,t);let c,o={at:[DX,.8,0],t};N.QI.userData.qi(t,.5);N.raHome();
 const bz=(t>.5&&t<.9)||(t>1.2&&t<1.6)?1:0;let lit=1;
 if(i<3){N.RA.position.x+=.0024*bz*Math.sin(t*190);N.RA.position.y+=.0018*bz*Math.abs(Math.sin(t*150));N.RA.rotation.y+=.012*bz*Math.sin(t*170);lit=t<.45?0:bz?1:.35+.35*Math.sin(t*11)}
 ledOn(N.RA,lit);
 const m5=a(5);N.deng([off(t,b(2)-.45),off(t,b(3)-.45),t<b(4)?1:t<m5+1.5?(fbm(t*9,1,2)>.44?1:.12):0,1,1,1,t>14.6?1+1.6*Math.abs(Math.sin(t*5)):1]);
 const P=[DX-.12,0,-.62];
 if(i==1){const w=sp(t,3.0,.5);zuo('boy',t,{p:P,lean:.28,yaw:key(t,[[2.85,-.5],[4.9,-.5],[5.3,.3],[6.7,.34]]),pitch:key(t,[[2.85,.14],[4.9,.14],[5.3,.27]]),handL:[.24,.80,.44],handR:mx([-.2,.78,.34],[-.20,.82,.50],w),bl:[3.4,5.1],face:{brow:.02,by:.32}})}
 if(i==3){const up=ss(t,15.65,16.05),pr=ss(t,17.0,17.2),tk=[[a(6)+2.05,b(6)-.12]];const hR=mx([-.18,.84,.42],[-.13,1.0,.36],up);const h=zuo('boy',t,{p:P,lean:.2,yaw:key(t,[[15.6,.15],[16.1,-.06],[20,-.06],[20.4,.25]]),pitch:key(t,[[15.6,.2],[16.1,.03],[19.9,.03],[20.4,.2]]),handL:[.24,.80,.44],handR:hR,poleR:[-.8,-.8,.1],talk:tk,bl:[16.2,19.95],face:{brow:.03,by:.32}});const q=shi(h,hR);N.RA.position.set(q[0]-.005,q[1]-.13-.004*pr,q[2]+.075);N.RA.rotation.set(-.12,2.95,.05);ledOn(N.RA,pr)}
 if(i==0)c=cam(mx([DX+.12,.93,.98],[DX+.02,.92,.80],ss(u,0,1)),[DX-.36,.93,.1],36);
 else if(i==1)c=cam(mx([DX+.44,1.3,2.0],[DX+.36,1.28,1.8],u),[DX-.03,1.02,-.5],33);
 else if(i==2){const z=key(t,[[6.68,[.44,.10,0]],[9.9,[.46,.13,.05]],[10.4,[.50,.13,.30]],[13.9,[.50,.13,.36]],[14.6,[.42,.08,0]],[15.6,[.42,.08,.02]]]);c=cam([DX+z[0]+.02,1.72-z[2]*1.15,z[1]+.36],[DX+z[0],.75,z[1]],38);o.key=.62;o.hemi=.8}
 else c=cam(mx([DX+.3,1.32,1.12],[DX+.22,1.3,.92],u),[DX-.12,1.16,-.5],35);
 N.pai(c,'chen',o)}

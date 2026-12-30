// 第一场 对讲机点名：旁白 1–9 句，整集 0–26.2 秒
import {T,sc,cam,hemi,m,stone,wood,steel,LUO,radio,ledOn,render,lamp,add,box,rbox,vtube,tex,flatT,std,label,fbm,R,seed} from './ku.js';
import {cl,ss,mix,mx,sp,key,blink,kill,put,wor,cut} from './dh.js';
export const T0=0,LEN=26.2,FPS=25;seed(21);
box(sc,9,.1,8,wood('#6d4e33',2.2,2.2,6),{p:[0,-.05,0]});const w=stone('#857b68',3,1.2);box(sc,9,3.2,.2,w,{p:[0,1.6,-2.3]});box(sc,.2,3.2,5,w,{p:[-3.0,1.6,-.2]});
box(sc,2.1,.07,1.0,wood('#7b5636',1.5,.8,5),{p:[0,.705,.1],ol:2.4});[[-.95,-.3],[.95,-.3],[-.95,.52],[.95,.52]].forEach(([x,z])=>box(sc,.08,.68,.08,wood('#5b3f28'),{p:[x,.34,z]}));
{const g=new T.Group();box(g,1.5,1.15,.04,new T.MeshBasicMaterial({color:new T.Color(.78,.92,1.12)}),{cast:false});const wf=wood('#4c3a29');[[0,.58,1.66,.1],[0,-.58,1.66,.1],[-.78,0,.1,1.25],[.78,0,.1,1.25],[0,0,.06,1.15],[0,0,1.5,.06]].forEach(([a,b,c,d])=>box(g,c,d,.1,wf,{p:[a,b,.05]}));g.position.set(1.25,1.55,-2.17);sc.add(g)}
{const sh=wood('#5a4029',1,1,2);[1.25,1.8].forEach(y=>box(sc,1.5,.05,.3,sh,{p:[-1.75,y,-2.05]}));for(let i=0;i<6;i++)add(sc,new T.CylinderGeometry(.07,.08,.18+R(.1),16),std({color:[0x5c6f73,0x7c4a34,0xb59a62,0x445b46][i%4],roughness:.5}),{p:[-2.3+i*.22,1.39,-2.05]});for(let i=0;i<8;i++)box(sc,.05+R(.03),.26+R(.07),.2,std({color:[0x7b2f28,0x2e4a5f,0x8b7a4a,0x3c5a42][i%4]}),{p:[-2.35+i*.085,1.98,-2.05]})}
// 墙上十九道年头，一年一张奖状大的日历皮
for(let i=0;i<19;i++){const c=['#d8cdb0','#cfc3a4','#dcd3ba'][i%3];box(sc,.17,.22,.01,std({map:label(String(2008+i).slice(2),.17,.22,{bg:c,c:'#8d2b1e',fs:300})}),{p:[-.72+(i%7)*.2-.0,2.3-Math.floor(i/7)*.27,-2.19],r:[0,0,R(-.05,.05)]})}
// 地图，七个点是小红灯
const PT=[[.66,.80],[.80,.55],[.58,.52],[.30,.72],[.22,.42],[.46,.26],[.74,.22]];
const mp=tex(1400,900,(c,W,H)=>{const d=c.createImageData(W,H);for(let y=0;y<H;y++)for(let x=0;x<W;x++){const h=fbm(x*.0042+3,y*.0042+1,5)*13,k=Math.abs(h-Math.round(h)),e=k<.045?.72:1,n=fbm(x*.02,y*.02,3)*.1,i=(y*W+x)*4,g=(h/13-.3)*.5;d.data.set([(222-g*70)*e*(.95+n),(210-g*30)*e*(.95+n),(172-g*60)*e*(.95+n),255],i)}c.putImageData(d,0,0);c.strokeStyle='#8a5a33';c.lineWidth=5;c.setLineDash([16,10]);c.beginPath();PT.forEach(([x,y],i)=>c[i?'lineTo':'moveTo'](x*W,y*H));c.stroke();c.setLineDash([]);c.strokeStyle='#5d84a0';c.lineWidth=9;c.beginPath();c.moveTo(0,H*.62);c.bezierCurveTo(W*.2,H*.9,W*.4,H*.6,W*.5,H*.98);c.stroke();
 c.textAlign='center';PT.forEach(([x,y],i)=>{c.font='900 46px "Noto Sans CJK SC"';c.lineWidth=9;c.strokeStyle='#e0d3ab';const s='一二三四五六七'[i]+'号';c.strokeText(s,x*W,y*H+80);c.fillStyle='#3a2a1c';c.fillText(s,x*W,y*H+80)});c.strokeStyle='#4a3524';c.lineWidth=8;c.strokeRect(20,20,W-40,H-40)});
const MW=.98,MH=.63,MP=[.42,.742,.12];box(sc,MW,.006,MH,std({map:mp}),{p:MP});
const D=PT.map(([x,y],i)=>{const q=[MP[0]+(x-.5)*MW,MP[1]+.012,MP[2]+(y-.5)*MH];add(sc,new T.CylinderGeometry(.018,.021,.014,20),std({color:0x3a3a38,metalness:.4,roughness:.5}),{p:q,ol:1.6});const b=add(sc,new T.SphereGeometry(.0145,18,14),new T.MeshBasicMaterial({color:0xff2200}),{p:[q[0],q[1]+.009,q[2]],cast:false});return b});
const ra=radio();ra.scale.setScalar(.62);sc.add(ra);
{const lb=new T.Group();add(lb,rbox(.3,.03,.22,.008),std({color:0x39506b}),{p:[0,.015,0],ol:2.2});lb.position.set(-.72,.742,.22);lb.rotation.y=.25;sc.add(lb);add(sc,new T.CylinderGeometry(.007,.007,.18,8),std({color:0xb84a2c}),{p:[-.66,.782,.2],r:[Math.PI/2,0,.9]});add(sc,new T.CylinderGeometry(.052,.046,.11,28),std({color:0xe9e5da,roughness:.35}),{p:[-.55,.797,-.18],ol:2.2})}
const KL=new T.SpotLight(0xcfe0ff,44,0,.8,.7,2);KL.position.set(2.6,3.0,2.4);KL.target.position.set(0,.8,-.4);KL.castShadow=true;KL.shadow.mapSize.set(2048,2048);KL.shadow.bias=-.0006;KL.shadow.normalBias=.012;KL.shadow.radius=5;sc.add(KL,KL.target);
const RL=lamp(sc,[0,1,.4],0xff3a1c,.0,0,false);const ST=lamp(sc,[-2.4,1.2,.4],0xff9a55,2.2,0,false);hemi(0x8ea6cf,0x4b3826,.8);
const S=[[0,2.86],[2.86,6.72],[6.72,17.95],[17.95,20.75],[20.75,LEN]];
const beat=(t,a,b,h=6)=>t>a&&t<b?.55+.45*Math.sin(t*h*6.28):0;
function luo(t,i){const P=[-.12,0,-.62],s=1.05,br=Math.sin(t*2.2)*.006;const talk=i==3&&t>18.3&&t<20.6;
 const lift=i>=3?1:0,hold=[-.13,.985+br,.40];let hR=mx([-.24,.80,.44],hold,lift),hL=[.26,.80,.46];
 let yaw,pitch,f;
 if(i==1){yaw=key(t,[[2.86,-.05],[3.3,-.42],[5.2,-.42],[5.6,.35],[6.7,.4]]);pitch=key(t,[[2.86,.2],[3.3,.16],[5.2,.16],[5.6,.3]]);f={brow:.04,by:.28,eye:blink(t,[3.35,5.45])?'shut':undefined,squint:t>5.9}}
 else if(i==3){yaw=key(t,[[17.95,-.08],[18.4,-.12]]);pitch=.02+.03*Math.sin((t-18.3)*5)*(talk?1:0);f={brow:.05,by:.27,mouth:talk&&Math.sin(t*26)>-.35?'open':undefined,mo:.35+.3*Math.abs(Math.sin(t*13)),eye:blink(t,[18.9,20.55])?'shut':undefined}}
 else{yaw=key(t,[[20.75,-.1],[22.2,-.1],[23.0,.42],[26.2,.46]]);pitch=key(t,[[20.75,.02],[22.2,.02],[23.0,.27],[26.2,.29]]);f={brow:.055,by:.25,squint:1,eye:blink(t,[22.3,24.9])?'shut':undefined}}
 const p=wor([hR[0]+.0,hR[1],hR[2]],P,0,s);
 if(i>=3){ra.position.set(p[0]-.005,p[1]-.13,p[2]+.075);ra.rotation.set(-.12,2.95,0.05)}
 return put(LUO({hip:[0,.5,-.02],neck:[0,1.0+br,.05],fold:1,footL:[.17,.07,.32],footR:[-.17,.07,.3],kneeL:[.17,.52,.36],kneeR:[-.17,.52,.36],handL:hL,handR:hR,poleR:lift?[-.8,-.8,.1]:undefined,yaw,pitch,face:f}),P,0,s)}
export function frame(t){kill();const [i,u]=cut(S,t);let c;
 // 对讲机放桌上时，响一声抖一抖
 const buzz=(t>.55&&t<.95)||(t>1.25&&t<1.65)?1:0;if(i<3){ra.position.set(-.38+.0022*buzz*Math.sin(t*190),.742+.0016*buzz*Math.abs(Math.sin(t*150)),.12);ra.rotation.set(0,.28+.012*buzz*Math.sin(t*170),0)}
 const lit=i<3?(t<.5?0:buzz?1:.22+beat(t,3,6.5,1.6)*.5):1;ledOn(ra,lit);RL.intensity=(i<3?.10:.0)*lit;RL.position.set(-.36,1.03,.24);
 // 七个点
 const on=[t<7.35?1:t<7.9&&Math.sin(t*50)>0?.8:0,t<9.05?1:t<9.6&&Math.sin(t*47)>0?.8:0,t<12.7?1:t<14.35?(fbm(t*9,1,2)>.42?1:.1):0,1+2*ss(t,15.75,15.9)*(1-ss(t,16.0,16.3)),1+2*ss(t,16.25,16.4)*(1-ss(t,16.5,16.8)),1+2*ss(t,16.8,16.95)*(1-ss(t,17.1,17.5)),1];
 D.forEach((b,k)=>{const q=on[k];b.material.color.setRGB(.05+3.2*q,.02+.16*q,.02+.08*q)});
 if(i!=2&&i!=0)luo(t,i);
 if(i==0)c=cam(mx([.12,.93,.98],[.02,.92,.80],ss(u,0,1)),[-.36,.93,.1],36);
 else if(i==1)c=cam(mx([.42,1.32,2.05],[.36,1.3,1.88],u),[-.02,1.05,-.5],34);
 else if(i==2){const z=key(t,[[6.72,[.44,.10,.0]],[9.9,[.46,.13,.05]],[10.6,[.50,.13,.30]],[14.6,[.50,.13,.36]],[15.4,[.33,.09,.05]],[17.95,[.33,.09,.08]]]);c=cam([z[0]+.02,1.72-z[2]*1.15,z[1]+.36],[z[0],.75,z[1]],38)}
 else if(i==3)c=cam(mx([.30,1.36,1.02],[.27,1.36,.95],u),[-.1,1.24,-.5],34);
 else c=cam(mx([.95,1.55,2.75],[.55,1.48,1.95],ss(u,0,1)),mx([-.05,1.3,-.8],[-.08,1.2,-.6],u),35);
 KL.intensity=i==2?30:44;
 render(sc,c,{ex:1.0,ao:.25,vig:.75,fog:{level:-99,hz:0,top:0x0a0d14,bot:0x0a0d14}})}

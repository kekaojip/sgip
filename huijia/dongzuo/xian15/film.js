import * as THREE from 'three';
import {rng,lerp,clamp,ss} from '/engine/core.js';
import {simCrowd} from '/engine/crowd.js';
import {People,P,look,pose,phase,mix} from '/engine/people.js';
const S=Math.sin,C=Math.cos,PI=Math.PI,Y=-6.44;let people;
const F=(eye=1.2,brow=.5,mouth='o',by=.8)=>({eye,brow,by,mouth,mw:.9,look:[0,0]});
const HERO=look(900,{shirt:'#f2b705',pants:'#34507c',style:'hair',hair:'#17120f',skin:'#e6bb98',sleeve:true,item:null,size:1.03,wide:1.02,hs:1.18,shoe:'#efeee8',browh:.0095});
const SH=['#c9c6ba','#7d8fa6','#5b6b86','#a85a4a','#8fa08a','#dcd6c8','#4a4f5c','#b98f8f','#6f7f6a','#93a7b5','#8a5f52','#e4e0d6','#5f7486','#a69a86'],PT=['#2a2d35','#353a45','#4b4a45','#5a5f6a','#23262e','#6a6050'];
const CIV=[...Array(110)].map((_,i)=>{const r=rng(i*31+5),w=r(),kid=i%11===4;return look(i+40,{shirt:SH[i*5%14],pants:PT[i%6],style:w<.42?'hair':w<.62?'bun':w<.76?'perm':w<.88?'cap':'hair',hat:['#5a6a7a','#7a4a40','#d8d2c2'][i%3],hair:['#15110e','#211a15','#1b1918','#8a8680'][i%9===0?3:i%3],hem:i%3?1:0,skirt:w>.42&&w<.76&&i%4===1?['#5b6b86','#8a5f52','#4a4f5c'][i%3]:undefined,item:null,sleeve:i%3!==1,size:kid?.66:.94+r()*.12,wide:.94+r()*.14,hs:kid?1.3:1.14})});
const ZO=[...Array(60)].map((_,i)=>look(i+400,{shirt:['#4a4d4a','#34383a','#5a564e','#3f3b36'][i%4],pants:['#23262a','#2f2d2a'][i%2],style:i%4===1?'perm':i%4===2?'bun':'hair',hair:'#121110',hem:i%2,skirt:undefined,item:null,skin:['#a9b59e','#b3bba8','#9aa896'][i%3],sleeve:i%2===0,size:.95+(i%7)*.022,hs:1.14}));
const ZF={eye:1.1,brow:-1,by:-.2,mouth:'o',mw:1.3,look:[0,0],iris:'#c9cdb8',white:'#d8dac8'};

const BL=[[-6.9,-3.6,.8],[9.9,3.4,.8],[-10.2,4.7,.7],[13,5,.7],[5.6,-9.8,.6],[-4.9,-6.6,.9],[-3,-7.2,.9],[6.7,4.7,.3],[-3.2,-4.4,.6],[2.4,-7,.5],[3.3,-7.1,.5],[-8.6,-1.9,.6],[8.6,3.2,.6],[10.9,4.8,.8]].map(b=>({x:b[0],z:b[1],r:b[2]}));
const BX=[[-5.6,-4.3,-1.1,1.6],[-5.6,-4.3,2.1,4.5],[3.5,5.9,-5.9,-4.4],[7.6,9.8,-15.3,-10.7],[-4.4,2.1,-14,-8.3],[-20,-10,-15,4.9],[12.6,30,-15,3.2]].map(b=>({x0:b[0],x1:b[1],z0:b[2],z1:b[3]}));
const D=(a,b,c,d)=>Math.hypot(a-c,b-d);
const WC=[1.6,.6,.55],T0=4.05;               // 轮椅：位置朝向、几时站起来
// 三轮车路线
const TP=[[-1.6,-3.2],[-.6,-1.3],[.5,1.2],[1.9,3.6],[4.0,5.9],[7.0,7.5],[11,8.1],[18,8.2]],TL=[0];for(let i=1;i<TP.length;i++)TL.push(TL[i-1]+D(...TP[i],...TP[i-1]));
const cr=(a,b,c,d,k)=>.5*((2*b)+(c-a)*k+(2*a-5*b+4*c-d)*k*k+(3*b-a-3*c+d)*k*k*k);
const tpos=s=>{s=clamp(s,0,TL.at(-1)-.01);let i=0;while(TL[i+1]<s)i++;const k=(s-TL[i])/(TL[i+1]-TL[i]),q=j=>TP[clamp(j,0,TP.length-1)];return[0,1].map(e=>cr(q(i-1)[e],q(i)[e],q(i+1)[e],q(i+2)[e],k))};
const tdist=t=>{const u=Math.max(0,t-4.0),a=1.05,v=3.3,c=v/a;return u<c?a*u*u/2:a*c*c/2+v*(u-c)};
const trike=t=>{const s=tdist(t),a=tpos(s),b=tpos(s+.35),c=tpos(s+1.7);const yaw=Math.atan2(b[0]-a[0],b[1]-a[1]),y2=Math.atan2(c[0]-a[0],c[1]-a[1]);return{x:a[0],z:a[1],yaw,s,steer:clamp(Math.atan2(S(y2-yaw),C(y2-yaw))*1.6,-.6,.6)}};
const loc=(K,x,y,z)=>[K.x+C(K.yaw)*x+S(K.yaw)*z,Y+y,K.z-S(K.yaw)*x+C(K.yaw)*z];
// 站位
const bad=(x,z)=>BL.some(b=>D(x,z,b.x,b.z)<b.r+.45)||BX.some(b=>x>b.x0-.4&&x<b.x1+.4&&z>b.z0-.4&&z<b.z1+.4)||D(x,z,WC[0],WC[1])<1.1||D(x,z,-1.4,-2.6)<2.8;
const scat=(n,seed,gap,x0,x1,z0,z1)=>{const r=rng(seed),o=[];for(let i=0;i<9000&&o.length<n;i++){const x=x0+r()*(x1-x0),z=z0+r()*(z1-z0);if(bad(x,z)||o.some(q=>D(q[0],q[1],x,z)<gap))continue;o.push([x,z,r()])}return o};
const CP=scat(60,11,.95,-9,11.6,-7.4,9.6),NC=CP.length;
const ZP=[...scat(17,21,.8,3.4,11.5,-22,-12.2),...scat(17,27,.8,-24,-13.2,6.1,9.8)],NZ=ZP.length;
const EX=[[19,8.2],[19,7],[12.1,1.6],[12.1,-3.2],[-9.6,-4.4],[-9.6,2],[-2.4,-7.8],[0,-7.8]],TT=10.4;
let civ,zom;const CATCH=[],HC=[],HZ=[];const DOG=[];
const near=(x,z,t)=>{const a=[[8,-14+t*3.6],[-15+t*3.8,7.8]];return a.map(s=>[s[0],s[1],D(x,z,...s)]).sort((m,n)=>m[2]-n[2])[0]};
function sims(){
  const cs=CP.map(([x,z,q],i)=>({x,z,q,yaw:Math.atan2(6.7-x,4.7-z)+(q-.5)*.9,rt:.95+Math.min(...[[8,-9],[-11,7.8]].map(s=>D(x,z,...s)))*.055+rng(i+3)()*.35,v:(CIV[i].size<.8?3.7:4.0+rng(i+77)()*1.1)}));
  civ=simCrowd({agents:cs,T:TT,blocks:[...BL,...BX],movers:t=>{const K=trike(t);return[{x:K.x,z:K.z,r:1.15}]},brain:(p,t,i)=>{
    const a=cs[i];if(t<a.rt-.35)return{gx:p.x,gz:p.z,v:0,face:a.yaw};const s=near(p.x,p.z,t);
    if(t<a.rt)return{gx:p.x,gz:p.z,v:0,face:Math.atan2(s[0]-p.x,s[1]-p.z)};
    if(a.ex===undefined){let b=1e9;EX.forEach((e,j)=>{const d=D(p.x,p.z,...e),c=((e[0]-p.x)*(s[0]-p.x)+(e[1]-p.z)*(s[1]-p.z))/(d*s[2]+.01),q=d*.55+9*Math.max(0,c)+rng(i*9+j)()*5;if(q<b){b=q;a.ex=j}})}
    const e=EX[a.ex];let ex=e[0]-p.x,ez=e[1]+(a.ex<2?(a.q-.5)*2.4:0)-p.z;if(t>a.rt+.55&&p.v<1.4){const w=(Math.floor(t*1.3+i)%2?1:-1)*1.5,c=C(w),s=S(w),L=Math.hypot(ex,ez)/4;[ex,ez]=[(ex*c-ez*s)/L,(ex*s+ez*c)/L]}return{gx:p.x+ex,gz:p.z+ez,v:a.v*clamp((t-a.rt)/.35+.3,0,1)}}});
  const run=()=>simCrowd({agents:ZP.map(([x,z])=>({x,z,yaw:x>0?0:PI/2})),T:TT,gap:.7,blocks:[...BL,...BX],movers:t=>{const K=trike(t);return t<4?[{x:K.x,z:K.z,r:.75}]:[{...(b=>({x:b[0],z:b[2],r:1.35}))(loc(K,0,0,.5))}]},brain:(p,t,i)=>{
    const c=CATCH.find(c=>c.z===i);if(c&&t>c.t)return{fix:1};const v=3.5+rng(i+5)()*1.0;
    if(i%17<3&&t<T0+.5){const g=[[2.7,-.7],[1.5,-1.3],[.2,.9]][i%17],q=[[4.6,-9.5],[4.6,-9.5],[-8,6.2]][i%17],o=i<17?p.z<-7.6:p.x<-8.5;return o?{gx:i<17?6.9:q[0],gz:i<17?-7:q[1],v:4.9}:{gx:g[0],gz:g[1],v:4.7}};
    if((i%17>=3&&i%17<7)||(i%17<3)){const K=trike(t),b=loc(K,(i%5-2)*.75,0,-lerp(4.6,2.1,ss(5.6,9.2,t))-(i%3)*.6);return{gx:b[0],gz:b[2],v:t<5.6?v:3.3+.25*(i%4)}}
    let b=null,bd=1e9;for(let j=0;j<NC;j++){const w=CATCH.find(c=>c.c===j);if(w&&t>w.t)continue;const q=civ.at(j,t),e=EX[cs[j].ex??0];if(D(q.x,q.z,...e)<.9||q.x>14)continue;const d=D(p.x,p.z,q.x,q.z)+(j*7+i*3)%5*.5;if(d<bd){bd=d;b=q}}
    return b?{gx:b.x+S(b.yaw)*.3,gz:b.z+C(b.yaw)*.3,v}:{gx:17,gz:8,v:v*.8}}});
  for(let n=0;n<7;n++){zom=run();let f=null;for(let t=CATCH.length?CATCH.at(-1).t+.12:1;t<7.5&&!f;t+=1/24)for(let i=0;i<NZ&&!f;i++){if(i%17<7||CATCH.some(c=>c.z===i))continue;const p=zom.at(i,t);for(let j=0;j<NC;j++){if(CATCH.some(c=>c.c===j))continue;const q=civ.at(j,t);if(D(p.x,p.z,q.x,q.z)<.75&&D(q.x,q.z,...EX[cs[j].ex??0])>1.6&&q.x<11){f={t,z:i,c:j,x:q.x,z0:q.z,yaw:q.yaw,v:q.v,dist:q.dist};break}}}if(!f)break;CATCH.push(f)}
  zom=run();const mn=(o,i,a,b)=>{let m=9;for(let t=a;t<b;t+=1/12){const K=trike(t),q=o.at(i,t);for(const z of[0,1.3]){const c=loc(K,0,0,z);m=Math.min(m,D(q.x,q.z,c[0],c[2]))}}return m};CP.forEach((_,i)=>{HC[i]=mn(civ,i,0,5.7)<.62?0:mn(civ,i,5.71,9.3)<1.25?5.7:99});ZP.forEach((_,i)=>{HZ[i]=mn(zom,i,5.71,9.3)<.95?5.7:99});console.log('CATCH',HC.filter(x=>x<9).join(),HZ.filter(x=>x<9).join(),JSON.stringify(CATCH.map(c=>[+c.t.toFixed(2),+c.x.toFixed(1),+c.z0.toFixed(1)])));
}

const put=(l,p,x,z,yaw,y=Y,g=true,ik={})=>people.put(l,p,{x,y,z,yaw},ik,g);
const idle=(i,q)=>{const m=i%8;const p=m===0?pose({head:-.42,aR:[2.45,.25,.35],aL:[.1,.12,.2]}):m===3?pose({head:-.25,lean:-.04,turn:(q-.5)*1.4,aL:[.9,.1,1.7],aR:[.05,.12,.2]}):pose({head:-.38+q*.2,turn:(q-.5)*.7,lean:-.02,aL:[.04+q*.1,.12,.2],aR:[.06,.13,.22+q*.3],lL:[.08,.05,.05],lR:[-.06,.05,.05]});return p};
const OLD=look(77,{shirt:'#7f8a94',hem:1,pants:'#2a2d35',style:'hair',hair:'#c9c6c0',skin:'#d9a27c',sleeve:true,item:null,size:1,wide:1,hs:1.16,shoe:'#1c1a19',browc:'#b9b6b0'}),
 RID=look(78,{shirt:'#4f7a5a',pants:'#2f3440',style:'hair',hair:'#17130f',skin:'#cf9670',sleeve:false,item:null,size:1.02,wide:1.06,hs:1.15}),
 PS=[['#c65a48','#2a2d35','perm'],['#e4e0d6','#353a45','hair'],['#5d86b8','#23262e','bun'],['#8a6bb0','#3b3833','hair']].map((c,i)=>look(80+i,{shirt:c[0],pants:c[1],style:c[2],hem:i%2,hair:'#17130f',item:null,sleeve:true,size:.98,wide:1,hs:1.15}));

const CUT=[0,134/24,242/24,300/24,15],PGP=[[1.8,-4.6],[-3.4,-.9],[-.4,.9],[.9,-1.2]];
const face0=(m='smile',e=1)=>F(e,.1,m,.1);
const wchair=(x,z,y,p)=>people.put(OLD,p,{x:x+S(y)*.12,y:Y+.56,z:z+C(y)*.12,yaw:y},{},false);
const sit=(h=0,tu=0)=>pose({lean:.08,head:h,turn:tu,lL:[1.42,.1,1.3],lR:[1.42,.1,1.3],aL:[.62,.12,.75],aR:[.62,.12,.75]});
const rider=(x,z,y,h,tu,f)=>{const l=(a,b,c)=>[x+C(y)*a+S(y)*c,Y+b,z-S(y)*a+C(y)*c],p=pose({lean:.12,head:h,turn:tu});p.face=f;const q=l(0,.88,.86);people.put(RID,p,{x:q[0],y:q[1],z:q[2],yaw:y},{hL:l(.25,1.03,1.4),hR:l(-.25,1.03,1.4),fL:l(.12,.45,1.12),fR:l(-.12,.15,1.12)},false)};
const seq=(ks,t)=>{let a=ks[0];for(const b of ks.slice(1)){if(t<b[0]){return mix(a[1],b[1],ss(b[0]-(b[2]??.4),b[0],t))}a=b}return a[1]};
export default{W:1280,H:720,fps:24,duration:15.05,shots:[
 {id:'1',t0:0,t1:CUT[1],cam:()=>({at:[-2.72,Y+5.98+1.08,-10.05],dist:13.5,yaw:.30,pitch:.33,fov:13.2})},{id:'2',t0:CUT[1],t1:CUT[2],cam:()=>({at:[-.6,Y+1.4,-1.9],dist:28,yaw:.30,pitch:.5,fov:25.5})},
 {id:'3',t0:CUT[2],t1:CUT[3],cam:()=>({at:[6.2,Y+4.6,4.4],dist:15,yaw:-.42,pitch:.4,fov:25})},{id:'4',t0:CUT[3],t1:15.05,cam:()=>({at:[.9,Y+1.5,-1.9],dist:37,yaw:0,pitch:.61,fov:29.5})}],texts:[],look:{sun:'#fff',sunI:2.5,sunDir:[-.5,.8,-.3],sky:'#fff',gnd:'#888',hemiI:1.2,fog:'#888',fogD:[50,200],bg:'#888',exposure:1},
 build(st){people=new People(st.scene,220);window.__people=[people];const M=new THREE.MeshStandardMaterial({color:'#b5aa98'});for(const y of[Y,Y+5.98]){const g=new THREE.Mesh(new THREE.PlaneGeometry(y>Y?4:80,y>Y?2:80),M);g.rotation.x=-PI/2;g.position.set(y>Y?-2.4:0,y,y>Y?-10.5:0);st.scene.add(g)}},
 update(T){people.begin();const BY=Y+5.98,s=T<CUT[1]?1:T<CUT[2]?2:T<CUT[3]?3:4,t=T-CUT[s-1];const pr={s,t};
  if(s===1){
   const stand=pose({lean:.05,head:.10,turn:-.12,lL:[.05,.05,.05],lR:[-.04,.05,.05]}),lift=pose({lean:.02,head:-.02,turn:.10,lL:[.05,.05,.05],lR:[-.04,.05,.05]}),
    dog=pose({lean:.16,twist:.12,head:.30,turn:.80,lL:[.12,.05,.10],lR:[-.08,.05,.08]}),out=pose({lean:.30,head:.18,turn:.35,lL:[.10,.05,.08],lR:[-.12,.05,.10]}),out2=pose({lean:.40,head:.22,turn:-.55,lL:[.14,.05,.10],lR:[-.16,.05,.12]});
   const p=seq([[0,stand],[2.0,stand],[2.35,lift,.3],[2.55,lift],[3.05,dog,.45],[4.05,dog],[4.65,out,.55],[4.9,out],[5.4,out2,.45]],T);
   const wk=ss(4.0,4.6,T),z=lerp(-10.22,-9.97,wk),sh=(1-ss(1.75,2.05,T)),bt=S(T*2*PI*1.45),x=-3.55;
   if(wk>0&&wk<1){p.lL=[p.lL[0]+.35*S(wk*PI),.05,.1+.5*S(wk*PI)]}
   const up=lerp(1.20,1.02,ss(2.0,2.6,T))+sh*(.05+.11*Math.max(-.6,bt)),hy=lerp(up,.965,ss(4.25,4.75,T))+.20*S(PI*ss(4.05,4.7,T)),hz=lerp(z+.40+sh*.05*bt,-9.55+.035,ss(4.1,4.7,T)),hw=lerp(.27+.02*sh*bt,.29,ss(4.1,4.7,T)),dz=.10*ss(2.6,3.05,T)*(1-wk);
   const hL=[x+hw,BY+hy,hz-dz],hR=[x-hw,BY+hy-.03*sh*bt,hz+dz*.6];pr.tw=[hL,hR,sh*bt,wk];
   p.face=T<2.15?F(1,.05,'line',.1):F(1.05+.28*ss(2.35,2.7,T),.5,T<4.3?'o':'line',.9);people.put(HERO,p,{x,y:BY,z,yaw:lerp(.02,.22,ss(2.6,3.2,T)*(1-wk))},{hL,hR},true)}
  if(s===2){
   put(HERO,pose({lean:.24,head:.3}),-3.0,-9.98,.15,BY);
   const k=ss(0,.5,t)*0+t*.42,wx=1.6-S(.9)*(1.9-k),wz=.6-C(.9)*(1.9-k);pr.wheel=[wx,wz,.9,k];const sp=sit(.05+.03*S(t*2),.5*S(t*.9));sp.face=face0();wchair(wx,wz,.9,sp);
   {const p=P.walk(phase(k,'walk'));p.lean=.16;p.aL=[.95,.12,.4];p.aR=[.95,.12,.4];p.face=face0();put(CIV[3],p,wx-S(.9)*.62,wz-C(.9)*.62,.9)}
   rider(-1.4,-2.8,.8,-.1+.05*S(t*1.7),.7*S(t*.8+.6),face0());
   [[7,-3.6,1.2,-1.5],[9,-3.5,.1,-1.7],[12,-3.7,3.6,-1.5],[13,4.4,-3.9,2.9],[18,5.4,-3.8,3.3]].forEach(([i,x,z,y],n)=>{const q=S(t*2.2+n*1.7),p=pose({lean:.3+.06*q,head:.25+.08*S(t*1.6+n),turn:.25*S(t*.9+n),aL:[1.0+.15*q,.1,.5],aR:n%2?[1.1-.18*q,.1,.4]:[.1,.12,.3]});p.face=face0();put(CIV[i],p,x,z,y)});
   [[20,-6.1,.2,1.5],[21,-6.1,3.3,1.5],[22,4.9,-6.4,-.2]].forEach(([i,x,z,y],n)=>{const p=pose({lean:.12,turn:.3*S(t*1.1+n),aL:[.9+.2*S(t*3+n),.2,.9],aR:[1.3+.25*S(t*2.4+n*2),.2,.4]});p.face=face0(S(t*7+n)>0?'o':'smile');put(CIV[i],p,x,z,y)});
   [[4,.1,3.6,1.9],[5,.5,4.35,1.9],[15,3.9,-1.7,-.2],[16,3.15,-1.3,-.2],[26,-.6,-5.2,.4],[24,6.9,1.2,.2],[25,8.8,-4.2,.1],[27,8.2,-7.6,3.1],[28,-7.6,5.9,1.57],[29,-1.4,6.9,1.57],[30,3.4,7.6,-1.5],[31,7.8,7.0,1.5],[32,-6.4,7.4,-1.6],[33,11.2,1.2,.3],[34,2.3,-3.0,-2.2],[35,-8.0,1.6,3.0],[37,10.9,-6.2,.1]].forEach(([i,x,z,y],n)=>{const d=t*(1.0+.25*((n*7)%5)/4),p=P.walk(phase(d,'walk')+n*1.9);p.head=.03;p.turn=.2*S(t*.8+n);p.face=face0(i%3?'line':'smile');put(CIV[i],p,x+S(y)*d,z+C(y)*d,y)});
   [[39,5.0,.0,2.2],[40,5.7,-.6,-.9],[41,-1.3,1.6,.9],[42,-.7,2.2,-2.3]].forEach(([i,x,z,y],n)=>{const q=S(t*3+n*1.4),p=pose({head:.06*S(t*2+n),turn:.1,aR:n%2?[1.0+.25*q,.3,1.2]:[.05,.12,.2],aL:[.05+.05*q,.12,.2]});p.face=face0(S(t*9+n*2)>.2&&n%2===(t%2<1?1:0)?'o':'smile');put(CIV[i],p,x,z,y)})}
  if(s===3){const T0=.42;{const u=ss(T0+.25,T0+.6,t),p=mix(sit(.05,.3),sit(-.35,0),u);p.face=u>.5?F(1.25,.4,'line'):face0();wchair(1.6,.6,.9,p);pr.wheel=[1.6,.6,.9,0]}
   [[1,5.0,6.0],[2,8.3,6.6],[3,4.2,3.0],[6,5.2,1.4],[8,8.6,1.2],[9,3.0,5.0],[12,7.6,7.9],[13,6.4,-.6],[14,3.6,-1.4],[15,1.8,3.3],[16,9.6,6.9],[17,2.6,7.2],[20,.4,1.8],[21,6.6,8.8],[22,4.8,8.4],[23,8.9,-2.0]].forEach(([i,x,z],n)=>{const ye=Math.atan2(6.7-x,4.7-z)+(n%3-1)*.15,tr=T0+.12+((n*5)%7)*.09,mv=n%3!==1,y0=ye+[1.1,-.9,.7][n%3],d=mv?1.05*Math.min(0,t-tr):0,u=ss(tr,tr+.38,t);
     const wk=P.walk(phase(d+3,'walk')+n);wk.head=.04;const up=pose({head:-.45,turn:(n%5/4-.5)*.5,lean:-.05,aL:[.05,.12,.2],aR:i%4===0?[2.3,.3,.5]:[.06,.13,.3]}),p=mix(mv?wk:pose({head:.08,turn:.3*S(t*2+n)}),up,u);p.face=u>.5?F(1.25,.4,i%2?'o':'line'):face0('line');put(CIV[i],p,x+S(y0)*d,z+C(y0)*d,lerp(y0,ye,u))})}
  if(s===4){put(HERO,pose({lean:.22,head:.25,turn:.2*S(t*1.4),aL:[.95,.25,.5],aR:[.95,.25,.5],face:F(1.3,.5,'o')}),-3.0,-9.98,.15,BY);
   const stopat=(l,i,q,x,z)=>{const r=rng(i*13+2),yaw=Math.atan2(6.7-x,4.7-z)+(q-.5)*.9,tr=.1+r()*.75,mv=r()<.6,d=mv?1.05*Math.min(0,t-tr):0,u=ss(tr,tr+.35,t);const wk=mv?P.walk(phase(d+3,'walk')+i):pose({head:.05,turn:.4*S(t+i)});const p=mix(wk,idle(i,q),u);if(i%5===1&&t>1.2)p.turn=lerp(p.turn,(q>.5?.8:-.8),ss(1.2,1.6,t));p.face=u>.5?F(1.25,.5,i%3?'o':'line'):face0('line');put(l,p,x+S(yaw)*d,z+C(yaw)*d,yaw)};
   CP.forEach(([x,z,q],i)=>stopat(CIV[i],i,q,x,z));PGP.forEach(([x,z],i)=>stopat(PS[i],i+1,.4+i*.1,x,z));
   {const p=sit(-.3,0);p.face=F(1.1,.3,'line');wchair(WC[0],WC[1],WC[2],p);pr.wheel=[WC[0],WC[1],WC[2],0]}
   const K=trike(0);rider(K.x,K.z,K.yaw,-.35,.2*S(t),F(1.2,.3,'line'));pr.trike=[K.x,K.z,K.yaw,0,0,0]}
  window.__props=pr;people.end()}};

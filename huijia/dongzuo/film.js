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
const HIDE={x:0,y:-90,z:0,yaw:0};
const put=(l,p,x,z,yaw,y=Y,g=true,ik={})=>people.put(l,p,{x,y,z,yaw},ik,g);
const idle=(i,q)=>{const m=i%8;const p=m===0?pose({head:-.42,aR:[2.45,.25,.35],aL:[.1,.12,.2]}):m===3?pose({head:-.25,lean:-.04,turn:(q-.5)*1.4,aL:[.9,.1,1.7],aR:[.05,.12,.2]}):pose({head:-.38+q*.2,turn:(q-.5)*.7,lean:-.02,aL:[.04+q*.1,.12,.2],aR:[.06,.13,.22+q*.3],lL:[.08,.05,.05],lR:[-.06,.05,.05]});return p};
const OLD=look(77,{shirt:'#7f8a94',hem:1,pants:'#2a2d35',style:'hair',hair:'#c9c6c0',skin:'#d9a27c',sleeve:true,item:null,size:1,wide:1,hs:1.16,shoe:'#1c1a19',browc:'#b9b6b0'}),
 RID=look(78,{shirt:'#4f7a5a',pants:'#2f3440',style:'hair',hair:'#17130f',skin:'#cf9670',sleeve:false,item:null,size:1.02,wide:1.06,hs:1.15}),
 PS=[['#c65a48','#2a2d35','perm'],['#e4e0d6','#353a45','hair'],['#5d86b8','#23262e','bun'],['#8a6bb0','#3b3833','hair']].map((c,i)=>look(80+i,{shirt:c[0],pants:c[1],style:c[2],hem:i%2,hair:'#17130f',item:null,sleeve:true,size:.98,wide:1,hs:1.15}));
// 跳车的四个人：起点、几时跳、车斗里的位子
const PG=[[1.8,-4.6,6.3,[-.25,.62,.35]],[-3.4,-.9,6.9,[.26,.62,.05]],[-.4,.9,7.5,[-.2,.62,-.42]],[.9,-1.2,99,[.12,0,-1.15]]];
const chase=(i,t)=>{ // 追车的路线，位置和走过的路
  const f=u=>{const g=PG[i],K=trike(u),b=loc(K,g[3][0]*1.5+[-.35,.45,0,.12][i],0,[-1.15,-1.05,-1.2,-1.22][i]),k=ss(1.7+i*.15,Math.min(g[2]-.15,6.7),u);return[lerp(g[0],b[0],k),lerp(g[1],b[2],k)]};
  let d=0,a=f(0);for(let u=1/24;u<=t+1e-6;u+=1/24){const b=f(u);d+=D(...a,...b);a=b}const p=f(t),n=f(t+.08),v=D(...p,...n)/.08;return{x:p[0],z:p[1],yaw:v>.25?Math.atan2(n[0]-p[0],n[1]-p[1]):Math.atan2(6.7-p[0],4.7-p[1]),d,v}};
export default{W:1280,H:720,fps:24,duration:TT,shots:[{id:'a',t0:0,t1:3.5,cam:()=>({at:[.9,Y+1.5,-1.9],dist:37,yaw:0,pitch:.61,fov:29.5})},{id:'b',t0:3.5,t1:5.7,cam:()=>({at:[2.3,Y+.7,1.4],dist:20,yaw:-.12,pitch:.5,fov:13.5})},{id:'c',t0:5.7,t1:TT,cam:()=>({at:[1.7,Y+.7,1.9],dist:22,yaw:-.3,pitch:.5,fov:20})}],texts:[],look:{sun:'#fff',sunI:2.5,sunDir:[-.5,.8,-.3],sky:'#fff',gnd:'#888',hemiI:1.2,fog:'#888',fogD:[50,200],bg:'#888',exposure:1},
 build(st){people=new People(st.scene,220);window.__people=[people];sims();const M=new THREE.MeshStandardMaterial({color:'#b5aa98'}),g=new THREE.Mesh(new THREE.PlaneGeometry(80,80),M);g.rotation.x=-PI/2;g.position.y=Y;st.scene.add(g);const bx=(w,h,d,c)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),new THREE.MeshStandardMaterial({color:c}));return m};const tr=new THREE.Group(),b=bx(1.05,.12,1.5,'#3a6a9a');b.position.set(0,.56,0);const c=bx(.06,.5,.06,'#333');c.position.set(0,.6,.86);const e=bx(.5,.05,.05,'#333');e.position.set(0,1.03,1.4);const f=bx(.05,.66,.66,'#222');f.position.set(0,.33,1.75);tr.add(b,c,e,f);const w=new THREE.Group(),w1=bx(.5,.08,.45,'#222');w1.position.y=.5;const w2=bx(.5,.5,.05,'#222');w2.position.set(0,.75,-.22);w.add(w1,w2);st.scene.add(tr,w);for(const q of BX){const m=bx(q.x1-q.x0,.9,q.z1-q.z0,'#8a6a4a');m.position.set((q.x0+q.x1)/2,Y+.45,(q.z0+q.z1)/2);st.scene.add(m)}window.__pv=[tr,w]},
 update(t){people.begin();const BY=Y+5.98;
  {const k=ss(1.4,1.9,t),p=mix(pose({lean:.22,head:.25,aL:[.95,.25,.5],aR:[.95,.25,.5]}),pose({lean:-.14,head:.2,aL:[1.3,.35,1.5],aR:[1.1,.4,1.5],lL:[-.25,.05,.25],lR:[.3,.05,.2]}),k);p.face=F(1.35,.7,'o',1);put(HERO,p,-3.0,lerp(-9.98,-10.3,k),.15,BY)}
  const RT=civ&&CP.map((_,i)=>0);
  CP.forEach(([x,z,q],i)=>{const a=civ.at(i,t),c=CATCH.find(c=>c.c===i&&t>=c.t);
    if(c){const k=ss(0,.38,t-c.t),s=Math.min(1,c.v*.16)*k,b=P.prone();b.aL=[2.4,.35,.5+.3*S(t*9+i)];b.lL=[-.05,.14,.4+.35*S(t*11+i)];const p=mix(P.run(phase(c.dist)),b,k);p.face=F(1.35,.7,'o');put(CIV[i],p,c.x+S(c.yaw)*s,c.z0+C(c.yaw)*s,c.yaw);return}
    if(t>=HC[i]-1e-4||EX.some((e,j)=>j>1&&D(a.x,a.z,...e)<.6)||a.x>18.4){people.put(CIV[i],idle(i,q),HIDE);return}
    const r=clamp(a.v/2.4,0,1),ph=phase(a.dist),m=i%3===0?P.scare(t+i,ph):P.run(ph);const p=mix(idle(i,q),m,r);if(i%4===1)p.turn=lerp(p.turn,(q>.5?1:-1)*.8,r);p.face=r>.3?F(1.35,.7,'o'):F(1.25,.5,i%3?'o':'line');put(CIV[i],p,a.x,a.z,a.yaw)});
  ZP.forEach((_,i)=>{const a=zom.at(i,t),c=CATCH.find(c=>c.z===i&&t>=c.t);
    if(c){const k=ss(0,.4,t-c.t),s=Math.min(1,c.v*.16),bx=c.x+S(c.yaw)*(s-.35)+C(c.yaw)*.36,bz=c.z0+C(c.yaw)*(s-.35)-S(c.yaw)*.36,w=S(t*8+i)*.12;const g=pose({lean:.95+w,head:-.1+w,aL:[1.5+w,.15,.35],aR:[1.6-w,.2,.3],lL:[1.35,.3,2.35],lR:[.2,.3,1.7]});const p=mix(P.lunge(),g,k);p.face=ZF;const A=zom.at(i,c.t);put(ZO[i],p,lerp(A.x,bx,k),lerp(A.z,bz,k),A.yaw);return}
    if(t>=HZ[i]-1e-4){people.put(ZO[i],P.stand(0),HIDE);return}
        // 丧尸步态：每只一种坏法，步子一长一短，拖一条腿，身子跟着栽，头耷拉着时不时猛抽一下
    const q=rng(i*31+7),k=[q(),q(),q(),q(),q(),q()],ty=i%5,sd=k[0]<.5?1:-1,run=clamp((a.v-1.4)/2.2,0,1),ph=phase(a.dist,'run')*(1.12+.25*k[1])+k[2]*6.28,lp=S(ph)+.45*S(2*ph+.9)*k[3],hit=Math.max(0,S(ph+.5))**3;
    const jt=Math.max(0,S(t*(1.3+k[4])*2.1+i*2.3))**14,jk=Math.sin(t*34+i)*jt;
    const good=[lp*.62+.06,.04,Math.max(0,C(ph))*1.15+.12],drag=[-lp*.42-.12,.16+.06*k[5],.10+.22*Math.max(0,-C(ph))];
    const p=pose({lean:[.42,.72,.30,.95,.55][ty]+.20*hit*run+.10*S(ph*2+k[2]),side:sd*(.16+.20*hit),twist:sd*(.22*lp)+(ty===2?sd*.35:0),head:[.25,-.55,.15,-.75,.05][ty]+.10*S(ph*2)-.5*jt,tilt:sd*(.30+.45*k[3])+.5*jk,turn:.45*S(t*1.1+i)*(ty===0?1:.4)+.5*jk});
    const sw=S(ph*1+k[4]*2),lim=[.18+.55*sw,.10+.10*k[5],.18+.25*Math.max(0,sw)],reach=[1.55+.35*sw+.4*k[1],.05+.25*k[3],.25+.45*k[4]],claw=[1.15+.55*S(ph+1.6),.35+.2*k[2],1.25-.5*S(ph+1.6)],back=[-.55+.3*sw,.25,.35];
    const A=[[reach,lim],[claw,claw.map((x,j)=>j===0?1.15-.55*S(ph+1.6):x)],[lim,[-.1-.35*sw,.08,.10]],[back,reach],[reach,claw]][ty];
    if(sd>0){p.aL=A[0];p.aR=A[1];p.lL=good;p.lR=drag}else{p.aR=A[0];p.aL=A[1];p.lR=good;p.lL=drag}
    const wob=.10*S(ph)*run;p.face=ZF;put(ZO[i],p,a.x+C(a.yaw)*wob,a.z-S(a.yaw)*wob,a.yaw+sd*.10+.14*S(ph+k[1]))});
  // 轮椅大爷
  const W=[];{const k=ss(T0,T0+.34,t),u=Math.max(0,t-T0-.22),v=5.4,ac=11,tc=v/ac,d=u<tc?ac*u*u/2:ac*tc*tc/2+v*(u-tc);
   const p0=[WC[0]+S(WC[2])*.12,WC[1]+C(WC[2])*.12],pa=[p0,[2.7,2.3],[4.2,5.0],[7,7.3],[12,8],[22,8.2]];let s=d,i=0;while(i<pa.length-2&&s>D(...pa[i],...pa[i+1])){s-=D(...pa[i],...pa[i+1]);i++}const L=D(...pa[i],...pa[i+1]),pt=q=>{let s=q,i=0;while(i<pa.length-2&&s>D(...pa[i],...pa[i+1])){s-=D(...pa[i],...pa[i+1]);i++}const f=s/D(...pa[i],...pa[i+1]);return[lerp(pa[i][0],pa[i+1][0],f),lerp(pa[i][1],pa[i+1][1],f)]},n=6;let x=0,z=0,x2=0,z2=0;for(let j=0;j<n;j++){const a=pt(d+j*.18),b=pt(d+.4+j*.18);x+=a[0]/n;z+=a[1]/n;x2+=b[0]/n;z2+=b[1]/n}const o=pt(.45);if(d<.01){x=p0[0];z=p0[1]}const w0=ss(0,.6,d);x=lerp(p0[0]+S(WC[2])*d,x,w0);z=lerp(p0[1]+C(WC[2])*d,z,w0);
   const yaw=lerp(WC[2],Math.atan2(x2-x,z2-z),ss(0,.8,d)),hd=t<2.4?0:t<T0-.1?ss(2.4,2.7,t)*lerp(1.25,-1.25,ss(3.45,3.68,t)):0;
   const sit=pose({lean:.1,head:lerp(-.3,.05,ss(1.2,2.2,t)),turn:hd,twist:hd*.3,lL:[1.42,.1,1.3],lR:[1.42,.1,1.3],aL:[.62,.12,.75],aR:[.62,.12,.75]});sit.lean+=.45*ss(T0-.12,T0+.1,t)*(1-k);
   const rn=P.run(phase(d));rn.aL[0]*=1.25;rn.aR[0]*=1.25;rn.lean=.42;const p=mix(sit,rn,k);p.face=t<2.3?F(1.1,.3,'line'):F(1.35,.7,'o',1.1);
   people.put(OLD,p,{x,y:Y+lerp(.56,.915,k)*1+(1-k)*0,z,yaw},{},false);
   const back=1.5*(1-Math.exp(-Math.max(0,t-T0-.1)*2.2));W.push(WC[0]-S(WC[2])*back,WC[1]-C(WC[2])*back,WC[2]+.75*(1-Math.exp(-Math.max(0,t-T0-.1)*1.6)),-back)}
  // 三轮车
  const K=trike(t),pd=K.s/.33*.62+Math.max(0,Math.min(t,4)-1.6)*0,go=ss(3.7,4.1,t);
  {const hs=[1,-1].map(e=>{const a=K.steer,hx=e*.25*C(a),hz=1.40-e*.25*S(a);return loc(K,hx,1.03,hz)}),ft=[0,PI].map((o,i)=>loc(K,(i?-1:1)*.12,.30+.15*C(pd+o),1.12+.15*S(pd+o)));
   const p=pose({lean:lerp(.12,.62,go),side:go*S(pd)*.10,head:lerp(-.35,-.35,go),turn:t>1.6&&t<3.8?ss(1.6,1.9,t)*1.1:0});p.face=t<1.6?F(1.1,.3,'line'):F(1.35,.9,'o',1);const h=loc(K,S(pd)*.03*go,.88+.07*go,.86+.06*go);people.put(RID,p,{x:h[0],y:h[1],z:h[2],yaw:K.yaw},{hL:hs[0],hR:hs[1],fL:ft[0],fR:ft[1]},false)}
  PG.forEach((g,i)=>{const tj=g[2],c=chase(i,Math.min(t,tj)),r=clamp(c.v/2.2,0,1);
   if(t<tj){let p=mix(idle(i+1,.4+i*.1),i===2?P.scare(t,phase(c.d)):P.run(phase(c.d)),r);p.face=r>.2?F(1.35,.7,'o'):F(1.2,.5,'o');const ik={};if(i===3&&t>7.2){ik.hL=loc(K,.26,.66,-.80);ik.hR=loc(K,-.02,.66,-.80);p.lean=.62;p.head=-.5}
     put(PS[i],p,c.x,c.z,i===3&&t>7.1?K.yaw:c.yaw,Y,true,ik);return}
   const k=clamp((t-tj)/.42,0,1),e=ss(0,1,k),b=loc(K,...g[3]),q=i===1?P.cower(t):P.kneel();q.turn=i===0?.0:.5;q.head=-.1;if(i!==1){q.lean=.35;q.aL=[1.0,.3,.5];q.aR=[1.1,.3,.6]}const p=mix(mix(P.run(phase(c.d)),pose({lean:.7,aL:[2.2,.2,.3],aR:[2.2,.2,.3],lL:[.9,.1,1.4],lR:[-.5,.1,1.2]}),ss(0,.4,k)),q,ss(.45,1,k));p.face=F(1.35,.7,'o');
   put(PS[i],p,lerp(c.x,b[0],e),lerp(c.z,b[2],e),K.yaw+[2.9,.6,3.3][i]*ss(.5,1,k)*(i===1?1:1),lerp(Y,Y+.62,e)+.34*S(PI*k))});
  window.__props={trike:[K.x,K.z,K.yaw,K.s,K.steer,pd],wheel:W};const pv=window.__pv;pv[0].position.set(K.x,Y,K.z);pv[0].rotation.y=K.yaw;pv[1].position.set(W[0],Y,W[1]);pv[1].rotation.y=W[2];people.end()}};

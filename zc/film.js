// 《涨潮纪元》前15秒：0–3.7 高架，3.7–15.2 泵房
import {rng,clamp,lerp,ss,lerpA} from '/engine/core.js';
import {People,P,look,pose,mix,phase} from '/engine/people.js';
const PI=Math.PI,S=Math.sin,C=Math.cos,TB=89/24,B=5.0,B2=12.2;let people;
const HERO=look(900,{shirt:'#f2b01e',pants:'#26324a',hem:1,style:'hair',hair:'#17120f',skin:'#dba47e',sleeve:true,item:null,size:1.05,wide:1.04,hs:1.16,shoe:'#1b1a18',browh:.0095});
const COL=['#c9473a','#3f78a8','#e8e2d2','#5f8f68','#7a5a8a','#d8a24a','#4a5a6e','#cf7f92','#8c9aa0','#2f3a4a','#e6d3b0','#a8553a'];
const GR=i=>look(i+40,{shirt:COL[(i*5+3)%12],hem:i%3?1:undefined,sleeve:i%4>0,item:null,style:['hair','bun','perm','hair','cap'][i%5],hat:'#4a4d55',size:i%13==6?.68:.96+(i%7)*.02,hs:i%13==6?1.3:1.12});
const GONG=i=>look(i+300,{shirt:'#35608f',pants:'#2c3a52',hem:1,sleeve:true,item:null,style:'cap',hat:'#e9e4d6',size:1,hs:1.14,shoe:'#1b1a18'});
const fc=(e,m,b=.5,lk=[0,0])=>({eye:e,brow:b,by:.5,mouth:m,mw:1,look:lk});
// 六条不打架的道：[x, 快慢, 是不是跑]
const LN=[[1.02,1.5,0],[1.55,2.9,1],[4.28,1.3,0],[5.12,3.0,1],[7.98,1.6,0],[8.72,2.8,1]];
const CR=[];{const r=rng(21);LN.forEach(([x,v,run],k)=>{let z=27-r()*2;while(z>-66){CR.push({x:x+(r()-.5)*.16,z,v:v,run,s:r()*6.28,back:r()<.14,wave:r()<.13});z-=1.15+r()*(run?3.4:2.4)}})}
const stair=x=>clamp((x-1.62)/5.2)*3.9,FL=(x,z)=>z<-3.95?stair(x):0;
const PATH=pts=>{let L=[0];for(let i=1;i<pts.length;i++)L.push(L[i-1]+Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]));return d=>{d=clamp(d,0,L.at(-1));let i=1;while(i<L.length-1&&d>L[i])i++;const k=(d-L[i-1])/(L[i]-L[i-1]),a=pts[i-1],b=pts[i],q=pts[Math.min(i+1,pts.length-1)];let yw=Math.atan2(b[0]-a[0],b[1]-a[1]);if(i<pts.length-1){const y2=Math.atan2(q[0]-b[0],q[1]-b[1]);yw=lerpA(yw,y2,ss(L[i]-.5,L[i],d))}return{x:lerp(a[0],b[0],k),z:lerp(a[1],b[1],k),yaw:yw,end:d>=L.at(-1)-1e-6}}};
const END=[[5.65,-3.2],[1.15,-3.35],[1.3,-4.55],[2.0,-4.6],[7.55,-4.6],[7.75,-5.3]];
const W=[{p:PATH([[6.75,-1.1],...END]),y0:PI/2,d:.35,v:3.3,st:'look'},{p:PATH([[5.55,1.3],...END]),y0:-PI/2,d:.65,v:3.5,st:'look'},{p:PATH([[.3,-3.6],[1.3,-4.5],[2.0,-4.6],[7.55,-4.6],[7.75,-5.3]]),y0:PI,d:.55,v:2.9,st:'stand'},{p:PATH([[2.9,2.9],[5.7,2.6],...END]),y0:PI+.5,d:.8,v:3.6,st:'stand'}];
export default{W:1280,H:720,fps:24,duration:16,shots:[{id:'a',t0:0,t1:TB,cam:()=>({at:[0,0,0],dist:42,yaw:-.36,pitch:.43,fov:30})},{id:'b',t0:TB,t1:16,cam:()=>({at:[-.35,1.3,-.35],dist:23,yaw:.12,pitch:.6,fov:27.5})}],texts:[],look:{sun:'#fff',sunI:1,sunDir:[1,1,1],sky:'#fff',gnd:'#888',hemiI:1,fog:'#888',fogD:[50,200],bg:'#888',exposure:1},
 build(st){people=new People(st.scene,330);window.__people=[people]},
 update(t,shot){people.begin();window.__props={};const put=(l,p,x,y,z,yw,ik={},g=true)=>people.put(l,p,{x,y,z,yaw:yw},ik,g);
  if(shot.id=='a'){
   const tz=-22+7*t+.3*t*t;window.__props.tz=tz;
   put(HERO,{...P.sit(),lean:-.02,turn:.25*S(t*1.1),aL:[1.15,.1,.35],aR:[1.15,.1,.35],face:fc(1,'line',-.5)},-4.33,1.45,tz+.66,0,{hL:[-4.15,1.68,tz+1.22],hR:[-4.51,1.68,tz+1.22]},false);
   CR.forEach((c,i)=>{const z=c.z-c.v*t,ph=phase(c.v*t,c.run?'run':'walk')+c.s;let p=c.run?{...P.run(ph),face:fc(1.3,'o')}:{...P.walk(ph),face:fc(1.1,'line')};if(c.back)p={...p,turn:1.1*ss(.5+c.s*.2,.9+c.s*.2,t)*(1-ss(1.7+c.s*.2,2.1+c.s*.2,t))};if(c.wave&&!c.run)p={...p,aR:[2.6+S(t*9+c.s)*.2,.35+S(t*9+c.s)*.25,.4]};
    put(GR(i),p,c.x+S(z*.7+c.s)*.05,0,z,PI)});
   [[2.92,-6.1],[6.62,-14.4],[6.62,3.2]].forEach(([x,z],i)=>put(GR(91+i*6),pose({lean:.05,head:-.08,turn:S(t*1.3+i)*.5,aR:[1.9+S(t*7+i)*.25*(i>0),.3+S(t*8+i)*.3*(i>0),.2],aL:[.2,.3,.5],lL:[.05,.16,.05],lR:[-.05,.16,.05]}),x,1.46,z,PI));
  }else{
   // 工人：先干活，水喷进来愣一下，全往楼梯跑
   W.forEach((w,i)=>{const s=t-B-w.d;let d=Math.max(0,s)**2*2.2;if(s>.7)d=.7*.7*2.2+(s-.7)*w.v;const q=w.p(d);if(q.end)return;const up=q.z<-3.95&&q.x>1.6,y=q.z<-3.95?stair(q.x):0;
    if(s<=0){const k=ss(B-.02,B+.18,t);const base=w.st=='look'?P.look(t,i):P.stand(t,i);put(GONG(i+1),{...mix(base,pose({lean:-.22,head:-.2,aL:[1.1,.5,1.2],aR:[1.2,.5,1.1],lL:[.3,.1,.3],lR:[-.2,.1,.2]}),k),face:fc(1+.35*k,k>.5?'o':'line')},q.x,0,q.z,lerpA(w.y0,Math.atan2(-8.4-q.x,-.5-q.z),k*.8));return}
    const ph=phase(d,'run')+i;const p=i==3&&s<2?P.scare(t,ph):P.run(ph);put(GONG(i+1),{...p,turn:i==1&&s>.8&&s<1.8?-.9:0,face:fc(1.35,'o')},q.x,y,q.z,lerpA(Math.atan2(-8.4-w.p(0).x,-.5-w.p(0).z),q.yaw,ss(0,.35,s)))});
   // 陈岩：盯着墙上渗水的地方，水柱炸开退一步，转身去关总阀
   const A=[-6.35,.55],M=[-5.75,.70],V=[-3.80,.74],a=B+.05,b=B+.45,c=B+.75,d=B+1.95;
   if(t<b){const k=ss(B-.02,B+.16,t),m=ss(a,b,t);put(HERO,{...mix(pose({lean:.05,head:-.32,turn:.12*S(t*2),aL:[.1,.1,.3],aR:[2.05+.05*S(t*3),.1,.35],lL:[.1,.06,.1],lR:[-.08,.06,.1]}),pose({lean:-.32,head:-.1,aL:[2.0,.35,1.5],aR:[2.1,.35,1.4],lL:[.5,.1,.5],lR:[-.35,.1,.35]}),k),face:fc(1+.3*k,k>.5?'o':'line',.3)},lerp(A[0],M[0],m),0,lerp(A[1],M[1],m),-PI/2-.25)}
   else if(t<d){const k=ss(c-.15,d,t),x=lerp(M[0],V[0],k),z=lerp(M[1],V[1],k)-.10*S(k*PI),yw=lerpA(-PI/2-.25,t>d-.4?lerpA(PI/2,0,ss(d-.4,d,t)):PI/2,ss(b,c+.1,t));const mv=clamp((k*(1-k))*8);put(HERO,{...mix(pose({lean:.1,aL:[.9,.2,1.2],aR:[.9,.2,1.2]}),{...P.run(phase(k*1.96,'run')),lean:.5,side:.1},mv),face:fc(.8,'line',-.6)},x,0,z,yw)}
   else{const u=t-d,T=1.05,n=Math.floor(u/T),f=u/T-n,pull=ss(.12,.72,f),ret=ss(.78,1.,f),an=.75*(pull-ret)-.38,th=.75*(n+pull);window.__props.th=th;const R=.40,cx=-3.8,cz=1.55,y=1.155,g=s=>[cx+R*S(an+s),y+(ret>0&&ret<1?.09*S(ret*PI):0),cz-R*C(an+s)];const k=ss(d,d+.25,t),lk=ss(B2+.05,B2+.3,t)*(1-ss(B2+1.3,B2+1.7,t));
    put(HERO,{...pose({lean:.52+.10*pull-.08*ret,head:.05-.35*lk,turn:-1.0*lk,twist:-.25*an,side:.12*an,lL:[.35,.16,.5],lR:[-.40,.16,.32]}),face:fc(.75+.6*lk,lk>.5?'o':'wob',-.6)},V[0]+.05*an,0,V[1]-.05,0,{hL:g(.62),hR:g(-.62)})}
  }
  people.end()}};

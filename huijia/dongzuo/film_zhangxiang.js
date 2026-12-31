import {rng} from '/engine/core.js';
import {People,P,look,pose,phase} from '/engine/people.js';
const S=Math.sin,C=Math.cos,PI=Math.PI,Y=-6.44;let people;
const F=(eye=1.2,brow=.5,mouth='o',by=.8)=>({eye,brow,by,mouth,mw:.9,look:[0,0]});
const HERO=look(900,{shirt:'#f2b705',pants:'#34507c',style:'hair',hair:'#17120f',skin:'#e6bb98',sleeve:true,item:null,size:1.03,wide:1.02,hs:1.18,shoe:'#efeee8',browh:.0095});
const SH=['#c9c6ba','#7d8fa6','#5b6b86','#a85a4a','#8fa08a','#dcd6c8','#4a4f5c','#b98f8f','#6f7f6a','#93a7b5','#8a5f52','#e4e0d6','#5f7486','#a69a86'],PT=['#2a2d35','#353a45','#4b4a45','#5a5f6a','#23262e','#6a6050'];
const CIV=[...Array(110)].map((_,i)=>{const r=rng(i*31+5),w=r(),kid=i%11===4;return look(i+40,{shirt:SH[i*5%14],pants:PT[i%6],style:w<.42?'hair':w<.62?'bun':w<.76?'perm':w<.88?'cap':'hair',hat:['#5a6a7a','#7a4a40','#d8d2c2'][i%3],hair:['#15110e','#211a15','#1b1918','#8a8680'][i%9===0?3:i%3],hem:i%3?1:0,skirt:w>.42&&w<.76&&i%4===1?['#5b6b86','#8a5f52','#4a4f5c'][i%3]:undefined,item:null,sleeve:i%3!==1,size:kid?.66:.94+r()*.12,wide:.94+r()*.14,hs:kid?1.3:1.14})});
const ZO=[...Array(60)].map((_,i)=>look(i+400,{shirt:['#4a4d4a','#34383a','#5a564e','#3f3b36'][i%4],pants:['#23262a','#2f2d2a'][i%2],style:i%4===1?'perm':i%4===2?'bun':'hair',hair:'#121110',hem:i%2,skirt:undefined,item:null,skin:['#a9b59e','#b3bba8','#9aa896'][i%3],sleeve:i%2===0,size:.95+(i%7)*.022,hs:1.14}));
const ZF={eye:1.1,brow:-1,by:-.2,mouth:'o',mw:1.3,look:[0,0],iris:'#c9cdb8',white:'#d8dac8'};
// 占位：树、摊、店、车
const BL=[[-6.9,-3.6,1],[9.9,3.4,1],[-10.2,4.7,.9],[13,5,.9],[5.6,-9.8,.8],[-4.9,-6.6,1.1],[-3,-7.2,1.1],[-4.9,.2,1.35],[-4.9,3.3,1.35],[4.7,-5.2,1.35],[6.7,4.7,.5],[10.9,4.8,1.2],[-8.9,-7,1.1]],CAR=[[8.7,-13,1.4,2.8],[6.5,10.8,2.8,1.4]];
const okp=(x,z,m=0)=>!BL.some(b=>Math.hypot(x-b[0],z-b[1])<b[2]+m)&&!CAR.some(c=>Math.abs(x-c[0])<c[2]&&Math.abs(z-c[1])<c[3])&&x>-9&&x<11.8&&!(z<-7.6&&x<5)&&z<10.4;
const scatter=(n,seed,gap,f=()=>true,taken=[])=>{const r=rng(seed),o=[];for(let i=0;i<9000&&o.length<n;i++){const x=-9+r()*20.5,z=-13+r()*23;if(!okp(x,z)||!f(x,z,r)||[...o,...taken].some(q=>Math.hypot(q[0]-x,q[1]-z)<gap))continue;o.push([x,z,r()])}return o};
const put=(l,p,x,z,yaw,y=Y,g=true)=>people.put(l,p,{x,y,z,yaw},{},g);
export default{W:1280,H:720,fps:24,duration:4,shots:[{id:'a',t0:0,t1:4,cam:()=>({at:[0,Y,0],dist:26,yaw:0,pitch:.7,fov:30})}],texts:[],look:{sun:'#fff',sunI:1,sunDir:[1,1,1],sky:'#fff',gnd:'#888',hemiI:1,fog:'#888',fogD:[50,200],bg:'#888',exposure:1},
 build(st){people=new People(st.scene,220);window.__people=[people]},
 update(t){people.begin();const k=Math.round(t),BY=Y+5.98;
  if(k===1){ // 阳台晾衣服，被大黄吓住
   put(HERO,pose({lean:.06,twist:.2,head:.20,turn:.62,aR:[.35,.25,.9],aL:[.95,.18,1.0],face:F(1.3,.55,'o',1)}),-3.55,-10.2,.45,BY);
   scatter(34,3,1).forEach(([x,z,q],i)=>put(CIV[i],P.walk(q*6.3),x,z,q*6.28));}
  if(k===2){
   put(HERO,pose({lean:.22,head:.25,aL:[.95,.25,.5],aR:[.95,.25,.5],face:F(1.2,.4,'line')}),-3.0,-9.98,.15,BY);
   const A=scatter(64,11,.95);A.forEach(([x,z,q],i)=>{const r=rng(i*17+3),to=Math.atan2(6.7-x,4.7-z),yaw=to+(r()-.5)*.9,m=i%8;
    const p=m===0?pose({head:-.42,aR:[2.45,.25,.35],aL:[.1,.12,.2],turn:0}):m===3?pose({head:-.25,lean:-.04,turn:(q-.5)*1.4,aL:[.9,.1,1.7],aR:[.05,.12,.2]}):m===5?pose({lean:-.05,head:-.4,lL:[.42,.03,.12],lR:[-.38,.03,.3],aL:[-.3,.1,.3],aR:[.35,.1,.3]}):pose({head:-.38+q*.2,turn:(q-.5)*.7,lean:-.02,aL:[.04+q*.1,.12,.2],aR:[.06,.13,.22+q*.3],lL:[.08,.05,.05],lR:[-.06,.05,.05]});
    p.face=F(1.25,.5,i%3?'o':'line');put(CIV[i],p,x,z,yaw)});}
  if(k===3){
   put(HERO,pose({lean:-.18,head:.15,aL:[1.2,.35,1.3],aR:[1.0,.4,1.4],lL:[-.3,.05,.3],lR:[.35,.05,.2],face:F(1.35,.7,'o',1.1)}),-3.0,-10.5,.15,BY);
   const Z=[];const zs=[...scatter(15,21,.95,(x,z)=>x>5.6&&z<-3.6),...scatter(15,27,.95,(x,z)=>x<-1.5&&z>5.6)];
   const PIN=[[3.0,-3.4,.6],[.6,4.4,2.2],[-2.6,-.6,-1.2],[7.6,.4,2.9]]; // 被扑倒的
   const taken=[...zs,...PIN];const A=scatter(58,33,.9,(x,z)=>!(x>6.3&&z<-5)&&!(x<-3&&z>6.5),taken);
   const src=[[8.5,-8],[-6.5,8.5]];
   A.forEach(([x,z,q],i)=>{let dx=0,dz=0;for(const[sx,sz]of[...src,...PIN]){const a=x-sx,b=z-sz,d=Math.hypot(a,b)+.3,w=1/(d*d);dx+=a/d*w;dz+=b/d*w}const r=rng(i*13+7),yaw=Math.atan2(dx,dz)+(r()-.5)*.9,ph=q*6.28;
    if(i%13===6){const p=P.prone();p.face=F(1.35,.7,'o');put(CIV[i],p,x,z,yaw);return}
    const p=i%3===0?P.scare(i*1.7,ph):P.run(ph);if(i%4===1)p.turn=(q>.5?1:-1)*.9;p.face=F(1.35,.7,'o');put(CIV[i],p,x,z,yaw)});
   zs.forEach(([x,z,q],i)=>{let b=null,bd=1e9;for(const a of A){const d=Math.hypot(a[0]-x,a[1]-z);if(d<bd){bd=d;b=a}}const p=i%5===2?P.lunge():P.stiff(q*6.28,i);p.face=ZF;put(ZO[i],p,x,z,Math.atan2(b[0]-x,b[1]-z))});
   PIN.forEach(([x,z,a],i)=>{const b=P.back();b.aL=[1.9,.4,.6];b.aR=[2.2,.5,.4];b.lL=[.9,.2,1.3];b.face=F(1.35,.7,'o');put(CIV[80+i],b,x,z,a);const p=pose({lean:.95,head:-.15,aL:[1.5,.15,.35],aR:[1.6,.2,.3],lL:[1.35,.3,2.35],lR:[.2,.3,1.7],face:ZF});put(ZO[40+i],p,x+S(a+PI/2)*.42,z+C(a+PI/2)*.42,a-PI/2)});}
  people.end()}};

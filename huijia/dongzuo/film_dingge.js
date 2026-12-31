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
const D2=(x,z)=>Math.abs(x-8.7)<1.35&&Math.abs(z+13)<2.6;const put=(l,p,x,z,yaw,y=Y,g=true,ik={})=>people.put(l,p,{x,y,z,yaw},ik,g);
const ik0={};const RID=look(78,{shirt:'#4f7a5a',pants:'#2f3440',style:'hair',hair:'#17130f',skin:'#cf9670',sleeve:false,item:null,size:1.02,wide:1.06,hs:1.15}),OLD=look(77,{shirt:'#7f8a94',hem:1,pants:'#2a2d35',style:'hair',hair:'#c9c6c0',skin:'#d9a27c',sleeve:true,item:null,size:1,wide:1,hs:1.16,shoe:'#1c1a19',browc:'#b9b6b0'});const face0=(m='smile',e=1)=>F(e,.1,m,.1);const walk=(i,x,z,yaw,ph,fc='smile')=>{const p=P.walk(ph);p.face=face0(i%3?'line':fc);put(CIV[i],p,x,z,yaw)};const up=(i,x,z,yaw,q=.5)=>{const p=pose({head:-.45,turn:(q-.5)*.5,lean:-.05,aL:[.05,.12,.2],aR:i%4===0?[2.3,.3,.5]:[.06,.13,.3]});p.face=F(1.25,.4,i%2?'o':'line');put(CIV[i],p,x,z,yaw)};
export default{W:1280,H:720,fps:24,duration:12,shots:[{id:'a',t0:0,t1:12,cam:()=>({at:[0,Y,0],dist:26,yaw:0,pitch:.7,fov:30})}],texts:[],look:{sun:'#fff',sunI:1,sunDir:[1,1,1],sky:'#fff',gnd:'#888',hemiI:1,fog:'#888',fogD:[50,200],bg:'#888',exposure:1},
 build(st){people=new People(st.scene,220);window.__people=[people]},
 update(t){people.begin();const k=Math.round(t),BY=Y+5.98;

  const wc=(x,z,y,f)=>{const p=pose({lean:.08,head:f?-.35:.05,lL:[1.42,.1,1.3],lR:[1.42,.1,1.3],aL:[.62,.12,.75],aR:[.62,.12,.75]});p.face=face0(f?'line':'smile');people.put(OLD,p,{x:x+S(y)*.12,y:Y+.56,z:z+C(y)*.12,yaw:y},{},false)};
  const tk=(x,z,y)=>{const l=(a,b,c)=>[x+C(y)*a+S(y)*c,Y+b,z-S(y)*a+C(y)*c],p=pose({lean:.12,head:-.2,turn:.4});p.face=face0();const h=l(0,.88,.86);people.put(RID,p,{x:h[0],y:h[1],z:h[2],yaw:y},{hL:l(.25,1.03,1.4),hR:l(-.25,1.03,1.4),fL:l(.12,.45,1.12),fR:l(-.12,.15,1.12)},false)};
  if(k===2){ // 一切正常
   put(HERO,pose({lean:.24,head:.3,turn:.3,aL:[.95,.25,.5],aR:[.95,.25,.5],face:F(1.1,.3,'line')}),-3.0,-9.98,.15,BY);wc(1.6,.6,.9);tk(-1.4,-2.8,.8);
   {const p=pose({lean:.16,head:.1,aL:[.95,.12,.4],aR:[.95,.12,.4]});p.face=face0();put(CIV[3],p,1.6-S(.9)*.62,.6-C(.9)*.62,.9)}
   [[7,-3.6,1.2,-1.5],[9,-3.5,.1,-1.7],[12,-3.7,3.6,-1.5],[13,4.4,-3.9,2.9],[18,5.4,-3.8,3.3]].forEach(([i,x,z,y],n)=>{const p=pose({lean:.3,head:.25,aL:[1.0,.1,.5],aR:n%2?[1.1,.1,.4]:[.1,.12,.3]});p.face=face0();put(CIV[i],p,x,z,y)});
   [[20,-6.1,.2,1.5],[21,-6.1,3.3,1.5],[22,4.9,-6.4,-.2]].forEach(([i,x,z,y])=>{const p=pose({lean:.12,aL:[.9,.2,.9],aR:[1.3,.2,.4]});p.face=face0();put(CIV[i],p,x,z,y)});
   [[4,.1,3.6,1.9],[5,.5,4.35,1.9],[15,4.2,2.4,-2.6],[16,3.4,2.9,-2.6],[26,-.6,-5.2,.4],[24,6.9,1.2,.2],[25,8.8,-4.2,.1],[27,8.2,-7.6,3.1],[28,-7.6,4.7,2.0],[29,-1.4,6.9,1.57],[30,3.4,7.6,-1.5],[31,7.8,7.0,1.5],[32,-6.4,7.4,-1.6],[33,11.2,1.2,.3],[34,2.3,-3.0,-2.2],[35,-8.0,1.6,3.0],[37,10.9,-6.2,.1]].forEach(([i,x,z,y],n)=>walk(i,x,z,y,n*1.9));
   [[39,5.0,.0,2.2],[40,5.7,-.6,-.9],[41,-1.3,1.6,.9],[42,-.7,2.2,-2.3]].forEach(([i,x,z,y],n)=>{const p=pose({head:0,turn:.1,aR:n%2?[1.1,.3,1.2]:[.05,.12,.2],aL:[.05,.12,.2]});p.face=face0();put(CIV[i],p,x,z,y)});}
  if(k===3){wc(1.6,.6,.9,1);
   [[1,5.0,6.0],[2,8.3,6.6],[3,4.2,3.0],[6,5.2,1.4],[8,8.6,1.2],[9,3.0,5.0],[12,7.6,7.9],[13,6.4,-.6],[14,3.6,-1.4],[15,1.8,3.3],[16,9.6,6.9],[17,2.6,7.2],[20,.4,1.8],[21,6.6,8.8],[22,4.8,8.4],[23,8.9,-2.0]].forEach(([i,x,z],n)=>up(i,x,z,Math.atan2(6.7-x,4.7-z)+(n%3-1)*.15,n%5/4))}
  if(k===5){wc(1.6,.6,.9,1);tk(-1.4,-2.8,.8);
   [[1,6.3,-1.2],[2,7.6,.6],[3,8.8,-2.4],[6,5.0,.9],[7,9.4,.3],[8,6.4,1.9],[9,8.3,-5.4],[12,4.0,-.6],[13,10.9,-1.4],[14,3.1,-2.6],[15,7.7,-3.4],[16,10.6,-4.9],[17,5.5,3.4],[20,8.5,2.0],[21,3.4,2.0],[22,11.2,1.4],[4,7.1,-.2]].forEach(([i,x,z],n)=>up(i,x,z,Math.atan2(6.7-x+(n%3-1)*.6,6.5-z),n%5/4));
   const r=rng(5);[[7.6,-11.5],[9.0,-10.2],[10.4,-11.7],[8.2,-9.0]].concat([...Array(26)].map((_,i)=>[7.0+(i%4)*1.25+r()*.6,-15.9-Math.floor(i/4)*1.25-r()*.6])).filter(([x,z])=>!(x<10.1&&x>7.3&&z<-10.6&&z>-15.4&&D2(x,z))).forEach(([x,z],i)=>{const p=i%5===2?P.lunge():P.stiff(i*1.7,i);p.face=ZF;put(ZO[i],p,x,z,-.1+r()*.2)})}
  if(k===7){put(HERO,pose({lean:-.30,side:.12,head:.12,turn:-.55,aL:[.72,.05,.35],aR:[.88,.1,.3],lL:[-.45,.1,.35],lR:[.55,.1,.25],face:F(1.35,.7,'o',1.1)}),-2.52,-10.62,-1.15,BY,true);
   const A=scatter(26,33,.9,(x,z)=>x>-6&&x<5&&z>-7.5&&z<6);A.forEach(([x,z,q],i)=>{const zz=i%3===0,p=zz?P.stiff(q*6.28,i):i%3===1?P.scare(i*1.7,q*6.28):P.run(q*6.28);p.face=zz?ZF:F(1.35,.7,'o');put(zz?ZO[i]:CIV[i],p,x,z,1.2+(q-.5)*1.2)})}
  if(k===8){put(HERO,pose({lean:.72,head:-.42,turn:.15,lL:[.62,.06,.75],lR:[-.55,.06,.22],face:F(1.2,-.35,'wob',.2)}),-.22,.08,-PI/2,0,true,{hL:[-.98,.72,.42],hR:[-.98,.72,-.30]})}
  if(k===9){put(HERO,pose({lean:.30,head:-.18,turn:.05,aL:[.55,.55,.35],aR:[.75,-.05,1.7],lL:[1.32,.16,2.25],lR:[-.10,.1,1.52],face:F(1.4,.8,'o',1.2)}),.62,.30,-PI/2+.22,0)}
  people.end()}};

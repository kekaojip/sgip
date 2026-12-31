// 《涨潮纪元》第1集 三张样图的人。t=0 高架  t=1 泵房
import {rng} from '/engine/core.js';
import {People,P,look,pose} from '/engine/people.js';
const PI=Math.PI,S=Math.sin,C=Math.cos;let people;
const HERO=look(900,{shirt:'#f2b01e',pants:'#26324a',hem:1,style:'hair',hair:'#17120f',skin:'#dba47e',sleeve:true,item:null,size:1.05,wide:1.04,hs:1.16,shoe:'#1b1a18',browh:.0095});
const COL=['#c9473a','#3f78a8','#e8e2d2','#5f8f68','#7a5a8a','#d8a24a','#4a5a6e','#cf7f92','#8c9aa0','#2f3a4a','#e6d3b0','#a8553a'];
const GR=(i)=>look(i+40,{shirt:COL[(i*5+3)%12],hem:i%3?1:undefined,sleeve:i%4>0,item:null,style:['hair','bun','perm','hair','cap'][i%5],hat:'#4a4d55',size:i%13==6?.68:.96+(i%7)*.02,hs:i%13==6?1.3:1.12});
const GONG=i=>look(i+300,{shirt:'#35608f',pants:'#2c3a52',hem:1,sleeve:true,item:null,style:'cap',hat:'#e9e4d6',size:1,hs:1.14,shoe:'#1b1a18'});
const fc=(e,m,b=.5)=>({eye:e,brow:b,by:.5,mouth:m,mw:1,look:[0,0]});
export default{W:1280,H:720,fps:24,duration:3,shots:[{id:'a',t0:0,t1:3,cam:()=>({at:[0,0,0],dist:40,yaw:-.4,pitch:.5,fov:30})}],texts:[],look:{sun:'#fff',sunI:1,sunDir:[1,1,1],sky:'#fff',gnd:'#888',hemiI:1,fog:'#888',fogD:[50,200],bg:'#888',exposure:1},
 build(st){people=new People(st.scene,190);window.__people=[people]},
 update(t){people.begin();const r=rng(21),put=(l,p,x,y,z,yw,ik={},g=true)=>people.put(l,p,{x,y,z,yaw:yw},ik,g);
  if(t<.9){
   put(HERO,{...P.sit(),aL:[1.0,.1,.4],aR:[1.0,.1,.4],face:fc(1,'line',-.5)},-4.33,1.47,6.86,0,{},false);
   let n=0;const q=[];
   for(let i=0;i<900&&n<84;i++){const ln=[1.02,4.78,8.62][(r()*3)|0],x=ln+(r()-.5)*(ln>8?.5:.7),z=16-r()*66;if(q.some(e=>Math.hypot(e[0]-x,e[1]-z)<.95))continue;q.push([x,z]);
    const k=r(),ph=r()*6.28,yw=PI+(r()-.5)*.35;let p;
    if(k<.52)p={...P.run(ph),face:fc(1.3,'o')};else if(k<.74)p={...P.walk(ph),face:fc(1.1,'line')};else if(k<.86)p={...P.run(ph),turn:1.25,face:fc(1.35,'o')};
    else p=pose({lean:.05,head:-.1,turn:(r()-.5)*1.2,aL:[2.3+r()*.4,.4,.5],aR:[.3,.3,.6],lL:[.1,.1,.1],lR:[-.1,.1,.1],face:fc(1.3,'o')});
    put(GR(n),p,x,0,z,k>.86?PI+(r()-.5)*2.4:yw);n++}
   // 站在车顶往前看的两个
   put(GR(91),pose({lean:.05,head:-.05,aR:[1.9,.25,.15],aL:[.2,.3,.5],lL:[.05,.16,.05],lR:[-.05,.16,.05]}),6.62,1.43,-6.6,PI);
   put(GR(97),pose({lean:.1,head:-.1,aR:[2.5,.5,1.6],aL:[2.5,.5,1.6],lL:[.05,.14,.05],lR:[-.05,.14,.05]}),2.92,1.43,-19.3,PI+.3);
  }else{
   // 主角顶着水拧阀门。阀门轮心 (-3.6,1.12,1.55) 半径 .42
   put(HERO,{...pose({lean:.62,head:-.35,twist:.1,lL:[.62,.1,.55],lR:[-.45,.12,.35],up:0}),face:fc(.7,'wob',-.6)},-2.98,.0,1.75,-PI/2-.12,{hL:[-3.42,1.14,1.95],hR:[-3.38,1.14,1.20]});
   const rise=(x)=>Math.max(0,Math.min(1,(x-1.6)/5.2))*3.9;
   put(GONG(1),{...P.run(1.1),face:fc(1.35,'o')},4.05,rise(4.05)+.02,-4.55,PI/2);
   put(GONG(2),{...P.scare(1.3,2.7),face:fc(1.35,'o')},2.5,rise(2.5)+.02,-4.5,PI/2-.15);
   put(GONG(3),{...P.run(4.2),turn:-.9,head:-.1,face:fc(1.35,'o')},.55,0,-3.1,PI/2+.5);
   put(GONG(4),{...P.reach(2.2),face:fc(1.35,'o')},6.0,rise(6.0)+.02,-4.55,PI/2);
  }
  people.end()}};

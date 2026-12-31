// 分镜样图的人。每个整数秒是一张图：1 海滨 2 超市 3 装车 4 大厦剖面 5-8 四十五层机房(箱子/电话/窗/倒计时) 9 西山 10 楼梯间焊接
import {rng} from '/engine/core.js';
import {People,P,look,pose} from '/engine/people.js';
const PI=Math.PI,Y=-6.44;let people;
const HERO=look(900,{shirt:'#f2b01e',pants:'#26324a',hem:1,style:'hair',hair:'#17120f',skin:'#dba47e',sleeve:true,item:null,size:1.05,wide:1.04,hs:1.16,shoe:'#1b1a18',browh:.0095});
const COL=['#c9473a','#3f78a8','#e8e2d2','#5f8f68','#7a5a8a','#d8a24a','#4a5a6e','#cf7f92','#8c9aa0','#2f3a4a','#e6d3b0','#a8553a'];
const GR=i=>look(i+40,{shirt:COL[(i*5+3)%12],hem:i%3?1:undefined,sleeve:i%4>0,item:null,style:['hair','bun','perm','hair','cap'][i%5],hat:'#4a4d55',size:i%13==6?.68:.96+(i%7)*.02,hs:i%13==6?1.3:1.12});
const GONG=i=>look(i+300,{shirt:'#35608f',pants:'#2c3a52',hem:1,sleeve:true,item:null,style:'cap',hat:'#e9e4d6',size:1,hs:1.14,shoe:'#1b1a18'});
const fc=(e,m,b=.5,lk=[0,0])=>({eye:e,brow:b,by:.5,mouth:m,mw:1,look:lk});
export default{W:1280,H:720,fps:24,duration:13,shots:[{id:'a',t0:0,t1:13,cam:()=>({at:[0,Y,0],dist:36,yaw:0,pitch:.6,fov:30})}],texts:[],look:{sun:'#fff',sunI:1,sunDir:[1,1,1],sky:'#fff',gnd:'#888',hemiI:1,fog:'#888',fogD:[50,200],bg:'#888',exposure:1},
 build(st){people=new People(st.scene,330);window.__people=[people]},
 update(t){const s=Math.floor(t);people.begin();const r=rng(77+s);let n=0;const put=(l,p,x,y,z,yw,ik={},g=true)=>people.put(l,p,{x,y,z,yaw:yw},ik,g),q=[];
  const free=(x,z,d)=>{if(q.some(e=>Math.hypot(e[0]-x,e[1]-z)<d))return false;q.push([x,z]);return true};
  if(s==1){for(let i=0;i<900&&n<64;i++){const front=n<30,x=-15+r()*30,z=front?-5.6+r()*1.7:-2+r()*8.5;if((!front&&([[-9,1.2],[-3,2.2],[4,1.4],[10,2.4]].some(e=>Math.hypot(e[0]-x,e[1]-z)<2.3)))||!free(x,z,.85))continue;const k=r();put(GR(n),front?(k<.3?pose({lean:.35,head:-.2,aL:[1.1,.1,.6],aR:[1.1,.1,.6]}):k<.5?pose({lean:-.05,head:-.1,aR:[1.75,.1,.1],aL:[.1,.1,.3]}):{...P.stand(0,i),turn:(r()-.5)*.7}):k<.35?{...P.run(r()*6),face:fc(1.3,'o')}:pose({lean:-.12,head:-.1,aL:[.9,.4,1.1],aR:[.9,.4,1.1],lL:[.2,.1,.3],lR:[-.15,.1,.15],face:fc(1.3,'o')}),x,Y,z,front?PI+(r()-.5)*.5:k<.35?(r()-.5)*1.1:PI+(r()-.5)*.6);n++}}
  if(s==2){for(let i=0;i<1600&&n<125;i++){const a=r(),x=-6.2+r()*13,z=-8.2+r()*13.5,d=Math.hypot(x+1.2,z+8.6);if(!free(x,z,.62+.03*d))continue;const k=r(),out=d>3&&r()<.33,yw=out?Math.atan2(x+1.2,z+8.6):Math.atan2(-1.2-x,-8.8-z);put(GR(n),d<3?pose({lean:.35,head:-.2,aL:[1.9+r()*.8,.25,.4],aR:[1.9+r()*.8,.25,.4],lL:[.4,.05,.4],lR:[-.3,.05,.4],face:fc(1.3,'o')}):k<.7?{...P.run(r()*6.28),face:fc(1.3,'o')}:{...P.scare(r()*9,r()*6),face:fc(1.35,'o')},x,Y,z,yw+(r()-.5)*.4);n++}}
  if(s==3){put(HERO,pose({lean:.1,head:-.1,aR:[1.6,.3,.2],aL:[.5,.3,1.2],lL:[.1,.12,.1],lR:[-.12,.12,.1],face:fc(1,'line',-.5)}),-3.0,Y,1.9,1.2);
   put(GONG(1),pose({lean:.35,head:-.2,aL:[1.25,.05,.35],aR:[1.25,.05,.35],lL:[.5,.05,.4],lR:[-.45,.05,.3]}),1.25,Y,-3.1,PI/2-.35);put(GONG(2),pose({lean:-.12,aL:[1.0,.1,.9],aR:[1.0,.1,.9],lL:[.35,.05,.3],lR:[-.3,.05,.2]}),.2,Y,-.9,PI*.62);put(GONG(3),pose({lean:.5,head:.1,aL:[1.0,.1,.4],aR:[1.0,.1,.4],lL:[.4,.05,.5],lR:[-.2,.05,.3]}),-1.7,Y,-4.6,.9);
   for(let i=0;i<300&&n<20;i++){const x=-6+r()*19,z=7.4+r()*3.2;if(!free(x,z,1.3))continue;put(GR(n),{...P.run(r()*6.28),face:fc(1.3,'o')},x,Y-.1,z,-PI/2+(r()-.5)*.3);n++}}
  if(s==4){put(HERO,pose({lean:.05,aL:[1.3,.2,.5],aR:[.2,.1,.3],face:fc(1,'line',-.5)}),6.6,-7.86,.4,.4);for(let i=0;i<14;i++){const f=[-4,-3,-2,1,2][i%5];put(GR(i),i%3?{...P.run(r()*6),face:fc(1.2,'o')}:P.stand(0,i),-10+r()*13,f*4+.12,.6+r()*1.6,(r()<.5?1:-1)*PI/2)}}
  if(s==5)put(HERO,pose({lean:.75,head:.1,aL:[.8,.05,.3],aR:[.8,.05,.3],lL:[.75,.12,.9],lR:[-.2,.12,.6],face:fc(1,'line',-.4)}),-.4,0,1.2,.5,{hL:[-.05,.42,1.72],hR:[.25,.42,1.55]});
  if(s==6)put(HERO,pose({lean:.05,head:.22,turn:.1,aR:[1.0,.1,2.2],aL:[.15,.1,.3],lL:[.06,.08,.08],lR:[-.06,.08,.08],face:fc(1.25,'line',.7,[0,-.6])}),1.5,0,.9,.35);
  if(s==7)put(HERO,pose({lean:-.05,head:-.12,aR:[.25,.2,.35],aL:[.1,.18,.3],lL:[.05,.12,.05],lR:[-.05,.12,.05]}),.4,0,-2.5,PI);
  if(s==8)put(HERO,pose({lean:-.18,head:-.2,aL:[.5,.35,1.0],aR:[.5,.35,1.0],lL:[.35,.1,.3],lR:[-.25,.1,.15],face:fc(1.35,'o',.7)}),.9,0,1.1,-1.05);
  if(s==9){for(let i=0;i<60;i++)put(GR(i),r()<.5?{...P.scare(r()*9,r()*6),face:fc(1.3,'o')}:P.stand(0,i),0,-60,0,0)}
  if(s==10){put(HERO,pose({lean:.42,head:.12,aL:[1.15,.1,.4],aR:[1.25,.05,.35],lL:[1.1,.12,1.7],lR:[-.15,.12,1.3],face:fc(.6,'line',-.6)}),.35,0,1.25,PI-.25)}
  if(s==11){for(let i=0;i<900&&n<46;i++){const x=-15+r()*15,z=-9+r()*15;if(!free(x,z,1.1))continue;put(GR(n),{...P.run(r()*6.28),face:fc(1.35,'o')},x,Y,z,-PI/2+(r()-.5)*.7);n++}}
  if(s==9)for(let i=0;i<0;i++);
  people.end()}};

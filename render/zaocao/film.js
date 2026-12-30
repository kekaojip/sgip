// 《早操》。不配音。所有东西由时间 t 直接算出来。
import * as THREE from 'three';
import {rng,ss,lin,hit,lerp,clamp,lerpA} from '/engine/core.js';
import {People,P,mix,look,phase,pose} from '/engine/people.js';
import {simCrowd} from '/engine/crowd.js';
import * as Q from '/engine/props.js';
const PI=Math.PI,S=Math.sin,C=Math.cos,V=(x,y,z)=>new THREE.Vector3(x,y,z);
/* ───── 时间表（秒） ───── */
export const K={fall:5.15,stop:7.3,up:9.7,gateShut:19,climb:20.75,grab:21.35,play:26.9,heed:27.9,cut:30.2,skip:6,flash:34.2,cross:36.6,snap:43.6,turn:45.5,count1:48.5,enter:52.5,hold:54.2,count2:56.5,out:58.4,squeeze:64.4,snow:66.8,win:71,wave:74.3,end:81.5};
/* ───── 广播操：一拍半秒，拍拍到位再停住 ───── */
const dn=pose({aL:[0,.1,.1],aR:[0,.1,.1]}),fw=pose({aL:[1.52,.03,.04],aR:[1.52,.03,.04]}),up=pose({aL:[3.0,.14,.03],aR:[3.0,.14,.03],head:-.28}),sd=pose({aL:[0,1.52,.04],aR:[0,1.52,.04]}),
 cr=pose({aL:[1.45,-.05,2.1],aR:[1.45,-.05,2.1]}),opn=pose({aL:[-.25,1.5,.05],aR:[-.25,1.5,.05],lean:-.08}),tw=s=>pose({aL:[0,1.5,.05],aR:[0,1.5,.05],twist:s*.95,turn:s*.25}),
 jk=pose({aL:[0,2.75,.05],aR:[0,2.75,.05],lL:[0,.34,.02],lR:[0,.34,.02],up:.02}),bd=s=>pose({side:s*.42,aL:s>0?[0,.5,.9]:[0,2.75,.25],aR:s>0?[0,2.75,.25]:[0,.5,.9],lL:[0,.2,0],lR:[0,.2,0]});
const MOVES=[[fw,up,sd,dn],[cr,opn,cr,opn],[tw(1),sd,tw(-1),sd],[jk,dn,jk,dn],[bd(1),sd,bd(-1),sd]];
const mvAt=t=>t<14?0:t<33.2?0:t<K.flash?0:t<K.cross?0:t<39.4?1:t<K.snap+.1?3:t<53?0:t<61.4?0:t<K.squeeze?1:t<K.win?0:0;
const EX=t=>{const b=t/.5,i=Math.floor(b),f=b-i,m=MOVES[mvAt(t+.001)],k=ss(0,.42,f),p=mix(m[(i%4+7)%4],m[(i%4+4)%4],k);if(m===MOVES[3])p.up+=S(Math.min(1,f*2)*PI)*.13;return p};
const beatOn=b=>{const t=b*.5;return t<K.stop||(t>=K.play+.1&&t<K.snap)||(t>=K.count1&&t<K.count1+4.1)||t>=K.count2};
/* ───── 走位：给关键点，按路程摆腿 ───── */
function walker(keys,sig=.14){const a=keys[0][0],b=keys.at(-1)[0],dt=1/60,n=Math.ceil((b-a)/dt)+1,raw=[],o=[];
  for(let i=0;i<n;i++){const t=a+i*dt;let j=1;while(j<keys.length-1&&keys[j][0]<t)j++;const p=keys[j-1],q=keys[j],k=clamp((t-p[0])/(q[0]-p[0]||1));raw.push([lerp(p[1],q[1],k),lerp(p[2],q[2],k)])}
  const w=Math.round(sig/dt);let D=0;for(let i=0;i<n;i++){let x=0,z=0,s=0;for(let k=-2*w;k<=2*w;k++){const g=Math.exp(-k*k/(2*w*w)),q=raw[clamp(i+k,0,n-1)];x+=q[0]*g;z+=q[1]*g;s+=g}x/=s;z/=s;if(i)D+=Math.hypot(x-o[i-1].x,z-o[i-1].z);o.push({x,z,dist:D,v:0,yaw:0})}
  let yw=keys[0][3]??0;for(let i=0;i<n;i++){const p=o[Math.max(0,i-3)],q=o[Math.min(n-1,i+3)],d=Math.hypot(q.x-p.x,q.z-p.z);o[i].v=d/(6*dt);if(o[i].v>.25)yw=lerpA(yw,Math.atan2(q.x-p.x,q.z-p.z),.16);o[i].yaw=yw}
  return t=>{const f=clamp((t-a)/dt,0,n-1.001),i=f|0,k=f-i,p=o[i],q=o[i+1];return{x:lerp(p.x,q.x,k),z:lerp(p.z,q.z,k),dist:lerp(p.dist,q.dist,k),v:lerp(p.v,q.v,k),yaw:lerpA(p.yaw,q.yaw,k)}}}
const gait=(w,t,s=0)=>w.v>2.4?P.run(phase(w.dist)):w.v>.2?mix(P.stand(t,s),mix(P.walk(phase(w.dist,'walk')),P.run(phase(w.dist)),ss(1.7,2.4,w.v)),ss(.2,.7,w.v)):P.stand(t,s);
/* ───── 场地尺寸 ───── */
const SL=[];for(let r=0;r<9;r++)for(let c=0;c<13;c++)SL.push({c,r,x:(c-6)*1.5,z:-5+r*1.45});
const LZ={x:0,z:.8},DAD0={x:1.5,z:.8},TR={x:6.4,z:10.5},FY=3.5,RX=7.6,HORN=V(-4.6,5.75,-7.3),ROOFY=2.32;
const HOOD=[3.05,10.5];
const BLUE=['#46607c','#3f5872','#50677f','#4a5b70','#586b7c','#3c5068','#5d6c78'];
const GREY='#93a38f',RED='#d32f28',YEL='#ffc21a';
const DAD=look(1,{shirt:RED,pants:'#2b303c',hair:'#17130f',style:'hair',size:1.02,wide:1.02,item:null,sleeve:true}),
 GIRL=look(2,{shirt:YEL,pants:'#8a3a3a',hair:'#1a1512',style:'bun',size:.7,wide:.95,item:null,sleeve:true}),
 OLD=look(3,{shirt:'#55606a',pants:'#33363b',hair:'#8b8984',style:'hair',size:1,wide:1,item:null,sleeve:true,skin:'#c9a68a'});
const zom=l=>({...l,skin:GREY,hair:l.hair});
let L={},ag=[],crowd,people;
const tc=t=>t<K.cut?t:t+K.skip;                         // 走回队列那段跳过几秒
const DW=walker([[0,1.5,.8,PI],[3.75,1.5,.8],[4.2,.85,.85],[5.3,.85,.85],[5.75,1.05,1.5],[9.72,1.05,1.5],[10.15,1.75,1.25],[10.65,1.75,1.25],[11.7,.8,4.6],[13.2,-3.6,11.6],[13.8,-4.3,13],[15.3,-4.3,13],[16.2,-3.7,10.8],[17.7,-2.5,7.1],[18.75,-2.5,7.1],[20.75,2.35,10.4]]);
const DC=walker([[36.6,.75,8.4,PI],[37.5,.75,7.3],[38,.75,7.1],[38.9,.75,5.9],[39.4,.75,5.6],[42.5,.75,-.45],[50.9,.75,-.45],[51.4,.75,-2],[52.7,-1.9,-7.6]]);
const GW=walker([[58.2,.75,-7.2,0],[64.4,.75,-1.3]]),GO=walker([[64.4,.2,11.2,0],[65.2,0,14.2],[65.8,0,15.35],[66.4,.5,17.2],[66.8,.5,17.4]]);
export default{
 W:1280,H:720,fps:24,duration:K.end,
 look:{sun:'#ffd8a6',sunI:4.2,sunDir:[-.66,.86,.42],hemiI:1.35,fogD:[55,170],exposure:.82},
 shots:[
  {t0:0,t1:3.5,cam:(t,k)=>({at:[.2,.4,lerp(.4,.9,ss(0,1,k))],dist:lerp(39,31,ss(0,1,k)),yaw:.42,pitch:.62,fov:25})},
  {t0:3.5,t1:6.3,cam:(t,k)=>({at:[.55,.85,1],dist:lerp(9.6,8.8,ss(0,.7,k)),yaw:.5,pitch:.72,fov:26})},
  {t0:6.3,t1:8.6,cam:(t,k)=>({at:[RX-.2,FY+.72,-9.7],dist:lerp(7.4,6.9,ss(0,1,k)),yaw:PI-.32,pitch:.52,fov:34,focus:6.6,dof:.55,shadow:26})},
  {t0:8.6,t1:11.2,cam:(t,k)=>({at:[.4,.6,1.5],dist:lerp(7.4,8.6,ss(K.up,K.up+.6,t)),yaw:.62,pitch:.66,fov:27,shake:.06*ss(K.up,K.up+.08,t)*(1-lin(K.up+.2,K.up+.9,t))})},
  {t0:11.2,t1:15.2,cam:(t,k)=>({at:[0,0,lerp(3.6,5.6,ss(0,1,k))],dist:lerp(35,40,ss(0,1,k)),yaw:-.4,pitch:.72,fov:26})},
  {t0:15.2,t1:18.5,cam:t=>{const a=DW(t);return{at:[a.x+.4,.8,a.z-1.5],dist:15,yaw:-.42,pitch:.64,fov:26}}},
  {t0:18.5,t1:20.3,cam:(t,k)=>({at:[lerp(-.4,1.6,k),.6,lerp(6,9,k)],dist:18,yaw:-.5,pitch:.66,fov:26})},
  {t0:20.3,t1:22.6,cam:(t,k)=>({at:[3.75,1.95+.75*ss(21.9,22.3,t),10.4],dist:lerp(9.4,8.6,ss(0,1,k)),yaw:-.42,pitch:.46,fov:27,shake:.05*ss(K.grab,K.grab+.05,t)*(1-lin(K.grab+.2,K.grab+.7,t))})},
  {t0:22.6,t1:25,cam:(t,k)=>({at:[5.6,1.2,10.3],dist:lerp(15,25,ss(0,1,k)),yaw:-.35,pitch:lerp(.75,.92,k),fov:26})},
  {t0:25,t1:27.5,cam:(t,k)=>({at:[RX-.1,FY+.75,-9.8],dist:lerp(6.4,5.7,ss(0,.6,k)),yaw:PI-.3,pitch:.3,fov:34,focus:8,dof:.22,shadow:26})},
  {t0:27.5,t1:K.cut,cam:(t,k)=>({at:[4.6,2.1,10.2],dist:lerp(11.5,13,ss(.3,1,k)),yaw:-.6,pitch:.54,fov:27})},
  {t0:K.cut,t1:K.flash,cam:(t,k)=>({at:[.8,.2,lerp(4.2,3.2,ss(0,1,k))],dist:lerp(36,34,ss(0,1,k)),yaw:-.3,pitch:.7,fov:26})},
  {t0:K.flash,t1:K.cross,cam:t=>({at:[.2,.4,.9],dist:31,yaw:.42,pitch:.62,fov:25})},
  {t0:K.cross,t1:39.4,cam:t=>{const a=DC(t);return{at:[.75,.85,a.z-.7],dist:8.6,yaw:.38,pitch:.68,fov:27}}},
  {t0:39.4,t1:42.7,cam:(t,k)=>{const a=DC(t);return{at:[.75,.75,a.z-.3],dist:lerp(10.5,12,k),yaw:-.45,pitch:.7,fov:26}}},
  {t0:42.7,t1:44.5,cam:(t,k)=>({at:[RX+.55,FY+.86,-9.62],dist:lerp(2.7,2.3,ss(0,1,k)),yaw:PI-.45,pitch:.78,fov:28,dof:.8,shadow:20})},
  {t0:44.5,t1:47.4,cam:(t,k)=>({at:[.75,.95,-.5],dist:lerp(10.5,7.2,ss(.2,1,k)),yaw:PI-.42,pitch:.56,fov:26})},
  {t0:47.4,t1:49.4,cam:(t,k)=>({at:[RX-.35,FY+.8,-9.8],dist:lerp(4.6,4.2,ss(0,1,k)),yaw:PI-.5,pitch:.5,fov:32,focus:4.3,dof:.6,shadow:26})},
  {t0:49.4,t1:52.4,cam:t=>{const a=DC(t),u=ss(50.8,52,t);return{at:[lerp(.75,a.x,.6*u),.9,lerp(-.5,a.z,.6*u)],dist:lerp(7.6,14,u),yaw:lerp(.55,.3,u),pitch:lerp(.64,.8,u),fov:26}}},
  {t0:52.4,t1:55,cam:(t,k)=>({at:[6.7,FY+.7,-10.7],dist:5.6,yaw:PI-.42,pitch:.56,fov:32,focus:5.6,dof:.6,shadow:26})},
  {t0:55,t1:K.out,cam:(t,k)=>({at:[7.0,FY+1.12,-10.35],dist:lerp(4.5,4.9,ss(.3,.7,k)),yaw:PI-.62,pitch:.36,fov:31,focus:4.4,dof:.7,shadow:26})},
  {t0:K.out,t1:K.squeeze,cam:(t,k)=>({at:[3.5,3.05,lerp(-5,-4.4,ss(0,1,k))],dist:lerp(21,20.4,ss(0,1,k)),yaw:-.2,pitch:.36,fov:29,dof:.45,shadow:22})},
  {t0:K.squeeze,t1:K.snow,cam:(t,k)=>({at:[.4,.75,14.9],dist:8.4,yaw:.5,pitch:.6,fov:27})},
  {t0:K.snow,t1:K.win,cam:(t,k)=>({at:[.6,.7,lerp(13.6,14.6,ss(0,1,k))],dist:lerp(21,17.5,ss(0,1,k)),yaw:.2,pitch:.5,fov:28,dof:.7,shadow:24})},
  {t0:K.win,t1:73.4,cam:(t,k)=>({at:[RX-.1,FY+.95,-9.4],dist:lerp(7.4,5.4,ss(0,.8,k)),yaw:-.32,pitch:.16,fov:27,dof:.6,shadow:16})},
  {t0:73.4,t1:77,cam:(t,k)=>({at:[lerp(5.9,6.3,ss(0,.6,k)),lerp(2.75,2.8,ss(0,.6,k)),-7.5],dist:lerp(19.5,16.9,ss(0,.6,k)),yaw:-.2,pitch:.3,fov:lerp(27,23.5,ss(0,.6,k)),focus:19,dof:.3,shadow:18})},
  {t0:77,t1:K.end,cam:(t,k)=>({at:[lerp(3.2,3.35,ss(0,.6,k)),lerp(1.25,1.4,ss(0,.6,k)),7],dist:lerp(19.4,18.6,ss(0,.6,k)),yaw:-.27,pitch:.125,fov:29,focus:20,dof:.16,shadow:30})},
 ],
 texts:[
  {kind:'title',t0:.35,t1:3.2,text:'1997 年 冬\n北山机械厂 早操'},
  {kind:'bubble',t0:4.25,t1:5.3,text:'老周？',at:()=>L.dad,dx:.5},
  {kind:'bubble',t0:15.5,t1:16.9,text:'妞妞！',at:()=>L.dad,dx:.5},
  {kind:'bubble',t0:25.35,t1:26.35,text:'爸！',at:()=>L.girl,dx:.6,size:1.05},
  {kind:'bubble',t0:28.9,t1:30,text:'？',at:()=>L.dad,dx:.5},
  {kind:'title',t0:K.flash+.05,t1:K.cross-.05,text:'每天\n早上八点'},
  {kind:'bubble',t0:K.count1,t1:K.count1+.95,text:'一！二！',at:()=>L.girl,dx:.45},
  {kind:'bubble',t0:49.5,t1:50.7,text:'三！四！',at:()=>[HORN.x,HORN.y,HORN.z],dx:.2,edge:1},
  {kind:'bubble',t0:K.count2+.1,t1:K.count2+1.6,text:'我来数。',at:()=>L.dad,dx:-.5},
  {kind:'bubble',t0:60.5,t1:62.4,text:'二 二 三 四',at:()=>L.dad,dx:-.45},
  {kind:'title',t0:K.snow+.1,t1:K.snow+1.7,text:'三天后'},
  {kind:'bubble',t0:68.1,t1:69.4,text:'谁在喊操？',at:()=>L.ask,dx:.4},
  {kind:'bubble',t0:69.6,t1:70.85,text:'我爸。',at:()=>L.girl,dx:-.5},
  {kind:'bubble',t0:71.45,t1:73.3,text:'五 六 七 八',at:()=>L.dad,dx:.5},
 ],
 fx:t=>{const f=(a,d)=>t>=a?Math.max(0,1-(t-a)/d):0;const w=Math.max(f(K.flash,.16),f(K.flash+.8,.16),f(K.flash+1.6,.16),f(K.cross,.2));return{fade:Math.max(lin(K.snow-.28,K.snow-.02,t)*(t<K.snow?1:0),t>=K.snow?1-lin(K.snow,K.snow+.35,t):0,lin(K.end-1.2,K.end-.2,t)),tint:[1,.97,.9,w*.85]}},
 build(st){const s=st.scene,r=rng(41);
  s.add(Q.ground(46,28,{cz:1.5}),Q.ground(120,10.6,{kind:'road',cz:20.2,y:-.02,seed:8}),Q.ground(120,14,{cz:32,y:.01,seed:12}),Q.ground(120,30,{cz:-27,y:-.01,seed:15}));
  // 白点：每个人站的位置
  Q.inst(new THREE.CylinderGeometry(.1,.1,.012,14),Q.mat('#e8e2d4',{roughness:.9}),SL.map(q=>({x:q.x,y:.008,z:q.z})),s).castShadow=false;
  // 四周的房子
  for(const[x,z,ro,o]of[[-14.3,.5,PI/2,{w:23,h:5,d:5,wins:8,flat:true,awn:null,sign:'北山机械厂',door:true}],[14.3,.5,-PI/2,{w:23,h:4.4,d:5,wins:8,awn:'#7f8b74'}],[-7.6,-13,0,{w:9.6,h:3.6,wins:3,door:true,sign:'食堂'}],[-15,30,PI,{w:12,wins:4}],[1,30.5,PI,{w:13,wins:4}],[17,30,PI,{w:11,wins:4}]]){const g=Q.house(o);g.position.set(x,0,z);g.rotation.y=ro;s.add(g)}
  const ch=Q.cyl(.75,1.15,17,Q.brick(),-17.5,8.5,-15,s,20);for(const y of[13.6,15.4])Q.cyl(.92,.96,.5,'#d8d2c4',-17.5,y,-15,s,20);
  this.smoke=[...Array(14)].map((_,i)=>{const m=new THREE.Mesh(new THREE.IcosahedronGeometry(1,2),new THREE.MeshStandardMaterial({color:'#d9d4cc',transparent:true,opacity:.5,roughness:1,depthWrite:false}));s.add(m);return m});
  // 广播楼：下面车库，上面广播室
  const bk=Q.brick(),G=new THREE.Group();s.add(G);const bx=(w,h,d,x,y,z,p=G,m=bk)=>Q.mesh(Q.uvBox(w,h,d,1.6),m,x,y,z,p);
  bx(12,3.3,5.4,7,1.65,-11.3);Q.box(12.3,.2,5.7,'#988f83',7,3.4,-11.3,G);for(const x of[3.2,7,10.8]){Q.box(2.7,2.5,.1,'#56705f',x,1.25,-8.57,G);for(let i=0;i<5;i++)Q.box(.04,2.4,.04,'#3f5548',x-1.1+i*.55,1.25,-8.5,G);Q.box(2.95,.2,.2,'#a79d90',x,2.62,-8.52,G)}
  const y0=FY,H=2.55;bx(5.6,.85,.18,RX,y0+.425,-9);bx(5.6,H-2.25,.18,RX,y0+2.25+(H-2.25)/2,-9);for(const q of[-1,1])bx(1.3,1.4,.18,RX+q*2.15,y0+1.55,-9);
  bx(.18,H,4.4,RX+2.8,y0+H/2,-11.1);bx(.18,H,2.2,RX-2.8,y0+H/2,-10.0);bx(.18,H,1.1,RX-2.8,y0+H/2,-12.75);bx(.18,.4,1.1,RX-2.8,y0+H-.2,-11.65);
  Q.box(3.1,.09,.36,'#b0a698',RX,y0+.88,-8.92,G);for(const q of[-1,1]){const w=Q.box(.06,1.34,.05,'#4c6655',RX+q*1.52,y0+1.55,-8.9,G);const sh=new THREE.Group();sh.position.set(RX+q*1.52,y0+1.55,-8.88);for(const e of[0,.72])Q.box(.05,1.34,.04,'#4c6655',q*e,0,0,sh);for(const e of[-.65,0,.65])Q.box(.76,.05,.04,'#4c6655',q*.36,e,0,sh);const gl=Q.box(.7,1.3,.012,new THREE.MeshStandardMaterial({color:'#9fc0c8',transparent:true,opacity:.28,roughness:.1,metalness:.3}),q*.36,0,0,sh);gl.castShadow=false;sh.rotation.y=-q*1.05;G.add(sh)}
  Q.box(5.5,.05,4.3,'#8a6b4c',RX,y0+.02,-11.1,G);
  this.cap=new THREE.Group();s.add(this.cap);Q.box(6.1,.16,4.9,'#8d857b',RX,y0+H+.08,-11.1,this.cap);bx(5.6,H,.18,RX,y0+H/2,-13.3,this.cap);
  const sg=Q.board('广播室',1.7,.5,RX-1.95,y0+2.0,-8.86);G.add(sg);
  // 楼梯
  for(let i=0;i<15;i++)Q.box(.36,.1,1.1,'#9a9084',-3.2+i*.31,.18+i*.235,-9.75,G);for(const z of[-10.25,-9.25]){for(let i=0;i<8;i++)Q.box(.04,.95,.04,'#6f7a72',-3.1+i*.62,.65+i*.47,z,G);const a=Q.box(5.35,.05,.05,'#6f7a72',-.95,2.75,z,G);a.rotation.z=Math.atan2(.235,.31)}
  for(let i=0;i<7;i++)Q.box(.04,.9,.04,'#6f7a72',1.1+i*.62,FY+.45,-8.7,G);Q.box(3.8,.05,.05,'#6f7a72',2.95,FY+.9,-8.7,G);
  // 广播室里：桌子、录音机、功放、话筒、椅子、奖状
  Q.box(2.9,.06,.72,'#9a7348',RX,y0+.78,-9.5,G);for(const x of[-1.35,1.35])for(const z of[-.28,.28])Q.box(.07,.76,.07,'#7a5836',RX+x,y0+.38,-9.5+z,G);
  const dk=new THREE.Group();dk.position.set(RX+.55,y0+.81,-9.52);G.add(dk);Q.box(.78,.13,.5,'#4a4f55',0,.065,0,dk);Q.box(.74,.012,.46,mat2('#b9bcbc'),0,.136,0,dk);this.reel=[-1,1].map(q=>{const o=new THREE.Group();o.position.set(q*.19,.16,.03);Q.cyl(.165,.165,.014,mat2('#d9dadb'),0,0,0,o,28);for(let i=0;i<3;i++){const m=Q.cyl(.043,.043,.018,'#2b2622',C(i*2.094)*.095,.001,S(i*2.094)*.095,o,14)}Q.cyl(.026,.026,.05,'#22201e',0,.01,0,o,12);o.tape=Q.cyl(.12,.12,.022,'#4a2d1d',0,.012,0,o,26);dk.add(o);return o});
  this.btn=Q.box(.075,.035,.055,'#c33227',-.02,.155,-.18,dk);for(const x of[-.24,-.13,.1,.21])Q.box(.06,.02,.05,'#e6e2d6',x,.147,-.18,dk);
  this.loose=Q.mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[.19,.17,.03],[.12,.3,-.05],[.0,.2,.1],[-.1,.33,-.02],[-.22,.18,-.12],[-.34,.26,.06],[-.42,.1,.16],[-.5,.02,.05]].map(q=>V(...q))),50,.006,4),'#5a3420',0,0,0,dk);
  Q.box(.5,.34,.4,'#5a6066',RX+1.18,y0+.98,-9.48,G);this.lamp=Q.mesh(new THREE.SphereGeometry(.032,12,8),new THREE.MeshBasicMaterial({color:'#fff'}),RX+1.05,y0+1.17,-9.6,G);Q.mesh(new THREE.SphereGeometry(.02,8,6),'#d8c27a',RX+1.25,y0+1.16,-9.6,G);
  Q.cyl(.09,.1,.03,'#2d2f31',RX-.5,y0+.82,-9.42,G);const nk=Q.cyl(.012,.012,.34,mat2('#8f9496'),RX-.5,y0+.99,-9.47,G,8);nk.rotation.x=-.3;Q.mesh(new THREE.SphereGeometry(.045,12,9),'#26282a',RX-.5,y0+1.16,-9.53,G).scale.y=1.35;this.mic=[RX-.5,y0+1.1,-9.55];
  Q.box(.42,.05,.42,'#7a5836',RX-1.5,y0+.46,-10.5,G);for(const a of[-.17,.17])for(const b of[-.17,.17])Q.box(.045,.45,.045,'#6a4a2e',RX-1.5+a,y0+.23,-10.5+b,G);Q.box(.42,.5,.04,'#7a5836',RX-1.5,y0+.75,-10.3,G);
  Q.box(.05,1.7,1.5,'#7c5f42',RX+2.6,y0+.85,-11.6,G);for(let i=0;i<4;i++)for(let j=0;j<8;j++)Q.box(.2,.24,.1,['#8c3b32','#3f5f7a','#b59a5b','#56705f'][(i*3+j)%4],RX+2.5,y0+.28+i*.4,-12.2+j*.16,G);
  for(let i=0;i<3;i++)Q.box(.02,.42,.58,i%2?'#d9b64c':'#c9523f',RX-2.69,y0+1.6,-9.55-i*.0-.0+i*-.0,G).visible=i===0;
  this.room=new THREE.PointLight('#ffb765',0,9,1.6);this.room.position.set(RX,y0+2.1,-11);s.add(this.room);
  // 大喇叭
  const pl=Q.pole(7,true);pl.position.set(-4.6,0,-7.3);pl.rotation.y=.5;s.add(pl);const p2=Q.pole(6.5,false);p2.position.set(12.6,0,16.6);const p3=Q.pole(6.5,false);p3.position.set(-22,0,16.6);s.add(p2,p3);for(const o of[-.5,.5])0;Q.wire([-4.6,6.4,-7.3],[4.8,6,-9],.3,s);
  this.rings=[...Array(8)].map(()=>{const m=new THREE.Mesh(new THREE.RingGeometry(.89,1,64),new THREE.MeshBasicMaterial({color:'#fff4d2',transparent:true,depthWrite:false,side:THREE.DoubleSide,fog:false}));s.add(m);return m});
  // 院墙和铁门（中间留一道小孩能过的缝）
  Q.wall(-17,-3.1,15,1.9,s);Q.wall(3.1,17,15,1.9,s);for(const x of[-3.1,3.1])Q.mesh(Q.uvBox(.6,2.7,.6,1.6),bk,x,1.35,15,s);
  this.leaf=[-1,1].map(q=>{const o=new THREE.Group();o.position.set(q*2.78,0,15);const W=2.56,m='#4d5a52';for(const y of[.25,1.25,2.2])Q.box(W,.06,.05,m,-q*W/2,y,0,o);for(let i=0;i<=12;i++)Q.box(.035,2.25,.035,m,-q*W*i/12,1.2,0,o);s.add(o);return o});
  this.chain=Q.mesh(new THREE.TorusGeometry(.17,.02,6,20),mat2('#8f9496'),0,1.52,15,s);this.chain.scale.set(1.7,.42,1);for(const q of[-1,1]){const c=Q.mesh(new THREE.TorusGeometry(.06,.016,6,12),mat2('#8f9496'),q*.12,-.1,.02,this.chain);c.rotation.y=q*.7}Q.box(.1,.26,.05,'#b08c3a',0,-.42,.03,this.chain);
  // 卡车
  this.truck=truck('#3f6b8c');this.truck.position.set(TR.x,0,TR.z);this.truck.rotation.y=-PI/2;s.add(this.truck);
  this.jeep=truck('#59663f',true);this.jeep.position.set(7.6,0,20.4);this.jeep.rotation.y=-PI/2;s.add(this.jeep);
  // 两边的过道堵着：木箱、油桶、煤堆。只能从队伍中间穿
  const cr2=[],dr=[];for(const q of[-1,1])for(let z=-6.4;z<8;z+=1.06){if(r()<.3){dr.push({x:q*(10.75+r()*.3),y:.45,z,c:['#5b6f7a','#8a4a35','#6d7355'][r()*3|0]},{x:q*(10.1+r()*.1),y:.45,z:z+.2,c:'#5b6f7a'});continue}const n=1+(r()*2.4|0);for(let k=0;k<n;k++)cr2.push({x:q*(10.6+r()*.25),y:.4+k*.8,z:z+(r()-.5)*.1,ry:(r()-.5)*.25,s:[1.1,.78,.92],c:['#a5794a','#946b40','#b28a58'][r()*3|0]})}
  Q.inst(new THREE.BoxGeometry(1,1,1),Q.mat('#ffffff',{roughness:.9}),cr2,s);Q.inst(new THREE.CylinderGeometry(.3,.3,.9,16),Q.mat('#ffffff',{roughness:.5,metalness:.25}),dr,s);
  const co=[];for(let i=0;i<420;i++){const a=r()*6.28,R=Math.sqrt(r())*1.9;co.push({x:-9+C(a)*R,y:Math.max(0,(1.9-R)*.55)+r()*.08,z:11.6+S(a)*R*.95,rx:r()*3,ry:r()*3,s:.13+r()*.16,c:['#26242a','#312e33','#1d1c20'][r()*3|0]})}Q.inst(new THREE.IcosahedronGeometry(1,0),Q.mat('#ffffff',{roughness:.6}),co,s);
  Q.trees([[-11.6,-9.6,4.6],[-15,18,5],[12,-15.6,5.2],[-1.5,-16.6,5.5],[16.5,17.6,5],[-24,24,5.4],[-6,26,5],[9,26,5.4],[24,25,5]].map(q=>({x:q[0],z:q[1],h:q[2],n:240})),s);
  L.lit=Q.litter(150,-9,9,-5,14,5,s);
  // 雪
  this.snow=snowField(s,r);
  /* ───── 人 ───── */
  people=new People(s,190,Q.clothBump());window.__people=[people];
  ag=SL.filter(q=>!(q.c===6&&q.r===5)&&!(q.c===7&&q.r===4)).map((q,i)=>{const d=Math.hypot(q.x-LZ.x,q.z-LZ.z),old=q.c===6&&q.r===4;return{x:q.x,z:q.z,yaw:PI,sx:q.x,sz:q.z,c:q.c,r:q.r,d,old,q:r(),w:r(),lag:r()*.1,run:3.6+r()*1.3,gx:(r()-.5)*4.4,dir:r()<.5?-1:1,lane:18.4+r()*3.6,s:r()*9,id:i}});
  L.old=ag.findIndex(a=>a.old);
  // 谁会倒：越靠中间越早；边上的大多跑掉
  const o=ag.filter(a=>!a.old).map(a=>[a.d*(.55+a.q*.9)+(Math.abs(a.sx)>6?5:0),a]).sort((a,b)=>a[0]-b[0]);o.forEach(([,a],k)=>{a.conv=k<70?10.85+Math.pow(k/70,.85)*2.9:1e9;});ag[L.old].conv=-1;L.vic=ag.findIndex(a=>a.c===5&&a.r===4);ag[L.vic].conv=10.5;
  // 围车的位置：绕车三圈
  const rg=[];for(const[e,n]of[[.62,25],[1.25,28],[1.9,30]]){const hx=3.25+e,hz=1.1+e,per=4*(hx+hz);for(let i=0;i<n;i++){let u=(i+.5)/n*per;let x,z;if(u<2*hx){x=-hx+u;z=-hz}else if((u-=2*hx)<2*hz){x=hx;z=-hz+u}else if((u-=2*hz)<2*hx){x=hx-u;z=hz}else{u-=2*hx;x=-hx;z=hz-u}rg.push([TR.x+x,Math.min(TR.z+z,14.45)])}}
  const zs=ag.filter(a=>a.conv<1e8);zs.sort((a,b)=>a.conv-b.conv).forEach((a,i)=>a.tr=rg[i%rg.length]);ag[L.old].tr=[2.55,9.75];L.zn=zs.length;
  const cS=[{x0:-17,x1:-3.1,z0:14.7,z1:15.3},{x0:3.1,x1:17,z0:14.7,z1:15.3},{x0:3.2,x1:9.6,z0:9.4,z1:11.6},{x0:-12,x1:-9.95,z0:-7,z1:8.4},{x0:9.95,x1:12,z0:-7,z1:8.4},{x0:-3.4,x1:13,z0:-14,z1:-8.4},{x:-9,z:11.6,r:1.8},{x:-4.6,z:-7.3,r:.2}];
  crowd=simCrowd({agents:ag.map(a=>({...a})),T:42,gap:.6,blocks:cS,movers:t=>t>9.7&&t<20.8?[{x:DW(t).x,z:DW(t).z,r:t<10.9?.85:t<12.6?.35:t<15.4?.7:t<19.6?1.9:lerp(1.9,.5,lin(19.6,20.8,t))}]:[],brain:(p,t,i)=>{const a=ag[i];
    const st0=10.5+a.d*.07+a.w*.2,home={gx:a.sx,gz:a.sz,v:0,face:PI};
    if(i===L.vic&&t>=5.5&&t<a.conv)return{gx:-1.15,gz:2.05,v:1.6,face:Math.atan2(1.15,-.3)};
    if(a.old){if(t<K.up+.3)return{fix:1};if(t<10.9)return{gx:-1.0,gz:1.95,v:4}}
    else if(t<a.conv){
      if(t<5.55||(t<st0&&a.d>4.4))return a.d<1.6&&t>4.9&&t<5.6?home:{fix:1};
      if(t<st0){let q=Math.atan2(p.x-LZ.x,p.z-LZ.z-.9)-.6;q=Math.atan2(S(q),C(q));if(Math.abs(q)<1.05)q=q<0?-1.05-a.w*.3:1.05+a.w*.3;q+=.6;const R=1.9+a.q*1.5;return{gx:LZ.x+S(q)*R,gz:LZ.z+.9+C(q)*R,v:1.5,face:Math.atan2(LZ.x-p.x,LZ.z+.9-p.z)}}
      if(p.z<15.4){const nr=p.z>12;return{gx:nr?clamp(p.x,-2.2,2.2)*.8:a.gx,gz:nr?17:13,v:a.run}}return{gx:a.dir*60,gz:a.lane,v:a.run}}
    if(!a.old&&t<a.conv+1.9)return{gx:p.x,gz:p.z,v:0};
    if(t<K.heed+a.w*.5){const D=t<20.6?DW(t):null;if(D){if(t<17.2)return{gx:(a.q-.5)*11,gz:t<15?-1+a.w*4.5:lerp(-1+a.w*4.5,2.2+a.w*2.5,lin(15,17.2,t)),v:1+a.q*.7};const ex=p.x-D.x,ez=p.z-D.z,far=Math.hypot(ex,ez)||1,k=clamp(far/9),R=t<20.5?1.9+a.w*1.6:.9;return{gx:D.x+ex/far*R+(a.q-.5)*5*k,gz:Math.min(D.z+ez/far*R+(a.w-.5)*3*k,14.2),v:t<18.9?1.2+a.q*.6:t<19.6?1.7+a.q*.6:t<20.8?2.1+a.q*.7:2.7+a.q*1.2}}const f=Math.atan2(TR.x-p.x,TR.z-p.z);return{gx:a.tr[0],gz:a.tr[1],v:3.1+a.q*.8,face:Math.abs(p.x-TR.x)<3?(p.z>TR.z?PI:0):f}}
    if(t<29+a.q*.6)return{gx:p.x,gz:p.z,v:0,face:Math.atan2(HORN.x-p.x,HORN.z-p.z)};
    const e=Math.hypot(a.sx-p.x,a.sz-p.z);return{gx:a.sx,gz:a.sz,v:e<.12?0:2.1+a.q*.4,face:PI}}});
  window.__film={ag,crowd,L,DW,DC}},
 update(t,sh,st){st.aim(sh,t);const i=this.shots.indexOf(sh),room=[2,9,15,17,19,20].includes(i),flash=i===12,snow=t>=K.snow;
  /* 光 */
  const set=(a,I,sky,gd,hI,fog,ex)=>{st.sun.color.set(a);st.sun.intensity=I;st.hemi.color.set(sky);st.hemi.groundColor.set(gd);st.hemi.intensity=hI;st.scene.fog.color.set(fog);st.scene.background.set(fog);st.mP.uniforms.ex.value=ex};
  const fl=flash?Math.floor((t-K.flash)/.8001):-1;
  if(fl===0)set('#fff0d0',3.6,'#bfe0c8','#8a8a66',1.9,'#c3ccb6',.86);else if(fl===1)set('#fffaf0',5.6,'#a9cdf0','#9a8a74',1.5,'#c9ccc6',.86);else if(fl===2)set('#ffb464',4.6,'#c9b49a','#8a6a50',1.2,'#cbb394',.84);
  else if(snow)set('#ffe2c4',2.7,'#b4c8e2','#a9adb8',1.75,'#c3ccd8',.8);else if(room)set('#ffd8a6',3.7,'#a9c3dd','#8a7466',1.7,'#c3b9ac',.86);else set('#ffd8a6',4.2,'#a9c3dd','#8a7466',1.35,'#c3b9ac',.82);
  this.cap.visible=!room;this.room.intensity=snow?26:room?3:7;
  this.snow.show(snow,t);L.lit.visible=t>12.5&&!flash&&!snow;
  /* 播没播：喇叭圈、转盘、灯 */
  const on=t<K.stop||(t>=K.play&&t<K.snap),mic=(t>=K.count1&&t<K.count1+4.1)||t>=K.count2;
  let n=0;for(let b=Math.floor(t/.5);b>Math.floor(t/.5)-3&&n<8;b--){if(!beatOn(b)&&!flash)continue;const u=(t-b*.5)/1.25;if(u<0||u>=1)continue;const m=this.rings[n++];m.visible=true;m.position.copy(HORN);m.quaternion.copy(st.cam.quaternion);m.scale.setScalar(.5+u*4.4);m.material.opacity=(1-u)*(1-u)*.85}for(;n<8;n++)this.rings[n].visible=false;
  const spin=t<K.stop?t:t<K.play?K.stop:t<K.snap?K.stop+t-K.play:K.stop+K.snap-K.play+(1-Math.exp(-(t-K.snap)*2.2))*1.6,left=t<K.play?.6:clamp(1-(t-K.play)/(K.snap-K.play))*.6;
  this.reel.forEach((o,q)=>{o.rotation.y=-spin*(q?3.2:4.2);const R=q?.055+.1*Math.sqrt(1-left):.055+.1*Math.sqrt(left);o.tape.scale.set(R/.12,1,R/.12)});
  this.loose.visible=t>=K.snap&&!flash;this.loose.scale.set(1,ss(K.snap,K.snap+.12,t)*(1+.12*S(t*18)*Math.exp(-(t-K.snap)*2)),1);
  this.lamp.material.color.set(on||mic?'#59ff6a':'#ff3a2a').multiplyScalar(on||mic?2.2:3);this.btn.position.y=.155-.02*(t>K.play?1:0);
  this.smoke.forEach((m,q)=>{const u=((t*.045+q/14)%1);m.position.set(-17.5+u*u*9+S(q)*.4,17+u*9,-15-u*3);m.scale.setScalar(.7+u*2.6);m.material.opacity=.42*(1-u)*ss(0,.08,u)});
  /* 铁门 */
  const g=flash||t<K.gateShut?1:1-ss(K.gateShut,K.gateShut+.9,t);this.leaf[0].rotation.y=-g*1.62+(1-g)*.0;this.leaf[1].rotation.y=g*1.62;const rat=t>K.squeeze&&t<K.snow?S(t*40)*.012*ss(65,65.2,t)*(1-lin(65.6,66.2,t)):0;this.leaf[0].rotation.y+=rat;this.chain.visible=g<.02;this.jeep.visible=snow;
  /* 群演 */
  L.hand=t>K.grab-.12&&t<K.grab+.78?[3.24+S(t*27)*.03,1.84+S(t*27)*.015,10.55]:null;
  people.begin();const T=tc(t),ex=EX(t),grid=t>=K.flash&&!flash,
   halt=ss(K.snap+.05,K.snap+.6,t)*(1-ss(K.count1+.15,K.count1+.4,t))+ss(K.hold,K.hold+.5,t)*(1-ss(K.count2+.05,K.count2+.35,t));
  const dadAt=t<20.75?DW(t):t>=K.cross&&t<53?DC(t):{x:TR.x,z:TR.z};
  const work=(a,o={})=>look(a.id+20,{shirt:BLUE[a.id*7%7|0],pants:'#2f3a4a',item:null,style:['hair','cap','hair','bun','hair'][a.id%5],hat:'#4a5a70',skin:undefined,...o});
  ag.forEach((a,k)=>{
    let l=work(a);if(l.skin===undefined)delete l.skin;l={...look(a.id+20),...l};if(a.old)l=OLD;
    if(flash){const sm=fl===1?{shirt:['#dcd9cf','#e6e3da','#cfd3d2'][a.id%3],sleeve:false}:fl===0?{shirt:['#7390a8','#829bb0','#6a87a0'][a.id%3]}:{shirt:['#7a6a58','#6f6350','#5f6a70'][a.id%3]};people.put({...l,...sm},EX(t-a.lag*.5),{x:a.sx,z:a.sz,yaw:PI});return}
    const inf=t>=(a.old?K.up-.1:a.conv+1.1);
    if(snow){if(!inf)return;people.put({...zom(l),snow:1},pose({...ex,tilt:S(a.s*7)*.3,head:ex.head+.12}),{x:a.sx,z:a.sz,yaw:PI});return}
    if(grid){if(!inf)return;const zl=zom(l);let p=pose({...ex,tilt:S(a.s*7)*.32,head:ex.head+.1});
      if(halt>0){const w=t>K.hold-.5?{x:RX,z:-9}:{x:dadAt.x,z:dadAt.z},dx=w.x-a.sx,dz=w.z-a.sz,ya=Math.atan2(dx,dz),rl=Math.atan2(S(ya-PI),C(ya-PI)),far=Math.hypot(dx,dz);const h1=t>K.hold-.5?ss(K.hold+.25,K.hold+.75,t):ss(K.turn+a.w*.25,K.turn+.4+a.w*.25,t);
        let q=mix(pose({aL:[.05,.1,.2],aR:[.05,.12,.25],lean:.06,head:.32,tilt:S(a.s*7)*.35}),pose({aL:[.05,.1,.2],aR:[.05,.12,.25],lean:.1,head:-.05,turn:clamp(rl,-1.35,1.35),twist:clamp(rl,-1.6,1.6)*.32,tilt:S(a.s*7)*.35}),h1);
        // 静下来以后，近的几个开始伸手
        const rc=t<K.hold-.5?ss(46.5+far*.06,47.3+far*.06,t)*(1-ss(K.count1+.1,K.count1+.35,t)):0;let yw=PI;if(rc>0&&far<3.6){yw=lerpA(PI,ya,rc);q=mix(q,pose({lean:.34,head:-.2,aL:[1.55,.06,.15],aR:[1.4,.08,.2],lL:[.35,.05,.25],lR:[-.25,.05,.2],tilt:.2}),rc)}
        p=mix(p,q,halt);people.put(zl,p,{x:a.sx,z:a.sz,yaw:lerpA(PI,yw,halt)});return}
      people.put(zl,p,{x:a.sx,z:a.sz,yaw:PI});return}
    // 老周：倒下、抽、扑
    if(a.old&&t<K.up+.3){const f=hit(K.fall,K.fall+.5,t),u=ss(K.up-.05,K.up+.3,t),tk=(x,d=.06)=>ss(x,x+d,t)*(1-ss(x+d,x+2.2*d,t)),j=tk(8.95)+tk(9.3)+tk(9.42);
      let p=mix(pose({head:.55,lean:.14,side:S(t*1.7)*.07,tilt:.22,aL:[.02,.07,.06],aR:[.02,.07,.06]}),{...P.back(),aL:[.1+j*.6,.55,.2+j],aR:[.2+j*.3,.45,.4],up:j*.03,head:j*.3},f);p=mix(p,P.lunge(),u);const dd=Math.max(0,t-K.up)*1.6;people.put(inf?zom(OLD):OLD,p,{x:LZ.x+dd*.3,z:LZ.z+dd*.5+f*.0,yaw:lerpA(PI,.7,ss(K.up,K.up+.25,t))});return}
    if(a.old&&t>=20.6&&t<K.cut&&i!==6){ // 抓住他胳膊的就是老周
      const hx=2.9,hz=10.66,D=L.hand,gr=ss(K.grab-.18,K.grab,t)*(1-ss(K.grab+.62,K.grab+.72,t));const hd=t>K.heed+.2?1:0;const p=hd?mix(pose({lean:.15,head:-.4,aL:[2.3,.15,.2],aR:[2.2,.15,.2]}),pose({head:.05,turn:.5,aL:[.05,.12,.2],aR:[.05,.12,.2],tilt:.3}),ss(K.heed+.2,K.heed+.8,t)):pose({lean:.22,side:S(t*5)*.06,head:-.5,aL:[2.5+S(t*9)*.15,.12,.15],aR:[2.4-S(t*8)*.15,.12,.2],up:.02});
      if(t<29.4){people.put(zom(OLD),p,{x:hx,z:hz,yaw:1.35},gr>.4&&D?{hR:D}:{});return}}
    const c=crowd.at(k,T);if(t>=K.cut){const e=Math.hypot(c.x-a.sx,c.z-a.sz);c.arr=1-ss(.15,.7,e)}
    if(!inf&&t<a.conv){ // 还是人
      if(t>19.9||c.z>40||Math.abs(c.x)>34)return;let p;
      if(c.v>2)p=(k%5===0)?P.scare(t+k,phase(c.dist)):P.run(phase(c.dist)+k);
      else{const near=a.d<4.6,q=ss((near?5.5:7.35)+a.w*.35,(near?5.9:7.8)+a.w*.35,t);p=mix(EX(t-a.lag),mix(P.stand(t,a.s),pose({lean:.14,head:.22,turn:clamp(Math.atan2(S(Math.atan2(LZ.x-c.x,LZ.z+1-c.z)-c.yaw),C(Math.atan2(LZ.x-c.x,LZ.z+1-c.z)-c.yaw)),-1.2,1.2)*.8}),.75),q);if(c.v>.25)p=mix(p,P.walk(phase(c.dist,'walk')+k),clamp(c.v/.9));if(c.v>.9)p=mix(p,P.run(phase(c.dist)+k),clamp((c.v-.9)/1.1))}
      if(k===L.vic&&t>K.up)p=mix(p,pose({lean:-.2,aL:[1.9,.3,1],aR:[1.9,.3,1],lL:[.35,.1,.3],lR:[-.25,.1,.2]}),ss(K.up+.15,K.up+.4,t));
      people.put(l,p,c);return}
    const u=t-a.conv; // 被扑倒 → 爬起来
    if(!a.old&&u<1.95){const f=hit(0,.34,u),vb=k===L.vic,e=ss(1.35,1.9,u),j=ss(.9,.95,u)*(1-ss(1,1.08,u));people.put(u>1?zom(l):l,mix(mix(vb?pose({lean:-.2,aL:[1.9,.3,1],aR:[1.9,.3,1]}):P.run(phase(c.dist)+k),vb?{...P.back(),aL:[1.7,.3,.9],aR:[1.5,.4,.9]}:{...P.prone(),tilt:j*.4,up:j*.04},f),P.lunge(),e*(1-.0)),c);return}
    const zl=zom(l);let p;
    if(T<K.heed+.4){const near=t>20.6&&c.v<.6;p=near?pose({lean:.2+S(t*3+a.s)*.05,side:S(t*4+a.s)*.08,head:-.45,tilt:S(a.s*7)*.3,aL:[2.3+S(t*7+a.s)*.28,.12,.25],aR:[2.2+C(t*6+a.s)*.28,.12,.3]}):mix(pose({lean:.3,head:-.2,aL:[1.5,.1,.3],aR:[1.3,.1,.4],tilt:S(a.s*7)*.35}),P.stiff(phase(c.dist)+k,a.s),ss(.3,1.4,c.v));
      const q=ss(K.heed+a.w*.4-.15,K.heed+a.w*.4+.45,t);if(q>0)p=mix(p,pose({head:-.08,aL:[.04,.1,.15],aR:[.04,.1,.15],tilt:S(a.s*7)*.35}),q)}
    else{p=mix(pose({head:-.02,aL:[.04,.1,.15],aR:[.04,.1,.15],tilt:S(a.s*7)*.35}),P.walk(phase(c.dist,'walk')+k),clamp(c.v/1.1));if(c.arr)p=mix(p,pose({...ex,tilt:S(a.s*7)*.32,head:ex.head+.1}),c.arr*ss(31,31.6,t+a.w*.4))}
    if(c.arr===1||(c.arr>0&&t>32.5)){c.x=lerp(c.x,a.sx,c.arr);c.z=lerp(c.z,a.sz,c.arr);c.yaw=lerpA(c.yaw,PI,c.arr)}
    people.put(zl,p,c)});
  /* ───── 爸爸 ───── */
  let h,bit=t>=K.grab+.7&&!flash,dl=bit?{...DAD,skinL:GREY,sleeveL:false}:DAD;L.dad=null;
  const inWin=t>=K.count2; // 站在话筒前
  if(flash)people.put({...DAD,...(fl===1?{sleeve:false}:{})},EX(t-.03),{x:DAD0.x,z:DAD0.z,yaw:PI});
  else if(t<K.climb){const w=DW(t);let p=gait(w,t,2),ik={},ya=w.yaw;
    if(t<3.75){p=EX(t-.03);ya=PI}else if(t<K.fall+.15){ya=lerpA(PI,-PI/2-.15,ss(3.75,4.15,t));const q=ss(4.1,4.35,t)*(1-ss(K.fall-.05,K.fall+.1,t));p=mix(p,pose({lean:.12,head:.1}),.8);if(q>.02){const a=[LZ.x+.2,1.36+S(t*18)*.02,LZ.z+.02];const b=[w.x-.15,.95,w.z-.1];ik.hR=[lerp(b[0],a[0],q),lerp(b[1],a[1],q),lerp(b[2],a[2],q)]}}
    else if(t<9.74){ya=lerpA(-PI/2,-PI/2-.35,ss(5.4,5.8,t));p=mix(p,pose({lean:.62,head:.25,aL:[1.1,.1,.35],aR:[1,.1,.4],lL:[1.35,.12,2.35],lR:[.1,.1,1.75]}),ss(5.7,6.2,t))}
    else if(t<10.55){const f=ss(9.74,10,t)*(1-ss(10.25,10.55,t));ya=lerpA(-PI/2-.35,-1.1,ss(9.74,9.9,t));p=mix(pose({lean:-.15,aL:[1.9,.4,.8],aR:[1.9,.4,.8],lL:[.5,.1,.6],lR:[-.3,.1,.3]}),pose({lean:-.5,aL:[1.5,.5,.7],aR:[1.6,.4,.8],lL:[1.2,.2,1.1],lR:[.7,.2,1.6]}),f)}
    else if(t>14.6&&t<15.45)ya=lerpA(w.yaw,PI-.5,ss(14.5,14.9,t));else if(t>18.05&&t<18.55)p=pose({lean:-.2,aL:[1.2,.5,.6],aR:[1.2,.5,.6],lL:[.45,.1,.4],lR:[-.3,.1,.3],head:-.1});
    h=people.put(DAD,p,{...w,yaw:ya},ik)}
  else if(t<K.cross&&t>=K.climb){ // 上车头 → 车顶
    const a=ss(K.climb,K.climb+.4,t),b=ss(22.02,22.35,t),x=lerp(lerp(2.35,3.75,a),4.75,b),y=lerp(lerp(0,1.27,a),ROOFY,b)+S(a*PI)*.25+S(b*PI)*.18,z=lerp(10.3,10.35,a);
    const gq=ss(K.grab-.12,K.grab+.02,t)*(1-ss(K.grab+.62,K.grab+.78,t));let ya=lerpA(1.35,t>22?1.35-ss(22.4,23,t)*2.6+S(t*1.3)*.5:-1.7,ss(K.climb+.9,K.climb+1.1,t));
    ya=lerpA(1.5,-1.45,ss(K.grab-.15,K.grab+.1,t)*(1-ss(21.95,22.1,t)));if(t>22.35)ya=lerpA(1.5,1.35-ss(22.5,23,t)*2.6+S(t*1.3)*.4,ss(22.35,22.6,t));
    let p=mix(P.run(phase(t*3)),pose({lean:.6,head:-.2,aL:[1.3,.2,.8],aR:[1.3,.2,.8],lL:[1.35,.14,2.1],lR:[.35,.12,1.6]}),ss(K.climb+.1,K.climb+.4,t));
    p=mix(p,P.stand(t,2),b);let ik={};
    if(gq>0){p=mix(p,pose({lean:.16,head:.2,side:-.06,aL:[1.3,.1,.1],aR:[-.5,.9,.5],lL:[1.35,.16,1.5],lR:[.95,.2,1.9]}),gq);if(gq>.35&&L.hand)ik.hL=L.hand}
    if(t>22.4){const k=ss(22.4,22.7,t),sc=1-ss(K.heed+.3,K.heed+1,t);p=mix(p,pose({lean:.3,head:.38*sc,aL:[.9,.12,1.5],aR:[.8,.15,1.4],lL:[.25,.14,.35],lR:[.2,.14,.3]}),k*(.25+.75*sc))}
    if(t>K.heed+.6)ya=lerpA(ya,t<K.cut?-2.3:PI+.6,ss(K.heed+.6,K.heed+1.4,t));
    h=people.put(dl,p,{x,y,z,yaw:ya},ik)}
  else if(t<52.5){const w=DC(t);let p=gait(w,t,2),ya=t<50.9?PI:w.yaw;const ph=phase(w.dist,'walk');
    const tip=pose({...P.walk(ph),lean:.3,aL:[.7,.25,1.5],aR:[.7,.25,1.5],head:-.05});
    if(t<39.4){const dk=ss(37.45,37.62,t)*(1-ss(38.1,38.4,t));p=mix(tip,pose({lean:.75,head:-.1,aL:[1.2,.1,1.9],aR:[1.2,.1,1.9],lL:[1.05,.12,1.8],lR:[.55,.12,1.6]}),dk);ya=PI+S(t*2.3)*.25}
    else if(t<K.snap+.15){const e=EX(t-.07);p=pose({...e,lL:[e.lL[0]+S(ph)*.22,e.lL[1],e.lL[2]+Math.max(0,C(ph))*.4],lR:[e.lR[0]-S(ph)*.22,e.lR[1],e.lR[2]+Math.max(0,-C(ph))*.4],turn:S(t*3)*.5})}
    else if(t<50.9){const e=EX(K.snap+.05),q=ss(45.7,46.6,t),z=t>K.count1+1;p=mix(pose({...e,up:0}),pose({lean:-.08,head:.05,turn:S(t*2.2)*.9,aL:[1.2,.15,1.9],aR:[1.2,.15,1.9],lL:[.12,.06,.2],lR:[.1,.06,.2]}),q);if(z)p=mix(p,pose({head:-.2,aL:[.4,.2,.9],aR:[.4,.2,.9]}),.7)}
    h=people.put(dl,p,{...w,yaw:ya})}
  else if(t<K.out+.0||inWin||t>=K.out){ // 广播室里
    const y=FY+.045;
    if(t<K.count2-1.2){const k=ss(52.5,53.25,t),x=lerp(5.0,6.62,k),z=lerp(-11.65,-10.6,k),hug=ss(53.15,53.5,t)*(1-ss(54.45,54.85,t));const w={x,z};let p=mix(k<1?P.run(phase(k*2.2)):P.stand(t,1),pose({lean:.35,head:.12,lL:[1.4,.12,2.2],lR:[.1,.1,1.72],aL:[1.2,.1,.7],aR:[1.2,.1,.7]}),hug);const ik=hug>.5?{hL:[7.07,FY+.87,-10.43],hR:[7.03,FY+1.0,-10.23]}:{};
      const up=ss(54.5,54.9,t);p=mix(p,pose({head:-.1,turn:-.5,aL:[.1,.12,.2],aR:[.1,.12,.2]}),up);h=people.put(dl,p,{x,y,z,yaw:lerpA(1.0,.75,up)},ik)}
    else if(t<K.count2){const q=ss(55.2,55.5,t)*(1-ss(56.05,56.3,t));h=people.put(dl,mix(P.stand(t,1),pose({lean:.12,head:.42,turn:.3,aR:[.1,.12,.3]}),q),{x:6.62,y,z:-10.6,yaw:.75},q>.1?{hL:[lerp(6.86,7.02,q),y+lerp(.9,1.34,q),lerp(-10.7,-10.66,q)]}:{})}
    else{ // 握着话筒数
      const m=ss(K.count2,K.count2+.35,t),z=lerp(-10.6,-9.95,m),x=lerp(6.62,RX-.52,m),gone=snow,wv=ss(K.wave,K.wave+.8,t),late=t>K.count2+.3,hs=(t%.5)<.16?.035:0;
      let p=pose({lean:.16,head:.14+hs,turn:gone?0:t<K.out?.95*ss(K.count2+.2,K.count2+.6,t)*(1-ss(57.9,58.3,t)):0,aR:[1.1,.1,1.2],aL:gone?[.1,.12,.2]:[-.35,.1,.5],tilt:gone?.2*(1-wv):0,side:gone?.05:0});const ik={hR:[this.mic[0],this.mic[1]-.06,this.mic[2]-.02]};
      let ll=dl;if(gone)ll={...DAD,skin:GREY,skinL:GREY,sleeveL:false,hair:'#2a2622'};
      if(gone&&wv>0){const a=S((t-K.wave)*4.4)*.34*ss(K.wave+.5,K.wave+1.1,t);p=mix(p,pose({head:-.06,lean:.14,aL:[.12,2.3+a,.3],aR:[1.1,.1,1.2]}),wv)}
      if(t>=K.out&&!gone){p.head=-.02;p.lean=.1}
      h=people.put(ll,p,{x,y,z,yaw:lerpA(.75,0,m)},late?ik:{})}}
  if(h)L.dad=[h.head.x,h.head.y+.22,h.head.z];
  /* ───── 女儿 ───── */
  h=null;const gy=FY+.045;const put=(p,at,ik={},g=true,l=GIRL)=>h=people.put(l,p,at,ik,g);
  if(flash)put(pose({head:-.05,aL:[1.1,.1,.7],aR:[1.1,.1,.7]}),{x:RX-.2,y:gy,z:-10.0,yaw:0});
  else if(t<K.out){
    const tp=[RX+.53,FY+.99,-9.7];
    if(t<9){const a=ss(5.6,6,t),b=ss(7.0,7.22,t)*(1-ss(7.6,7.9,t));put(mix(mix(P.stand(t,3),EX(t-.04),1-a),pose({lean:.42,head:-.12,aL:[1.1,.1,.6],aR:[1,.1,.8]}),a),{x:lerp(RX-.25,RX+.32,ss(6.6,7.05,t)),y:gy,z:-10.02,yaw:lerp(0,.12,b)},b>.05?{hL:[lerp(RX+.45,tp[0],b),lerp(FY+.7,tp[1],b),lerp(-9.95,tp[2],b)]}:{})}
    else if(t<30){ // 躲在桌子底下 → 探头 → 拍按键
      const a=ss(25.05,25.35,t),b=ss(26.6,K.play,t)*(1-ss(27.1,27.4,t));put(mix(P.cower(t*.6),mix(pose({lean:.4,head:-.15,aL:[1.25,.1,.5],aR:[1.25,.1,.5]}),pose({lean:.5,head:.2,aL:[1.2,.1,.4],aR:[.9,.1,.8]}),b),a),{x:lerp(RX-.3,RX+.32,ss(26.35,26.65,t)),y:gy,z:lerp(-10.35,-10.02,a),yaw:0},b>.05?{hL:[tp[0],tp[1]+(1-b)*.28,tp[2]]}:{})}
    else if(t<47.5){const b=ss(43.75,44,t);put(mix(pose({lean:.3,head:.25,aL:[1.1,.1,.6],aR:[1.1,.1,.6]}),pose({lean:.45,head:.35,aL:[1.3,.2,.5],aR:[1.3,.2,.5]}),b),{x:RX+.3,y:gy,z:-10.12,yaw:.12},b>.1?{hL:[RX+.72+S(t*21)*.03*b,FY+1.02,-9.62],hR:[RX+.36+C(t*19)*.03*b,FY+1.02,-9.62]}:{})}
    else if(t<52.9){const a=ss(47.55,47.95,t);const sh2=t>K.count1?Math.abs(S((t-K.count1)*PI*2))*.05:0;put(pose({lean:.36+sh2,head:-.18-sh2,aL:[1.3,.1,.9],aR:[1.3,.1,.9]}),{x:lerp(RX+.3,RX-.45,a),y:gy,z:-10.08,yaw:lerp(-.6*S(a*PI),0,a)},a>.7?{hL:[this.mic[0]+.05,this.mic[1]-.1,this.mic[2]-.03],hR:[this.mic[0]-.05,this.mic[1]-.13,this.mic[2]-.03]}:{})}
    else{const hug=ss(53.05,53.4,t)*(1-ss(54.45,54.8,t)),lv=ss(57.3,58.4,t),sd2=ss(54.75,55.2,t),bk=ss(56.7,57.1,t),x=lerp(lerp(lerp(RX-.45,7.05,ss(52.9,53.2,t)),7.95,sd2),5.6,lv),z=lerp(lerp(lerp(-10.08,-10.33,ss(52.9,53.2,t)),-10.08,sd2),-11.6,lv);
      h=put(lv>0?P.walk(phase(lv*2.8,'walk')):sd2>0?mix(P.walk(phase(sd2,'walk')),mix(pose({lean:.2,head:-.05,aL:[1,.1,.7],aR:[1,.1,.7]}),pose({head:-.35,aL:[.1,.1,.3],aR:[.1,.1,.3]}),bk),ss(.6,1,sd2)):mix(pose({head:-.35,aL:[.1,.1,.3],aR:[.1,.1,.3]}),pose({lean:.1,head:-.1,aL:[1.5,.2,.9],aR:[1.5,.2,.9]}),hug),{x,y:gy,z,yaw:t<54.6?lerpA(0,-2.15,ss(52.8,53.1,t)):lerpA(lerpA(lerpA(-2.15,.1,sd2),-1.6,bk),-2.0,ss(57.3,57.6,t))});}}
  else if(t<K.squeeze){const w=GW(t);const e=EX(t-.05),ph=phase(w.dist*1.6,'walk'),wk=P.walk(ph);put(pose({...e,lean:.05,lL:wk.lL,lR:wk.lR,turn:S(t*1.5)*.3,twist:e.twist*.5}),{...w,yaw:0})}
  else if(t<K.snow){const w=GO(t),sq=ss(64.75,65.05,t)*(1-ss(65.7,65.95,t)),tb=ss(66.15,66.5,t);const wk=P.run(phase(w.dist*1.4));put(mix(mix(wk,pose({aL:[.2,.05,.3],aR:[.2,.05,.3],lean:.05,lL:P.walk(phase(w.dist*1.5,'walk')).lL,lR:P.walk(phase(w.dist*1.5,'walk')).lR}),sq),P.stand(t,1),tb),{...w,yaw:sq*1.45+tb*PI})}
  else{ // 三天后，她站在门外
    const wv=ss(77.9,78.5,t),a=S((t-77.9)*4.4)*.3*ss(78.4,78.9,t);put(mix(mix(P.stand(t*.5,1),pose({head:-.12,aL:[.05,.1,.15],aR:[.05,.1,.15]}),.8),pose({head:-.2,aL:[.05,.1,.15],aR:[.12,2.45+a,.25]}),wv),{x:.75,z:16.6,yaw:PI-(t<K.win?.0:0)},{},true,{...GIRL,snow:0})}
  if(h)L.girl=[h.head.x,h.head.y+.16,h.head.z];
  /* 救援的人 */
  if(snow){[[2.35,16.9,2.7],[3.5,16.4,3.3],[-1.6,17.3,2.9],[-2.8,16.6,3.4],[4.6,17.8,2.9],[-3.9,17.9,2.8],[1.9,19.3,3],[-.9,19.6,3.2]].forEach(([x,z,y],k)=>{if(t>=77){if(k!==1&&k!==4)return;if(k===1){x=4.3;z=16.2}else{x=5.3;z=16.9}}const p=mix(P.stand(t,k*2),pose({head:-.05,aL:[.7,.1,1.3],aR:[.9,.1,1.1],lean:.05}),k%2?.75:.35);if(k===0){p.turn=lerp(-.4,-1.0,ss(67.9,68.2,t));p.head=.2;p.lean=.1}const q=people.put(look(k+500,{shirt:'#5d6b45',pants:'#4c5839',style:'cap',hat:'#55623f',item:k%3===1?'pack':null,pack:'#4a5538',sleeve:true}),p,{x,z,yaw:y});if(k===0)L.ask=[q.head.x,q.head.y+.18,q.head.z]})}
  people.end()}
};
function mat2(c){return Q.mat(c,{metalness:.6,roughness:.32})}
// 老式卡车，车头朝 +Z
function truck(c,cover=false){const g=new THREE.Group(),b=(w,h,d,m,x,y,z)=>Q.box(w,h,d,m,x,y,z,g),gl=Q.mat('#22303a',{roughness:.12,metalness:.4}),pt=Q.mat(c,{roughness:.42,metalness:.15});
 b(.8,.18,5.9,'#33302e',0,.62,-.1);b(1.5,.55,1.35,pt,0,1.0,2.45);b(1.42,.1,1.3,pt,0,1.3,2.42);b(1.16,.44,.06,'#2c2f31',0,1.0,3.14);for(let i=0;i<6;i++)b(.05,.42,.05,mat2('#c9ccca'),-.45+i*.18,1.0,3.17);
 b(1.95,.16,.2,mat2('#c0c2bf'),0,.62,3.25);for(const s of[-1,1]){const h=Q.cyl(.14,.14,.1,Q.mat('#f6edcf',{roughness:.2}),s*.68,1.12,3.12,g,16);h.rotation.x=PI/2;const f=Q.mesh(new THREE.CylinderGeometry(.56,.56,.36,20,1,false,0,PI),pt,s*.86,.62,2.4,g);f.rotation.set(PI/2,PI/2,0);f.rotation.order='YXZ';f.rotation.set(0,0,PI/2);f.scale.set(1,1,1)}
 b(1.9,.7,1.3,pt,0,1.12,1.15);b(1.84,.72,.1,gl,0,1.8,1.72);b(1.8,.72,.1,gl,0,1.8,.56);for(const s of[-1,1]){b(.08,.66,.95,gl,s*.9,1.8,1.15);for(const z of[.55,1.74])b(.1,.76,.1,pt,s*.9,1.8,z);b(.05,.05,.2,mat2('#c9ccca'),s*.98,1.32,.85)}b(.06,.7,.12,pt,0,1.8,1.74);b(2.0,.12,1.46,pt,0,2.24,1.14);
 const wd=Q.mat(cover?'#56613f':'#8a6a48',{roughness:.85});b(2.1,.1,3.5,wd,0,1.0,-1.35);for(const s of[-1,1]){for(let k=0;k<3;k++)b(.05,.17,3.5,k%2?c:wd,s*1.04,1.16+k*.2,-1.35);for(let k=0;k<5;k++)b(.08,.66,.07,'#4a4038',s*1.08,1.34,-3+k*.82)}for(const z of[.38,-3.08])for(let k=0;k<3;k++)b(2.1,.17,.05,k%2?c:wd,0,1.16+k*.2,z);
 if(cover){const m=Q.mesh(new THREE.CylinderGeometry(1.06,1.06,3.4,20,1,false,-PI/2,PI),Q.mat('#4f5a3a',{roughness:.95,side:THREE.DoubleSide}),0,1.72,-1.35,g);m.rotation.order='YXZ';m.rotation.set(-PI/2,0,0);m.scale.set(1,1,.75)}
 else for(let i=0;i<7;i++){const q=rng(i+3);b(.7,.24,.45,['#c9b78f','#b8a57c'][i%2],-.6+(i%3)*.6,1.18+(i>4?.24:0),-2.6+(i>>1)*.55).rotation.y=(q()-.5)*.5}
 for(const[x,z]of[[.86,2.4],[-.86,2.4],[.9,-1.6],[-.9,-1.6],[.9,-2.45],[-.9,-2.45]]){const w=Q.cyl(.42,.42,.28,'#1f1d1d',x,.42,z,g,22);w.rotation.z=PI/2;const h=Q.cyl(.2,.2,.3,'#8d9290',x,.42,z,g,14);h.rotation.z=PI/2}return g}
// 三天后的雪：地上、墙头、车顶一层，天上还在飘
function snowField(s,r){const G=new THREE.Group();s.add(G);const m=new THREE.MeshStandardMaterial({color:'#e9eff6',roughness:.95});
 m.onBeforeCompile=o=>{o.vertexShader=o.vertexShader.replace('void main() {','varying vec3 wq;void main() {wq=(modelMatrix*vec4(position,1.)).xyz;');o.fragmentShader=o.fragmentShader.replace('void main() {','varying vec3 wq;float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}void main() {').replace('#include <color_fragment>',`#include <color_fragment>
  float n=n2(wq.xz*.55)*.55+n2(wq.xz*1.7)*.3+n2(wq.xz*6.)*.15;vec2 c=vec2(wq.x/1.5,(wq.z+5.)/1.45);vec2 d=(c-floor(c+.5))*vec2(1.5,1.45);float ing=step(-6.4,c.x)*step(c.x,6.4)*step(-.4,c.y)*step(c.y,8.4);float hole=smoothstep(.62,.3,length(d)+(n-.5)*.25)*ing;/*脚下踩出来的坑*/
  float road=smoothstep(1.2,.5,abs(abs(wq.z-20.6)-1.1))*step(16.,wq.z)*step(wq.z,25.);float k=n-.30-hole*.5-road*.35;if(k<0.)discard;diffuseColor.rgb*=mix(.80,1.,smoothstep(0.,.12,k))*(.93+.1*n2(wq.xz*22.));`)};
 const g=new THREE.PlaneGeometry(120,70);g.rotateX(-PI/2);const f=new THREE.Mesh(g,m);f.position.set(0,.022,2);f.receiveShadow=true;G.add(f);
 const w=Q.mat('#edf2f8',{roughness:.95}),b=(a,h,d,x,y,z,rx=0)=>{const o=Q.box(a,h,d,w,x,y,z,G);o.rotation.x=rx;return o};b(13.9,.12,.44,-10.05,2.02,15);b(13.9,.12,.44,10.05,2.02,15);b(6.2,.12,5,RX,FY+2.76,-11.1);b(5.4,.1,.5,RX-0,FY+.0,-8.62).visible=false;b(3.9,.1,3,2.95,FY+.06,-11.6);b(3.05,.06,.3,RX,FY+.95,-8.9);
 b(1.5,.08,2.02,5.25,2.34,10.5);b(3.4,.12,2.0,7.8,1.42,10.5);b(1.3,.08,1.4,3.97,1.38,10.5);for(const[x,z,W,D]of[[-14.3,.5,5.3,23.3]])b(W,.14,D,x,5.28,z);
 const n=1500,p=new Float32Array(n*3),q=new Float32Array(n);for(let i=0;i<n;i++){p[i*3]=(r()-.5)*50;p[i*3+1]=r()*16;p[i*3+2]=(r()-.5)*50+6;q[i]=r()}const pg=new THREE.BufferGeometry();pg.setAttribute('position',new THREE.BufferAttribute(p,3));pg.setAttribute('q',new THREE.BufferAttribute(q,1));const pm=new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{t:{value:0},h:{value:720}},vertexShader:'attribute float q;uniform float t,h;varying float a;void main(){vec3 p=position;p.y=mod(p.y-t*(.8+q*.7),16.);p.x+=sin(t*.8+q*30.)*.35;p.z+=cos(t*.7+q*20.)*.3;vec4 m=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*m;gl_PointSize=clamp((.035+q*.03)*h*projectionMatrix[1][1]*.5/-m.z,1.,14.);a=.55+q*.4;}',fragmentShader:'varying float a;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(vec3(1.25),a*smoothstep(1.,.35,d));}'});const pt=new THREE.Points(pg,pm);pt.frustumCulled=false;G.add(pt);
 return{show(v,t){G.visible=v;pm.uniforms.t.value=t}}}

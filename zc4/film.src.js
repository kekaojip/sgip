// 《涨潮纪元》第1集全部动作。镜头表来自 mkfilm.py（按旁白算），高架和泵房沿用前15秒的动作（old.js）
import old from '/old.js';
import {rng,clamp,lerp,ss,lerpA} from '/engine/core.js';
import {People,P,look,pose,mix,phase} from '/engine/people.js';
const SH=__SHOTS__;const PI=Math.PI,S=Math.sin,C=Math.cos,Y=-6.44;
const HERO=look(900,{shirt:'#f2b01e',pants:'#26324a',hem:1,style:'hair',hair:'#17120f',skin:'#dba47e',sleeve:true,item:null,size:1.05,wide:1.04,hs:1.16,shoe:'#1b1a18',browh:.0095});
const COL=['#c9473a','#3f78a8','#e8e2d2','#5f8f68','#7a5a8a','#d8a24a','#4a5a6e','#cf7f92','#8c9aa0','#2f3a4a','#e6d3b0','#a8553a'];
const GR=i=>look(i+40,{shirt:COL[(i*5+3)%12],hem:i%3?1:undefined,sleeve:i%4>0,item:null,style:['hair','bun','perm','hair','cap'][i%5],hat:'#4a4d55',size:i%13==6?.68:.96+(i%7)*.02,hs:i%13==6?1.3:1.12});
const GONG=i=>look(i+300,{shirt:'#35608f',pants:'#2c3a52',hem:1,sleeve:true,item:null,style:'cap',hat:'#e9e4d6',size:1,hs:1.14,shoe:'#1b1a18'});
const fc=(e,m,b=.5,lk=[0,0])=>({eye:e,brow:b,by:.5,mouth:m,mw:1,look:lk});
const place=(seed,N,fn,d)=>{const r=rng(seed),q=[],o=[];for(let i=0;i<4000&&o.length<N;i++){const c=fn(r,o.length);if(!c||q.some(e=>Math.hypot(e[0]-c.x,e[1]-c.z)<(c.d||d)))continue;q.push([c.x,c.z]);o.push({...c,s:r()*6.28,k:r()})}return o};
const HAI=place(78,58,(r,n)=>{const f=n<30,x=-15+r()*30,z=f?-5.6+r()*1.7:-2+r()*8.5;if(!f&&[[-9,1.2],[-3,2.2],[4,1.4],[10,2.4]].some(e=>Math.hypot(e[0]-x,e[1]-z)<2.3))return;return{x,z,f}},.85);
const SHI=place(79,112,(r)=>{const x=-6.4+r()*13.4,z=-8.1+r()*15,D=Math.hypot(x+1.2,z+8.6);return{x,z,D,d:.62+.03*D}},.62);
const GANG=place(88,46,(r)=>({x:-13+r()*13.2,z:-9+r()*15}),1.05);
const JIE=place(80,16,(r)=>({x:-6+r()*26,z:7.4+r()*3.2}),1.3);
const pumpT=(n,u)=>n=='beng1'?4.86+u:n=='beng2'?3.74+u*.27:u<1.6?3.74+u*1.26/1.6:5+(u-1.6);
export default{W:1280,H:720,fps:24,duration:84,shots:SH.map((s,i)=>({id:s.n,t0:s.t0,t1:s.t1,cam:()=>({at:[0,0,0],dist:42,yaw:0,pitch:.43,fov:30})})),texts:[],look:old.look,
 build(st){old.build(st)},
 update(t,shot){const people=window.__people[0],s=SH.find(e=>t>=e.t0-1e-4&&t<e.t1-1e-4)||SH.at(-1),u=t-s.t0,n=s.n;
  if(n.startsWith('beng')){const p=pumpT(n,u);old.update(p,{id:'b'});window.__props.pt=p;return}
  if(n=='gao1'||n=='gao2'){old.update(n=='gao1'?.55+u:u*.84,{id:'a'});return}
  people.begin();window.__props={};const pr=window.__props;const put=(l,p,x,y,z,yw,ik={},g=true)=>people.put(l,p,{x,y,z,yaw:yw},ik,g);
  if(n=='hai')HAI.forEach((c,i)=>{const w=.95+c.k*.6+(c.f?0:.2),b=u-w; // 先站着等水退，再发现水没退
    let p=c.f?(c.k<.3?pose({lean:.35+.03*S(t*2+c.s),head:-.2,aL:[1.1,.1,.6],aR:[1.1,.1,.6]}):c.k<.5?pose({lean:-.05,head:-.1,aR:[1.75+.08*S(t*3+c.s),.1,.1],aL:[.1,.1,.3]}):{...P.stand(t,i),turn:S(t*.8+c.s)*.35}):{...P.stand(t,i),turn:S(t*.6+c.s)*.4};
    const y0=PI+(c.s-3.14)*.08;if(b<=0){put(GR(i),p,c.x,Y,c.z,y0);return}
    const k=ss(0,.35,b);if(c.k<.62){const d=Math.max(0,b-.3)*1.1;put(GR(i),{...mix(p,mix(P.walk(-d*4.3+c.s),pose({lean:-.12,aL:[1.0,.45,1.1],aR:[1.0,.45,1.1]}),.55),k),face:fc(1.3,'o')},c.x,Y,c.z+d,y0)}
    else{const d=Math.max(0,b-.25)*2.2,yw=(c.s-3.14)*.15;put(GR(i),{...mix(p,P.run(phase(d)+c.s),k),face:fc(1.3,'o')},c.x+d*S(yw),Y,c.z+d*C(yw),lerpA(y0,yw,ss(0,.4,b)))}});
  if(n=='shi')SHI.forEach((c,i)=>{const go=c.D>3.2,d0=go?Math.min(u*2.3,Math.max(0,c.D-3-c.k*2.2)):0,x=c.x+(-1.2-c.x)*d0/c.D,z=c.z+(-8.6-c.z)*d0/c.D,mv=go&&u*2.3<c.D-3-c.k*2.2,yw=Math.atan2(-1.2-x,-8.8-z)+(c.k-.5)*.3;
    put(GR(i),mv?{...(c.k<.3?P.scare(t,phase(d0)+c.s):P.run(phase(d0)+c.s)),face:fc(1.3,'o')}:pose({lean:.32+.06*S(t*9+c.s),head:-.2,aL:[2.0+.45*S(t*11+c.s),.25,.4],aR:[2.0+.45*C(t*10+c.s),.25,.4],lL:[.4,.05,.4],lR:[-.3,.05,.4],face:fc(1.3,'o')}),x,Y+(mv?0:.03*Math.abs(S(t*10+c.s))),z,yw)});
  if(n=='gang')GANG.forEach((c,i)=>{const w=.55+c.k*.35,b=u-w;if(b<0){put(GR(i),{...P.stand(t,i),turn:S(t+c.s)*.5,lean:.1*ss(.35,.6,u)*S(t*30+i)},c.x,Y,c.z,PI/2+c.s);return}
    const d=b*b<.5?b*b*1.6:.8+(b-.707)*(2.7+c.k),yw=-PI/2+(c.k-.5)*.7;put(GR(i),{...mix(pose({lean:-.2,aL:[1.6,.6,.9],aR:[1.6,.6,.9]}),c.s>5?P.scare(t,phase(d)+c.s):P.run(phase(d)+c.s),ss(0,.3,b)),face:fc(1.35,'o')},c.x+d*S(yw),Y,c.z+d*C(yw),lerpA(PI/2+c.s,yw,ss(0,.35,b)))});
  if(n=='zhuang'){const a=ss(.2,.5,S(u*2.2)*.5+.5);put(HERO,pose({lean:.08,head:-.08,turn:.25*S(u*1.6),aR:[1.45+.25*a,.3,.25],aL:[.5,.3,1.2],lL:[.1,.12,.1],lR:[-.12,.12,.1],face:fc(1,S(u*9)>0?'o':'line',-.5)}),-3.0,Y,1.9,1.1);
   const x1=-.9+.62*u;pr.drum=x1+.74;put(GONG(1),{...P.walk(phase(.62*u,'walk')),lean:.42,head:-.2,aL:[1.25,.05,.35],aR:[1.25,.05,.35]},x1,Y,-3.1,PI/2);
   const x2=-1.9+1.05*u;pr.box=x2;put(GONG(2),{...P.walk(phase(1.05*u,'walk')),lean:-.10,aL:[1.0,.05,1.0],aR:[1.0,.05,1.0]},x2,Y,-.7,PI/2,{hL:[x2+.42,Y+1.0,-.98],hR:[x2+.42,Y+1.0,-.42]});
   const x3=-4.1+.8*u;pr.reel=x3+.78;put(GONG(3),{...P.walk(phase(.8*u,'walk')),lean:.55,head:-.1,aL:[1.0,.1,.4],aR:[1.0,.1,.4]},x3,Y,-4.9,PI/2);
   JIE.forEach((c,i)=>{const d=u*2.9;put(GR(i),{...P.run(phase(d)+c.s),face:fc(1.3,'o')},c.x-d,Y-.1,c.z,-PI/2)})}
  if(n=='ti'){const k=ss(.15,3.6,u),ly=-12+20*k;pr.ly=ly;put(HERO,pose({lean:.03,head:-.12,turn:.2*S(u*1.1),aL:[1.3,.2,.5],aR:[.2,.1,.3],face:fc(1,'line',-.5)}),6.6,ly+.14,.0,.4,{},false);
   for(let i=0;i<14;i++){const f=[-4,-3,-2,1,2][i%5],v=(i%3?1.9:0)*(i%2?1:-1),r=rng(i+5),x0=-10+r()*12;let x=x0+v*u;x=-10.5+Math.abs(((x+10.5)%26+26)%26-13);const dir=Math.sign(v)||0;put(GR(i),i%3?{...P.run(phase(Math.abs(v)*u)+i),face:fc(1.2,'o')}:P.stand(t,i),x,f*4+.12-.12,-.6-r()*1.2,dir>0?PI/2:dir<0?-PI/2:0,{},false)}}
  if(n=='han')put(HERO,pose({lean:.42+.015*S(u*31),head:.12,aL:[1.15,.1,.4],aR:[1.25+.03*S(u*23),.05,.35],lL:[1.1,.12,1.7],lR:[-.15,.12,1.3],face:fc(.6,'line',-.6)}),.35,0,1.25,PI-.25);
  if(n=='xiang'){const b=clamp((u-.15)/.95,0,1),h=.72*(1-b*b),q=ss(1.35,1.75,u),pu=ss(1.6,2.4,u)*.12;pr.h=h;pr.pu=pu;const up=ss(1.15,1.9,u);const zz=pu*.88,xx=pu*.48;
   put(HERO,{...mix(pose({lean:.22+.5*b,head:.1,aL:[.9,.05,.5],aR:[.9,.05,.5],lL:[.2+.6*b,.12,.3+.7*b],lR:[-.12,.12,.2+.45*b],face:fc(1,'line',-.4)}),pose({lean:.12,head:-.15,turn:.3,aL:[.2,.15,.35],aR:[1.9,.3,2.0],lL:[.08,.1,.1],lR:[-.08,.1,.1]}),up),face:fc(1,'line',-.3)},-.4,0,1.2,.5,up>.05?{}:{hL:[-.05,.42+h,1.72],hR:[.25,.42+h,1.55]})}
  if(n=='hao'){const a=ss(.05,.6,u),b=ss(1.85,2.7,u),k=a*(1-b);put(HERO,{...mix(pose({lean:.14,head:.32+.12*b,aR:[.45,.1,.6],aL:[.15,.1,.3],lL:[.06,.08,.08],lR:[-.06,.08,.08],face:fc(b>.3?1.25:1,'line',.7,[0,-.6*b])}),pose({lean:.03,head:-.02,turn:.12+.1*S(u*2),aR:[1.05,.12,2.3],aL:[.15,.1,.3],lL:[.06,.08,.08],lR:[-.06,.08,.08]}),k),face:fc(1.05+.25*b,'line',.3+.4*b,[0,-.6*b])},1.5,0,.9,.35)}
  if(n=='yun'){const r=ss(3.72,3.95,u),tr=ss(3.95,4.6,u);put(HERO,{...mix(pose({lean:-.04+.02*S(u*1.4),head:-.12,aR:[.25,.2,.35],aL:[.1,.18,.3],lL:[.05,.12,.05],lR:[-.05,.12,.05]}),pose({lean:-.12,head:-.18,aL:[.6,.35,1.0],aR:[.5,.35,1.0],lL:[.2,.1,.2],lR:[-.15,.1,.1]}),r),turn:-.9*r*(1-tr),face:fc(1.3,'o',.7)},.4,0,-2.5+.35*tr,lerpA(PI,-.6,tr))}
  if(n=='shu'){const a=ss(.3,.8,u),b=ss(2.5,3.1,u);put(HERO,{...mix(pose({lean:-.08,head:-.2,aL:[.4,.3,.9],aR:[.4,.3,.9],lL:[.2,.1,.2],lR:[-.15,.1,.1]}),mix(pose({lean:-.2,head:-.22,aL:[.75+.05*S(u*9),.4,1.1],aR:[.75+.05*C(u*9),.4,1.1],lL:[.35,.1,.3],lR:[-.25,.1,.15]}),pose({lean:.02,head:-.15,aL:[.05,.12,.12],aR:[.05,.12,.12],lL:[.06,.1,.05],lR:[-.06,.1,.05]}),b),a),face:fc(1.35,b>.5?'line':'o',.7)},.9,0,1.1,-1.05)}
  people.end()}};

// 第二场 上塔看雾：旁白 10–13 句，整集 26.2–39.9 秒
import {T,sc,cam,hemi,m,stone,wood,steel,LUO,tower,hut,wave,pines,render,sun,add,box,rbox,vtube,terrain,tex,flatT,std,beam,fbm,R,seed} from './ku.js';
import {cl,ss,mix,mx,sp,key,blink,kill,put,wor,cut,sunAt} from './dh.js';
export const T0=26.2,LEN=13.7,FPS=25;seed(31);
const H=(x,z)=>{const r=Math.hypot(x*1.05,z);let y=-Math.pow(Math.max(0,r-6),.93)*1.02;y+=(fbm(x*.055+4,z*.055,5)-.48)*Math.min(20,r*.42);[[-120,-150,46,38],[70,-210,60,52],[-230,-190,70,60],[190,-150,38,40],[-20,-330,80,85],[-330,-330,90,120],[170,-380,75,110]].forEach(([a,b,h,w])=>{const q=Math.hypot(x-a,z-b)/w;y=Math.max(y,-82+h*1.35*Math.exp(-q*q*.8)+(fbm(x*.05,z*.05,5)-.4)*24)});return Math.max(-95,y)};
{const mt=tex(1024,1024,(c,w,h)=>{const d=c.createImageData(w,h);for(let y=0;y<h;y++)for(let x=0;x<w;x++){const n=fbm(x*.03,y*.03,5),k=fbm(x*.11+5,y*.11,3),i=(y*w+x)*4,s=T.MathUtils.smoothstep(n,.42,.56);d.data.set([64+s*58+k*34,72+s*42+k*30,46+s*46+k*26,255],i)}c.putImageData(d,0,0)},14,14);terrain(sc,900,900,420,H,std({map:mt,bumpMap:mt,bumpScale:3,roughness:1}));
const L=[];for(let i=0;i<5200;i++){const a=R(6.283),r=9+Math.pow(R(),.75)*330,x=Math.cos(a)*r,z=Math.sin(a)*r-(r>70?100:0),y=H(x,z);if(y<-58||Math.abs(x)<2.4&&z>0&&z<75)continue;if(fbm(x*.04,z*.04,3)<.36)continue;L.push([x,y-.2,z,R(.6,1.25)*(r>90?1.7:.85)])}pines(L);
const sm=std({color:0xb9b2a0});for(let i=0;i<230;i++){const z=6+i*.3,x=Math.sin(i*.03)*1.6;box(sc,1.7,.28,.34,sm,{p:[x,H(x,z)+.12,z]})}}
add(sc,new T.CylinderGeometry(8.4,10,3,40),stone('#7f7a6c',10,1.2),{p:[0,-1.45,0]});const TW=tower([3.6,0,-1.6],10);TW.userData.flag.material.emissive=new T.Color(0x5a120a);hut([-1.9,0,-2.6],.15);for(let k=0;k<44;k++){const a=k/44*6.283;if(Math.abs(a-Math.PI/2)<.13)continue;box(sc,1.24,1.1,.3,m('w',()=>stone('#89826f',.6,.5)),{p:[Math.cos(a)*8.2,.5,Math.sin(a)*8.2],r:[0,-a+Math.PI/2,0]})}
// 梯子
const LX=3.6,LZ=.06;[-.24,.24].forEach(x=>beam(sc,[LX+x,0,LZ],[LX+x,11.1,LZ],.05,steel()));for(let y=.3;y<11;y+=.3)beam(sc,[LX-.24,y,LZ],[LX+.24,y,LZ],.032,steel());
{const wt=new T.Group(),c=std({map:flatT('#c9c2b0',40)});add(wt,new T.CylinderGeometry(2.6,3.4,30,20),c,{p:[0,15,0]});add(wt,new T.CylinderGeometry(7,3.2,5,28),c,{p:[0,32,0]});add(wt,new T.CylinderGeometry(7,7,5,28),c,{p:[0,37,0]});add(wt,new T.ConeGeometry(7.6,3,28),std({color:0x9c4a36}),{p:[0,41,0]});add(wt,new T.CylinderGeometry(7.05,7.05,.9,28),std({color:0xb23a28}),{p:[0,37,0]});wt.position.set(-158,-84,-68);wt.scale.setScalar(1.42);sc.add(wt)}
const SD=[-.75,.3,-.55],SU=sun(sc,SD,0xffc890,4.2,62,[0,-18,5]);hemi(0x9db8dc,0x5a5a55,1.15);
const FI=new T.DirectionalLight(0xffe6c8,0);FI.position.set(-3,14,8);FI.target.position.set(3.6,11,-1.2);sc.add(FI,FI.target);
// 登记本，字一笔一笔出来
const cv=document.createElement('canvas');cv.width=720;cv.height=1000;const g2=cv.getContext('2d'),bt=new T.CanvasTexture(cv);bt.colorSpace=T.SRGBColorSpace;bt.anisotropy=8;let bk=-1;
const page=k=>{const q=Math.round(k*60);if(q==bk)return;bk=q;const c=g2;c.fillStyle='#efe7d0';c.fillRect(0,0,720,1000);c.strokeStyle='#b9c4cf';c.lineWidth=3;for(let i=1;i<10;i++){c.beginPath();c.moveTo(36,i*98);c.lineTo(684,i*98);c.stroke()}c.strokeStyle='#d08a7a';c.beginPath();c.moveTo(110,20);c.lineTo(110,980);c.stroke();c.fillStyle='#8a8f98';c.font='700 52px "Noto Serif CJK SC"';['晴  风三级','晴  无事','阴  无事'].forEach((s,i)=>c.fillText(s,140,82+i*98));c.fillStyle='#1c2533';c.font='900 128px "Noto Serif CJK SC"';'水塔半截'.split('').forEach((s,i)=>{const a=Math.min(1,Math.max(0,k*4-i));if(a<=0)return;c.save();c.beginPath();c.rect(126+i*136,380,140,170*a);c.clip();c.fillText(s,130+i*136,506);c.restore()});bt.needsUpdate=true};
const BK=new T.Group();add(BK,rbox(.30,.018,.40,.006),std({color:0x39506b}),{ol:2.2});add(BK,new T.PlaneGeometry(.27,.375),std({map:bt}),{p:[0,.011,0],r:[-Math.PI/2,0,0]});sc.add(BK);
const PEN=new T.Group();add(PEN,new T.CylinderGeometry(.007,.007,.16,10),std({color:0xb84a2c}),{p:[0,.08,0],ol:1.6});add(PEN,new T.ConeGeometry(.007,.02,10),std({color:0x222222}),{p:[0,-.008,0],r:[Math.PI,0,0]});sc.add(PEN);
const S=[[0,1.95],[1.95,3.75],[3.75,5.2],[5.2,9.7],[9.7,11.2],[11.2,LEN]];
function climb(t){const P=.86,st=.6,v=st/P,y0=2.2+v*t,p=[LX,y0,LZ+.40],loY=(b,o)=>{const c=t/P+o,n=Math.floor(c),f=c-n;return b+st*(n+ss(f,0,.42)-o)-(v*t)};
 const g=s=>Math.sin(Math.PI*cl((((t/P+s)%1)/.42)));const hl=loY(1.5,0),hr=loY(1.5,.5),fl=loY(.12,.5),fr=loY(.12,0),sw=Math.sin(t/P*6.283)*.03;
 return put(LUO({hip:[sw,.80,.0],neck:[sw*.5,1.3,.06],handL:[.17,hl,.35-.07*g(0)],handR:[-.17,hr,.35-.07*g(.5)],footL:[.13,fl,.28-.10*g(.5)],footR:[-.13,fr,.28-.10*g(0)],kneeL:[.2,(fl+.8)/2+.1,.32],kneeR:[-.2,(fr+.8)/2+.1,.32],poleL:[.8,-.5,-.2],poleR:[-.8,-.5,-.2],pitch:-.34,face:{brow:.04}}),p,Math.PI,1.05)}
const LP=[3.35,10.1,-1.5],LR=-1.95,LS=1.05;
function top(t){const br=Math.sin(t*2.3)*.006,wr=t>11.2?1:0,k=ss(t,9.9,10.55),wx=wr?Math.sin(t*17)*.012:0,wz=wr?Math.sin(t*23)*.012:0,pr=cl((t-11.35)/1.75);const nb=mx([.12,.72,.24],[.02,1.0,.40],k);
 const adv=wr?-(.09-pr*.17):0;const tip=[nb[0]+(wr?.105-pr*.205:-.04)+wx,nb[1]+.03,nb[2]-.0+wz+.0];const hR=mx([-.25,.72,.1],[tip[0]-.055,tip[1]+.055,tip[2]-.09],k);
 const q=wor(nb,LP,LR,LS);BK.visible=PEN.visible=true;BK.position.set(...q);BK.rotation.set(0,LR+Math.PI,0);BK.rotateX(.22);const pq=wor([tip[0],tip[1]-.012,tip[2]+.012],LP,LR,LS);PEN.position.set(...pq);PEN.rotation.set(0,LR,0);PEN.rotateX(-.55);PEN.rotateZ(.35);PEN.visible=k>.5;BK.visible=k>.15;page(wr?pr:0);
 return put(LUO({hip:[0,.8,0],neck:[0,1.3+br,.03],footL:[.17,.07,.1],footR:[-.18,.07,-.06],handL:[nb[0]+.13,nb[1]-.03,nb[2]-.05],handR:hR,yaw:key(t,[[9.7,.12],[10.0,.12],[10.4,0]]),pitch:key(t,[[9.7,.05],[10.05,.05],[10.5,.42]]),face:{brow:.055,by:.26,squint:1,eye:blink(t,[10.15])?'shut':undefined}}),LP,LR,LS)}
export function frame(t){kill();const [i,u]=cut(S,t);let c;wave(TW,t);BK.visible=PEN.visible=false;FI.intensity=0;
 if(i==0){climb(t);sunAt(SU,SD,9,[3.4,4.5,-.5]);FI.intensity=.9;c=cam(mx([6.6,1.5,5.2],[6.5,1.7,5.0],u),mx([3.2,4.0,-.6],[3.2,4.9,-.6],u),44)}
 else if(i==1){sunAt(SU,SD,62,[0,-18,5]);c=cam(mx([31,14.6,45.5],[28.5,13.6,42],ss(u,-.1,1.1)),[-13,-8,-6],41)}
 else if(i==2){sunAt(SU,SD,40,[-158,-40,-68]);c=cam([-20,6,2],[-158,-27.5+1.2*u,-68],mix(19,17.5,u))}
 else if(i==3){sunAt(SU,SD,14,[3,12,-3]);c=cam(mx([8.9,16.7,.55],[8.3,16.45,.3],u),[-8,12.1,-6.9],44)}
 else if(i==4){top(t);sunAt(SU,SD,5,[3.4,11,-1.4]);FI.intensity=1.6;c=cam(mx([.1,11.95,.15],[.3,11.95,.1],u),[3.3,11.42,-1.45],31)}
 else{top(t);sunAt(SU,SD,3,[3.2,11,-1.4]);FI.intensity=1.0;const a=wor([-.03,1.78,.62],LP,LR,LS),b=wor([-.01,1.0,.42],LP,LR,LS),f=wor([0,0,1],[0,0,0],LR,1);c=cam(a,b,mix(34,31,u));c.up.set(...f);c.lookAt(...b)}
 render(sc,c,{ex:.92,ao:i==0||i>3?.4:2.5,fog:{level:-46,amp:5.5,sc:.032,den:.45,haze:.0021,far:760,lit:0xfff0dc,shade:0x7f93b4,hz:0xb4c0d2,top:0x4d78b4,bot:0xf0d2b0,sun:[-.75,.16,-.62],sunc:0xffb070,sunp:1}})}

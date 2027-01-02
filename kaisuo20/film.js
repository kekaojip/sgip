// 第一集前 20 秒：觉醒 F 级。四个镜头：全景上台 → 近景白光出字 → 全景哄笑 → 中景一个人站着
import {rng,lerp,clamp,ss} from '/engine/core.js';
import {People,P,look,pose,mix,phase} from '/engine/people.js';
const PI=Math.PI,S=Math.sin;let people;
const F=(o={})=>({eye:1,brow:0,by:0,mouth:'line',mw:1,look:[0,0],...o});
const JC=look(900,{shirt:'#1f7fe0',pants:'#2c3648',style:'hair',hair:'#17130f',skin:'#e6bb98',sleeve:true,item:null,size:1.05,wide:1,hs:1.1,shoe:'#e8e4dc'}),
 LW=look(901,{shirt:'#ff6f9c',pants:'#f0e6dc',skirt:'#ff7ba6',style:'veil',hair:'#2a1a14',skin:'#f0c8a8',sleeve:true,item:null,size:.97,wide:.86,hs:1.1,shoe:'#f4efe8'}),
 TE=look(903,{shirt:'#7a5a3a',pants:'#3a3a40',style:'hair',hair:'#4a4844',skin:'#dcaa84',sleeve:true,item:null,size:1,wide:1.1,hs:1.1});
const UNI=['#c4ccd6','#aab6c6','#d6d2c6','#8d9fb6','#b9c0b4','#c9b8a8','#98a8a4'];
const LT=9.75;   // 第一声笑
// 台下每个人：座位、笑法、几时开始笑，开场前全定死
const AU=(()=>{const r=rng(21),o=[];for(let row=0;row<7;row++)for(const sd of[-1,1])for(let c=0;c<7;c++){const x=sd*(1.35+c*.84),z=-1.55+row*1.16,i=row*20+(sd>0?10:0)+c,k=r(),k2=r(),k3=r(),q=[r(),r(),r(),r()];
  if(row===0&&sd===1&&c===0){o.push({lw:1,x,z});continue}if(k3<.05)continue;
  o.push({x,z,sd,k,q,nb:(c%2?1:-1)*(.5+q[0]*.5),L:look(i+40,{shirt:UNI[(q[1]*7)|0],item:null,sleeve:q[2]<.7,style:k2<.36?'bun':k2<.5?'veil':'hair',hs:1.05}),t0:LT+.13*Math.hypot(x-2.2,(z-3.1))+q[3]*.55})}return o})();
const laugh=a=>{const {k,q,nb,sd}=a;
  if(k<.15)return[pose({lean:.12,head:-.05,turn:(q[0]-.5)*.7,aL:[.15,-.05,1.5],aR:[1.45+q[1]*.2,.06,.06],lL:[.05,.1,.05],lR:[-.05,.1,.05]}),PI-a.x*.05,1];
  if(k<.30)return[pose({...P.sit(),lean:-.28,head:-.5,aL:[.30,-.10,1.35],aR:[.30,-.10,1.35]}),PI+(q[0]-.5)*.3,0];
  if(k<.52)return[pose({...P.sit(),lean:.30,head:.02,twist:nb*.7,turn:nb*.9,aL:[.35,.05,1.0],aR:[.45,.05,1.25]}),PI+nb*.35,0];
  if(k<.62)return[pose({...P.sit(),lean:.72,head:.3,aL:[.5,.05,1.1],aR:[.6,.1,.5]}),PI,0];
  if(k<.70)return[pose({...P.sit(),lean:.1,turn:.2,aL:[.5,.05,.8],aR:[1.55,.1,.1]}),PI,0];
  return[pose({...P.sit(),twist:sd*1.15,turn:sd*(.75+q[1]*.35),lean:.04,head:-.18-q[2]*.15,aL:[.5,.2,.9],aR:[.5,.1,.8]}),PI+sd*(.45+q[1]*.35),0]};
// 江澈：走上台，转过身，把手放上去
const A0=[.10,-2.35],A1=[.98,-5.2],LEN=Math.hypot(A1[0]-A0[0],A1[1]-A0[1]),YW=Math.atan2(A1[0]-A0[0],A1[1]-A0[1]);
const stepY=z=>clamp((-2.45-z)/1.05)*.9;
function jc(t){const s=LEN*clamp(t/2.35)*(1),ez=LEN*(1-(1-clamp(t/2.5))**1.25),d=ez,k=d/LEN,x=lerp(A0[0],A1[0],k),z=lerp(A0[1],A1[1],k);
 const tu=ss(2.15,2.85,t),yaw=lerp(YW,-.25+2*PI*(YW>1?1:0)*0+(YW>0?0:0),tu),w=1-ss(2.1,2.5,t);
 const up=ss(2.75,3.35,t)*(1-ss(17.0,17.9,t));                      // 手抬到石头上，最后慢慢放下
 const lit=ss(4.5,4.9,t),see=ss(6.95,7.3,t),drop=ss(8.35,8.9,t),low=ss(17.2,18.4,t);
 let p=mix(pose({lean:.03,head:.02,aL:[.05,.12,.25],aR:[.05,.12,.25],lL:[.05,.06,.06],lR:[-.04,.06,.05]}),P.walk(phase(d,'walk')),w);
 p={...p,lean:p.lean+.05*up,turn:-.45*ss(2.9,3.3,t)*(1-see*.75)*(1-low),head:lerp(lerp(.12,-.26,see),.34,Math.max(low,0))*ss(2.4,3,t)};
 p.face=t<4.5?F({eye:1,brow:-.15,mouth:'line',look:[-.7,-.1]}):t<7.0?F({eye:1.28,by:.7*lit,brow:.15,mouth:'smile',mw:1.15,look:[-.6,0]}):t<8.35?F({eye:1.3,by:.8,mouth:'smile',mw:1.15,look:[-.25,.9]}):t<8.62?F({eye:1.25,by:.5,mouth:'smile',mw:.75,look:[-.2,.85]}):t<9.0?F({eye:1.2,by:.2,brow:.3,mouth:'line',mw:.9,look:[-.2,.8]}):t<9.1?F({eye:.1,brow:.4,mouth:'line',mw:.8}):t<9.6?F({eye:1.4,by:.6,brow:.55,mouth:'o',mw:.5,look:[-.2,.85]}):t<17?F({eye:1.15,brow:.6,mouth:'line',mw:.8}):F({eye:.8,brow:.7,mouth:'sad',mw:.8,look:[0,-.7]});
 const ik={};if(up>0){const a=[.72,1.74,-5.05],b=[.44,2.02,-5.38];ik.hR=a.map((v,i)=>lerp(v,b[i],up)+(i===1?S(up*PI)*.10:0))}
 people.put(JC,p,{x,y:stepY(z),z,yaw},ik)}
export default{W:1280,H:720,fps:24,duration:20,shots:[{id:'a',t0:0,t1:20,cam:()=>({at:[0,0,0],dist:26,yaw:0,pitch:.7,fov:30})}],texts:[],look:{sun:'#fff',sunI:1,sunDir:[1,1,1],sky:'#fff',gnd:'#888',hemiI:1,fog:'#888',fogD:[50,200],bg:'#888',exposure:1},
 build(st){people=new People(st.scene,220);window.__people=[people]},
 update(t){people.begin();jc(t);
  const th=ss(10.6,11.2,t);people.put(TE,mix(pose({lean:.04,head:.05,turn:.1,aL:[.35,.05,1.3],aR:[.15,.1,.5]}),pose({lean:.16,head:.25,aL:[.35,.05,1.3],aR:[1.9,.35,2.05]}),th),{x:3.5,y:.9,z:-5.3,yaw:-1.15});
  for(const a of AU){if(a.lw){const k=ss(10.6,11.4,t);people.put(LW,pose({...P.sit(),lean:.02+.05*k,head:-.12+.38*k,turn:.0,aL:[.75,.0,.9],aR:[.75,.0,.9],face:F({eye:.9,brow:.3})}),{x:a.x,y:.56,z:a.z,yaw:PI},{},false);continue}
   const[q,yw,stand]=laugh(a),k=ss(a.t0,a.t0+.5,t),T=t-a.t0,ph=a.q[0]*6.28;
   const idle=pose({...P.sit(),lean:.05+.05*a.q[2],head:-.16,turn:(a.q[1]-.5)*.16+.05*S(t*.8+ph),aL:[.7,.02,.85],aR:[.7,.02,.85]});
   const p=mix(idle,q,k),burst=k*clamp(.35+.65*S(T*2.1+ph))*Math.exp(-Math.max(0,t-15)*.12),j=S(t*2*PI*3.1+ph);p.lean+=.045*burst*j;p.head-=.05*burst*j;if(stand)p.aR=[p.aR[0]+.07*burst*S(T*9),p.aR[1],p.aR[2]];
   p.face=T<-.2?F({eye:1.05}):T<.15?F({eye:1.25,by:.6,mouth:'o',mw:.6}):F({eye:.1,by:.5,mouth:(S(T*3+ph)>-.2)?'o':'smile',mw:1.35});
   const s=a.L.size;people.put(a.L,p,{x:a.x,y:stand?lerp(.56,.925*s,k):.56,z:a.z-(stand?.34*k:0),yaw:lerp(PI,yw,k)},{},false)}
  people.end()}};

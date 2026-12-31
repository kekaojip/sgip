# 新前 15 秒：开头就炸
s=open('/root/xian6/film.js').read();a=open('/root/xian15/gen.py').read()
i=s.index("export default{W");head=s[:i];old=s[i:].replace('put(HERO,p,-3.0','if(window.__h0!=null){const T=window.__h0,q=pose({lean:.30+.03*S(T*3),head:.25,turn:.45*S(T*3.4+.4),lL:[.10,.05,.08],lR:[-.12,.05,.10]});q.face=F(1.3,.6,"o",1);people.put(HERO,q,{x:-3.45,y:BY,z:-9.99,yaw:.25},{hL:[-3.12,BY+.97,-9.53],hR:[-3.80,BY+.97,-9.53]},true)}else put(HERO,p,-3.0').replace("export default{W","const F6={W",1).rstrip()
if not old.endswith(';'):old+=';'
j=s.index("const q=rng(i*31+7)");k=s.index("const wob=",j);gait=s[j:k]
body=r'''
const CUT=[0,48/24,96/24,168/24,192/24,264/24,282/24,312/24,15.05];
const SIM=[[2.15,'A'],[3.72,'B'],[6.22,'C']];
const seq=(ks,t)=>{let a=ks[0];for(const b of ks.slice(1)){if(t<b[0]){return mix(a[1],b[1],ss(b[0]-(b[2]??.4),b[0],t))}a=b}return a[1]};
const zgait=(i,t,dist,v)=>{const a={v,dist};'''+gait+r'''return{p,sd,ph,run}};
// 广场上剩下的丧尸
const ZE=(()=>{const r=rng(91),o=[[-.95,-2.15,.9,.2,.3],[.35,-1.65,4.1,.55,.1],[-2.25,-1.5,2.2,.35,.8],[-.25,-.55,5.2,.8,.5],[-1.6,-.25,1.3,.1,.95]];for(let i=0;i<20000&&o.length<34;i++){const x=-7.2+r()*13.4,z=-5.6+r()*9.6;if(BL.some(b=>D(x,z,b.x,b.z)<b.r+.35)||BX.some(b=>x>b.x0-.3&&x<b.x1+.3&&z>b.z0-.3&&z<b.z1+.3)||D(x,z,WC[0],WC[1])<.9||D(x,z,4.4,-4.2)<1.3||D(x,z,-4.0,1.0)<1.3||o.some(q=>D(q[0],q[1],x,z)<1.02))continue;o.push([x,z,r()*6.28,r(),r()])}return o})();
const zend=(T)=>{const u=T-CUT[5];ZE.forEach(([x,z,y0,q,q2],i)=>{const tf=.10+q*.38,tl=.10+q2*.40+q*.06,go=(CUT[7]-CUT[5])+.10+q*.30,L=l=>l;
   const uq=T-CUT[3],te=.35+q2*.45,wd=uq<te?-(te-uq)*(te-uq)/te*(.8+q):0;let v0=1.2,d=wd,px=x+S(y0)*d,pz=z+C(y0)*d;const ya=Math.atan2(-2.4-x,-9.3-z);
   const g=zgait(i,T,d+20,v0),fr=pose({lean:.16+.22*q+.05*S(T*1.7+i),side:(q2-.5)*.4+.06*S(T*1.3+i*2),tilt:(q-.5)*1.1,head:.35+.2*q2,turn:.35*S(T*.9+i*1.7),aL:[.15+.3*q2+.05*S(T*2+i),.10,.25],aR:[.05+.35*q+.05*S(T*1.6+i),.12,.3],lL:[.12,.06,.16],lR:[-.12,.06,.10]});
   const jk=S(T*41+i*3)*Math.max(0,S(T*3.3+i*1.9))**10;
   const up=pose({lean:-.06+.05*q,head:-.92-.14*q2,turn:(q-.5)*.3+.10*jk,tilt:(q2-.5)*1.0+.22*jk,side:(q-.5)*.22,aL:[.10+.25*q,.14,.25+.5*q2],aR:[-.05+.35*q2,.16,.2+.55*q],lL:[.10,.07,.12],lR:[-.12,.07,.08]});
   let p=mix(mix(g.p,fr,ss(te-.25,te+.05,uq)),up,ss(tl,tl+.11,u));const e=(y0-ya+PI*5)%(2*PI)-PI;let yaw=ya+e*(1-ss(tl-.04,tl+.24,u));
   if(u>go){const w=u-go,acc=4.2,vm=3.5+q*1.1,dd=w<vm/acc?acc*w*w/2:vm*vm/acc/2+vm*(w-vm/acc),v=Math.min(vm,acc*w),tx=-2.4+(x+2.4)*.62,L=D(x,z,tx,-9.0),h=zgait(i,T,dd+20,v);const k=dd/L;px=x+(tx-x)*k;pz=z+(-9.0-z)*k;yaw=Math.atan2(tx-x,-9.0-z)+h.sd*.08;h.p.head=lerp(h.p.head,-.95,.85);h.p.lean=Math.min(h.p.lean,.34);{const cx=px-WC[0],cz=pz-WC[1],cd=Math.hypot(cx,cz);if(cd<.75){px+=(cx<0?-1:1)*(.75-cd)*1.1}}h.p.aL=[lerp(h.p.aL[0],1.9,.45),h.p.aL[1],h.p.aL[2]];p=mix(up,h.p,ss(0,.22,w));if(pz<-8.3){return}}
   p.face=ZF;put(ZO[i],p,px,pz,yaw)})};
export default{...F6,duration:15.05,shots:[
 {id:'A',t0:0,t1:CUT[1],cam:()=>({at:[-.2,Y,-2.2],dist:13.1,yaw:-2.84,pitch:.80,fov:40})},{id:'B',t0:CUT[1],t1:CUT[2],cam:()=>({at:[2.3,Y+.7,1.4],dist:20,yaw:-.12,pitch:.5,fov:13.5})},{id:'C',t0:CUT[2],t1:CUT[3],cam:()=>({at:[1.7,Y+.7,1.9],dist:22,yaw:-.3,pitch:.5,fov:20})},
 {id:'Q',t0:CUT[3],t1:CUT[4],cam:()=>({at:[-.4,Y+.7,-1.1],dist:15.5,yaw:PI+.05,pitch:.93,fov:27})},{id:'D',t0:CUT[4],t1:CUT[5],cam:()=>({at:[-2.95,Y+5.98+.98,-10.05],dist:13.5,yaw:.26,pitch:.27,fov:10.6})},
 {id:'E',t0:CUT[5],t1:CUT[6],cam:()=>({at:[-.4,Y+.7,-1.1],dist:15.5,yaw:PI+.05,pitch:.93,fov:27})},{id:'F',t0:CUT[6],t1:CUT[7],cam:()=>({at:[-.95,Y+1.15,-1.45],dist:14.8,yaw:PI+.05,pitch:.90,fov:10.6})},{id:'G',t0:CUT[7],t1:15.05,cam:()=>({at:[-.4,Y+.7,-1.1],dist:15.5,yaw:PI+.05,pitch:.93,fov:27})}],
 update(T){let s=0;while(s<7&&T>=CUT[s+1])s++;
  if(s<3){const t=SIM[s][0]+T-CUT[s];window.__h0=s===0?T:null;F6.update(t);window.__props.sim=t;window.__props.s=s;return}
  people.begin();const BY=Y+5.98,pr={s,sim:9};
  if(s===4){const u=T-CUT[4],x=-3.55,bk=2.45,tr=S(T*52)*.010;
   const see=pose({lean:.34,head:.30,turn:.05,lL:[.10,.05,.08],lR:[-.12,.05,.10]}),back=pose({lean:-.12,head:.22,turn:.02,lL:[-.18,.05,.20],lR:[.26,.05,.15]}),dog=pose({lean:.10,twist:.25,head:.25,turn:.95,lL:[-.08,.06,.12],lR:[.20,.06,.14]});
   const p=seq([[0,see],[.45,see],[.80,back,.28],[bk+.06,back],[bk+.36,dog,.22]],u);p.turn+=tr*2;
   const zz=lerp(-9.99,-10.28,ss(.45,.85,u)),rl=ss(.50,.78,u),d2=ss(bk+.08,bk+.36,u);
   let hL=[lerp(x+.29,x+.26,rl),BY+lerp(.965,1.24,rl)+tr,lerp(-9.52,zz+.30,rl)],hR=[lerp(x-.29,x-.22,rl),BY+lerp(.965,1.20,rl)-tr,lerp(-9.52,zz+.30,rl)];
   hL=[lerp(hL[0],x+.52,d2),lerp(hL[1],BY+1.10,d2),lerp(hL[2],zz+.22,d2)];hR=[lerp(hR[0],x+.30,d2),lerp(hR[1],BY+1.02,d2),lerp(hR[2],zz+.42,d2)];
   pr.tw=[hL,hR,u];pr.u=u;pr.bk=bk;p.face=u<.4?F(1.2,.3,'line',.4):F(1.4,.75,'o',1);people.put(HERO,p,{x,y:BY,z:zz,yaw:lerp(.06,.30,d2)},{hL,hR},true)}
  else{pr.wheel=[WC[0],WC[1],WC[2],0];zend(T)}
  window.__props=pr;people.end()}};
'''
open('/root/xian16/film.js','w').write(head+old+body)

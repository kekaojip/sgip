src=open('/root/xian6/film.js').read()
i=src.index('const HIDE=');head=src[:i]   # 长相、站位、模拟函数都带着，只用站位
s2=open('/root/xian2/film.js').read()
j=src.index("const idle=(i,q)");idle=src[j:src.index("const OLD=look")]
k=src.index("const OLD=look");looks=src[k:src.index("// 跳车的四个人")]
body=r'''
const put=(l,p,x,z,yaw,y=Y,g=true,ik={})=>people.put(l,p,{x,y,z,yaw},ik,g);
'''+idle+looks+r'''
const CUT=[0,134/24,242/24,300/24,15],PGP=[[1.8,-4.6],[-3.4,-.9],[-.4,.9],[.9,-1.2]];
const face0=(m='smile',e=1)=>F(e,.1,m,.1);
const wchair=(x,z,y,p)=>people.put(OLD,p,{x:x+S(y)*.12,y:Y+.56,z:z+C(y)*.12,yaw:y},{},false);
const sit=(h=0,tu=0)=>pose({lean:.08,head:h,turn:tu,lL:[1.42,.1,1.3],lR:[1.42,.1,1.3],aL:[.62,.12,.75],aR:[.62,.12,.75]});
const rider=(x,z,y,h,tu,f)=>{const l=(a,b,c)=>[x+C(y)*a+S(y)*c,Y+b,z-S(y)*a+C(y)*c],p=pose({lean:.12,head:h,turn:tu});p.face=f;const q=l(0,.88,.86);people.put(RID,p,{x:q[0],y:q[1],z:q[2],yaw:y},{hL:l(.25,1.03,1.4),hR:l(-.25,1.03,1.4),fL:l(.12,.45,1.12),fR:l(-.12,.15,1.12)},false)};
const seq=(ks,t)=>{let a=ks[0];for(const b of ks.slice(1)){if(t<b[0]){return mix(a[1],b[1],ss(b[0]-(b[2]??.4),b[0],t))}a=b}return a[1]};
export default{W:1280,H:720,fps:24,duration:15.05,shots:[
 {id:'1',t0:0,t1:CUT[1],cam:()=>({at:[-2.72,Y+5.98+1.08,-10.05],dist:13.5,yaw:.30,pitch:.33,fov:13.2})},{id:'2',t0:CUT[1],t1:CUT[2],cam:()=>({at:[-.6,Y+1.4,-1.9],dist:28,yaw:.30,pitch:.5,fov:25.5})},
 {id:'3',t0:CUT[2],t1:CUT[3],cam:()=>({at:[6.2,Y+4.6,4.4],dist:15,yaw:-.42,pitch:.4,fov:25})},{id:'4',t0:CUT[3],t1:15.05,cam:()=>({at:[.9,Y+1.5,-1.9],dist:37,yaw:0,pitch:.61,fov:29.5})}],texts:[],look:{sun:'#fff',sunI:2.5,sunDir:[-.5,.8,-.3],sky:'#fff',gnd:'#888',hemiI:1.2,fog:'#888',fogD:[50,200],bg:'#888',exposure:1},
 build(st){people=new People(st.scene,220);window.__people=[people];const M=new THREE.MeshStandardMaterial({color:'#b5aa98'});for(const y of[Y,Y+5.98]){const g=new THREE.Mesh(new THREE.PlaneGeometry(y>Y?4:80,y>Y?2:80),M);g.rotation.x=-PI/2;g.position.set(y>Y?-2.4:0,y,y>Y?-10.5:0);st.scene.add(g)}},
 update(T){people.begin();const BY=Y+5.98,s=T<CUT[1]?1:T<CUT[2]?2:T<CUT[3]?3:4,t=T-CUT[s-1];const pr={s,t};
  if(s===1){
   const stand=pose({lean:.05,head:.10,turn:-.12,lL:[.05,.05,.05],lR:[-.04,.05,.05]}),lift=pose({lean:.02,head:-.02,turn:.10,lL:[.05,.05,.05],lR:[-.04,.05,.05]}),
    dog=pose({lean:.16,twist:.12,head:.30,turn:.80,lL:[.12,.05,.10],lR:[-.08,.05,.08]}),out=pose({lean:.30,head:.18,turn:.35,lL:[.10,.05,.08],lR:[-.12,.05,.10]}),out2=pose({lean:.40,head:.22,turn:-.55,lL:[.14,.05,.10],lR:[-.16,.05,.12]});
   const p=seq([[0,stand],[2.0,stand],[2.35,lift,.3],[2.55,lift],[3.05,dog,.45],[4.05,dog],[4.65,out,.55],[4.9,out],[5.4,out2,.45]],T);
   const wk=ss(4.0,4.6,T),z=lerp(-10.22,-9.97,wk),sh=(1-ss(1.75,2.05,T)),bt=S(T*2*PI*1.45),x=-3.55;
   if(wk>0&&wk<1){p.lL=[p.lL[0]+.35*S(wk*PI),.05,.1+.5*S(wk*PI)]}
   const up=lerp(1.20,1.02,ss(2.0,2.6,T))+sh*(.05+.11*Math.max(-.6,bt)),hy=lerp(up,.965,ss(4.25,4.75,T))+.20*S(PI*ss(4.05,4.7,T)),hz=lerp(z+.40+sh*.05*bt,-9.55+.035,ss(4.1,4.7,T)),hw=lerp(.27+.02*sh*bt,.29,ss(4.1,4.7,T)),dz=.10*ss(2.6,3.05,T)*(1-wk);
   const hL=[x+hw,BY+hy,hz-dz],hR=[x-hw,BY+hy-.03*sh*bt,hz+dz*.6];pr.tw=[hL,hR,sh*bt,wk];
   p.face=T<2.15?F(1,.05,'line',.1):F(1.05+.28*ss(2.35,2.7,T),.5,T<4.3?'o':'line',.9);people.put(HERO,p,{x,y:BY,z,yaw:lerp(.02,.22,ss(2.6,3.2,T)*(1-wk))},{hL,hR},true)}
  if(s===2){
   put(HERO,pose({lean:.24,head:.3}),-3.0,-9.98,.15,BY);
   const k=ss(0,.5,t)*0+t*.42,wx=1.6-S(.9)*(1.9-k),wz=.6-C(.9)*(1.9-k);pr.wheel=[wx,wz,.9,k];const sp=sit(.05+.03*S(t*2),.5*S(t*.9));sp.face=face0();wchair(wx,wz,.9,sp);
   {const p=P.walk(phase(k,'walk'));p.lean=.16;p.aL=[.95,.12,.4];p.aR=[.95,.12,.4];p.face=face0();put(CIV[3],p,wx-S(.9)*.62,wz-C(.9)*.62,.9)}
   rider(-1.4,-2.8,.8,-.1+.05*S(t*1.7),.7*S(t*.8+.6),face0());
   [[7,-3.6,1.2,-1.5],[9,-3.5,.1,-1.7],[12,-3.7,3.6,-1.5],[13,4.4,-3.9,2.9],[18,5.4,-3.8,3.3]].forEach(([i,x,z,y],n)=>{const q=S(t*2.2+n*1.7),p=pose({lean:.3+.06*q,head:.25+.08*S(t*1.6+n),turn:.25*S(t*.9+n),aL:[1.0+.15*q,.1,.5],aR:n%2?[1.1-.18*q,.1,.4]:[.1,.12,.3]});p.face=face0();put(CIV[i],p,x,z,y)});
   [[20,-6.1,.2,1.5],[21,-6.1,3.3,1.5],[22,4.9,-6.4,-.2]].forEach(([i,x,z,y],n)=>{const p=pose({lean:.12,turn:.3*S(t*1.1+n),aL:[.9+.2*S(t*3+n),.2,.9],aR:[1.3+.25*S(t*2.4+n*2),.2,.4]});p.face=face0(S(t*7+n)>0?'o':'smile');put(CIV[i],p,x,z,y)});
   [[4,.1,3.6,1.9],[5,.5,4.35,1.9],[15,3.9,-1.7,-.2],[16,3.15,-1.3,-.2],[26,-.6,-5.2,.4],[24,6.9,1.2,.2],[25,8.8,-4.2,.1],[27,8.2,-7.6,3.1],[28,-7.6,5.9,1.57],[29,-1.4,6.9,1.57],[30,3.4,7.6,-1.5],[31,7.8,7.0,1.5],[32,-6.4,7.4,-1.6],[33,11.2,1.2,.3],[34,2.3,-3.0,-2.2],[35,-8.0,1.6,3.0],[37,10.9,-6.2,.1]].forEach(([i,x,z,y],n)=>{const d=t*(1.0+.25*((n*7)%5)/4),p=P.walk(phase(d,'walk')+n*1.9);p.head=.03;p.turn=.2*S(t*.8+n);p.face=face0(i%3?'line':'smile');put(CIV[i],p,x+S(y)*d,z+C(y)*d,y)});
   [[39,5.0,.0,2.2],[40,5.7,-.6,-.9],[41,-1.3,1.6,.9],[42,-.7,2.2,-2.3]].forEach(([i,x,z,y],n)=>{const q=S(t*3+n*1.4),p=pose({head:.06*S(t*2+n),turn:.1,aR:n%2?[1.0+.25*q,.3,1.2]:[.05,.12,.2],aL:[.05+.05*q,.12,.2]});p.face=face0(S(t*9+n*2)>.2&&n%2===(t%2<1?1:0)?'o':'smile');put(CIV[i],p,x,z,y)})}
  if(s===3){const T0=.42;{const u=ss(T0+.25,T0+.6,t),p=mix(sit(.05,.3),sit(-.35,0),u);p.face=u>.5?F(1.25,.4,'line'):face0();wchair(1.6,.6,.9,p);pr.wheel=[1.6,.6,.9,0]}
   [[1,5.0,6.0],[2,8.3,6.6],[3,4.2,3.0],[6,5.2,1.4],[8,8.6,1.2],[9,3.0,5.0],[12,7.6,7.9],[13,6.4,-.6],[14,3.6,-1.4],[15,1.8,3.3],[16,9.6,6.9],[17,2.6,7.2],[20,.4,1.8],[21,6.6,8.8],[22,4.8,8.4],[23,8.9,-2.0]].forEach(([i,x,z],n)=>{const ye=Math.atan2(6.7-x,4.7-z)+(n%3-1)*.15,tr=T0+.12+((n*5)%7)*.09,mv=n%3!==1,y0=ye+[1.1,-.9,.7][n%3],d=mv?1.05*Math.min(0,t-tr):0,u=ss(tr,tr+.38,t);
     const wk=P.walk(phase(d+3,'walk')+n);wk.head=.04;const up=pose({head:-.45,turn:(n%5/4-.5)*.5,lean:-.05,aL:[.05,.12,.2],aR:i%4===0?[2.3,.3,.5]:[.06,.13,.3]}),p=mix(mv?wk:pose({head:.08,turn:.3*S(t*2+n)}),up,u);p.face=u>.5?F(1.25,.4,i%2?'o':'line'):face0('line');put(CIV[i],p,x+S(y0)*d,z+C(y0)*d,lerp(y0,ye,u))})}
  if(s===4){put(HERO,pose({lean:.22,head:.25,turn:.2*S(t*1.4),aL:[.95,.25,.5],aR:[.95,.25,.5],face:F(1.3,.5,'o')}),-3.0,-9.98,.15,BY);
   const stopat=(l,i,q,x,z)=>{const r=rng(i*13+2),yaw=Math.atan2(6.7-x,4.7-z)+(q-.5)*.9,tr=.1+r()*.75,mv=r()<.6,d=mv?1.05*Math.min(0,t-tr):0,u=ss(tr,tr+.35,t);const wk=mv?P.walk(phase(d+3,'walk')+i):pose({head:.05,turn:.4*S(t+i)});const p=mix(wk,idle(i,q),u);if(i%5===1&&t>1.2)p.turn=lerp(p.turn,(q>.5?.8:-.8),ss(1.2,1.6,t));p.face=u>.5?F(1.25,.5,i%3?'o':'line'):face0('line');put(l,p,x+S(yaw)*d,z+C(yaw)*d,yaw)};
   CP.forEach(([x,z,q],i)=>stopat(CIV[i],i,q,x,z));PGP.forEach(([x,z],i)=>stopat(PS[i],i+1,.4+i*.1,x,z));
   {const p=sit(-.3,0);p.face=F(1.1,.3,'line');wchair(WC[0],WC[1],WC[2],p);pr.wheel=[WC[0],WC[1],WC[2],0]}
   const K=trike(0);rider(K.x,K.z,K.yaw,-.35,.2*S(t),F(1.2,.3,'line'));pr.trike=[K.x,K.z,K.yaw,0,0,0]}
  window.__props=pr;people.end()}};
'''
out=head+body
open('/root/xian15/film.js','w').write(out)

// 库里耶尔矿难 1906。旁白时间表在 duan.json，镜头卡着旁白切。所有东西由时间 t 直接算
import * as THREE from 'three';
import {rng,ss,lin,hit,lerp,clamp,lerpA,pop} from '/engine/core.js';
import {People,P,mix,look,phase,pose} from '/engine/people.js';
import * as Q from '/engine/props.js';
import {SEG} from '/seg.js';
const PI=Math.PI,S=Math.sin,C=Math.cos,V=(x,y,z)=>new THREE.Vector3(x,y,z),T=i=>SEG[i][0],E_=i=>SEG[i][1];
const NO=`float h3(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.x+p.y)*p.z);}float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}float f3(vec3 p){return n3(p)*.52+n3(p*2.1+3.)*.27+n3(p*4.3+7.)*.14+n3(p*9.1+1.)*.07;}`;
const patch=(m,color,bump)=>{m.customProgramCacheKey=()=>color+bump;m.onBeforeCompile=o=>{o.vertexShader=o.vertexShader.replace('void main() {','varying vec3 wq,wn;void main() {').replace('#include <begin_vertex>','#include <begin_vertex>\nwq=(modelMatrix*vec4(position,1.)).xyz;wn=normalize(mat3(modelMatrix)*normal);');o.fragmentShader=o.fragmentShader.replace('void main() {',`varying vec3 wq,wn;${NO}\nvoid main() {`).replace('#include <color_fragment>',`#include <color_fragment>\n${color}`).replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>\n{vec3 p=wq;${bump}}`)};return m};
// 岩层：斜着的层理，夹几道黑亮的煤
const rockMat=()=>patch(new THREE.MeshStandardMaterial({roughness:.88}),`{vec3 p=wq;float n=f3(p*.55);float y=p.y+p.x*.045+(n-.5)*1.6;float b=fract(y*.36+.1);vec3 c=mix(vec3(.105,.088,.078),vec3(.19,.155,.125),smoothstep(.1,.7,n));c=mix(c,vec3(.135,.13,.135),smoothstep(.35,.5,b)*.7);float hc=h3(vec3(floor(y*.36+.1),3.,7.));float coal=smoothstep(.93-hc*.42,.97-hc*.42,b+(n3(p*2.)-.5)*.1)*step(.38,hc);c=mix(c,vec3(.022,.022,.027),coal);c*=.72+.56*f3(p*2.6);c=mix(c,vec3(.17,.12,.075),smoothstep(-1.5,-.2,p.y));if(wn.z<.5)c*=.8;diffuseColor.rgb=c;}`,
 `float e=.05;float a=f3(p*2.2);vec3 g=vec3(f3((p+vec3(e,0,0))*2.2)-a,f3((p+vec3(0,e,0))*2.2)-a,f3((p+vec3(0,0,e))*2.2)-a)/e;g-=dot(g,wn)*wn;normal=normalize(normal-(viewMatrix*vec4(g,0.)).xyz*.34);`);
// 雪地：雪里露泥，人走过的地方发黑
const snowMat=(mud='vec2(0.,0.)',r=9)=>patch(new THREE.MeshStandardMaterial({roughness:.95}),`{vec3 p=wq;float n=f3(vec3(p.xz*.42,2.));float w=smoothstep(${r.toFixed(1)},${(r*.35).toFixed(1)},length((p.xz-${mud})*vec2(.55,1.)));float k=smoothstep(.36,.44,n+.16-w*.24);vec3 c=mix(vec3(.12,.095,.08)*(0.7+.6*f3(vec3(p.xz*3.,1.))),vec3(.78,.83,.90),k);diffuseColor.rgb=c*(.93+.14*n3(vec3(p.xz*7.,4.)));}`,
 `float e=.06;float a=f3(vec3(p.xz*1.1,2.));vec3 g=vec3(f3(vec3((p.xz+vec2(e,0.))*1.1,2.))-a,0.,f3(vec3((p.xz+vec2(0.,e))*1.1,2.))-a)/e;normal=normalize(normal-(viewMatrix*vec4(g,0.)).xyz*.25);`);
const rockG=()=>{const g=new THREE.IcosahedronGeometry(1,3),p=g.attributes.position,v=new THREE.Vector3(),pl=[...Array(11)].map((_,i)=>{const a=i*2.39996,y=1-(i+.5)/5.5;const q=Math.sqrt(1-y*y);return[new THREE.Vector3(C(a)*q,y,S(a)*q),.70+.2*((S(i*91.7)*4375.5%1+1)%1)]});for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i).normalize();let r=1;for(const[n,d]of pl){const k=v.dot(n);if(k>.01)r=Math.min(r,d/k)}r*=1+.035*S(v.x*9+v.y*7)+.03*S(v.z*13-v.y*8);p.setXYZ(i,v.x*r,v.y*r*.85,v.z*r)}g.computeVertexNormals();return g};
const rubM=()=>patch(new THREE.MeshStandardMaterial({roughness:.85}),'diffuseColor.rgb*=.55+1.0*f3(wq*2.6);',`float e=.06;float a=f3(p*3.);vec3 g=vec3(f3((p+vec3(e,0,0))*3.)-a,f3((p+vec3(0,e,0))*3.)-a,f3((p+vec3(0,0,e))*3.)-a)/e;g-=dot(g,wn)*wn;normal=normalize(normal-(viewMatrix*vec4(g,0.)).xyz*.3);`);
const metal=c=>Q.mat(c,{metalness:.55,roughness:.4}),glow=(c,k=1)=>new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(k)});
/* ── 走位 ── */
function walker(keys,sig=.14){const a=keys[0][0],b=keys.at(-1)[0],dt=1/60,n=Math.ceil((b-a)/dt)+1,raw=[],o=[];for(let i=0;i<n;i++){const t=a+i*dt;let j=1;while(j<keys.length-1&&keys[j][0]<t)j++;const p=keys[j-1],q=keys[j],k=clamp((t-p[0])/(q[0]-p[0]||1));raw.push([lerp(p[1],q[1],k),lerp(p[2],q[2],k)])}
 const w=Math.round(sig/dt);let D=0;for(let i=0;i<n;i++){let x=0,z=0,s=0;for(let k=-2*w;k<=2*w;k++){const g=Math.exp(-k*k/(2*w*w)),q=raw[clamp(i+k,0,n-1)];x+=q[0]*g;z+=q[1]*g;s+=g}x/=s;z/=s;if(i)D+=Math.hypot(x-o[i-1].x,z-o[i-1].z);o.push({x,z,dist:D,v:0,yaw:0})}
 let yw=keys[0][3]??0;for(let i=0;i<n;i++){const p=o[Math.max(0,i-3)],q=o[Math.min(n-1,i+3)],d=Math.hypot(q.x-p.x,q.z-p.z);o[i].v=d/(6*dt);if(o[i].v>.2)yw=lerpA(yw,Math.atan2(q.x-p.x,q.z-p.z),.16);o[i].yaw=yw}
 return t=>{const f=clamp((t-a)/dt,0,n-1.001),i=f|0,k=f-i,p=o[i],q=o[i+1];return{x:lerp(p.x,q.x,k),z:lerp(p.z,q.z,k),dist:lerp(p.dist,q.dist,k),v:lerp(p.v,q.v,k),yaw:lerpA(p.yaw,q.yaw,k)}}}
const gait=(w,t,s=0)=>w.v>2.2?P.run(phase(w.dist)):w.v>.12?mix(P.stand(t,s),P.walk(phase(w.dist,'walk')),ss(.12,.6,w.v)):P.stand(t,s);
/* ── 巷道的地面高度 ── */
const fy=x=>x<=10?-14:x<16?lerp(-14,-14.6,(x-10)/6):x<24?lerp(-14.6,-16.4,(x-16)/8):x<30?lerp(-16.4,-17,(x-24)/6):-17,inc=x=>-14-.6875*(x+10);
const IX=300,CX=600,GX=800;   // 医务室、矿门口、墓地，各放一处
/* ── 人 ── */
const DUST='#b28a6c',SOOT='#75594a',LN=['#77705f','#6a6e74','#80745f','#5f6468','#8a7d68','#6b6354'],HAT='#33291f';
const RED='#b3382a',YEL='#e2ad2c';
const man=(i,o={})=>look(i+900,{shirt:LN[i%6],pants:['#3a3a3d','#45403a','#33363c'][i%3],skin:DUST,hair:'#16120f',style:i%4===1?'hair':'leather',hat:HAT,item:null,sleeve:true,hem:1,soot:SOOT,size:.97+(i%5)*.015,...o});
const DAD=man(0,{shirt:RED,style:'hair',size:1.02}),SON=man(1,{shirt:YEL,style:'hair',size:.82,wide:.92}),NENY=man(2,{shirt:'#5a7388',style:'hair',size:1.03}),WAT=man(3,{shirt:'#5e7a58',style:'leather'});
const CREW=[DAD,SON,NENY,WAT,...[4,5,6,7,8,9,10,11,12].map(i=>man(i))];
const RESC=i=>look(i+700,{shirt:['#2f3a4a','#3a3f48','#2a3340'][i%3],pants:'#23262c',skin:'#c9a184',style:'leather',hat:'#4a3a28',item:null,sleeve:true,hem:1});
const WID=i=>look(i+400,{shirt:'#17161a',pants:'#17161a',skirt:'#151417',style:'hood',hat:'#131216',skin:'#d8b09a',item:null,sleeve:true,size:.94+(i%4)*.02});
const TOWN=i=>i%3===0?WID(i):look(i+430,{shirt:['#3f4247','#4a4640','#33383f','#54504a','#5b5148'][i%5],pants:'#26272b',style:'cap',hat:['#2c2d30','#3a352f'][i%2],item:null,sleeve:true,hem:i%7!==2,...(i%7===2?{skirt:'#3b3a40',style:'hood',hat:'#4b4742'}:{})});
const lie=(o={})=>({...P.back(),aL:[.1,.3,.2],aR:[.15,.28,.3],lL:[.02,.07,.05],lR:[.03,.07,.08],...o});
let people,pf,L={},A={},vis;
// 镜头：[名字, 起, 止, 机位]
const SH=[];const shot=(id,t0,t1,cam)=>SH.push({id,t0,t1,cam});
const at=(x,y,z,dist,yaw,pitch,fov=26,o={})=>({at:[x,y,z],dist,yaw,pitch,fov,...o});
shot('xifu',0,6.75,(t,k)=>at(IX+.1,1.1,-.6,lerp(7,5.8,ss(0,.8,k)),.3,.2,27,{dof:.55}));
shot('zha',6.75,10.25,(t,k)=>at(6,-9.5,-2,lerp(104,98,ss(0,1,k)),-.1,.2,27,{dof:.12,shadow:52,shake:.9*ss(8.5,8.6,t)*(1-lin(8.8,10,t))}));
shot('sou',10.25,15.1,(t,k)=>at(CX+1.2,1.1,-3,lerp(13,10.5,ss(0,.7,k)),.3,.3,27));
shot('mafang',15.1,21.35,(t,k)=>at(lerp(33.1,32.2,ss(.2,.75,k)),-15.95,-2.4,lerp(8.6,6.6,ss(.2,.75,k)),.62,.3,29,{dof:.6,shadow:9}));
shot('huozhe',21.35,23.75,(t,k)=>at(31.3,-16,-2.2,lerp(6.6,7.4,k),.5,.24,30,{dof:.6,shadow:9}));
shot('shisan',23.75,27.5,(t,k)=>at(lerp(32.2,35.4,ss(0,1,k)),-15.95,-2.2,7.2,.12,.2,28,{dof:.6,shadow:9}));
shot('fuzi',27.5,29.1,(t,k)=>at(35.5,-15.95,-1.9,lerp(6,5.5,k),-.12,.16,27,{dof:.8,shadow:8}));
shot('liangdao',29.1,32.75,(t,k)=>at(-7,-18,-2,lerp(62,58,ss(0,1,k)),.0,.16,28,{dof:.12,shadow:40}));
shot('pao',32.75,36.8,(t,k)=>{const x=lerp(17.5,8,lin(32.75,36.8,t));return at(x-.6,-23.8,-2.2,9.2,.35,.2,28,{dof:.6,shadow:9})});
shot('gun',36.8,41.85,(t,k)=>{const q=ss(38.75,41.35,t),x=lerp(-3.4,5.6,q);return at(x,inc(x)+1.1,-2.2,lerp(11,10,k),.22,.2,29,{dof:.5,shadow:11,shake:.05*ss(38.8,39,t)*(1-lin(41,41.6,t))})});
shot('wu',41.85,44.1,(t,k)=>at(8.2,-24.4,-2.2,lerp(8.2,7.4,k),.25,.42,27,{dof:.6,shadow:9}));
shot('shupi',44.1,47.35,(t,k)=>at(14.2,-23.95,-2.2,lerp(6,5,ss(0,1,k)),.5,.16,27,{dof:.8,shadow:8}));
shot('koutou',47.35,51.2,(t,k)=>at(14.15,-23.85,-2.2,lerp(4.4,3.7,ss(0,1,k)),-.35,.14,26,{dof:.9,shadow:8}));
shot('sihu',51.2,54.2,(t,k)=>at(-26.6,-23.8,-2.4,lerp(11,9.4,ss(0,1,k)),-.3,.2,28,{dof:.6,shadow:10}));
shot('wa',54.2,57.1,(t,k)=>{const x=digX(t);return at(x-1.6,-23.9,-2.3,8.2,-.35,.18,28,{dof:.6,shadow:9})});
shot('ta',57.1,58.3,(t,k)=>at(-10.6,-23.9,-2.3,lerp(8.2,9.4,k),-.35,.18,28,{dof:.5,shadow:9,shake:.22*(1-lin(57.3,58.2,t))}));
shot('shui',58.3,59.85,(t,k)=>at(-29.75,-24.4,-1.95,lerp(4.7,4.3,k),-.5,.3,26,{dof:.8,shadow:7}));
shot('ma',59.85,62.7,(t,k)=>at(-32.6,-23.75,-2.5,lerp(7,6.1,ss(0,1,k)),.42,.14,27,{dof:.7,shadow:8}));
shot('hei',62.7,73.35,(t,k)=>at(1.5,-12.75,-2.3,lerp(9.6,8,ss(0,.8,k)),.08,.14,28,{dof:.5,shadow:9}));
shot('bao',73.35,76.3,(t,k)=>at(1.45,-13.1,-2.3,lerp(5.2,4.5,ss(0,1,k)),.35,.16,26,{dof:.8,shadow:8}));
shot('laiguo',76.3,80.4,(t,k)=>at(1.5,-12.7,-2.3,lerp(9.6,9.2,k),.2,.17,28,{dof:.5,shadow:10}));
shot('sanhao',80.4,84.0,(t,k)=>at(-24.7,lerp(-12.7,-10.9,ss(.05,.75,k)),-2.4,12.6,.3,lerp(.12,-.26,ss(.05,.75,k)),34,{dof:.4,shadow:12}));
shot('dao',84.0,87.1,(t,k)=>at(lerp(4,14,ss(0,1,k)),-13,-2,lerp(52,46,ss(0,1,k)),-.04,.14,28,{dof:.12,shadow:36}));
shot('mo',87.1,90.3,(t,k)=>{const x=lerp(15,18.4,lin(87.1,90.3,t));return at(x,fy(x)+1.15,-2.3,8.8,.38,.15,28,{dof:.6,shadow:10})});
shot('feng',90.3,92.5,(t,k)=>at(22.6,fy(22.6)+1.25,-2.2,lerp(4.6,4.2,k),.45,.1,27,{dof:.8,shadow:8}));
shot('deng',92.5,95.3,(t,k)=>at(lerp(23.5,24.5,k),fy(24)+1.35,-2.3,5.4,-PI/2+.16,.1,34,{dof:.45,focus:5,shadow:9}));
shot('men',95.3,97.0,(t,k)=>at(29.6,-15.85,-2.3,lerp(5.6,5,k),-.62,.14,28,{dof:.7,shadow:8}));
shot('qiang',97.0,100.3,(t,k)=>at(CX-7.6,1.5,-6,lerp(20,15.5,ss(0,1,k)),.22,.36,27,{shadow:20}));
shot('cai',100.3,102.55,(t,k)=>at(CX-7.4,1.45,-6.6,lerp(7.6,7,k),.3,.2,27,{dof:.8}));
shot('tou',102.55,106.1,(t,k)=>at(IX+1.75,.98,-2.6,lerp(6.7,6,ss(0,1,k)),-.32,.3,27,{dof:.7}));
shot('shang',106.1,108.6,(t,k)=>at(IX+2.05,1.0,-2.95,lerp(4.3,3.8,k),-.2,.4,25,{dof:.8}));
shot('bing',108.6,113.0,(t,k)=>at(IX+1.45,.82,-2.5,lerp(7.2,6.2,ss(0,1,k)),-.12,.5,27,{dof:.6}));
shot('daifu',113.0,116.4,(t,k)=>at(IX+1.75,1.0,-2.9,lerp(6,5.3,ss(0,1,k)),-.4,.36,27,{dof:.7}));
shot('jiu',116.4,120.25,(t,k)=>at(IX+1.1,.7,-2.95,lerp(4.9,4.2,ss(0,1,k)),-.05,.72,26,{dof:.7}));
shot('niang',120.25,122.6,(t,k)=>at(IX+.35,.95,-.9,7.4,.42,.28,27,{dof:.55}));
shot('che',122.6,126.55,(t,k)=>at(IX+1.75,.98,-2.6,lerp(5.4,4.5,ss(0,.8,k)),-.4,.34,26,{dof:.8}));
shot('shizi',126.55,130.05,(t,k)=>at(GX,lerp(.6,1.5,ss(0,1,k)),lerp(-1,-13,ss(0,1,k)),lerp(9,34,ss(0,1,k)),.25,lerp(.12,.48,ss(0,1,k)),30,{dof:.35,shadow:30}));
shot('houlai',130.05,133.2,(t,k)=>at(CX+.6,1.2,-5,lerp(16,14,ss(0,1,k)),-.3,.28,27,{shadow:16}));
shot('san',133.2,139.3,(t,k)=>at(CX+1.4,lerp(1.05,1.2,k),1.2,lerp(12.5,10.4,ss(0,.7,k)),.24,.17,28,{dof:.6,shadow:14}));
const digX=t=>lerp(-21.6,-9.6,ss(54.1,57.1,t));
export default{W:1280,H:720,fps:24,duration:139.2,
 look:{sun:'#ffd8a6',sunI:4,sunDir:[-.6,.8,.5],hemiI:1.3,fogD:[70,230],exposure:.85,sunY:1,far:320,vig:.34,ao:1.1},
 shots:SH,
 texts:[{kind:'tag',right:1,fs:19,t0:.2,t1:6.4,text:'真实事件 · 动画演绎'},{kind:'title',y:.66,t0:6.95,t1:10,text:'1906 年 3 月 10 日\n法国 库里耶尔煤矿'},
  {kind:'tag',fs:26,t0:10.4,t1:14.9,text:'第 3 天'},{kind:'tag',fs:26,t0:15.3,t1:21.2,text:'第 20 天 · 井下 306 米'},
  {kind:'bubble',t0:29.6,t1:32.6,text:'爹',at:()=>[-27,-22.6,-1],dx:.2},{kind:'bubble',t0:30.2,t1:32.6,text:'儿子',at:()=>[13,-22.6,-1],dx:.2},
  {kind:'tag',fs:26,t0:32.9,t1:41.7,text:'第 1 天'},{kind:'tag',fs:26,t0:62.9,t1:65.5,text:'第十几天'},
  {kind:'tag',fs:26,t0:78.1,t1:80.3,text:'15 天前 · 同一个地方'},{kind:'tag',fs:26,t0:92.7,t1:101.9,text:'第 20 天'},
  {kind:'tag',fs:26,t0:130.2,t1:133,text:'很多年以后'},{kind:'tag',fs:30,t0:133.4,t1:138.6,text:t=>`3 月 ${Math.round(lerp(10,31,lin(134.2,135.7,t)))} 日`},
  ...SEG.map((s,i)=>({kind:'line',t0:s[0]-.03,t1:Math.min(s[1]+.28,(SEG[i+1]?.[0]??1e9)-.03),text:s[2]}))],
 fx:t=>{const f=(a,b,c,d)=>ss(a,b,t)*(1-ss(c,d,t)),q=(a,d)=>t>=a?Math.max(0,1-(t-a)/d):0;return{fade:Math.max(f(62.3,62.65,62.75,63.6)*1,f(6.55,6.72,6.76,6.95),lin(138.2,139,t),f(126.3,126.52,126.57,126.9),f(129.85,130.02,130.07,130.4)),tint:[1,.93,.8,Math.max(q(8.6,.35)*.75,q(78,.22)*.8,q(95.75,.4)*.0)]}},
 build(st){const s=st.scene,r=rng(77);
  vis={U:new THREE.Group(),I:new THREE.Group(),C:new THREE.Group(),G:new THREE.Group()};for(const k in vis)s.add(vis[k]);
  buildMine(vis.U,r,this);buildRoom(vis.I,r);buildGate(vis.C,r);buildGraves(vis.G,r);
  A.L=[...Array(5)].map(()=>{const l=new THREE.PointLight('#ffb35c',0,12,1.5);s.add(l);return l});
  pf=puffs(s);A.snow=snowfall(s,r);people=new People(s,230,Q.clothBump());window.__people=[people]},
 update(t,sh,st){const id=sh.id,G=/^(xifu|tou|shang|bing|daifu|jiu|niang|che)$/.test(id)?'I':/^(sou|qiang|cai|houlai|san)$/.test(id)?'C':id==='shizi'?'G':'U';
  for(const k in vis)vis[k].visible=k===G;
  const set=(sun,I,dir,sky,gd,hI,fog,ex)=>{st.look.sunDir=dir;st.sun.color.set(sun);st.sun.intensity=I;st.hemi.color.set(sky);st.hemi.groundColor.set(gd);st.hemi.intensity=hI;st.scene.fog.color.set(fog);st.scene.background.set(fog);st.mP.uniforms.ex.value=ex};
  A.L.forEach(l=>l.intensity=0);const lamp=(i,x,y,z,I,d=12,c='#ffb35c')=>{const l=A.L[i];l.position.set(x,y,z);l.intensity=I*(1+.05*S(t*13+i)+.03*S(t*29+i*2));l.distance=d;l.color.set(c)};
  const deep=(k=1,sky='#7f9cc4')=>set('#9db8e6',.95*k,[.22,.42,1],sky,'#2a2622',.42*k,'#0b0c10',1.05);
  pf.begin();people.begin();A.lan=0;A.lant.forEach(o=>o.visible=false);const lan=(x,y,z)=>{const o=A.lant[A.lan++];o.visible=true;o.position.set(x,y,z)};
  SON.wound=(t>15&&t<29.1)||(t>41.9&&t<116.4);SON.bandage=t>=116.4&&t<127;st.aim(sh,t);const dk=/^(hei|bao|laiguo)$/.test(id);const put=(l,p,a,ik,g)=>people.put(dk&&l.soot?{...l,soot:'#94765f'}:l,id==='hei'?{...p,head:p.head+(l===DAD?.1+.16*ss(71.7,72.4,t):.1)}:p,a,ik||{},g),X={t,id,st,set,deep,lamp,lan,put};
  A.snow.show(G==='C'||G==='G'||(G==='U'&&/^(zha|dao|liangdao)$/.test(id)),t,G==='C'?CX:G==='G'?GX:6,G==='U');
  (G==='U'?mine:G==='I'?room:G==='C'?gate:graves)(X);people.end();pf.end(st)}
};
/* ═════════ 矿井剖面 ═════════ */
function rough(p,r,j=.13){const o=[];for(let i=0;i<p.length;i++){const a=p[i],b=p[(i+1)%p.length],L=Math.hypot(b[0]-a[0],b[1]-a[1]),fl=a[2]||0,n=fl?1:Math.max(1,Math.round(L/.7));o.push(a);for(let k=1;k<n;k++){const q=k/n;o.push([lerp(a[0],b[0],q)+(r()-.5)*j,lerp(a[1],b[1],q)+(r()-.5)*j*1.6])}}return new THREE.Shape(o.map(q=>new THREE.Vector2(q[0],q[1])))}
function buildMine(g,r,film){const m=rockMat(),ex=s=>{const e=new THREE.ExtrudeGeometry(s,{depth:5,bevelEnabled:false});const o=new THREE.Mesh(e,m);o.position.z=-5;o.castShadow=o.receiveShadow=true;g.add(o)};
  // 上半块、下半块岩石；第三个数为 1 的边保持笔直
  ex(rough([[-24,-10.7],[-24,0,1],[39.5,0,1],[39.5,-13.4],[30,-13.4],[30,-14.2],[24,-14],[16,-12.1],[10,-10.9],[-9,-10.7]],r));
  const lo=rough([[-90,0,1],[-27.5,0],[-27.5,-14,1],[-10,-14,1],[6,-25,1],[20,-25],[20,-21.8],[6.2,-21.8],[-5.35,-14,1],[10,-14,1],[16,-14.6,1],[24,-16.4,1],[30,-17,1],[39.5,-17],[39.5,-18.6],[43,-18.6],[43,0,1],[110,0,1],[110,-60,1],[-90,-60,1]],r);
  lo.holes.push(rough([[-36,-25,1],[-7.6,-25],[-7.6,-22.7],[-21.5,-22.6],[-22.5,-21.7],[-36,-21.7]].reverse(),r));ex(lo);
  const bk=new THREE.Mesh(new THREE.PlaneGeometry(200,62),m);bk.position.set(10,-31,-5);bk.receiveShadow=true;g.add(bk);
  // 木架、横梁、铁轨、碎煤
  const po=[],be=[],ra=[],sl=[],co=[],fr=(x,y,h)=>{po.push({x,y:y+h/2,z:-4.75,s:[1,h,1]});be.push({x,y:y+h-.12,z:-2.6,s:[.26,.24,4.9]})};
  for(let x=-22.6;x<10;x+=2.1)if(x<-10.6||x>-4.4)fr(x,-14,3.2);for(let x=8;x<20;x+=2.1)fr(x,-25,3.1);for(let x=-35;x<-22;x+=2.1)fr(x,-25,3.2);for(let x=11.4;x<29;x+=2)fr(x,fy(x),x<14?2.8:2.4);for(let x=31.6;x<39;x+=2.4)fr(x,-17,3.5);
  for(let x=-8.6;x<5.6;x+=2)fr(x,inc(x),3.1);
  const railY=x=>x>30?null:fy(x);for(let x=-23;x<29.5;x+=.75){if(x>-10&&x<-5.4)continue;sl.push({x,y:fy(x)+.03,z:-2.7,s:[.16,.07,1.2]});for(const z of[-2.35,-3.05])ra.push({x:x+.37,y:fy(x+.37)+.1,z,rz:Math.atan2(fy(x+.74)-fy(x),.74),s:[.78,.07,.05]})}
  for(const[a,b]of[[-35.6,-22],[6.8,19.6]])for(let x=a;x<b;x+=.75){sl.push({x,y:-24.97,z:-3,s:[.16,.07,1.2]});for(const z of[-2.65,-3.35])ra.push({x:x+.37,y:-24.9,z,s:[.78,.07,.05]})}
  for(let i=0;i<900;i++){const k=r(),x=k<.4?lerp(-23.5,29,r()):k<.62?lerp(6.4,19.6,r()):k<.84?lerp(-35.7,-8,r()):lerp(-10,6,r()),y=k<.4?(x>-10&&x<-5.3?-99:fy(x)):k<.84?-25:inc(x);co.push({x,y:y+.02,z:-(.15+Math.pow(r(),.8)*4.7),rx:r()*3,ry:r()*3,s:.04+r()*r()*.17,c:['#17171b','#26231f','#3a332c','#101014'][r()*4|0]})}
  const wood=Q.mat('#6a4f35',{roughness:.92}),ro=rockG();Q.inst(new THREE.CylinderGeometry(.13,.15,1,9),wood,po,g);Q.inst(new THREE.BoxGeometry(1,1,1),wood,be,g);Q.inst(new THREE.BoxGeometry(1,1,1),Q.mat('#4a3626'),sl,g);Q.inst(new THREE.BoxGeometry(1,1,1),metal('#7a736b'),ra,g);Q.inst(ro,rubM(),co,g);
  A.post=Q.cyl(.15,.17,3.15,wood,14.75,-23.45,-2.35,g,12);for(let i=0;i<7;i++){const b=Q.box(.05,.5+r()*.5,.03,'#4b3521',14.75+C(i*.9)*.16,-23.5+(r()-.5)*1.6,-2.35+S(i*.9)*.16,g);b.rotation.y=-i*.9+PI/2}
  // 三号井里卡死的梁和罐笼
  A.jam=new THREE.Group();g.add(A.jam);for(let i=0;i<26;i++){const b=Q.box(.24,.24,2.4+r()*2.6,i%4?'#5b4430':'#6d6a66',-25.75+(r()-.5)*2,-7.2+(r()-.5)*2.6,-2.5+(r()-.5)*2.4,A.jam);b.rotation.set(r()*3,r()*3,r()*3)}
  const cg=new THREE.Group();for(const x of[-.9,.9])for(const z of[-1.1,1.1])Q.box(.09,2.4,.09,metal('#6f6860'),x,1.2,z,cg);for(const y of[.05,2.4])Q.box(2,.1,2.4,metal('#5a544d'),0,y,0,cg);for(let i=0;i<5;i++)Q.box(.03,2.3,2.2,metal('#4d4842'),-.9+i*.45,1.2,-1.1,cg).scale.z=.02;A.cage=cg;g.add(cg);
  for(const x of[-25.75,41.25])for(const q of[-1.45,1.45])for(const z of[-4.5]){const b=Q.box(.16,x<0?14:18.5,.16,'#5b4632',x+q,x<0?-7:-9.25,z,g)}
  // 挖的那段：岩石塞子往后退
  A.plug=new THREE.Mesh(new THREE.BoxGeometry(1,2.6,5),m);A.plug.castShadow=A.plug.receiveShadow=true;g.add(A.plug);
  A.fall=Q.inst(ro,rubM(),[...Array(150)].map(()=>({x:0,y:0,z:0,s:.1,c:['#4a443d','#5a4f43','#2c2c31','#665a4b'][r()*4|0]})),g);A.fr=[...Array(150)].map(()=>[r(),r(),r(),r()]);
  const rub=[];for(const[x,y,w]of[[-35.3,-25,1.4],[19.3,-25,1.2],[-26.6,-14.0,1.6]])for(let i=0;i<70;i++){const a=r(),q=r();rub.push({x:x+(a-.5)*w*2.2,y:y+q*(1-Math.abs(a-.5)*1.7)*1.5,z:-.3-r()*4.4,rx:r()*3,ry:r()*3,s:.12+r()*r()*.4,c:['#4a443d','#5a4f43','#2c2c31'][r()*3|0]})}Q.inst(ro,rubM(),rub,g);
  // 马房
  const bw=Q.brick();for(const[z,w]of[[-.75,1.5],[-3.95,2.1]])Q.mesh(Q.uvBox(.22,3.5,w,1.5),bw,30,-15.25,z,g);Q.mesh(Q.uvBox(.22,1.35,1.4,1.5),bw,30,-14.2,-2.2,g);A.door=new THREE.Group();A.door.position.set(30.02,-17,-2.88);for(let i=0;i<5;i++)Q.box(.06,2.1,.25,i%2?'#7a5a3a':'#6c4e32',0,1.07,.14+i*.265,A.door);for(const y of[.4,1.75])Q.box(.09,.13,1.3,'#4d3824',.03,y,.68,A.door);g.add(A.door);
  const hay=[];for(let i=0;i<900;i++)hay.push({x:lerp(30.5,39.2,r()),y:-16.98+r()*.05,z:-r()*4.8,ry:r()*6,rz:(r()-.5)*.3,s:[.22+r()*.2,.012,.015],c:['#c9a75a','#a98a45','#dcbf78'][r()*3|0]});for(let i=0;i<700;i++){const a=r()*6.28,q=r();hay.push({x:38.3+C(a)*q*.8,y:-16.95+(1-q)*.75*r(),z:-.9+S(a)*q*.7,ry:r()*6,rz:(r()-.5),s:[.26,.012,.016],c:['#c9a75a','#b7964c','#dcbf78'][r()*3|0]})}Q.inst(new THREE.BoxGeometry(1,1,1),Q.mat('#ffffff',{roughness:.9}),hay,g);
  Q.box(2.6,.5,.6,'#6c4e32',36.6,-16.2,-4.55,g);Q.box(.018,1.1,.018,'#3a2f24',34.2,-13.95,-2.2,g);Q.box(.12,.14,4.6,'#6a4f35',34.2,-13.46,-2.6,g);for(const x of[33.4,35.2])Q.box(.1,1.5,2,'#5e4329',x,-16.2,-4,g);A.horse=horse('#6b4a33');A.horse.position.set(36.5,-17,-3);A.horse.rotation.y=-1.25;g.add(A.horse);A.horse2=horse('#8b8073');A.horse2.position.set(-33.7,-25,-2.9);A.horse2.rotation.y=1.2;g.add(A.horse2);
  A.pail=new THREE.Group();Q.mesh(new THREE.CylinderGeometry(.17,.13,.3,16,1,true),new THREE.MeshStandardMaterial({color:'#8d9294',metalness:.6,roughness:.4,side:THREE.DoubleSide}),0,.15,0,A.pail);Q.cyl(.13,.13,.02,'#7a7f81',0,.01,0,A.pail,16);g.add(A.pail);
  A.pick=new THREE.Group();Q.cyl(.022,.026,.95,'#8a6a44',0,0,0,A.pick,8);const ph=Q.mesh(new THREE.TorusGeometry(.5,.028,6,14,1.15),metal('#8f8c88'),0,-.02,0,A.pick);ph.rotation.z=PI/2-.575;ph.position.y=-.02;g.add(A.pick);
  // 通风口的风：碎布条
  A.rag=[...Array(10)].map(()=>{const m=Q.box(.13,.012,.09,'#c9bb9c',0,0,0,g);m.castShadow=false;return m});
  A.lant=[...Array(7)].map(()=>{const o=new THREE.Group();Q.cyl(.05,.055,.05,metal('#a08a52'),0,0,0,o,10);Q.mesh(new THREE.CylinderGeometry(.038,.038,.11,10),glow('#ffcf7a',3.2),0,.08,0,o).castShadow=false;Q.cyl(.05,.045,.06,metal('#a08a52'),0,.165,0,o,10);const h=Q.mesh(new THREE.TorusGeometry(.045,.006,5,14),metal('#a08a52'),0,.23,0,o);g.parent.add(o);return o});
  // 那条旧道：一串光点
  A.trail=[...Array(46)].map((_,i)=>{const x=lerp(-1,41,i/45),m=Q.mesh(new THREE.SphereGeometry(.24,10,8),glow('#ffd37a',2.6),x,(x>39.5?-16:fy(Math.min(x,39)))+1.2,-1.4,g);m.castShadow=false;return m});
  /* 地面上 */
  const gr=new THREE.PlaneGeometry(240,90,1,1);gr.rotateX(-PI/2);const gm=new THREE.Mesh(gr,snowMat('vec2(6.,-16.)',22));gm.position.set(6,.03,-45);gm.receiveShadow=true;g.add(gm);
  for(const[x,z,w,ro2]of[[-44,-9,10],[-34.5,-9,8],[-15,-8,11],[-3,-8,11],[9,-8,11],[21,-8,11],[56,-9,12],[70,-9,12],[-50,-24,12],[-20,-22,12],[-6,-22,12],[8,-22,12],[22,-22,12],[60,-24,14],[-10,-38,14],[8,-38,14],[28,-38,14],[52,-40,14]]){const h=Q.house({w,h:3.6,d:5.4,wins:w>9?3:2,door:true,awn:null,roof:'#4d4a4c'});h.position.set(x,0,z);g.add(h);const c=Q.mesh(Q.uvBox(.6,1.5,.6,1.4),bw,x+w*.3,5.6,z,g);const sn=Q.box(w+.5,.09,3.0,'#e9eef5',x,4.47,z+1.42,g);sn.rotation.x=.505;sn.position.y=4.52}
  for(const[x,h]of[[-25.75,15],[41.25,15]]){const f=headframe(h);f.position.set(x,0,-2.5);g.add(f);(A.wh=A.wh||[]).push(f.w)}
  Q.mesh(Q.uvBox(9,7,8,1.6),bw,-36.2,3.5,-16,g);Q.mesh(Q.uvBox(9,7,8,1.6),bw,48,3.5,-20,g);for(const[x,z,h]of[[-52,-34,26],[36,-32,30]]){Q.mesh(new THREE.CylinderGeometry(.9,1.4,h,18),bw,x,h/2,z,g)}
  A.boom=[...Array(8)].map(()=>{const l=new THREE.PointLight('#ff8a2c',0,26,1.2);g.add(l);return l}).slice(0,0);
}
function headframe(h){const g=new THREE.Group(),m=Q.mat('#4a4642',{metalness:.35,roughness:.55}),bar=(a,b,w=.22)=>{const A0=V(...a),B0=V(...b),o=Q.box(w,A0.distanceTo(B0),w,m,0,0,0,g);o.position.copy(A0).lerp(B0,.5);o.quaternion.setFromUnitVectors(V(0,1,0),B0.sub(A0).normalize())};
  for(const x of[-1.7,1.7])for(const z of[-1.8,1.8]){bar([x*1.25,0,z*1.2],[x*.75,h,z*.7]);}for(let y=0;y<h-1;y+=3){const k=1-y/h*.4,q=1-(y+3)/h*.4;for(const z of[-1,1]){bar([-1.9*k,y,z*2*k],[1.9*q,y+3,z*2*q],.12);bar([1.9*k,y,z*2*k],[-1.9*q,y+3,z*2*q],.12);bar([-1.9*q,y+3,z*2*q],[1.9*q,y+3,z*2*q],.14)}for(const x of[-1,1])bar([x*1.9*k,y,-2*k],[x*1.9*q,y+3,2*q],.12)}
  bar([-1.3,h,0],[-9,0,0],.3);bar([-1.3,h*.62,0],[-9,0,0],.2);Q.box(3.6,.18,3.4,m,0,h,0,g);g.w=[];for(const z of[-.55,.55]){const w=new THREE.Group();w.position.set(0,h+1.35,z);Q.mesh(new THREE.TorusGeometry(1.25,.07,8,34),m,0,0,0,w);for(let i=0;i<6;i++){const s=Q.box(.05,2.45,.05,m,0,0,0,w);s.rotation.z=i*PI/6}g.add(w);g.w.push(w)}for(const x of[-.0])for(const z of[-1,1])bar([-1.5,h,z],[0,h+1.35,z],.16),bar([1.5,h,z],[0,h+1.35,z],.16);return g}
function horse(c){const g=new THREE.Group(),m=Q.mat(c,{roughness:.8}),d=Q.mat('#1d1713',{roughness:.9}),el=(r,x,y,z,sx,sy,sz,p=g,mm=m)=>{const o=Q.mesh(new THREE.SphereGeometry(r,18,14),mm,x,y,z,p);o.scale.set(sx,sy,sz);return o};
  el(.34,0,1.14,-.02,.92,.98,1.95);el(.33,0,1.16,-.5,.95,1.05,.95);el(.32,0,1.14,.42,.9,1.08,.9);
  g.n=new THREE.Group();g.n.position.set(0,1.32,.58);g.add(g.n);const nk=Q.mesh(new THREE.CylinderGeometry(.12,.21,.72,14),m,0,.26,.16,g.n);nk.rotation.x=.62;nk.scale.z=1.25;g.h=new THREE.Group();g.h.position.set(0,.55,.36);g.n.add(g.h);const hd=Q.mesh(new THREE.CylinderGeometry(.075,.13,.52,12),m,0,-.1,.2,g.h);hd.rotation.x=2.15;hd.scale.x=.85;el(.125,0,.02,.03,.9,1.05,1.05,g.h);el(.08,0,-.22,.41,.95,.85,1,g.h,d);for(const s of[-1,1]){const e=Q.mesh(new THREE.ConeGeometry(.04,.14,8),m,s*.07,.17,-.02,g.h);el(.018,s*.105,.03,.1,1,1,1,g.h,d)}
  for(let i=0;i<9;i++){const q=i/8;Q.box(.05,.2,.12,d,0,.62-q*.6,.22-q*.36,g.n).rotation.x=.6}
  for(const x of[-.17,.17])for(const z of[-.55,.45]){Q.mesh(new THREE.CylinderGeometry(.095,.06,.5,10),m,x,.72,z,g);Q.mesh(new THREE.CylinderGeometry(.052,.045,.42,10),m,x,.29,z+.01,g);Q.mesh(new THREE.CylinderGeometry(.06,.08,.1,10),d,x,.05,z+.02,g)}
  const tl=Q.mesh(new THREE.CylinderGeometry(.05,.02,.7,8),d,0,.95,-.86,g);tl.rotation.x=.22;return g}
/* 雾、烟、灰：一批软团子，每帧重新摆 */
function puffs(s){const N=700,p=new Float32Array(N*3),c=new Float32Array(N*4),z=new Float32Array(N*2),g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('c4',new THREE.BufferAttribute(c,4));g.setAttribute('sz',new THREE.BufferAttribute(z,2));
  const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{h:{value:720}},vertexShader:'attribute vec4 c4;attribute vec2 sz;uniform float h;varying vec4 v;varying float q;void main(){v=c4;q=sz.y;vec4 m=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*m;gl_PointSize=min(700.,sz.x*h*projectionMatrix[1][1]*.5/-m.z);}',fragmentShader:`varying vec4 v;varying float q;${NO}void main(){vec2 p=gl_PointCoord-.5;float r=length(p)*2.;float n=f3(vec3(p*3.,q*17.));float a=smoothstep(1.,.2,r+(n-.5)*1.1)*smoothstep(1.,.7,r);gl_FragColor=vec4(v.rgb*(.75+.5*n),v.a*a);}`});
  const o=new THREE.Points(g,m);o.frustumCulled=false;o.renderOrder=5;s.add(o);let i=0;const cc=new THREE.Color();return{begin(){i=0},add(x,y,zz,size,col,a,seed=0,mul=1){if(i>=N||a<=.004)return;p.set([x,y,zz],i*3);cc.set(col);c.set([cc.r*mul,cc.g*mul,cc.b*mul,a],i*4);z.set([size,seed],i*2);i++},end(st){m.uniforms.h.value=st.h;g.setDrawRange(0,i);for(const k in g.attributes)g.attributes[k].needsUpdate=true}}}
function snowfall(s,r){const n=2600,p=new Float32Array(n*3),q=new Float32Array(n);for(let i=0;i<n;i++){p[i*3]=(r()-.5)*70;p[i*3+1]=r()*18;p[i*3+2]=(r()-.6)*60;q[i]=r()}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('q',new THREE.BufferAttribute(q,1));const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{t:{value:0},h:{value:720},b:{value:0}},vertexShader:'attribute float q;uniform float t,h,b;varying float a;void main(){vec3 p=position;p.y=mod(p.y-t*(.9+q*.8),18.);p.x+=sin(t*.7+q*30.)*.5+t*.25;p.x=mod(p.x+35.,70.)-35.;vec4 m=modelViewMatrix*vec4(p*vec3(1.+b,1.,1.),1.);gl_Position=projectionMatrix*m;gl_PointSize=clamp((.035+q*.035)*(1.+b*3.)*h*projectionMatrix[1][1]*.5/-m.z,1.,14.);a=.45+q*.45;}',fragmentShader:'varying float a;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(vec3(1.1),a*smoothstep(1.,.3,d));}'});const o=new THREE.Points(g,m);o.frustumCulled=false;s.add(o);
  return{show(v,t,x,wide){o.visible=v;m.uniforms.t.value=t;m.uniforms.b.value=wide?1:0;o.position.set(x,.1,wide?-31:0)}}}
/* 井下所有戏 */
function mine(X){const{t,id,st,set,deep,lamp,lan,put}=X;
  A.trail.forEach((m,i)=>{const k=id==='dao'?ss(84.1+i*.05,84.35+i*.05,t):0;m.visible=k>0;m.scale.setScalar(k*(1+.25*S(t*9-i*.6)))});
  A.wh.forEach((w,k)=>w.forEach(o=>o.rotation.z=(t<8.6||k)?t*1.6:8.6*1.6));A.pail.visible=A.pick.visible=false;A.pail.scale.setScalar(1);A.pail.rotation.set(0,0,0);A.rag.forEach(m=>m.visible=false);A.horse2.visible=id==='ma';
  // 罐笼：炸的时候从三号井口飞出来
  const bu=t-8.6;A.cage.visible=t>7&&t<10.25;if(bu<0)A.cage.position.set(-25.75,-13.8+Math.max(0,t-7)*1.2,-2.5),A.cage.rotation.set(0,0,0);else{const u=Math.min(bu,2.2);A.cage.position.set(-25.75-u*3.4,-12+u*32-u*u*13.5,-2.5+u*1.4);A.cage.rotation.set(u*2.2,0,u*2.9)}A.jam.visible=!(t<10.25&&t>6.7);
  const dx=id==='wa'||id==='ta'?digX(t):id==='liangdao'||t<54?-21.6:-9.6;A.plug.scale.x=Math.max(.1,-7.4-dx);A.plug.position.set((dx-7.4)/2,-23.85,-2.5);A.fall.visible=t>57.1&&t<62;
  if(A.fall.visible){const o=new THREE.Object3D();A.fr.forEach((q,i)=>{const t0=57.16+q[0]*.45,u=Math.max(0,t-t0),y0=-22.7+q[1]*.3,gy=-24.95+Math.pow(q[2],2)*1.7*(1-Math.abs(q[3]-.5)*1.4),y=Math.max(gy,y0-u*u*12);o.position.set(-10.4+(q[3]-.5)*3.6,u<=0?-22.0+1:y,-.4-q[1]*4.2+q[0]*.2);o.rotation.set(q[0]*6+(y>gy?u*7:0),q[1]*6,q[2]*6);o.scale.setScalar(.12+q[2]*.42);o.updateMatrix();A.fall.setMatrixAt(i,o.matrix)});A.fall.instanceMatrix.needsUpdate=true}
  const smoke=(n,fn)=>{for(let i=0;i<n;i++)fn(i,(S(i*127.1)*43758.5%1+1)%1,(S(i*311.7)*24634.6%1+1)%1,(S(i*74.7)*9631.1%1+1)%1)};
  const dop=id==='mafang'?ss(17.25,17.95,t)*.62:id==='huozhe'||id==='shisan'||id==='fuzi'?1:id==='men'?ss(95.7,96.25,t)*.8:0;A.door.rotation.y=dop*1.55;
  A.horse.n.rotation.x=.55+S(t*.9)*.12-(id==='mafang'?ss(17.6,18.1,t)*.75:0);A.horse.h.rotation.x=S(t*2.3)*.05;
  if(id==='zha'||id==='liangdao'||id==='dao'){
    set('#ffd2a0',2.6,[-.45,.62,.75],'#a7bfdd','#4a4038',.85,'#a9b0bb',.95);
    if(id==='zha'){const run=[];for(let x=-22;x<9;x+=2.6)run.push([x,fy(x)]);for(let x=8;x<19;x+=2.4)run.push([x,-25]);for(let x=-34;x<-23;x+=2.4)run.push([x,-25]);run.forEach(([x,y],i)=>{const u=t-8.6;if(u<.12+Math.abs(x+6)*.012)put(CREW[i%13],P.walk(phase(t*1.3,'walk')+i),{x:x+(i%2?-1:1)*(t-7)*.7,y,z:-1.6-(i%3)*.6,yaw:i%2?-PI/2:PI/2})});
      [[-16,-12.6],[2,-12.6],[13,-23.6],[-29,-23.6]].forEach(([x,y],i)=>lamp(i,x,y,-1.2,t<8.6?70:0,14));
      if(bu>0){[[-20,-12.5],[0,-12.5],[14,-23.4],[-25.75,-3]].forEach(([x,y],i)=>lamp(i,x+S(t*20+i)*2,y,-.6,900*Math.exp(-bu*2.2),40,'#ff8426'));
        smoke(150,(i,a,b,c)=>{const br=i%5,sx=br===0?lerp(-24,10,a):br===1?lerp(7,19,a):br===2?lerp(-9,5,a):br===3?-25.75+(b-.5)*2:lerp(10,29,a),sy=br===0?-12.4:br===1?-23.5:br===2?inc(sx)+1.5:br===3?lerp(-13,2,a):fy(sx)+1.2,u=bu-Math.abs(sx+16)*.012-a*.05;if(u<0)return;const hot=Math.exp(-u*3);pf.add(sx+(b-.5)*1.2,sy+(c-.5)*1.4+(br===3?u*6:0),-.8-b*2,2.6+u*1.6,hot>.35?'#ff8a30':'#3a332e',.75*Math.exp(-u*.5)*Math.min(1,u*14),c,hot>.35?1+hot*6:1)});
        smoke(130,(i,a,b,c)=>{const u=bu-.12-a*1.1;if(u<0)return;const q=u<.35;pf.add(-25.75+(b-.5)*3+u*u*2.2,1+u*(9+c*9)-u*u*1.1,-2.5+(c-.5)*3,3+u*4.6,q?'#ff9a45':'#2c2826',.72*Math.min(1,u*9)*Math.exp(-u*.35),b,q?3:1)})}
      else smoke(26,(i,a,b,c)=>{for(const[x,z,h]of[[-52,-34,26],[36,-32,30]]){const u=(t*.16+a)%1;pf.add(x+u*u*10,h+u*9,z,2.4+u*5,'#8f8c8a',.4*(1-u),b)}})}
    if(id==='liangdao'){lamp(0,-27,-23.4,-.8,130,13,'#ff9a50');lamp(1,13,-23.4,-.8,130,13,'#ffd27a');put(DAD,P.stand(t,1),{x:-27,y:-25,z:-1.8,yaw:.4});put(SON,P.stand(t,3),{x:13,y:-25,z:-1.8,yaw:-.4});[-30,-24.5,-32.5].forEach((x,i)=>put(CREW[5+i],P.stand(t,i),{x,y:-25,z:-2.6,yaw:i}));[10.6,15.6,17].forEach((x,i)=>put(CREW[8+i],P.stand(t,i),{x,y:-25,z:-2.6,yaw:-i}))}
    if(id==='dao'){lamp(0,-2,-12.5,-.8,80,12);CREW.forEach((l,i)=>put(l,P.stand(t,i),{x:-6.4+(i<0?0:i%7)*.95+(i>6?.4:0)+3.4,y:-14,z:-1.5-(i>6?1:0),yaw:PI/2-.4}))}
    return}
  if(/mafang|huozhe|shisan|fuzi/.test(id)){set('#ffcf94',1.0,[.3,.5,1],'#8fa0b8','#4a3a2a',.55,'#0f0d0c',1.05);lamp(0,34.2,-14.4,-2.2,46,13);lan(34.2,-14.75,-2.2);Q; 
    if(id==='mafang'){const k=ss(19.3,19.45,t),b=ss(15.1,15.4,t);const yw=lerpA(1.0,-PI/2+.15,ss(18.2,18.75,t)),px=33.6+S(yw)*.46,pz=-2.1+C(yw)*.46,hold=t<19.42?{hL:[px-C(yw)*.13,-16.06,pz+S(yw)*.13],hR:[px+C(yw)*.13,-16.06,pz-S(yw)*.13]}:{};const h=put(look(41,{shirt:'#6d6a58',pants:'#3a3a3d',style:'cap',hat:'#3b3a36',item:null,sleeve:true,hem:1,skin:'#d2a585'}),mix(pose({lean:.42,head:.15,aL:[1.0,.1,.5],aR:[.75,.12,.4],lL:[.1,.05,.1],lR:[-.1,.05,.1],turn:S(t*2)*.1}),pose({lean:-.16,head:-.02,aL:[.9,.5,1],aR:[.9,.5,1],lL:[.3,.1,.3],lR:[-.25,.1,.15]}),k),{x:33.6,y:-17,z:-2.1,yaw:yw},hold);
      A.pail.visible=true;const f=hit(19.4,19.62,t);A.pail.position.set(px,lerp(-16.35,-17,f),pz);A.pail.rotation.z=ss(19.6,19.95,t)*1.45;
      const pk=ss(17.7,18.1,t);if(pk>0)put(WAT,pose({lean:lerp(.2,.5,pk),head:-.12,turn:S(t*2.4)*.35*ss(18.3,18.8,t),aL:[.7,.2,.5],aR:[1.2,.1,.6]}),{x:lerp(29.0,29.62,pk),y:-17,z:-2.12,yaw:PI/2-.1},pk>.72?{hR:[30.02,-15.9,-1.8]}:{})}
    else{const order=[3,2,0,1,4,5,6,7,8,9,10,11,12];
      put(look(41,{shirt:'#6d6a58',pants:'#3a3a3d',style:'cap',hat:'#3b3a36',item:null,sleeve:true,hem:1,skin:'#d2a585'}),pose({lean:-.05,head:-.05,aL:[.9,.5,1.1],aR:[.9,.5,1.1],lL:[.2,.1,.2],lR:[-.2,.1,.15]}),{x:id==='huozhe'?33.4:38.4,y:-17,z:id==='huozhe'?-3.1:-3.6,yaw:-PI/2});
      if(id==='huozhe')order.slice(0,6).forEach((q,i)=>{const w=walker([[21.0+i*.42,28.6,-2.2,PI/2],[22.6+i*.42,31.4+(i%2)*.5,-2.2],[24.4+i*.42,33,-1.4-(i%3)*.8]])(t);if(t<21+i*.42)return;put(CREW[q],mix(gait(w,t,i),pose({lean:.35,head:.05,tilt:.15,aL:[.4,.2,.4],aR:i===0?[2.5,.3,.3]:[.5,.3,.6],lL:w.v>.2?P.walk(phase(w.dist,'walk')).lL:[.1,.05,.1],lR:w.v>.2?P.walk(phase(w.dist,'walk')).lR:[-.1,.05,.1]}),.6),{...w,y:-17})});
      else order.forEach((q,i)=>{const pos={3:0,2:1,0:9.2,1:10,4:2,5:3,6:4,7:5,8:6,9:7,10:8,11:11.2,12:12.2}[q],x=31.0+pos*.52,z=-1.75-(q===0||q===1?0:(i%2)*.75);const sq=pose({lean:.14+(i%3)*.05,head:.12,tilt:(i%2?.08:-.08),side:S(t*.9+i)*.03,turn:S(t*.6+i)*.2,aL:i%4===0?[1.95,.15,1.9]:[.06,.12,.25],aR:i%4===2?[1.95,.15,1.9]:[.05,.12,.25]});
        const ik=q===0?{hL:[x+.31,-17+1.18,z+.07]}:{};put(CREW[q],q===0?mix(sq,pose({turn:.3,lean:.12,head:.12}),.8):q===1?pose({lean:.16,head:.05,tilt:.22,turn:-.2}):sq,{x,y:-17,z,yaw:(q===0?.1:q===1?-.15:0)+S(i*3)*.2},ik)})}
    return}
  /* 儿子那头 */
  const ten=[1,2,3,4,5,6,7,8,9,10];
  if(id==='pao'){deep(.75);const lx=lerp(17.4,7.6,lin(32.75,36.8,t));lamp(0,lx-1.2,-23.7,-1.5,42,11);lamp(1,lx+3,-23.7,-2.6,26,10);ten.forEach((q,i)=>{const x=lx+[0,-1.3,-2.2,.9,1.8,2.6,3.5,4.3,-.5,1.4][i],z=-1.7-[.0,.8,.1,1.2,.2,1.4,.5,1.1,1.9,2.1][i],up=x<6.6?inc(Math.min(6,x-.6)):-25;put(CREW[q],P.run(phase((32.75-t)*2.45*-1)+i*1.1),{x,y:Math.max(-25,up),z,yaw:-PI/2});if(i===1||i===5)lan(x-.35,Math.max(-25,up)+1.0,z+.3)});
    smoke(26,(i,a,b,c)=>pf.add(lx+6+a*4-(t-32.7)*.3,-24.6+b*2.6,-1-c*3,2.2,'#3a342e',.4,c));return}
  if(id==='gun'){const g0=36.9;deep(lerp(1,.85,ss(38.8,40,t)));const go=ss(38.6,39.8,t),of=1-ss(40.9,41.6,t);lamp(0,-3.4,inc(-3.4)+1.6,-1.6,40*(1-go),11);lamp(1,-1,inc(-1)+1.6,-1.6,26*(1-ss(39.2,40.2,t)),10);{const lx=lerp(-1.2,6.6,ss(38.7,41,t));lamp(2,lx,Math.max(-25,inc(Math.min(6,lx)))+.75,-1.0,34*ss(38.6,39.2,t)*of*(1+.35*S(t*23)*ss(39,39.4,t)),11,'#ffc070')}
    ten.forEach((q,i)=>{const x0=-4.6+i*.62+(i%3)*.2,z=-1.5-(i*.73%1)*2.2,cl=Math.min(t,38.35+i*.05),x=x0+1.6-(cl-g0)*1.35*1.0,f0=38.55+i*.085,u=Math.max(0,t-f0);
      if(u<=0){const c2=ss(38.0,38.4,t);put(CREW[q],mix(P.run(phase((cl-g0)*1.6)+i),pose({lean:.5,head:.35,aL:[2.1,.1,2],aR:[1.2,.4,.9],lL:[.4,.1,.5],lR:[0,.1,.3]}),c2),{x,y:inc(x),z,yaw:-PI/2});return}
      const e=ss(0,2.45,u),xe=5.4+(i%5)*.75+(i>4?.5:0),X1=lerp(x,xe,e),rl=(1-e)*0+Math.min(1,u/2.4),sp=(1-Math.pow(1-rl,1.6))*(8.6+i%3);const y=X1<6?inc(X1):-25;put(CREW[q],mix(pose({lean:.5,aL:[1.8,.4,.8],aR:[1.8,.4,.8]}),{...P.prone(),aL:[2.2,.5,.7],aR:[1.4,.6,1]},ss(0,.3,u)),{x:X1,y:y+.12+Math.abs(S(sp*1.5))*.16*(1-e),z,yaw:PI/2+S(sp)*.9*(1-e)+i,});});
    smoke(120,(i,a,b,c)=>{const front=lerp(-9.5,4.5,ss(36.9,40.6,t)),x=front-a*a*13;pf.add(x+S(t+i)*.3,(x<-10?-14:inc(Math.min(6,Math.max(-10,x))))+.3+b*2.6,i%4?-3.2-c*1.6:-.4-c*.6,2.4+a*1.5,['#8c8a5a','#6f6f50','#9a9768'][i%3],(i%4?.05:.035)*ss(36.8,37.8,t),c,lerp(1,.5,ss(40.6,41.6,t)))});return}
  const wu=[1,2,3,4,5];
  if(id==='wu'){deep(1.0);lamp(0,9.6,-24.5,-1.2,9*(1-ss(43.3,44,t))*(1+.5*S(t*31)),7);lan(9.8,-24.95,-1.1);ten.forEach((q,i)=>{const x=5.6+(i%5)*1.15+(i>4?.5:0),z=-1.1-(i>4?1.75:0)-(i*.37%1)*.5,up=i<5?ss(42.1+i*.16,43.1+i*.18,t):0,yw=i*1.3+.6;const p=mix({...P.prone(),turn:(i%2?.6:-.6)},pose({pitch:0,lean:.62,head:.35,lL:[1.35,.14,2.2],lR:[.2,.12,1.9],aL:[1.2,.15,.3],aR:i%2?[2,.2,2.1]:[1.1,.2,.4]}),up);put(CREW[q],p,{x,y:-25,z,yaw:yw})});smoke(20,(i,a,b,c)=>pf.add(5+a*7,-24.8+b*1.6,-1-c*3.5,2.6,'#6f6f50',.16,c));return}
  if(id==='shupi'||id==='koutou'){deep(id==='shupi'?1.15:1.25);
    const kt=id==='koutou',a=kt?ss(47.7,48.4,t)*(1-ss(49.3,49.8,t)):0,b=kt?ss(49.5,50.1,t):0,ch=S(t*7)*.03;
    if(!kt){const pl=.05*S(t*2.6);put(SON,pose({lean:.24+pl,head:-.12+S(t*8)*.05,turn:.1,aL:[1.5,.1,.6],aR:[1.5,.1,.6],lL:[.15,.06,.1],lR:[-.12,.06,.06]}),{x:14.2,y:-25,z:-2.1,yaw:PI/2+.25},{hL:[14.64,-23.95+ch,-2.4],hR:[14.62,-23.78-ch,-2.08]})}
    else{const h=L.son||[14.2,-23.8,-2.1];put(SON,pose({lean:.16,head:.28*b+.1,turn:S(t*1.4)*.15,tilt:.12*a,aL:[.05,.1,.25],aR:[.2,.12,.5],lL:[.1,.06,.12],lR:[-.08,.06,.06]}),{x:14.2,y:-25,z:-2.1,yaw:-.2},a>.05||b>.05?{hR:[lerp(lerp(13.9,14.08,a),14.02,b),lerp(lerp(-24.1,-23.42,a),-23.93,b),lerp(lerp(-1.95,-2.14,a),-1.82,b)]}:{})}
    [[2,16.4,-3.4],[3,12.1,-3.6],[4,17.6,-2.6],[5,11.2,-2.9]].forEach(([q,x,z],i)=>put(CREW[q],i%2?P.cower(t*.1):pose({lean:.3,head:.4,lL:[1.5,.1,1.7],lR:[1.45,.1,1.6],aL:[.9,.1,.9],aR:[.9,.1,.9]}),{x,y:i%2?-25:-25+.18,z,yaw:.6-i*.4},{},i%2===1));return}
  /* 爹那头 */
  const eight=[0,5,6,7,8,9,10,11];
  if(id==='sihu'){deep(.7);lamp(0,-27.6,-24.2,-1.6,30,10);lan(-27.6,-24.95,-1.5);const w=walker([[51.2,-28.6,-1.15,PI/2],[52.5,-24.4,-1.3],[53.0,-23.2,-2.1]])(t);const h=ss(52.6,53.1,t);put(DAD,mix(gait(w,t),pose({lean:.2,head:-.1,aL:[1.6,.2,.4],aR:[1.6,.2,.4]}),h),{...w,y:-25},h>.5?{hL:[-22.62,-23.5,-2.5],hR:[-22.62,-23.65+S(t*3)*.12,-1.95]}:{});
    eight.slice(1).forEach((q,i)=>{const x=-33+i*1.45,z=-3.3+(i%3)*.75;i%3===0?put(CREW[q],pose({lean:.35,head:.35,lL:[1.5,.12,1.75],lR:[1.45,.12,1.65],aL:[.9,.1,.9],aR:[.9,.1,.9]}),{x,y:-24.72,z,yaw:.5},{},false):put(CREW[q],P.stand(t,i),{x,y:-25,z,yaw:.4+i*.5})});A.plug.position.x=-15;return}
  if(id==='wa'||id==='ta'){deep(.75);const x=dx;lamp(0,x-1.9,-23.5,-1.7,34,9);lan(x-1.9,-24.95,-1.15);
    const fl=id==='ta'?ss(57.15,57.45,t):0;[0,5,6,7].forEach((q,i)=>{const px=x-.95-[0,.15,2.0,3.3][i],z=-1.7-[0,1.25,.55,.2][i];const sw=S(t*13+i*2.4);const dig=i<2?pose({lean:.55+sw*.16,head:-.15,aL:[1.5+sw*.75,.1,.55],aR:[1.2+sw*.8,.1,.7],lL:[.5,.12,.6],lR:[-.35,.1,.3]}):pose({lean:.7,head:.1,aL:[1.1+S(t*8+i)*.3,.1,.4],aR:[1.1+S(t*8+i)*.3,.1,.4],lL:[.5+S(t*8)*.3,.1,.7],lR:[-.1-S(t*8)*.3,.1,.7]});
      put(CREW[q],mix(dig,pose({lean:-.35,aL:[2,.4,1.4],aR:[2,.4,1.4],lL:[.6,.12,.7],lR:[-.2,.12,.5]}),fl),{x:px-fl*(1.1+i*.3),y:-25,z,yaw:PI/2})});
    A.pick.visible=id==='wa';A.pick.position.set(x-.35,-23.6+S(t*13)*.4,-1.5);A.pick.rotation.z=-.9+S(t*13)*.7;
    smoke(40,(i,a,b,c)=>{const u=(t*1.6+a)%1;pf.add(x-u*1.8-.2,-24.8+b*1.6+u*.3,-1-c*2.4,.7+u*1.1,'#5a4e42',.32*(1-u),c)});if(id==='ta')smoke(90,(i,a,b,c)=>{const u=t-57.3-a*.25;if(u>0)pf.add(-10.4-u*(1.5+b*3.4)+(c-.5)*2,-24.6+b*2.2,-.8-c*3.4,1.4+u*2.4,'#6a5d4e',.62*Math.min(1,u*8)*Math.exp(-u*.7),c)});return}
  if(id==='shui'){deep(1.2);A.pail.visible=true;A.pail.scale.setScalar(.62);A.pail.position.set(-29.5,-24.98,-1.75);
    put(DAD,pose({lean:.8,head:.2,lL:[1.4,.14,2.25],lR:[.1,.12,1.75],aL:[1.1,.1,.4],aR:[1.1,.1,.4]}),{x:-30.0,y:-25,z:-1.9,yaw:PI/2-.2},{hL:[-29.62,-24.79,-1.84],hR:[-29.6,-24.79,-1.64]});put(CREW[6],P.cower(t*.1),{x:-28.2,y:-25,z:-3,yaw:-1});return}
  A.pail.scale.setScalar(1);
  if(id==='ma'){deep(.7);lamp(0,-31.9,-24.3,-1.3,22,9);lan(-31.4,-24.95,-1.1);A.horse2.n.rotation.x=.35+S(t*1.3)*.08;A.horse2.h.rotation.z=S(t*.9)*.08;const k=ss(60.9,61.7,t);put(DAD,mix(pose({lean:.05,head:.05,aL:[.1,.1,.2],aR:[.15,.12,.2]}),pose({lean:.12,head:.5,aL:[.1,.1,.2],aR:[.15,.12,.2]}),k),{x:-31.68,y:-25,z:-2.5,yaw:-PI/2-.1},{hL:[-32.35,-23.55,-2.35]});A.pick.visible=true;A.pick.position.set(-31.2,-24.52,-2.02);A.pick.rotation.z=PI;[[7,-30.2,-3.6],[8,-29.5,-2.6],[9,-30.6,-1.2]].forEach(([q,x,z],i)=>put(CREW[q],pose({head:.35,lean:.1}),{x,y:-25,z,yaw:-PI/2+.2*i}));return}
  /* 黑里头碰上 */
  const GA=[1,3,4],GB=[0,2,5,6,7,8,9,10,11,12];
  if(id==='hei'){const k=lerp(.66,.8,ss(63,65,t)),up=ss(71.6,73.2,t);deep(k+up*.45);
    GA.forEach((q,i)=>{const w=walker([[62.7,8.6+i*1.1,-2.1-i*.35,-PI/2],[65.4,4.4+i*1.1,-2.1-i*.35],[q===1?71.9:200,4.4+i*1.1,-2.1-i*.35],[q===1?73.2:201,q===1?1.95:4.4+i*1.1,-2.1-i*.35]])(Math.min(t,190));const st2=ss(65.2,65.6,t);put(CREW[q],mix(mix(gait(w,t,i),pose({lean:.2,head:.05,aL:[.6,.2,.6],aR:[1.35,.3,.3],lL:P.walk(phase(w.dist,'walk')).lL,lR:P.walk(phase(w.dist,'walk')).lR}),(1-st2)*.8),pose({lean:.12,head:-.1,aL:[.9,.3,1.6],aR:[.3,.15,.5]}),st2*(q===1&&t>71.8?0:.7)),{...w,y:-14,yaw:w.v>.2?w.yaw:-PI/2})});
    GB.forEach((q,i)=>{const s0=-1.0-i*.95,z=-2.2-(i%3)*.5,w=walker([[62.7,s0-4.6,z,PI/2],[65.5,s0,z],[q===0?72.0:200,s0,z],[q===0?73.2:201,q===0?1.2:s0,q===0?-2.15:z]])(Math.min(t,190));const st2=ss(65.3,65.7,t),hr=q===0?ss(71.7,72,t):0;put(CREW[q],mix(mix(gait(w,t,i),pose({lean:.2,head:.05,aL:[1.35,.3,.3],aR:[.6,.2,.6],lL:P.walk(phase(w.dist,'walk')).lL,lR:P.walk(phase(w.dist,'walk')).lR}),(1-st2)*.8),pose({lean:.14,head:-.12,turn:q===0?.15:0,aL:[.3,.15,.5],aR:q===0?[1.1,.3,1.9]:[.3,.15,.5]}),st2*(hr?1-hr:.7)),{...w,y:-14,yaw:w.v>.2?w.yaw:PI/2})});
    L.a=[4.4,-12.1,-2.1];L.b=[-1,-12,-2.2];return}
  const hug=(k=1)=>{const y=-14;put(DAD,pose({lean:.32,head:.2,tilt:.12,lL:[1.42,.14,2.25],lR:[.05,.12,1.72],aL:[1.2,.1,.8],aR:[1.2,.1,.8]}),{x:1.24,y,z:-2.2,yaw:PI/2},{hL:[1.70,y+.95+S(t*1.6)*.02,-2.32],hR:[1.73,y+.72,-2.06]});put(SON,pose({lean:.34,head:.22,tilt:-.2,lL:[1.35,.12,2.2],lR:[.1,.1,1.75],aL:[1.3,.2,.8],aR:[1.3,.2,.8]}),{x:1.76,y,z:-2.16,yaw:-PI/2},{hL:[1.33,y+.88,-2.03],hR:[1.36,y+1.05,-2.33]})};
  const around=()=>{GA.slice(1).forEach((q,i)=>put(CREW[q],pose({lean:.12,head:.25,...{aL:[.2,.12,.5],aR:[.2,.12,.5]}}),{x:4.0+i,y:-14,z:-2.7-i*.4,yaw:-PI/2}));GB.slice(1).forEach((q,i)=>put(CREW[q],pose({lean:.1,head:.28,turn:S(i)*.2}),{x:-1.1-i*.85,y:-14,z:-2.7-(i%3)*.5,yaw:PI/2}))};
  if(id==='bao'){deep(1.45);hug();around();return}
  if(id==='laiguo'){if(t<78){deep(1.1);hug();around();return}
    set('#ffcf94',.7,[.3,.45,1],'#8797ae','#3a3028',.45,'#0f0d0c',1.05);const RW=[0,1,2,3];RW.forEach(i=>{const w=walker([[77.6,-5.6-i*1.2,-2-(i%2)*.8,PI/2],[79.0,1.4-i*1.15,-2-(i%2)*.8],[79.55,1.4-i*1.15,-2-(i%2)*.8],[80.6,-1.6-i*1.15,-2-(i%2)*.8]])(t);const hl=i===0||i===2;const b=ss(78.8,79.1,t)*(1-ss(79.5,79.7,t));const p=mix(gait(w,t,i),pose({lean:.1,head:-.05,turn:S((t-78.9)*6)*.7}),b*.8);const hd=[w.x+S(w.yaw)*.42,-14+1.42,w.z+C(w.yaw)*.42+.12];put(RESC(i),p,{...w,y:-14},hl?{hR:hd}:{});if(hl){lan(hd[0],hd[1]-.24,hd[2]);lamp(i/2,hd[0],hd[1],hd[2]+.2,46,12)}});return}
  if(id==='sanhao'){deep(1);lamp(0,-25.7,-10,-1,16,11,'#a9c4ee');lamp(1,-24.4,-13,-.8,9,9,'#a9c4ee');CREW.forEach((l,i)=>{const x=-25.9+(i%7)*.86+(i>6?.4:0),z=-1.5-(i>6?1.15:0)-(i%2)*.25;put(l,pose({lean:-.12,head:-.62-(i%3)*.08,turn:S(t*.6+i)*.12,aL:i===2?[2.7,.15,.15]:[.05,.12,.2],aR:i===5?[2.6,.2,.3]:[.05,.12,.2]}),{x,y:-14+(x<-24.6?.55:0),z,yaw:-PI/2+.55-(i%4)*.2})});smoke(12,(i,a,b,c)=>{const u=(t*.5+a)%1;pf.add(-25.7+(b-.5)*2,-8-u*6,-1.4-c*2,.16,'#8a8276',.6*(1-u),c)});return}
  if(id==='mo'||id==='feng'||id==='deng'||id==='men'){
    const base=id==='mo'?lerp(19.6,22.6,lin(87.1,90.3,t)):id==='feng'?lerp(23.3,23.9,ss(90.3,91.2,t)):id==='deng'?lerp(25.2,27.4,lin(92.5,95.3,t)):lerp(28.4,29.22,ss(95.3,95.9,t)),wv=id==='feng'?1-ss(90.9,91.3,t):id==='men'?1-ss(95.7,96,t):1,ord=[3,0,1,2,4,5,6,7,8,9,10,11,12];
    if(id==='men'){deep(.95);const d=ss(95.75,96.3,t);lamp(0,31.6,-15.2,-2.2,140*d,16,'#ffb050')}else if(id==='deng'){deep(.7);lamp(0,29.6,-15.6,-2.2,26,9,'#ffb050');A.door.rotation.y=.0;for(let i=0;i<3;i++)pf.add(29.75,-15.75,-2.25,[.34,1.1,2.4][i],'#ffb95e',[1,.35,.16][i],.2,[7,2,1.2][i])}else deep(1.15);
    ord.forEach((q,i)=>{const x=base-i*.79,z=-2.3-(i%2)*.12,y=fy(x)+(x<16&&x>10?0:0),d=x*1.25;const wk=P.walk(phase(d,'walk')*wv);const p=pose({...wk,lean:.24,head:.1,turn:id==='feng'&&i<4?S(t*1.7+i)*.15:0,aL:[1.25,.12,.35],aR:[.5,.2,.4]});if(wv<.5){p.lL=[.1,.05,.12];p.lR=[-.1,.05,.08]}if(id==='feng'&&i<4){const k=ss(90.8,91.4,t);p.head=lerp(.1,-.38,k);p.lean=lerp(.24,.04,k)}if(id==='feng')p.flap=ss(90.75,91.2,t)*(.3+.13*S(t*11+i*1.7)+.06*S(t*23+i));
      const ik={};if(i>0)ik.hL=[x+.52,fy(x+.7)+1.34*(q===1?.9:1)*(ord[i-1]===1?.84:1),z+(i%2?.14:-.02)];else if(id==='men'&&t>95.72&&t<96.12)ik.hR=[29.84,-15.8,-2.05];if(id==='mo'||id==='feng')ik.hR=undefined;for(const kk in ik)if(!ik[kk])delete ik[kk];put(CREW[q],p,{x,y,z,yaw:PI/2},ik)});
    if(id==='feng'){const on=ss(90.75,91.1,t);A.rag.forEach((m,i)=>{const h=(S(i*57.3)*4375.5%1+1)%1,u=((t-90.3)*.62+h)%1.25;m.visible=u<1&&on>.5;m.position.set(26.6-u*8.4,fy(23)+.35+h*1.9+S(u*8+i)*.12,-.9-h*3);m.rotation.set(u*9+i,u*7,u*11)});smoke(230,(i,a,b,c)=>{const u=((t-90.3)*(.7+b*.4)+a)%1;pf.add(26.8-u*8.6,fy(23)+.15+b*2.3+S(u*7+c*6)*.12,-1.5-c*3.2,.014+c*.012,'#c4d2e6',on*.6*S(u*PI),c,1.1)})}return}
}
/* ═════════ 医务室 ═════════ */
function buildRoom(g,r){g.position.x=0;const x0=IX,wl=new THREE.MeshStandardMaterial({color:'#cfc9ba',roughness:.95}),dw=Q.mat('#7d8a7c',{roughness:.7});
  const fl=[];for(let i=0;i<46;i++)fl.push({x:x0-6+i*.27,y:-.03,z:-.5,s:[.262,.06,7.4],c:['#8a6a48','#7f6040','#94744f','#86663f'][r()*4|0]});Q.inst(new THREE.BoxGeometry(1,1,1),Q.mat('#ffffff',{roughness:.75}),fl,g);
  Q.box(12.4,3.4,.2,wl,x0,1.7,-4.1,g);Q.box(.2,3.4,7.4,wl,x0-6.1,1.7,-.5,g);Q.box(.2,3.4,7.4,wl,x0+6.1,1.7,-.5,g);Q.box(12.4,1.05,.05,dw,x0,.52,-3.98,g);Q.box(.05,1.05,7.3,dw,x0-5.98,.52,-.5,g);Q.box(12.4,.07,.09,'#5f6b60',x0,1.08,-3.95,g);
  for(const x of[-3.4,.2,3.6]){Q.box(1.3,1.5,.05,glow('#dfeaf8',1.5),x0+x,2.05,-3.98,g).castShadow=false;for(const e of[-.65,0,.65])Q.box(.06,1.56,.1,'#eae4d6',x0+x+e,2.05,-3.94,g);for(const e of[-.76,.1,.76])Q.box(1.36,.06,.1,'#eae4d6',x0+x,2.05+e,-3.94,g);Q.box(1.5,.07,.22,'#e4decf',x0+x,1.24,-3.9,g)}
  A.beds=[-3.9,-1.35,.55,2.45,4.7].map((x,i)=>{const o=new THREE.Group();o.position.set(x0+x,0,-2.6);o.x0=x0+x;const m=metal('#4a4d50');for(const sx of[-.47,.47])for(const z of[-1,1])Q.cyl(.024,.024,z<0?1.1:.85,m,sx,z<0?.55:.42,z,o,8);for(const z of[-1,1]){for(const y of z<0?[1.05,.75]:[.82,.6]){const b=Q.cyl(.018,.018,.94,m,0,y,z,o,8);b.rotation.z=PI/2}for(let k=-2;k<3;k++)Q.cyl(.01,.01,.45,m,k*.16,z<0?.82:.6,z,o,6)}Q.box(.94,.16,2,'#d8d2c2',0,.46,0,o);const pl=Q.mesh(new THREE.SphereGeometry(.3,18,12),'#efeadd',0,.6,-.78,o);pl.scale.set(1.15,.32,.62);
    o.bl=new THREE.Group();const bg=new THREE.CylinderGeometry(.5,.5,.96,24,1,false,-PI/2,PI);const b=Q.mesh(bg,['#8d7f6c','#7a8088','#93876f','#8a7a70','#7f8579'][i],0,.52,.52,o.bl);b.rotation.order='YXZ';b.rotation.set(-PI/2,0,0);b.scale.set(.98,1,.52);const fo=Q.mesh(new THREE.CylinderGeometry(.505,.505,.2,24,1,false,-PI/2,PI),'#ece6d8',0,.52,.13,o.bl);fo.rotation.order='YXZ';fo.rotation.set(-PI/2,0,0);fo.scale.set(.985,1,.545);o.add(o.bl);g.add(o);return o});
  Q.box(.5,.04,.5,'#7d5d3c',x0+1.5,.62,-3.5,g);for(const a of[-.2,.2])for(const b of[-.2,.2])Q.box(.04,.6,.04,'#6b4e32',x0+1.5+a,.31,-3.5+b,g);const ol=new THREE.Group();ol.position.set(x0+1.5,.64,-3.5);Q.cyl(.07,.1,.12,metal('#a08a52'),0,.06,0,ol,14);const gl=Q.mesh(new THREE.CylinderGeometry(.045,.06,.24,14,1,true),new THREE.MeshStandardMaterial({color:'#fff4d8',transparent:true,opacity:.3,roughness:.1}),0,.25,0,ol);gl.castShadow=false;const fm=Q.mesh(new THREE.SphereGeometry(.028,10,8),glow('#ffc66a',5),0,.2,0,ol);fm.scale.y=1.9;fm.castShadow=false;g.add(ol);A.oil=ol;
  Q.box(1.1,2.3,.08,'#6f5a41',x0-5.0,1.15,-3.96,g);Q.box(.5,1.6,.9,'#8a7355',x0+5.6,.8,.8,g);for(let i=0;i<9;i++)Q.cyl(.05,.05,.18,['#5a7a68','#8a5a3a','#6d7f92'][i%3],x0+5.5+(i%3)*.12-.1,1.7,.5+(i/3|0)*.25,g,10);
  A.bike=[bike(),bike()];A.bike.forEach(b=>vis.C.add(b));
}
function room(X){const{t,id,set,lamp,put}=X,x0=IX,night=/tou|shang|bing|daifu/.test(id);
  night?set('#b9c6e2',1.0,[-.45,.75,.8],'#a6aec2','#6a5a4a',.85,'#1a1a20',.98):set('#fff0d8',2.7,id==='jiu'||id==='che'?[.5,.75,-.75]:[-.45,.8,.7],'#c4d2e6','#8a7866',1.25,'#c9c9cc',.86);
  if(night)lamp(0,x0+1.45,1.75,-2.3,15,11,'#ffc27a');else lamp(0,x0+1.5,1.0,-3.3,2,6);
  const sl=ss(108.9,110.2,t),B=A.beds;B.forEach(b=>{b.position.x=b.x0});if(t>108.6&&t<126.6){B[3].position.x=lerp(B[3].x0,B[2].x0+.98,t<113?sl:1)}
  const dadX=B[2].position.x,sonX=B[3].position.x,bz=-2.5,inBed=(l,x,o={},dy=0)=>put({...l,hem:0},lie(o),{x,y:.5+dy,z:bz+.02,yaw:0});
  [0,4].forEach((b,i)=>inBed(CREW[6+i],B[b].position.x,{turn:i?.4:-.4,head:.1+S(t+i)*.03}));B.forEach((b,i)=>b.bl.visible=true);
  const clean={skin:'#c99c80',skinL:undefined},son={...SON,hem:0,...(t>113?{skin:'#d6a88c',soot:0}:{})},dad={...DAD,hem:/^(tou|shang)$/.test(id),skin:t>113?'#cf9f82':DUST,soot:t>113?0:SOOT};delete son.skinL;
  const nurse=(a,p,ik)=>put(look(61,{shirt:'#d9dde2',pants:'#3b4a5c',skirt:'#43546a',style:'hood',hat:'#e9ebee',apron:'#eceae2',item:null,sleeve:true,size:.96}),p,a,ik),doc=(a,p,ik)=>put(look(62,{shirt:'#dedacd',pants:'#2b2e33',style:'hair',hair:'#5b5852',item:null,sleeve:true,hem:1,size:1.02}),p,a,ik);
  if(id==='xifu'){B[1].bl.visible=false;const q=ss(2.0,2.6,t),q2=ss(4.0,4.35,t);inBed(CREW[8],B[2].position.x,{turn:-.5});inBed(CREW[9],B[3].position.x,{turn:.3});
    put(NENY,mix(pose({lean:.3,head:.42,lL:[1.42,.1,1.4],lR:[1.38,.1,1.35],aL:[.7,.1,.6],aR:[.7,.1,.6]}),pose({lean:.06,head:-.1,turn:.12,lL:[1.42,.1,1.4],lR:[1.38,.1,1.35],aL:[.6,.1,.6],aR:q2>0?[1.15,.12,.45]:[.7,.1,.6]}),q),{x:x0-1.05,y:.62,z:-1.45,yaw:.9},q2>.3?{hR:[lerp(x0-1.0,x0-.62,q2),lerp(.8,1.08,q2),lerp(-1.1,-1.0,q2)]}:{},false);
    put(WID(2),pose({lean:.03,head:.16+S(t*1.2)*.02,aL:[.75,.0,1.5],aR:[.75,.0,1.5]}),{x:x0+1.25,z:.05,yaw:-PI/2-.55},{hL:[x0+1.02,1.06,-.08],hR:[x0+1.0,1.0,.02]});nurse({x:x0+3.6,z:-3.0,yaw:-.6},P.look(t,1));return}
  if(id==='tou'||id==='shang'){B[1].bl.visible=true;inBed(CREW[8],B[1].position.x,{turn:.2});
    B[2].bl.visible=false;const k=ss(103.0,104.2,t),kb=id==='shang'?1:0;
    // 儿子趴着、侧过脸，后脑勺朝灯
    inBed(son,sonX,{turn:.85,head:.12,aL:[.1,.14,.2],aR:[.2,.3,.2]},.03);
    const px=lerp(B[2].position.x+.74,sonX-.7,k);put(dad,mix(P.stand(t,1),pose({lean:.62,head:.28,turn:-.1,aL:[1.2,.1,.4],aR:[1.2,.1,.4],lL:[.2,.08,.3],lR:[-.05,.08,.1]}),k),{x:px,z:-2.72,yaw:lerpA(.4,PI/2-.25,k)},kb?{hR:[sonX-.24-.16*ss(107.0,107.5,t),1.0+.16*ss(107.0,107.5,t),-3.12],hL:[sonX-.34,.72,-2.7]}:k>.6?{hL:[sonX-.36,.74,-2.55],hR:[sonX-.36,.74,-2.95]}:{});
    nurse({x:sonX+1.0,z:-2.3,yaw:-PI/2-.3},pose({lean:.15,head:.3,aL:[.8,.05,1.4],aR:[.8,.05,1.4]}));return}
  
  const reachD=(k)=>({hL:[lerp(dadX+.3,sonX-.42,k),.86,-2.45]});
  if(id==='bing'||id==='daifu'||id==='jiu'||id==='che'||id==='niang'){
    const eye=id==='che'||id==='niang',bad=id==='bing'||id==='daifu';
    if(!bad)A.oil;const k=bad?(id==='bing'?ss(110.4,111.2,t):1):1;
    if(id==='niang'||id==='che'){ // 半坐起来
      B[3].bl.visible=B[2].bl.visible=true;const sp=id==='che'?S(clamp((t-123.4)/2.2)*PI*5)*.05:0;put(son,pose({lean:-.32,head:-.02+sp,turn:-.62,lL:[1.5,.06,.05],lR:[1.5,.06,.05],side:id==='che'?S((t-124.4)*3.4)*.09*ss(124.2,124.6,t):0,...(id==='che'&&t>123.6?(q=>({aL:[.5+q*.85,.1+q*.12,.5-q*.1],aR:[.4+q*.95,.12+q*.1,.4]}))(ss(123.8,124.3,t)):{aL:[.5,.1,.5],aR:[.4,.12,.4]})}),{x:sonX,y:.66,z:-2.75,yaw:0},{},false);inBedDad();
      function inBedDad(){put(dad,pose({lean:-.3,head:.05,turn:.6,lL:[1.5,.06,.05],lR:[1.5,.06,.05],aL:[.5,.1,.5],aR:[.4,.12,.4]}),{x:dadX,y:.66,z:-2.75,yaw:0},{},false)}
      if(id==='niang'){const w=walker([[120.0,x0-3.6,1.4,.9],[121.35,x0-.1,-.35]])(t),f=ss(121.4,122.0,t);const sway=ss(121.15,121.45,t);put(look(63,{shirt:'#2a2a2e',pants:'#1c1b1f',skirt:'#1f1e22',style:'hood',hat:'#26252a',skin:'#dcb59d',item:null,sleeve:true,size:.96}),mix(gait(w,t),pose({lean:-.45,head:-.45,tilt:.3,aL:[.2,.4,.3],aR:[2.0,.2,1.9],lL:[.9,.1,1.5],lR:[.5,.1,1.3]}),Math.max(sway*.3,f)),{x:w.x-f*.35,z:w.z+f*.35,y:0,yaw:lerpA(w.yaw,.9+PI/2,sway)});
        const c=ss(121.2,121.7,t);nurse({x:lerp(x0-1.9,x0-.92,c),z:lerp(.7,.55,c),yaw:PI/2+.35},pose({lean:.3+f*.25,head:.1,aL:[1.25,.2,.5],aR:[1.25,.2,.5],lL:[.35,.08,.5],lR:[-.2,.08,.3]}))}
      else{put(look(63,{shirt:'#2a2a2e',pants:'#1c1b1f',skirt:'#1f1e22',style:'hood',hat:'#26252a',skin:'#dcb59d',item:null,sleeve:true,size:.96}),pose({lean:.28,head:.12,lL:[1.45,.1,1.45],lR:[1.45,.1,1.45],aL:[1,.1,.5],aR:[1,.1,.5]}),{x:sonX+.92,y:.52,z:-2.2,yaw:-PI/2-.35},{hL:[sonX+.38,.84,-2.35],hR:[sonX+.4,.84,-2.15]},false);Q}
      return}
    inBed(son,sonX,{head:.12,turn:id==='jiu'?-.7:.8,tilt:.1,aL:[.12,.12,.2],aR:[.25,.42,.15]},.03);inBed(dad,dadX,{turn:.95,head:.08,aL:[.35,.75,.1],aR:[.2,.12,.6]});
    if(id==='bing'){const pu=1-ss(110.2,110.5,t);nurse({x:sonX+.86,z:-1.9,yaw:-PI/2-.1},pose({lean:.4*pu+.06,head:.1,aL:[1.3,.1,.3],aR:[1.3,.1,.3],lL:[.35*pu,.05,.3],lR:[-.4*pu,.05,.1]}),{hL:[sonX+.5,.86,-1.75],hR:[sonX+.5,.86,-2.25]});put(RESC(1),pose({lean:.4*pu+.05,head:.15,aL:[1.3,.1,.3],aR:[1.3,.1,.3],lL:[-.4*pu,.05,.1],lR:[.35*pu,.05,.3]}),{x:sonX+.98,z:-3.1,yaw:-PI/2},{hL:[sonX+.5,.95,-2.95],hR:[sonX+.5,.95,-3.3]})}
    if(id==='daifu'){const u=ss(115.0,115.4,t);doc({x:sonX+.68,z:-3.12,yaw:-PI/2+.05},mix(pose({lean:.6,head:.2,aL:[1.2,.1,.6],aR:[1.2,.1,.6]}),pose({lean:.12,head:.1,turn:.35,aL:[.6,.1,1.2],aR:[.5,.1,1.1]}),u),u<.5?{hL:[sonX+.2,.9+S(t*4)*.015,-3.36],hR:[sonX+.24,.92,-3.14]}:{});nurse({x:sonX+1.25,z:-2.1,yaw:-PI/2-.35},pose({lean:.1,head:.25,aL:[.9,.05,1.3],aR:[.9,.05,1.3]}))}
    return}
}
/* ═════════ 矿门口 ═════════ */
function bike(){const g=new THREE.Group(),m=metal('#1f2124'),b=(a,c,w=.017)=>{const A0=V(...a),B0=V(...c),o=Q.cyl(w,w,A0.distanceTo(B0),m,0,0,0,g,8);o.position.copy(A0).lerp(B0,.5);o.quaternion.setFromUnitVectors(V(0,1,0),B0.sub(A0).normalize())};for(const z of[-.52,.55]){const w=new THREE.Group();w.position.set(0,.34,z);w.rotation.y=PI/2;Q.mesh(new THREE.TorusGeometry(.33,.018,8,34),'#17181a',0,0,0,w);for(let i=0;i<9;i++){const s=Q.cyl(.003,.003,.64,metal('#c9c9c6'),0,0,0,w,4);s.rotation.z=i*PI/9}g.add(w)}
  b([0,.34,-.52],[0,.3,-.08]);b([0,.3,-.08],[0,.82,-.22]);b([0,.34,-.52],[0,.72,-.2]);b([0,.72,-.2],[0,.78,.36]);b([0,.3,-.08],[0,.66,.38]);b([0,.92,.33],[0,.34,.55]);b([-.25,.96,.24],[.25,.96,.24]);b([0,.92,.33],[0,.97,.28]);Q.box(.13,.05,.24,'#3a2618',0,.86,-.24,g);for(const s of[-1,1])Q.cyl(.02,.02,.1,'#3a2618',s*.24,.96,.22,g,8).rotation.z=PI/2;return g}
function buildGate(g,r){const x0=CX,bw=Q.brick();const gr=new THREE.PlaneGeometry(150,110);gr.rotateX(-PI/2);const gm=new THREE.Mesh(gr,snowMat(`vec2(${x0}.,-6.)`,15));gm.position.set(x0,0,-18);gm.receiveShadow=true;g.add(gm);
  for(const[a,b]of[[-30,-3.4],[3.4,30]]){const w=Q.wall(x0+a,x0+b,-8.5,2.5,g);Q.box(b-a,.09,.46,'#e8edf4',x0+(a+b)/2,2.62,-8.5,g)}for(const x of[-3.4,3.4]){Q.mesh(Q.uvBox(.9,4.2,.9,1.6),bw,x0+x,2.1,-8.5,g);Q.box(1.1,.25,1.1,'#a79d90',x0+x,4.3,-8.5,g);Q.box(1,.1,1,'#e8edf4',x0+x,4.47,-8.5,g)}
  g.add(Q.board('二号井',4.2,1,x0,4.35,-8.35,{bg:'#2c3338',fg:'#e8e0cc'}));Q.box(6.4,.2,.25,'#4a4642',x0,3.72,-8.5,g);
  for(const q of[-1,1]){const o=new THREE.Group();o.position.set(x0+q*2.95,0,-8.5);for(let i=0;i<=11;i++)Q.box(.04,3,.04,'#3d4043',-q*i*.25,1.55,0,o);for(const y of[.3,1.6,2.9])Q.box(2.8,.07,.06,'#3d4043',-q*1.4,y,0,o);o.rotation.y=-q*1.35;g.add(o)}
  const f=headframe(17);f.position.set(x0+9,0,-24);g.add(f);A.gw=f.w;Q.mesh(Q.uvBox(16,8,9,1.6),bw,x0-3,4,-26,g);Q.box(16.6,.3,9.6,'#5c5753',x0-3,8.1,-26,g);Q.box(16.6,.12,9.6,'#e8edf4',x0-3,8.3,-26,g);for(let i=0;i<5;i++){Q.box(1.3,3.2,.1,'#2b363b',x0-9+i*3,4.4,-21.45,g);Q.box(1.6,.2,.3,'#a79d90',x0-9+i*3,2.7,-21.4,g)}Q.mesh(new THREE.CylinderGeometry(.9,1.5,30,18),bw,x0-17,15,-34,g);
  for(const[x,z,ro,w]of[[-24,-20,0,12],[24,-18,0,12],[38,-20,0,12],[-38,-22,0,12]]){const h=Q.house({w,h:3.8,d:6,wins:3,door:true,awn:null,roof:'#4d4a4c'});h.position.set(x0+x,0,z);h.rotation.y=ro;g.add(h)}
  // 名单：十三个真名
  const c=document.createElement('canvas');c.width=620;c.height=860;const k=c.getContext('2d');k.fillStyle='#ebe4d0';k.fillRect(0,0,620,860);k.fillStyle='#1d1a18';k.textAlign='center';k.font='700 58px "Noto Serif CJK SC"';k.fillText('LISTE',310,80);k.fillRect(60,104,500,4);k.font='600 45px "Noto Serif CJK SC"';['Boursier','Castel','Couplet','Danglot','Dubois','Lefebvre','Martin','Nény','Noiret','Pruvost Ch.','Pruvost A.','Vanoudenhove','Wattiez'].forEach((n,i)=>k.fillText(n,310,162+i*53));const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=8;const pp=Q.mesh(new THREE.PlaneGeometry(1.25,1.74),new THREE.MeshStandardMaterial({map:tx,roughness:.95,side:THREE.DoubleSide}),x0-7.6,1.55,-8.2,g);
  Q.trees([[-14,-14],[15,-13],[-30,-12],[30,-11]].map(q=>({x:x0+q[0],z:q[1],h:6.5,n:60,wild:true})),g);
  A.crowd=[...Array(150)].map((_,i)=>{const a=(r()-.5)*2.5,d=2.0+Math.sqrt(r())*8.6;return{x:x0-7.6+S(a)*d,z:-8.1+C(a)*d*.9,s:r()*9,w:r(),i}}).filter(p=>p.z>-7.6);for(let k2=0;k2<14;k2++)for(let i=0;i<A.crowd.length;i++)for(let j=0;j<i;j++){const p=A.crowd[i],q=A.crowd[j],dx=p.x-q.x,dz=p.z-q.z,d=Math.hypot(dx,dz)||.01;if(d<.62){const e=(.62-d)/2/d;p.x+=dx*e;p.z=Math.max(-7.5,p.z+dz*e);q.x-=dx*e;q.z=Math.max(-7.5,q.z-dz*e)}}
}
function gate(X){const{t,id,set,lamp,lan,put}=X,x0=CX;set('#ffe0bd',2.5,[-.62,.6,.55],'#b3c5de','#8c8f98',1.35,'#b9c2cf',.84);A.gw.forEach(o=>o.rotation.z=id==='houlai'?t*1.5:.3);A.bike.forEach(b=>b.visible=false);
  if(id==='sou'){set('#d8dfee',2.4,[-.5,.6,.75],'#b9c8de','#8c909a',1.7,'#aab5c5',.92);
    [0,1,2,3,4,5].forEach(i=>{const w=walker([[9.4+i*.12,x0+[0,-1.1,1.1,-.5,.8,-1.6][i],-14-i*1.0,0],[12.7+i*.12,x0+[.2,-1.3,1.6,-.6,.9,-2.2][i],-4.1-i*1.15]])(t),k=i===0?ss(12.8,13.3,t):ss(13,13.6,t);const p=mix(gait(w,t,i),pose({lean:.08,head:i===0?.18:.42,turn:i===0?S((t-13.1)*5.2)*.42*ss(13.1,13.3,t)*(1-ss(14.3,14.7,t)):0,aL:[.05,.1,.2],aR:[.1,.12,.3]}),k);const l={...RESC(i),skin:'#7d6455'};if(i===0&&t>13.25)Object.assign(l,{style:'hair',hair:'#4a4642'});const lh=i%2===0,hd=[w.x-.27,.93,w.z+.12];put(l,p,w,lh?{hR:hd}:{});if(lh){lan(hd[0],hd[1]-.26,hd[2]);if(i<4)lamp(i/2,hd[0],.75,hd[2]+.2,9,5)}});
    for(let i=0;i<26;i++){const s=i%2?1:-1,x=x0+s*(3+((i*.618)%1)*3.6),z=-6+(i/2|0)*.95,far=ss(13.6,14.4,t+(i%5)*.1);put(i%3?WID(i):TOWN(i),mix(P.stand(t,i),pose({lean:.3,head:.55,aL:[1.9,.05,2],aR:[1.9,.05,2]}),i%3===1?far:far*.25),{x,z,yaw:Math.atan2(x0-x,-5-z)})}return}
  if(id==='qiang'||id==='cai'){A.crowd.forEach((p,i)=>{const near=Math.hypot(p.x-(x0-7.6),p.z+8.1),lv=id==='cai'&&i%4===0?ss(100.9+p.w*.7,101.8+p.w*.7,t):0,f=Math.atan2(x0-7.6-p.x,-8.2-p.z);const jx=S(t*2.1+p.s)*.04,row=id==='cai'&&near<3.0&&Math.abs(p.x-(x0-7.6))<.6;if(id==='cai'&&p.z>-4.2&&p.x>x0-9)return;put(p.i%2?WID(p.i):TOWN(p.i),mix(pose({lean:.14+S(t*2+p.s)*.05,head:-.12+S(t*1.3+p.s)*.08,turn:S(t*.8+p.s)*.2,aL:[.1,.12,.3],aR:p.i%6===0?[1.7,.1,.3]:[.1,.12,.3]}),pose({lean:.32,head:.6,aL:[1.9,.05,2.05],aR:[1.9,.05,2.05]}),lv),{x:p.x+jx+(row?(p.x<x0-7.6?-.7:.7):0),z:p.z,yaw:f+lv*2.6})});return}
  // 多年以后：上工的人往门里走
  const mar=id==='san';if(mar)set('#dfe6f2',2.1,[-.62,.6,.55],'#b3c5de','#8c8f98',1.4,'#b3bdcb',.84);else set('#ffc98f',3.0,[-.75,.42,.5],'#b3c5de','#8c8070',1.15,'#c8bfb6',.84);
  const t0=mar?125:122;for(let i=0;i<44;i++){const la=(i%4-1.5)*1.05,x=x0+la*1.0+S(i*7)*.25,z=11-((t-t0)*1.25+i*1.02)%24+2,pz=z<-15?null:z;if(pz===null)continue;const nx=lerp(x,x0+la*.95,ss(3,-6,z));if(mar&&Math.abs(nx-(x0+2.6))<.9&&z>-1&&z<3)continue;put(man(i+20,{skin:'#cda085',soot:0,shirt:['#4a5562','#55524a','#3f4852','#5c574c'][i%4],style:i%3?'leather':'cap',hat:'#3a3027'}),pose({...P.walk(phase(-z,'walk')+i),lean:.1,head:.15}),{x:mar?nx-1.2:nx,z,yaw:PI});if(i%7===0&&z>-9){lan((mar?nx-1.2:nx)+.3,.62,z+.05)}}
  const AD=look(77,{shirt:YEL,pants:'#33353b',style:'cap',hat:'#3b3731',hair:'#2a211b',skin:'#d0a084',item:null,sleeve:true,hem:1,size:1.02});
  if(!mar){const z=lerp(1.2,-5.4,lin(130.05,133.2,t)),x=x0+2.0,b=A.bike[0];b.visible=true;b.position.set(x-.42,0,z-.1);b.rotation.y=PI;put(AD,pose({...P.walk(phase(-z*1.0,'walk')),lean:.08,turn:-.1}),{x,z,yaw:PI},{hL:[x-.42+.0+.23,.98,z-.33],})}
  else{const x=x0+2.9,z=1.2,b=A.bike[0];b.visible=true;b.position.set(x-.52,0,z-.05);b.rotation.y=PI;b.rotation.z=.04;const k=ss(134.8,135.6,t);put(AD,pose({lean:.0,head:lerp(-.05,.2,k),turn:lerp(.1,.0,k),aL:[.1,.1,.2],aR:[.05,.1,.15]}),{x,z,yaw:PI},{hL:[x-.3,.98,z-.28]})}
}
/* ═════════ 墓地：不多不少 1099 个十字架 ═════════ */
function buildGraves(g,r){const x0=GX,h=(x,z)=>-z*.035+S(x*.09)*.35+S(z*.13+1)*.3,gm=new THREE.PlaneGeometry(150,120,90,70);gm.rotateX(-PI/2);const p=gm.attributes.position;for(let i=0;i<p.count;i++)p.setY(i,h(p.getX(i),p.getZ(i)-30));gm.computeVertexNormals();const o=new THREE.Mesh(gm,snowMat(`vec2(${x0}.,900.)`,5));o.position.set(x0,0,-30);o.receiveShadow=true;g.add(o);
  const a=[],b=[],s=[];let n=0;for(let j=0;j<24&&n<1099;j++)for(let i=0;i<47&&n<1099;i++){n++;const x=(i-23)*1.35+(r()-.5)*.14,z=1.5-j*1.75+(r()-.5)*.16,y=h(x,z),ry=(r()-.5)*.16,rz=(r()-.5)*.07,c=['#4d3b2b','#5c4835','#43352a'][r()*3|0];a.push({x:x0+x,y:y+.5,z,ry,rz,s:[.09,1.1,.07],c});b.push({x:x0+x,y:y+.74,z,ry,rz,s:[.56,.09,.07],c});s.push({x:x0+x,y:y+.79,z,ry,rz,s:[.56,.045,.09]})}A.nx=n;
  const bg=new THREE.BoxGeometry(1,1,1),w=Q.mat('#ffffff',{roughness:.9});Q.inst(bg,w,a,g);Q.inst(bg,w,b,g);Q.inst(bg,Q.mat('#eef3f9'),s,g);Q.trees([[-34,-44],[-20,-47],[4,-48],[24,-46],[38,-43]].map(q=>({x:x0+q[0],y:h(q[0],q[1]),z:q[1],h:8,n:40,wild:true})),g)}
function graves(X){X.set('#ffe3c4',2.6,[-.7,.4,.5],'#b3c5de','#9aa0ac',1.3,'#c3cad6',.84);const h=(x,z)=>-z*.035+S(x*.09)*.35+S(z*.13+1)*.3;for(let i=0;i<9;i++){const x=[-1.4,2.0,-5.6,6.4,-9.5,10.8,-3.4,4.2,13.8][i],z=[-.2,-2.0,-3.7,-5.4,-7.2,-3.8,-9,-10.7,-9][i]+.95;X.put(i%4===3?TOWN(3):WID(i+3),pose({lean:.12,head:.5,aL:[.8,0,1.5],aR:[.8,0,1.5]}),{x:GX+x,y:h(x,z),z,yaw:PI+(i%3-1)*.2})}}

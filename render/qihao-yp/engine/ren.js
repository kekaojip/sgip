// 人物第二版：衣服有结构（翻领、皮带、口袋、羽绒格），手是连指手套带拇指，鞋有鞋底
import * as T from 'three';import {V,v,add,vtube,toon as toon0,rbox,label} from './lib.js';
// 人物自己不接影子、不吃环境阴影，脸和衣服才干净。透明度 .5 是给后期认人用的记号
const tm={},fm={};const own=(c,o)=>new T.MeshToonMaterial({color:c,gradientMap:toon0(0).gradientMap,...o});
export const toon=(c,o={})=>{const k=c+JSON.stringify(o);if(tm[k])return tm[k];const m=tm[k]=own(c,o);m.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <dithering_fragment>','#include <dithering_fragment>\ngl_FragColor.a=.5;')};return m};
const flat=c=>{if(fm[c])return fm[c];const m=fm[c]=new T.MeshBasicMaterial({color:c});m.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <fog_fragment>','#include <fog_fragment>\ngl_FragColor.a=.5;')};return m};
const A=(p,g,m,o={})=>add(p,g,m,{recv:false,...o});
const sm=(a,x)=>{const n=a.length-1,q=Math.min(Math.max(x,0),1)*n,i=Math.min(n-1,Math.floor(q)),f=q-i,k=f*f*(3-2*f);return a[i]*(1-k)+a[i+1]*k};
// 身子曲面：t 从下摆 0 到脖子 1，a 是绕身子的角度，0 在正前方，往人物左手边为正
function body(low,hip,mid,neck,rx,rz,puff=0){const c=new T.CatmullRomCurve3([low,hip,mid,neck],false,'centripetal');
 return (t,a,off=0)=>{const p=c.getPointAt(Math.min(1,Math.max(0,t))),up=c.getTangentAt(Math.min(1,Math.max(0,t))),fr=V(0,0,1);fr.addScaledVector(up,-fr.dot(up)).normalize();const sd=up.clone().cross(fr);
  const k=puff?1+.055*Math.pow(Math.abs(Math.sin(t*Math.PI*puff)),.9)-.03:1,x=sm(rx,t)*k,z=sm(rz,t)*k,s=Math.sin(a),q=Math.cos(a);const n=sd.clone().multiplyScalar(s/x).addScaledVector(fr,q/z).normalize();
  return {p:p.addScaledVector(sd,s*x).addScaledVector(fr,q*z).addScaledVector(n,off),n,up,sd}}}
function shell(S,seg=60,rs=44){const P=[],N=[],I=[];for(let j=0;j<=seg;j++)for(let i=0;i<=rs;i++){const q=S(j/seg,i/rs*Math.PI*2);P.push(...q.p.toArray())}
 const w=rs+1;for(let j=0;j<seg;j++)for(let i=0;i<rs;i++){const a=j*w+i;I.push(a,a+1,a+w,a+w,a+1,a+w+1)}
 [0,seg].forEach(j=>{const c=V(0,0,0);for(let i=0;i<rs;i++)c.add(V(...P.slice((j*w+i)*3,(j*w+i)*3+3)));c.multiplyScalar(1/rs);const b=P.length/3;P.push(...c.toArray());for(let i=0;i<rs;i++)j?I.push(b,j*w+i,j*w+i+1):I.push(b,j*w+i+1,j*w+i)});
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setIndex(I);g.computeVertexNormals();const n=g.attributes.normal;for(let j=0;j<=seg;j++){const a=j*w,b=a+rs,q=V(n.getX(a)+n.getX(b),n.getY(a)+n.getY(b),n.getZ(a)+n.getZ(b)).normalize();n.setXYZ(a,q.x,q.y,q.z);n.setXYZ(b,q.x,q.y,q.z)}return g}
// 贴在身上的布片，有厚度，能描边。f(u,w) 给出 [t,a]
function patch(S,f,th=.014,nu=16,nw=10,lift=0){const P=[],I=[],w=nw+1;[th+lift,-.01].forEach(o=>{for(let j=0;j<=nu;j++)for(let i=0;i<=nw;i++){const [t,a]=f(j/nu,i/nw);P.push(...S(t,a,o).p.toArray())}});const M=(nu+1)*w;
 for(let j=0;j<nu;j++)for(let i=0;i<nw;i++){const a=j*w+i;I.push(a,a+1,a+w,a+w,a+1,a+w+1)}
 const rim=[];for(let i=0;i<=nw;i++)rim.push(i);for(let j=1;j<=nu;j++)rim.push(j*w+nw);for(let i=nw-1;i>=0;i--)rim.push(nu*w+i);for(let j=nu-1;j>=0;j--)rim.push(j*w);
 for(let k=0;k<rim.length-1;k++){const a=rim[k],b=rim[k+1];I.push(a,a+M,b,b,a+M,b+M)}
 {const m=(nu>>1)*w+(nw>>1),q=k=>V(P[k*3],P[k*3+1],P[k*3+2]),a=q(m),b=q(m+1),c=q(m+w),fn=b.sub(a).cross(c.sub(a)),[t,an]=f((nu>>1)/nu,(nw>>1)/nw);if(fn.dot(S(t,an).n)<0)for(let i=0;i<I.length;i+=3){const x=I[i];I[i]=I[i+1];I[i+1]=x}}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setIndex(I);g.computeVertexNormals();return g}
const rect=(t0,t1,a0,a1,r=0)=>(u,w)=>{const e=r?r*(1-Math.pow(1-Math.pow(Math.abs(2*u-1),4),.5)):0;return [t0+(t1-t0)*u,a0+e*Math.sign(a1-a0)+(a1-a0-2*e*Math.sign(a1-a0))*w]};
export function person(o){const G=new T.Group(),ol=o.ol||2.6,W=o.who==='man',Z_=!!o.zhang,B_=o.who==='boy';const hip=v(o.hip||[0,.82,0]),neck=v(o.neck||[0,1.32,0]),mid=hip.clone().lerp(neck,.5).add(v(o.belly||[0,0,.012]));
 const c1=toon(Z_?0x5b7090:W?0x4d5743:0xe2622f),c2=toon(Z_?0x40516b:W?0x363e2f:0xb0431f),dark=toon(0x17130f),fur=toon(Z_?0x40516b:0x84603f),brass=toon(0xe0b04a,{emissive:0x2a1c04}),lea=toon(0x6e3f22),skin=toon(o.skin||(W?0xe3ad84:B_?0xeebd93:0xf2c8a2));
 const dn=hip.clone().sub(neck).normalize(),len=W?.31:.075,low=hip.clone().addScaledVector(dn,len*(o.fold?(W?.42:.8):1));
 const S=W?body(low,hip,mid,neck,[.222,.196,.178,.196,.186,.075],[.196,.172,.152,.16,.138,.072]):body(low,hip,mid,neck,B_?[.182,.186,.184,.2,.182,.075]:[.172,.182,.184,.19,.168,.072],[.152,.16,.16,.16,.134,.07],5);
 A(G,shell(S),c1,{ol});
 // 腿和鞋
 const pc=toon(W?0x3d3a33:0x39465a),bt=toon(W?0x2a211b:0xf1efe6);
 [['L',.092],['R',-.092]].forEach(([s,x])=>{const f=v(o['foot'+s]||[x*1.25,.07,0]),h=hip.clone().add(V(x*.9,-.02,0)),k=o['knee'+s]?v(o['knee'+s]):h.clone().lerp(f,.5).add(V(x*.25,.01,.045)),an=f.clone().add(V(0,.06,-.02)),kneel=f.z<-.3&&o['knee'+s];
  A(G,vtube([h,k,an],W?[.09,.084,.07]:[.086,.08,.074],30,20),pc,{ol});
  if(!W){const m=k.clone().lerp(h,.45),q=toon(0x2f3a4b),sd=Math.sign(x);A(G,rbox(.035,.12,.11,.012),q,{p:[m.x+sd*.077,m.y,m.z],ol:1.9});A(G,vtube([an.clone().lerp(k,.10),an.clone().lerp(k,.2)],[.082,.082],5,20),q,{ol:1.9})}
  const F=new T.Group();F.position.copy(f);if(kneel)F.rotation.x=1.15;else if(o['tilt'+s])F.rotation.x=o['tilt'+s];G.add(F);
  if(o['bare'+s]){A(F,new T.SphereGeometry(.07,24,18),toon(0xe9e4d6),{p:[0,-.005,.045],s:[.84,.66,1.5],ol});[.055,.085].forEach(z=>A(F,new T.TorusGeometry(.05,.007,8,24,Math.PI),toon(0x3f8f94),{p:[0,.0,z],s:[1.08,.86,1]}))}
  else if(W){if(!kneel){A(G,vtube([an.clone().lerp(k,.62),an.clone().lerp(k,.3),an],[.096,.09,.084],16,22),bt,{ol});A(G,vtube([an.clone().lerp(k,.56),an.clone().lerp(k,.68)],[.102,.102],5,22),fur,{ol:2})}
   A(F,new T.SphereGeometry(.082,26,20),bt,{p:[0,.004,.052],s:[.95,.8,1.62],ol});A(F,new T.SphereGeometry(.083,26,14),toon(0x100d0b),{p:[0,-.044,.053],s:[1.02,.34,1.68],ol:2})}
  else{A(F,new T.SphereGeometry(.076,26,20),bt,{p:[0,.004,.05],s:[.92,.82,1.62],ol});A(F,new T.SphereGeometry(.078,26,14),toon(0x2b6f73),{p:[0,-.04,.052],s:[1.02,.36,1.7],ol:2});A(F,new T.SphereGeometry(.05,18,14),toon(0xe8622c),{p:[0,.0,.125],s:[1.1,.72,1]});[.02,.048,.076].forEach(z=>A(F,vtube([[-.03,.056-z*.22,z],[.03,.056-z*.22,z]],[.006,.006],4,8),toon(0x39465a)))}});
 // 胳膊和手
 [['L',1],['R',-1]].forEach(([s,x])=>{const sh=neck.clone().add(V(x*.152,-.118,0)),h=v(o['hand'+s]||[x*.235,.655,.07]),d=sh.distanceTo(h),be=Math.sqrt(Math.max(.002,.31*.31-d*d/4)),pole=v(o['pole'+s]||[x*.7,-.3,-.7]).normalize(),e=sh.clone().lerp(h,.5).addScaledVector(pole,Math.min(.24,be)),dir=h.clone().sub(e).normalize();
  const rr=[];if(W)rr.push(.084,.08,.076,.07);else for(let i=0;i<=26;i++){const t=i/26;rr.push((.088-.016*t)*(1+.09*Math.pow(Math.abs(Math.sin(t*Math.PI*6)),.9)-.05))}
  A(G,vtube([sh,e,h],rr,W?34:78,24),c1,{ol});
  A(G,vtube([h.clone().addScaledVector(dir,W?-.062:-.03),h.clone().addScaledVector(dir,.008)],W?[.083,.083]:[.066,.062],6,24),W?fur:toon(0x2b6f73),{ol:2.2});
  if(W&&!Z_&&s=='L'){const m=sh.clone().lerp(e,.55),q=e.clone().sub(sh).normalize();A(G,vtube([m.clone().addScaledVector(q,-.045),m.clone().addScaledVector(q,.045)],[.0895,.088],6,24),toon(0xc43a28),{ol:2})}
  const H=new T.Group();H.position.copy(h).addScaledVector(dir,.062);const up=Math.abs(dir.y)>.9?V(0,0,1):V(0,1,0),z=dir.clone(),X=up.clone().cross(z).normalize(),Y=z.clone().cross(X);H.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(X,Y,z));G.add(H);const gm=W&&!Z_?toon(0xa9713c):skin;
  A(H,new T.SphereGeometry(.058,24,18),gm,{s:[1,.74,1.12],ol:2.3});A(H,vtube([[-x*.035,.008,-.012],[-x*.066,.02,.026],[-x*.05,.016,.058]],[.022,.022,.018],12,14),gm,{ol:2.1});
  [-.026,0,.026].forEach(q=>A(H,vtube([[q*1.05,.004,.03],[q*1.1,-.002,.066],[q*1.02,-.02,.084]],[.019,.0195,.016],10,12),gm,{ol:1.7}))});
 // 衣服细节
 const P=(f,m,th=.014,u=16,w=10,l=2,lift=0)=>A(G,patch(S,f,th,u,w,lift),m,{ol:l});
 const dot=(t,a,r,m,off=.02)=>{const q=S(t,a,off);const b=A(G,new T.SphereGeometry(r,16,12),m,{ol:1.5,s:[1,1,.55]});b.position.copy(q.p);b.quaternion.setFromUnitVectors(V(0,0,1),q.n);const l=G.children[G.children.length-1];l.position.copy(b.position);l.quaternion.copy(b.quaternion)};
 if(W){const bt0=o.fold?.42:.46;
  P((u,w)=>[.0+u*.80,.42+.02*Math.sin(u*3)-w*.62],c1,.012,34,8,2);                                         // 对襟压边
  [.1,.24,.62,.73].forEach(t=>{dot(t,.28,.0165,brass,.026);dot(t,-.34,.0165,brass,.012)});
  P(rect(bt0-.035,bt0+.035,-3.14,3.14),lea,.017,5,60,2);A(G,rbox(.082,.066,.02,.008),brass,{p:S(bt0,-.03,.03).p.toArray(),ol:1.9});A(G,rbox(.046,.034,.024,.004),lea,{p:S(bt0,-.03,.031).p.toArray()});
  [1,-1].forEach(x=>{P(rect(.17,.33,x*.72,x*1.42,.05),c1,.018,10,10,2);P(rect(.305,.35,x*.68,x*1.46),c2,.025,5,10,2);dot(.322,x*1.07,.012,brass,.032)});
  P((u,w)=>{const t=bt0+.02+u*(.93-bt0),a=-1.15+u*1.75;return [t+(w-.5)*.05,a+(w-.5)*.12]},lea,.021,26,5,1.9);                                                        // 斜挎皮带
  P(rect(.665,.705,.55,.95,.02),toon(0xe9dcb8),.016,5,8,1.5);
  [1,-1].forEach(x=>P((u,w)=>[.94-u*.2,x*(.2+.62*w*(1-u*.55)+u*.02)],fur,.036,12,10,2.2));                    // 毛翻领
  A(G,vtube([[neck.x+.105,neck.y-.06,neck.z+.085],[neck.x+.15,neck.y-.035,neck.z-.01],[neck.x+.09,neck.y+.0,neck.z-.115],[neck.x-.09,neck.y+.0,neck.z-.115],[neck.x-.15,neck.y-.035,neck.z-.01],[neck.x-.105,neck.y-.06,neck.z+.085]],[.032,.05,.056,.056,.05,.032],44,18),fur,{ol});A(G,vtube([neck.clone().add(V(0,-.07,.004)),neck.clone().add(V(0,.012,.006))],[.112,.092],8,28),toon(0xa33a2a),{ol:2})}
 else{[.2,.4,.8].forEach(t=>P(rect(t-.005,t+.005,-3.14,3.14),c2,.003,2,60,1));P(rect(.56,.68,-3.14,3.14),toon(0xf4ecd8),.008,9,60,1.9);P(rect(.02,.1,-3.14,3.14),c2,.006,6,60,1.9);
  P((u,w)=>[.02+u*.9,.055-w*.11],toon(0x2b6f73),.017,36,4,1.7);A(G,rbox(.02,.045,.014,.006),toon(0xf4ecd8),{p:S(.8,0,.03).p.toArray(),ol:1.5});
  [1,-1].forEach(x=>P((u,w)=>[.2+u*.2,x*(.62+.2*u)+x*w*.09],c2,.012,10,4,1.7));
  P((u,w)=>[.93-u*.8,.85-u*2.15+(w-.5)*.2],toon(0x24303f),.02,30,5,1.9);                                          // 挎包带
  const q=S(.1,-1.5,.075);const B=new T.Group();B.position.copy(q.p);B.quaternion.setFromUnitVectors(V(0,0,1),q.n);G.add(B);A(B,rbox(.2,.17,.1,.03,5),toon(0x24303f),{ol:2.4});A(B,rbox(.205,.09,.108,.028,5),toon(0x2b6f73),{p:[0,.045,.002],ol:2});A(B,rbox(.04,.03,.012,.004),brass,{p:[0,.0,.058],ol:1.4});
  A(G,vtube([neck.clone().add(V(0,-.07,0)),neck.clone().add(V(0,.05,.004))],[.132,.112],10,30,.96),toon(0x2b6f73),{ol});A(G,vtube([[neck.x-.12,neck.y-.03,neck.z-.06],[neck.x-.07,neck.y-.055,neck.z-.15],[neck.x+.07,neck.y-.055,neck.z-.15],[neck.x+.12,neck.y-.03,neck.z-.06]],[.045,.07,.07,.045],24,18),toon(0x235c60),{ol});
  [1,-1].forEach(x=>{const a=S(.92,x*.32,.03).p,b=S(.72,x*.24,.035).p;A(G,vtube([a,a.clone().lerp(b,.5).add(V(0,0,.008)),b],[.007,.007],10,8),toon(0xf4ecd8),{ol:1.3});A(G,vtube([b,b.clone().add(V(0,-.022,0))],[.0095,.0095],4,8),brass,{ol:1.2})})}
 // 头
 const r=o.hr||(W?.2:.205),H=new T.Group();H.position.copy(neck).add(v(o.ho||[0,.2,.02]));H.rotation.set(o.pitch||0,o.yaw||0,o.roll||0,'YXZ');G.add(H);A(G,vtube([neck.clone().add(V(0,-.05,0)),H.position.clone().add(V(0,-.1,0))],[.07,.07],6,16),skin);
 const hg=new T.SphereGeometry(r,56,42),hp=hg.attributes.position;const shp=(x,y,z)=>{const k=y/r;const j=k<0?1-(W?.05:B_?.085:.13)*k*k+(W?.05:0)*Math.exp(-Math.pow((k+.45)/.3,2)):1;return [x*j,y*(W?1.04:1.03),z*(k<0?1-.05*k*k:1)*.97]};for(let i=0;i<hp.count;i++)hp.setXYZ(i,...shp(hp.getX(i),hp.getY(i),hp.getZ(i)));hg.computeVertexNormals();A(H,hg,skin,{ol:2.8});
 const on=(yw,pt,k=1)=>{const q=shp(Math.sin(yw)*Math.cos(pt)*r,Math.sin(pt)*r,Math.cos(yw)*Math.cos(pt)*r);return V(...q).multiplyScalar(k)};
 const blob=(R_,c,yw,pt,k,sx=1,sy=1,sz=.25,m)=>{const q=on(yw,pt,k),e=add(H,new T.SphereGeometry(R_,24,18),m||flat(c),{cast:false,recv:false,s:[sx,sy,sz]});e.position.copy(q);e.quaternion.setFromUnitVectors(V(0,0,1),on(yw,pt).normalize());return e};
 const line=(a,w=.008,c=dark)=>A(H,vtube(a.map(q=>on(q[0],q[1],1.012)),a.map((_,i)=>(i==0||i==a.length-1)?w*.55:w),16,10),c,{cast:false});
 const f=o.face||{},ey=f.ey??.02;
 [1,-1].forEach(x=>{const ex=.36*x;
  if(f.eye=='shut')line([[ex-.17,ey],[ex,ey-.07],[ex+.17,ey]],.009);
  else if(f.eye=='wide'){blob(.05,0x14100e,ex,ey,1.0,1.02,1.16);blob(.0435,0xffffff,ex,ey,1.014,1.02,1.16);blob(.018,0x1a120d,ex+(f.lx||0),ey+(f.ly||0),1.06,1,1.1);blob(.0062,0xffffff,ex+(f.lx||0)+.035,ey+(f.ly||0)+.04,1.085)}
  else{blob(.029,0x14100e,ex,ey,1.004,1,f.squint?.62:1.28);blob(.0095,0xffffff,ex+.045,ey+(f.squint?.03:.07),1.035)}
  const b=f.brow??0,by=f.by??.31;line([[ex-.2*x,by-b],[ex+.02*x,by+.045],[ex+.23*x,by+b*.5-.02]],W?.0165:B_?.0145:.0105,W?toon(0x8d8a84):toon(B_?0x1f1713:0x3a2119));
  if(!W&&!B_)blob(.036,0xf0997a,.62*x,-.2,.992,1.15,.7,.16)});
 if(W){A(H,new T.SphereGeometry(.033,20,16),toon(0xd98262),{p:on(0,-.12,1.03).toArray(),s:[1.05,.9,1],ol:1.9});A(H,vtube(Array.from({length:13},(_,i)=>{const a=Math.PI+(i/12-.5)*2*1.35;return on(a,.1-.06*Math.cos((i/12-.5)*3),.965)}),[.03,.075,.085,.085,.075,.03],40,18),toon(0x7f7b74),{ol:1.8});[1,-1].forEach(x=>A(H,vtube([on(.0*x,-.27,1.04),on(.2*x,-.29,1.055),on(.42*x,-.4,1.02),on(.5*x,-.43,1.03)],[.026,.028,.018,.005],18,12),toon(0xa8a59d),{ol:1.8}));line([[-.62,-.02],[-.7,.03]],.005,toon(0xb9825f));line([[.62,-.02],[.7,.03]],.005,toon(0xb9825f))}
 else if(B_)A(H,new T.SphereGeometry(.019,16,12),toon(0xdf9f78),{p:on(0,-.12,1.02).toArray(),s:[1,.85,1],ol:1.4});else blob(.0135,0xdb8f6c,0,-.14,1.012,1.1,.8,.5);
 const my=f.my??(W?-.5:-.42);if(f.mouth=='open'){blob(.036,0x3a0f0c,0,my,1.0,1.1,f.mo||1,.3);blob(.02,0xd8604e,0,my-.07*(f.mo||1),1.022,1.05,.55*(f.mo||1),.3)}else if(f.mouth=='wavy')line([[-.24,my],[-.12,my+.055],[0,my-.02],[.12,my+.055],[.24,my]],.008);else line([[-.17,my-(f.sad??.03)],[0,my],[.17,my-(f.sad??.03)]],.008);
 if(f.sweat)A(H,new T.SphereGeometry(.02,14,12),toon(0x9fd4ef,{emissive:0x28526a}),{p:on(.85*f.sweat,.3,1.04).toArray(),s:[.8,1.35,.7],ol:1.6});
 [1,-1].forEach(x=>A(H,new T.SphereGeometry(.042,18,14),skin,{p:[x*r*.99,-.015,-.01],s:[.55,1,.8],ol:2}));
 if(Z_)A(H,vtube(Array.from({length:15},(_,i)=>{const a=Math.PI+(i/14-.5)*2*1.7;return on(a,.32,.97)}),[.02,.06,.07,.06,.02],40,16),toon(0x9a978f),{ol:1.8});
 else if(W){ // 雷锋帽，护耳系在上面，脸露干净
  const cl=toon(0x566049),cap=new T.SphereGeometry(r*1.1,48,24,0,Math.PI*2,0,Math.PI*.5);A(H,cap,cl,{p:[0,.06,-.006],s:[1,1.0,1.02],r:[-.09,0,0],ol:2.8});[0,1].forEach(i=>A(H,new T.TorusGeometry(r*1.108,.0045,8,60,Math.PI),c2,{p:[0,.06,-.006],r:[-.09,i*Math.PI/2,0]}));
  A(H,vtube(Array.from({length:19},(_,i)=>{const a=(i/18-.5)*2*2.62;return[Math.sin(a)*r*1.12,.078+.02*(1-Math.cos(a))*.5+(Math.abs(a)>1.15&&Math.abs(a)<2.1?.03:0),Math.cos(a)*r*1.1]}),[.03,.05,.052,.046,.046,.052,.05,.03],70,18),fur,{ol:2.6});
  A(H,vtube([[-.1,.125,r*1.12],[0,.15,r*1.15],[.1,.125,r*1.12]],[.05,.066,.05],20,18),fur,{ol:2.4});A(H,new T.CircleGeometry(.022,24),brass,{p:[0,.165,r*1.15+.069],r:[-.12,0,0]});const st=new T.Shape();for(let i=0;i<10;i++){const a=i/10*Math.PI*2+Math.PI/2,q=i%2?.007:.017;st[i?'lineTo':'moveTo'](Math.cos(a)*q,Math.sin(a)*q)}add(H,new T.ShapeGeometry(st),flat(0xc42a1c),{p:[0,.165,r*1.15+.072],r:[-.12,0,0],cast:false});
  [1,-1].forEach(x=>A(H,vtube([[x*r*1.1,.1,.01],[x*r*1.02,.19,.0],[x*r*.55,.262,-.0]],[.05,.05,.026],18,16),fur,{ol:2.4}));A(H,vtube([[-.045,.272,0],[0,.288,0],[.045,.272,0]],[.01,.013,.01],10,10),lea,{ol:1.6})}
 else if(B_){ // 男生短发：后面推短，头顶乱，刘海往一边倒，后脑勺翘一撮
  const hm=toon(0x211915),hi=toon(0x3b2c24),sd=toon(0x2f2621);const cut=(k,lim)=>{const g=new T.SphereGeometry(r*k,64,48),q=g.attributes.position,ix=[],id=g.index.array;for(let i=0;i<id.length;i+=3){const c=V(0,0,0);for(let j=0;j<3;j++)c.add(V(q.getX(id[i+j]),q.getY(id[i+j]),q.getZ(id[i+j])));c.multiplyScalar(1/3/(r*k));if(c.y>lim(c))ix.push(id[i],id[i+1],id[i+2])}g.setIndex(ix);return g};
  A(H,cut(1.035,c=>.56-1.0*T.MathUtils.smoothstep(-c.z,-.32,.1)),sd,{s:[1,1.04,1],p:[0,.004,-.004],ol:2});A(H,cut(1.1,c=>.6-.42*T.MathUtils.smoothstep(-c.z,-.5,.3)),hm,{s:[1,1.06,1.0],p:[0,.006,-.004],ol:2.6});
  [[-.75,.72,-.95,.36,.06],[-.5,.9,-.72,.4,.068],[-.2,1.02,-.42,.46,.07],[.1,1.06,-.1,.5,.068],[.4,1.0,.22,.52,.064],[.68,.82,.6,.5,.058],[.9,.66,.98,.36,.05]].forEach(([a0,p0,a1,p1,w],i)=>A(H,vtube([on(a0*.7+.12,p0+.22,1.06),on((a0+a1)/2+.05,(p0+p1)/2+.14,1.17),on(a1,p1,1.07)],[w*.7,w,.006],22,16,.6),i%3==1?hi:hm,{ol:1.9}));
  [[.0,.2,-.02,.02,.31,-.0],[-.08,.2,-.05,-.13,.29,-.07],[.08,.2,-.04,.14,.285,-.05],[.0,.19,-.1,-.03,.285,-.16],[.06,.17,-.13,.1,.24,-.2],[-.07,.16,-.14,-.12,.22,-.2]].forEach(([a,b,c,d,e,g])=>A(H,vtube([[a,b,c],[(a+d)/2,(b+e)/2+.01,(c+g)/2],[d,e,g]],[.055,.042,.005],14,14),hm,{ol:1.9}));
  }
 else{ // 头发：整片后发，加几绺刘海，高马尾，橘边耳罩
  const hm=toon(0x3a2119),hi=toon(0x573426);const g=new T.SphereGeometry(r*1.075,60,44),q=g.attributes.position,ix=[],id=g.index.array;for(let i=0;i<id.length;i+=3){const c=V(0,0,0);for(let k=0;k<3;k++)c.add(V(q.getX(id[i+k]),q.getY(id[i+k]),q.getZ(id[i+k])));c.multiplyScalar(1/3/(r*1.075));const lim=.52-1.18*T.MathUtils.smoothstep(-c.z,-.45,.12);if(c.y>lim)ix.push(id[i],id[i+1],id[i+2])}g.setIndex(ix);const h1=A(H,g,hm,{s:[1.0,1.05,1.0],p:[0,.004,-.006],ol:2.6});
  [[-.62,.66,-.86,.2,.05],[-.4,.86,-.6,.3,.056],[-.12,.98,-.3,.32,.058],[.16,1.0,.02,.36,.055],[.4,.9,.36,.36,.052],[.62,.7,.7,.26,.05]].forEach(([a0,p0,a1,p1,w],i)=>A(H,vtube([on(a0*.7,p0+.25,1.05),on((a0+a1)/2,(p0+p1)/2+.12,1.105),on(a1,p1,1.055)],[w*.8,w,.006],22,16,.55),i%3==1?hi:hm,{ol:1.9}));
  [1,-1].forEach(x=>A(H,vtube([on(.92*x,.62,1.06),on(1.06*x,.12,1.12),on(1.0*x,-.36,1.13),on(.86*x,-.72,1.1)],[.04,.038,.028,.005],22,14),hm,{ol:1.9}));
  A(H,new T.TorusGeometry(.04,.018,12,24),toon(0xe8622c),{p:[0,.135,-r*1.0],r:[.7,0,0],ol:1.8});A(H,vtube([[0,.13,-r*.95],[.0,.2,-r*1.3],[.03,.12,-r*1.72],[.05,-.05,-r*1.78],[.035,-.17,-r*1.55]],[.035,.062,.07,.05,.006],34,20),hm,{ol:2.4});A(H,vtube([[.03,.185,-r*1.3],[.065,.1,-r*1.66],[.08,-.04,-r*1.7]],[.012,.016,.004],18,10),hi)}
 G.userData.head=H;return G}
// 给鹅系一条红布巾，挂个铃
export function dress(g,neckPts){const c=new T.CatmullRomCurve3(neckPts.map(v),false,'centripetal'),a=c.getPointAt(.2),b=c.getPointAt(.36),r=toon(0xc8321f);A(g,vtube([a,b],[.093,.078],8,24),r,{ol:2.2});const f=a.clone().add(V(0,-.01,.085));A(g,vtube([f,f.clone().add(V(-.03,-.05,.035)),f.clone().add(V(-.045,-.11,.03))],[.02,.03,.008],12,12,.5),r,{ol:1.8});A(g,vtube([f,f.clone().add(V(.03,-.05,.035)),f.clone().add(V(.05,-.095,.03))],[.02,.028,.008],12,12,.5),r,{ol:1.8});A(g,new T.SphereGeometry(.021,16,12),toon(0xe0b04a),{p:[f.x,f.y-.008,f.z+.03],ol:1.5});return g}

import * as T from 'three';
export const V=(x,y,z)=>new T.Vector3(x,y,z);
export const v=a=>a.isVector3?a:V(...a);
// 随机与噪声
let sd=7;export const seed=s=>{sd=s};export const R=(a=1,b)=>{sd=(sd*1664525+1013904223)>>>0;const r=sd/4294967296;return b===undefined?r*a:a+r*(b-a)};
const h2=(x,y)=>{let n=Math.sin(x*127.1+y*311.7)*43758.5453;return n-Math.floor(n)};
const n2=(x,y)=>{const i=Math.floor(x),j=Math.floor(y);let f=x-i,g=y-j;f=f*f*(3-2*f);g=g*g*(3-2*g);return (h2(i,j)*(1-f)+h2(i+1,j)*f)*(1-g)+(h2(i,j+1)*(1-f)+h2(i+1,j+1)*f)*g};
export const fbm=(x,y,o=5)=>{let s=0,a=.5;for(let k=0;k<o;k++){s+=a*n2(x,y);x=x*2.03+17;y=y*2.03+9;a*=.5}return s};
// 画布贴图
export function tex(w,h,f,rx=1,ry=1,srgb=true){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rx,ry);t.anisotropy=8;if(srgb)t.colorSpace=T.SRGBColorSpace;return t}
let gs=99;const gr0=()=>{gs=(Math.imul(gs,1664525)+1013904223)>>>0;return gs/4294967296};function grain(g,w,h,amt,sc=1){const d=g.getImageData(0,0,w,h),p=d.data;for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=(y*w+x)*4,n=(fbm(x*.03*sc,y*.03*sc,4)-.47)*amt*2+(gr0()-.5)*amt*.35;p[i]+=n;p[i+1]+=n;p[i+2]+=n}g.putImageData(d,0,0)}
const col=(c,j=0)=>{const k=new T.Color(c);const h={};k.getHSL(h);k.setHSL(h.h,h.s,Math.min(1,Math.max(0,h.l+j)));return '#'+k.getHexString()};
export const stoneT=(base='#8a8578',rx=1,ry=1,gap='#4a463e')=>tex(512,512,(g,w,h)=>{g.fillStyle=gap;g.fillRect(0,0,w,h);let y=0,row=0;while(y<h){const H=48+((row*37)%5)*9;let x=-(row*53%70);while(x<w){const W=60+R(70);g.fillStyle=col(base,R(-.07,.07));g.beginPath();g.roundRect(x+3,y+3,W-6,H-6,12);g.fill();g.fillStyle='rgba(255,255,255,.07)';g.fillRect(x+10,y+6,W-20,5);x+=W}y+=H;row++}grain(g,w,h,34)},rx,ry);
export const woodT=(base='#7a5a3a',rx=1,ry=1,n=5)=>tex(512,512,(g,w,h)=>{for(let i=0;i<n;i++){g.fillStyle=col(base,R(-.05,.05));g.fillRect(i*w/n,0,w/n,h);for(let k=0;k<26;k++){g.strokeStyle=`rgba(30,15,5,${R(.05,.22)})`;g.lineWidth=R(1,2.5);const x=i*w/n+R(w/n);g.beginPath();g.moveTo(x,0);g.bezierCurveTo(x+R(-8,8),h*.3,x+R(-8,8),h*.6,x+R(-5,5),h);g.stroke()}g.fillStyle='rgba(15,8,3,.75)';g.fillRect(i*w/n,0,4,h)}grain(g,w,h,18)},rx,ry);
export const flatT=(base,amt=22,rx=1,ry=1,sc=1)=>tex(512,512,(g,w,h)=>{g.fillStyle=base;g.fillRect(0,0,w,h);grain(g,w,h,amt,sc)},rx,ry);
export const std=(o)=>new T.MeshStandardMaterial({roughness:.88,metalness:0,...o});
// 描边材质:法线外扩
const om={};export function outline(px=2.6,c=0x14100e){const k=px+'_'+c;return om[k]||(om[k]=new T.ShaderMaterial({side:T.BackSide,uniforms:{p:{value:px},c:{value:new T.Color(c)}},vertexShader:`uniform float p;void main(){vec4 q=projectionMatrix*modelViewMatrix*vec4(position,1.);vec3 n=normalize(normalMatrix*normal);vec2 d=normalize((projectionMatrix*vec4(n,0.)).xy+1e-6);q.xy+=d*p*2.*q.w/vec2(1600.,900.);gl_Position=q;}`,fragmentShader:`uniform vec3 c;void main(){gl_FragColor=vec4(c,.5);}`}))}
const gr=(()=>{const d=new Uint8Array(64*4);for(let i=0;i<64;i++){const x=i/63;let s=.36+.30*T.MathUtils.smoothstep(x,.30,.42)+.34*T.MathUtils.smoothstep(x,.62,.80);d.set([s*255,s*255,s*255,255],i*4)}const t=new T.DataTexture(d,64,1);t.minFilter=t.magFilter=T.LinearFilter;t.needsUpdate=true;return t})();
const tm={};export const toon=(c,o={})=>{const k=c+JSON.stringify(o);return tm[k]||(tm[k]=new T.MeshToonMaterial({color:c,gradientMap:gr,...o}))};
export function add(p,g,m,o={}){const e=new T.Mesh(g,m);if(o.p)e.position.set(...o.p);if(o.r)e.rotation.set(...o.r);if(o.s)Array.isArray(o.s)?e.scale.set(...o.s):e.scale.setScalar(o.s);e.castShadow=o.cast!==false;e.receiveShadow=o.recv!==false;p.add(e);if(o.ol){const l=new T.Mesh(g,outline(o.ol===true?2.6:o.ol));l.position.copy(e.position);l.rotation.copy(e.rotation);l.scale.copy(e.scale);l.userData.ol=1;p.add(l)}return e}
export const box=(p,x,y,z,m,o)=>add(p,new T.BoxGeometry(x,y,z),m,o);
export function rbox(x,y,z,r=.03,s=3){const S=new T.Shape(),a=x/2-r,b=y/2-r;S.absarc(a,b,r,0,Math.PI/2);S.absarc(-a,b,r,Math.PI/2,Math.PI);S.absarc(-a,-b,r,Math.PI,1.5*Math.PI);S.absarc(a,-b,r,1.5*Math.PI,2*Math.PI);const g=new T.ExtrudeGeometry(S,{depth:z-2*r,bevelEnabled:true,bevelSize:0.0001,bevelThickness:r,bevelSegments:s,curveSegments:5});g.translate(0,0,-(z-2*r)/2);return g}
// 变粗细的管子,两头封圆
export function vtube(pts,rad,seg=28,rs=16,flat=1,c0=.8){const c=new T.CatmullRomCurve3(pts.map(v),false,'centripetal'),fr=c.computeFrenetFrames(seg,false),pos=[],nor=[],idx=[],uv=[];
 const rr=t=>{const x=t*(rad.length-1),i=Math.min(rad.length-2,Math.floor(x)),f=x-i,k=f*f*(3-2*f);return rad[i]*(1-k)+rad[i+1]*k};
 const rings=[];const P0=c.getPointAt(0),P1=c.getPointAt(1),t0=fr.tangents[0],t1=fr.tangents[seg];
 for(let k=0;k<5;k++){const a=k/5*Math.PI/2;rings.push([P0.clone().addScaledVector(t0,-Math.cos(a)*rad[0]*c0),rr(0)*Math.sin(a)+1e-4,0,-Math.cos(a)])}
 for(let i=0;i<=seg;i++)rings.push([c.getPointAt(i/seg),rr(i/seg),i,0]);
 for(let k=4;k>=0;k--){const a=k/5*Math.PI/2;rings.push([P1.clone().addScaledVector(t1,Math.cos(a)*rad[rad.length-1]*.8),rr(1)*Math.sin(a)+1e-4,seg,Math.cos(a)])}
 rings.forEach(([p,r,i,b],j)=>{for(let s=0;s<=rs;s++){const a=s/rs*Math.PI*2,n=fr.normals[i].clone().multiplyScalar(Math.cos(a)).addScaledVector(fr.binormals[i],Math.sin(a)*flat);pos.push(p.x+n.x*r,p.y+n.y*r,p.z+n.z*r);const q=n.multiplyScalar(Math.sqrt(1-b*b)+.001).addScaledVector(fr.tangents[i],b).normalize();nor.push(q.x,q.y,q.z);uv.push(s/rs,j/rings.length)}});
 for(let j=0;j<rings.length-1;j++)for(let s=0;s<rs;s++){const a=j*(rs+1)+s,b=a+rs+1;idx.push(a,a+1,b,b,a+1,b+1)}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('normal',new T.Float32BufferAttribute(nor,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(idx);return g}
export function beam(p,a,b,r,m,o={}){a=v(a);b=v(b);const d=b.clone().sub(a),g=new T.BoxGeometry(r,d.length(),r),e=add(p,g,m,o);e.position.copy(a).addScaledVector(d,.5);e.quaternion.setFromUnitVectors(V(0,1,0),d.normalize());return e}
// 小人。局部坐标,面朝 +z
export const SK=0xe9b98e;
export function person(o){const G=new T.Group(),ol=o.ol||2.8,L=o.ol||2.8;const hip=v(o.hip||[0,.82,0]),neck=v(o.neck||[0,1.32,0]);
 const coat=toon(o.coat),pant=toon(o.pant||0x3a4048),skin=toon(o.skin||SK),dark=toon(0x17130f);
 // 腿
 [['L',.095],['R',-.095]].forEach(([s,x])=>{const f=v(o['foot'+s]||[x*1.25,.07,0]),k=o['knee'+s]?v(o['knee'+s]):hip.clone().lerp(f,.5).add(V(x*.3,.02,.05)),h=hip.clone().add(V(x*.9,-.02,0));add(G,vtube([h,k,f.clone().add(V(0,.05,-.02))],[.088,.075,.062]),pant,{ol});
  if(o['bare'+s]){add(G,new T.SphereGeometry(.07,18,14),toon(0xd8d4c8),{p:[f.x,f.y,f.z+.05],s:[.85,.72,1.55],ol})}else add(G,new T.SphereGeometry(.08,18,14),toon(o.shoe||0x2b2a28),{p:[f.x,f.y,f.z+.05],s:[.9,.8,1.6],ol})});
 // 身子
 const mid=hip.clone().lerp(neck,.5).add(v(o.belly||[0,0,.015])),len=o.len||.2,dn=hip.clone().sub(neck).normalize(),low=hip.clone().addScaledVector(dn,len*(o.fold?.3:1));
 add(G,vtube([low,hip,mid,neck.clone().add(V(0,-.09,0)),neck],[o.hem||.215,.205,.2,.165,.075],34,22,o.flat||.86,.18),coat,{ol});
 if(o.band)[.42,.6].forEach(t=>{const p=low.clone().lerp(neck,t),q=low.clone().lerp(neck,t+.045);add(G,vtube([p,q],[.206,.206],6,22,.87),toon(0xe8e6d0,{emissive:0x4a4a3a}))});
 if(o.collar)add(G,vtube([neck.clone().add(V(0,-.06,0)),neck.clone().add(V(0,.045,.005))],[.135,.125],8,20,.95),toon(o.collar),{ol});
 if(o.zip!==undefined){const fz=.205;const l=[];for(let i=0;i<=6;i++){const p=low.clone().lerp(neck.clone().add(V(0,-.08,0)),i/6);p.z+=(.19-.03*(i/6))*.98;l.push(p)}}
 // 胳膊
 [['L',1],['R',-1]].forEach(([s,x])=>{const sh=neck.clone().add(V(x*.155,-.115,0)),h=v(o['hand'+s]||[x*.27,.78,.06]),d=sh.distanceTo(h),bend=Math.sqrt(Math.max(.002,.31*.31-d*d/4)),pole=v(o['pole'+s]||[x*.7,-.3,-.7]).normalize(),e=sh.clone().lerp(h,.5).addScaledVector(pole,Math.min(.24,bend));
  add(G,vtube([sh,e,h],[.08,.074,.062]),coat,{ol});const dir=h.clone().sub(e).normalize();add(G,vtube([h.clone().addScaledVector(dir,-.045),h.clone().addScaledVector(dir,.005)],[.071,.071],4,16),toon(o.cuff||0x2b2f2a),{ol});
  const hp=h.clone().addScaledVector(dir,.06);add(G,new T.SphereGeometry(.062,18,14),o.glove?toon(o.glove):skin,{p:hp.toArray(),s:[1,1.08,1],ol})});
 // 脖子、头
 const H=new T.Group(),r=o.hr||.215;H.position.copy(neck).add(v(o.ho||[0,.2,.02]));H.rotation.set(o.pitch||0,o.yaw||0,o.roll||0,'YXZ');G.add(H);
 add(G,vtube([neck.clone().add(V(0,-.05,0)),H.position.clone().add(V(0,-.1,0))],[.07,.07],6,14),skin);
 add(H,new T.SphereGeometry(r,40,30),skin,{s:[1,1.06,.97],ol});
 const on=(yw,pt,k=1)=>V(Math.sin(yw)*Math.cos(pt)*r*k,Math.sin(pt)*r*1.06*k,Math.cos(yw)*Math.cos(pt)*r*.97*k);
 const stick=(e,yw,pt)=>{const p=on(yw,pt);e.position.copy(p);e.lookAt(p.clone().multiplyScalar(2));return e};
 const f=o.face||{};const line=(a,w=.008,c=dark)=>add(H,vtube(a.map(q=>on(q[0],q[1],1.012)),a.map((_,i)=>(i==0||i==a.length-1)?w*.6:w),14,8),c,{cast:false});
 [1,-1].forEach(x=>{const ex=.36*x,ey=f.ey??.03;const dirc=(p)=>{const q=on(ex,ey);p.position.copy(q);p.quaternion.setFromUnitVectors(V(0,0,1),q.clone().normalize())};
  const ey0=(R_,c,sx,sy,z,dx=0,dy=0)=>{const m=add(H,new T.SphereGeometry(R_,18,14),new T.MeshBasicMaterial({color:c}),{cast:false,recv:false,s:[sx,sy,.25]});const q=on(ex+dx,ey+dy,1+z);m.position.copy(q);m.quaternion.setFromUnitVectors(V(0,0,1),q.clone().normalize());return m};
  if(f.eye=='wide'){ey0(.047,0x14100e,1.05,1.18,0);ey0(.04,0xffffff,1.05,1.18,.012);ey0(.016,0x14100e,1,1.15,.055,(f.lx||0),(f.ly||0))}
  else if(f.eye=='shut'){line([[ex-.17,ey],[ex,ey-.07],[ex+.17,ey]],.009)}
  else {ey0(.026,0x14100e,1,f.squint?.55:1.3,.004);ey0(.008,0xffffff,1,1,.03,.06,.08)}
  const b=f.brow??0,by=f.by??.33;line([[ex-.22*x*1,by+ -b*1],[ex,by+.04],[ex+.2*x,by+b*.6]].map(q=>[q[0],q[1]]),f.bw||.011,o.browc?toon(o.browc):dark)});
 if(o.nose)add(H,new T.SphereGeometry(o.nose,16,12),toon(o.nosec||0xdb9a72),{p:on(0,-.12,1.02).toArray(),s:[1,.9,1],ol:1.8});
 const my=f.my??-.42;if(f.mouth=='open'){const m=add(H,new T.SphereGeometry(.036,18,14),new T.MeshBasicMaterial({color:0x4a1410}),{cast:false,s:[1.1,f.mo||1,.3]});const q=on(0,my,1.0);m.position.copy(q);m.quaternion.setFromUnitVectors(V(0,0,1),q.clone().normalize())}
 else if(f.mouth=='wavy')line([[-.26,my],[-.13,my+.06],[0,my-.02],[.13,my+.06],[.26,my]],.008);
 else if(f.mouth=='teeth'){const m=add(H,new T.SphereGeometry(.05,18,14),new T.MeshBasicMaterial({color:0xf4efe2}),{cast:false,s:[1.3,.5,.25],ol:2});const q=on(0,my,.995);m.position.copy(q);}
 else line([[-.2,my-(f.sad??.04)],[0,my],[.2,my-(f.sad??.04)]],.008);
 if(o.stache){[1,-1].forEach(x=>add(H,vtube([on(.02*x,-.24,1.03),on(.2*x,-.27,1.04),on(.4*x,-.38,1.0)],[.022,.024,.007],12,8),toon(o.stache),{ol:1.8}))}
 if(f.sweat){const q=on(.85*f.sweat,.3,1.03);add(H,new T.SphereGeometry(.02,12,10),toon(0x9fd4ef,{emissive:0x28526a}),{p:q.toArray(),s:[.8,1.35,.7],ol:1.6})}
 // 耳朵
 [1,-1].forEach(x=>add(H,new T.SphereGeometry(.045,14,12),skin,{p:[x*r*.99,-.015,-.01],s:[.55,1,.8],ol:2}));
 // 发型帽子
 if(o.hair){const hm=toon(o.hair);const cap=new T.SphereGeometry(r*1.06,36,20,0,Math.PI*2,0,Math.PI*.5);add(H,cap,hm,{r:[-.42,0,0],s:[1,1.08,1],p:[0,.012,-.012],ol});
  for(let i=0;i<7;i++){const a=-.95+i*.31;add(H,vtube([on(a*.85,1.0,1.06),on(a*.98,.68,1.09),on(a*1.08+.05,.44-(i%2)*.07,1.045)],[.05,.05,.008],10,8),hm,{ol:1.6})}
  if(o.tail){[1,-1].forEach(x=>add(H,vtube([on(1.05*x,.62,1.07),on(1.12*x,.1,1.12),on(1.02*x,-.45,1.13),on(.9*x,-.72,1.06)],[.045,.042,.036,.006],18,10),hm,{ol:2}));add(H,new T.SphereGeometry(.035,12,10),toon(0xd9452f),{p:[0,.07,-r*1.08]});add(H,vtube([[0,.07,-r*1.05],[o.tail*.05,.05,-r*1.6],[o.tail*.12,-.12,-r*1.85],[o.tail*.16,-.24,-r*1.7]],[.035,.06,.05,.008],20,12),hm,{ol})}}
 if(o.hat){const fur=toon(0x6b4a30),h=toon(o.hat);add(H,new T.SphereGeometry(r*1.09,36,20,0,Math.PI*2,0,Math.PI*.5),h,{p:[0,.055,-.005],s:[1,1.12,1],r:[-.08,0,0],ol});
  add(H,new T.TorusGeometry(r*1.05,.042,14,40),fur,{p:[0,.075,0],r:[Math.PI/2-.08,0,0],ol});add(H,rbox(.2,.105,.05,.025),fur,{p:[0,.145,r*1.0],r:[-.22,0,0],ol});add(H,new T.CircleGeometry(.024,5),toon(0xc22a1e,{emissive:0x3a0a06}),{p:[0,.15,r*1.0+.032],r:[-.22,0,0]});
  [1,-1].forEach(x=>add(H,vtube([[x*r*1.1,.07,0],[x*r*1.2,-.06,.0],[x*r*1.16,-.19,.02]],[.05,.062,.04],12,12),fur,{ol}))}
 G.userData.head=H;return G}
const bk0=new T.MeshBasicMaterial({color:0x111111}),wh0=new T.MeshBasicMaterial({color:0xffffff});
// 大白鹅
export function goose(o={}){const G=new T.Group();const w=toon(0xf3f1e8),or=toon(0xf08a24),ol=o.ol||2.6;const n=o.neck||[[0,.42,.16],[0,.6,.25],[0,.82,.2],[0,.98,.24]];
 add(G,vtube([[0,.46,-.36],[0,.38,-.24],[0,.34,0],[0,.4,.16]],[.02,.13,.19,.12],30,22,.82),w,{ol});
 [1,-1].forEach(x=>{const u=o.wing||0;add(G,vtube([[x*.12,.42,.12],[x*(.17+u*.25),.4+u*.22,-.05],[x*(.12+u*.45),.42+u*.4,-.32]],[.07,.1,.02],18,12,.5),toon(0xe4e2da),{ol});add(G,vtube([[x*.07,.2,.0],[x*.08,.04,.02]],[.02,.02],8,10),or,{ol:2});add(G,new T.SphereGeometry(.055,14,10),or,{p:[x*.08,.018,.06],s:[1,.3,1.35],ol:2})});
 add(G,vtube(n,[.105,.07,.056,.055],24,16),w,{ol});const e=v(n[n.length-1]),d=v(o.look||[0,-.05,1]).normalize(),H=new T.Group();H.position.copy(e);H.quaternion.setFromUnitVectors(V(0,0,1),d);G.add(H);
 add(H,new T.SphereGeometry(.078,22,18),w,{s:[.88,.95,1.2],p:[0,.01,.015],ol});if(o.open){add(H,vtube([[0,.015,.08],[0,.045,.2]],[.038,.014],10,12,.7),or,{ol:2});add(H,vtube([[0,-.015,.08],[0,-.075,.18]],[.032,.012],10,12,.7),or,{ol:2})}else add(H,vtube([[0,0,.08],[0,-.012,.21]],[.04,.016],10,12,.8),or,{ol:2});
 add(H,new T.SphereGeometry(.03,14,12),or,{p:[0,.055,.08],ol:1.6});[1,-1].forEach(x=>{if(o.shut)return add(H,vtube([[x*.06,.03,.025],[x*.066,.022,.045],[x*.056,.03,.064]],[.005,.005],8,6),toon(0x222222));add(H,new T.SphereGeometry(.017,12,10),bk0,{p:[x*.062,.028,.045]});add(H,new T.SphereGeometry(.005,8,6),wh0,{p:[x*.077,.034,.052]});if(o.angry)add(H,vtube([[x*.045,.05,.085],[x*.068,.07,.02]],[.007,.007],6,6),toon(0x222222))});return G}
// 地形
export function terrain(p,sx,sz,n,f,m){const g=new T.PlaneGeometry(sx,sz,n,n);g.rotateX(-Math.PI/2);const a=g.attributes.position;for(let i=0;i<a.count;i++)a.setY(i,f(a.getX(i),a.getZ(i)));g.computeVertexNormals();const e=new T.Mesh(g,m);e.receiveShadow=e.castShadow=true;p.add(e);return e}
export function inst(p,g,m,list,cast=true){const e=new T.InstancedMesh(g,m,list.length),d=new T.Object3D(),c=new T.Color();list.forEach((o,i)=>{d.position.set(...o.p);d.rotation.set(...(o.r||[0,0,0]));Array.isArray(o.s)?d.scale.set(...o.s):d.scale.setScalar(o.s||1);d.updateMatrix();e.setMatrixAt(i,d.matrix);if(o.c)e.setColorAt(i,c.set(o.c))});e.castShadow=cast;e.receiveShadow=true;p.add(e);return e}
export function pineG(){const P=[],N=[];const parts=[];for(let k=0;k<6;k++){const g=new T.ConeGeometry(1.25-k*.19,1.35,11,1,true);const a=g.attributes.position;for(let i=0;i<a.count;i++){if(a.getY(i)<0){const s=1+(i%2?.18:-.16);a.setX(i,a.getX(i)*s);a.setZ(i,a.getZ(i)*s);a.setY(i,a.getY(i)-(i%2?.22:0))}}g.rotateY(k*.7);g.translate(0,1.3+k*.68,0);parts.push(g.toNonIndexed())}
 parts.forEach(g=>{g.computeVertexNormals();P.push(...g.attributes.position.array);N.push(...g.attributes.normal.array)});const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.Float32BufferAttribute(N,3));return g}
export function tuftG(){const P=[],I=[],N=[];for(let k=0;k<9;k++){const a=R(6.28),b=R(.05,.3),h=R(.5,1),w=.022,x=Math.cos(a)*.06,z=Math.sin(a)*.06,i=P.length/3,cx=-Math.sin(a)*w,cz=Math.cos(a)*w;P.push(x-cx,0,z-cz,x+cx,0,z+cz,x+Math.cos(a)*b*.4-cx*.7,h*.6,z+Math.sin(a)*b*.4-cz*.7,x+Math.cos(a)*b*.4+cx*.7,h*.6,z+Math.sin(a)*b*.4+cz*.7,x+Math.cos(a)*b,h,z+Math.sin(a)*b);for(let q=0;q<5;q++)N.push(0,1,0);I.push(i,i+1,i+2,i+2,i+1,i+3,i+2,i+3,i+4)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.Float32BufferAttribute(N,3));g.setIndex(I);return g}
export function label(txt,w,h,o={}){return tex(o.pw||512,o.ph||Math.round(512*h/w),(g,W,H)=>{if(o.bg){g.fillStyle=o.bg;g.fillRect(0,0,W,H)}g.fillStyle=o.c||'#222';g.font=`900 ${o.fs||H*.6}px "Noto Sans CJK SC"`;g.textAlign='center';g.textBaseline='middle';String(txt).split('\n').forEach((t,i,a)=>g.fillText(t,W/2,H/2+(i-(a.length-1)/2)*(o.fs||H*.6)*1.2));if(o.worn){g.globalCompositeOperation='destination-out';for(let i=0;i<260;i++){g.fillStyle=`rgba(0,0,0,${R(.2,.7)})`;g.beginPath();g.arc(R(W),R(H),R(1,6),0,7);g.fill()}}})}
// 渲染:场景2倍采样 → AO → 体积雾 → 辉光调色
const FS=`varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}`;
let KR,KT={},KP={};
export function render(sc,cam,o){const W=1920,H=1080,S=o.S||2,r=KR||(KR=new T.WebGLRenderer({canvas:document.getElementById('c'),antialias:false,preserveDrawingBuffer:true}));if(!r.__ok){r.__ok=1;r.setSize(W,H,false);r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;r.toneMapping=T.NoToneMapping;r.outputColorSpace=T.LinearSRGBColorSpace;r.setClearColor(0,0);sc.background=null}
 cam.aspect=W/H;cam.updateProjectionMatrix();cam.updateMatrixWorld();
 let ti=0;const rt=(w,h,d)=>KT[w+'_'+(ti++)]||(KT[w+'_'+(ti-1)]=mk(w,h,d)),mk=(w,h,d)=>new T.WebGLRenderTarget(w,h,{type:T.HalfFloatType,depthBuffer:!!d,depthTexture:d?new T.DepthTexture(w,h,T.UnsignedIntType):null,minFilter:T.LinearFilter,magFilter:T.LinearFilter});
 const PF=window.PF,g_=PF&&r.getContext(),tk=n=>{if(PF){g_.readPixels(0,0,1,1,g_.RGBA,g_.HALF_FLOAT,new Uint16Array(4));const e=performance.now();PF[n]=(PF[n]||0)+e-window.PT;window.PT=e}};if(PF)window.PT=performance.now();
 const A=rt(W*S,H*S,1);r.setRenderTarget(A);r.clear();r.render(sc,cam);tk('画人和景');
 const q=new T.Mesh(new T.PlaneGeometry(2,2)),qs=new T.Scene();qs.add(q);q.frustumCulled=false;const qc=new T.Camera();const pass=(fs,un,t)=>{const M=KP[fs]||(KP[fs]=new T.ShaderMaterial({vertexShader:FS,fragmentShader:fs,uniforms:Object.fromEntries(Object.keys(un).map(k=>[k,{value:null}])),depthTest:false,depthWrite:false}));for(const k in un)M.uniforms[k].value=un[k];q.material=M;r.setRenderTarget(t);r.render(qs,qc)};
 const C=k=>new T.Color(k),f={level:-999,amp:1,sc:.1,den:1,haze:0,far:400,steps:72,lit:0xffffff,shade:0x8899aa,hz:0x99aabb,top:0x5577aa,bot:0xccd5dd,sun:[.3,.4,.5],sunc:0xffeecc,sunp:0,lp:[0,0,0],lc:0,lr:0,wall:[0,0,0,0],wind:[0,0,0],...o.fog};
 const com={tc:A.texture,td:A.depthTexture,iv:cam.projectionMatrixInverse,cw:cam.matrixWorld,cp:cam.position,res:new T.Vector2(W,H)};
 const HD=`varying vec2 u;uniform sampler2D tc,td;uniform mat4 iv,cw;uniform vec3 cp;uniform vec2 res;vec3 vp(vec2 p){p=(floor((p+.25/res)*res*2.)+.5)/(res*2.);float d=texture2D(td,p).x;vec4 q=iv*vec4(vec3(p,d)*2.-1.,1.);return q.xyz/q.w;}float hh(vec2 p){vec3 q=fract(vec3(floor(p).xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}\n`;
 const B=rt(W,H);pass(HD+`uniform float ao;void main(){vec2 px=1./(res*2.);vec4 c=vec4(0.);for(int i=0;i<4;i++)c+=texture2D(tc,u+(vec2(i%2,i/2)-.5)*px)*.25;float d=texture2D(td,u+.25/res).x;if(d>=1.){gl_FragColor=c;return;}
 vec3 p=vp(u);vec3 a=vp(u+vec2(px.x*2.,0.))-p,a2=p-vp(u-vec2(px.x*2.,0.)),b=vp(u+vec2(0.,px.y*2.))-p,b2=p-vp(u-vec2(0.,px.y*2.));if(abs(a2.z)<abs(a.z))a=a2;if(abs(b2.z)<abs(b.z))b=b2;vec3 n=normalize(cross(a,b));float o=0.,rr=ao;float rot=hh(u*res)*6.28;for(int i=0;i<20;i++){float k=(float(i)+.5)/20.;float an=rot+float(i)*2.4;vec2 s=u+vec2(cos(an),sin(an)*res.x/res.y)*k*min(.09,rr/-p.z*.8);vec3 w=vp(s)-p;float l=length(w);o+=max(0.,dot(w/l,n)-.08)*smoothstep(rr*1.6,rr*.3,l);}
 float k=clamp(1.-o/20.*2.3,0.,1.);gl_FragColor=vec4(c.rgb*mix(vec3(1.),vec3(k*k,k*.98,k),mix(.12,.85,smoothstep(.55,.95,c.a))),c.a);}`,{...com,ao:o.ao||.5},B);tk('暗角接缝');
 const D=rt(W,H);pass(HD.replace('uniform sampler2D tc,td','uniform sampler2D tc,td,tb')+`uniform float level,amp,sc,den,haze,far,sunp,lr;uniform vec3 lit,shade,hz,top,bot,sun,sunc,lp,lc;uniform vec4 wall;uniform vec3 wind;
 float h3(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
 float fb(vec3 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*n3(p);p=p*2.07+3.1;a*=.5;}return s;}
 float dn(vec3 p){if(p.y>level+1.1*amp)return 0.;float q0=0.;if(wall.w>0.){q0=dot(p.xz,wall.xy)-wall.z;if(q0+1.1*wall.w<=0.)return 0.;}float t=level;float n=fb((p-wind)*vec3(sc,sc*1.3,sc));float h=t+(n-.45)*2.*amp;float d=smoothstep(0.,amp*.45,h-p.y);if(wall.w>0.){float w=dot(p.xz,wall.xy)-wall.z+(n-.45)*2.*wall.w;d*=smoothstep(0.,wall.w*.6,w);}return d;}
 void main(){vec4 c=texture2D(tb,u);float dz=texture2D(td,u+.25/res).x;vec4 q=iv*vec4(u*2.-1.,1.,1.);vec3 rd=normalize((cw*vec4(normalize(q.xyz/q.w),0.)).xyz);float D=far;if(dz<1.)D=length(vp(u));vec3 S=normalize(sun);float sd=max(0.,dot(rd,S));
 vec3 sky=mix(bot,top,pow(clamp(rd.y*1.6,0.,1.),.55));sky+=sunc*(pow(sd,900.)*6.*step(.5,sunp)+pow(sd,24.)*.35*sunp+pow(sd,4.)*.18*sunp);float cov=0.;for(int i=0;i<4;i++)cov+=step(texture2D(td,u+(vec2(i%2,i/2)-.5)*.5/res).x,.9999999)*.25;vec3 col=c.rgb+sky*(1.-cov);
 if(dz<1.)col=mix(col,hz+sunc*pow(sd,6.)*.25*sunp,1.-exp(-haze*D));
 float t0=0.,t1=min(D,far);float topY=level+amp*1.2;if(rd.y<-1e-4&&cp.y>topY)t0=(topY-cp.y)/rd.y;else if(cp.y>topY)t0=1e9;if(rd.y>1e-4&&cp.y<topY)t1=min(t1,(topY-cp.y)/rd.y);
 float T_=1.;vec3 acc=vec3(0.);if(t0<t1){float L=min(t1-t0,far);const int N=72;float j=hh(u*res);for(int i=0;i<N;i++){float a=(float(i)+j)/float(N),b=(float(i)+j+1.)/float(N);float x=t0+L*a*a,dx=L*(b*b-a*a);vec3 p=cp+rd*x;float d=dn(p);if(d>.003){float ex=exp(-d*den*dx);float sh=exp(-(dn(p+S*amp*.35)+dn(p+S*amp*.9))*1.1);float hgt=clamp((p.y-level+amp)/(2.*amp),0.,1.);vec3 lc2=mix(shade,lit,sh*.75+hgt*.25)+sunc*pow(sd,5.)*.35*sunp*sh;vec3 e=lp-p;lc2+=lc*lr/(1.+dot(e,e)*2.2);float hzk=exp(-haze*x);lc2=mix(hz,lc2,hzk);acc+=T_*(1.-ex)*lc2;T_*=ex;if(T_<.01)break;}}}
 col=col*T_+acc;if(lr>0.){vec3 e=lp-cp;float b=dot(e,rd),cc=length(e-rd*b);if(b>0.&&b<D+.3)col+=lc*lr*.02/(cc*cc*6.+.03);}
 gl_FragColor=vec4(col,1.);}`,{...com,tb:B.texture,level:f.level,amp:f.amp,sc:f.sc,den:f.den,haze:f.haze,far:f.far,sunp:f.sunp,lr:f.lr,lit:C(f.lit),shade:C(f.shade),hz:C(f.hz),top:C(f.top),bot:C(f.bot),sun:V(...f.sun),sunc:C(f.sunc),lp:V(...f.lp),lc:C(f.lc),wall:new T.Vector4(...f.wall),wind:V(...f.wind)},D);tk('雾');
 const b1=rt(W/4,H/4),b2=rt(W/4,H/4),bl=(d,src,dst,th)=>pass(`varying vec2 u;uniform sampler2D t;uniform vec2 d;uniform float th;void main(){vec3 s=vec3(0.);float w=0.;for(int i=-12;i<=12;i++){float g=exp(-float(i*i)/60.);vec3 c=texture2D(t,u+d*float(i)).rgb;float lu=dot(c,vec3(.3,.59,.11));c*=max(lu-th,0.)/max(lu,1e-4);s+=min(c,vec3(3.))*g;w+=g;}gl_FragColor=vec4(s/w,1.);}`,{t:src,d,th},dst);
 bl(new T.Vector2(4/W,0),D.texture,b1,o.bth??.85);bl(new T.Vector2(0,4/H),b1.texture,b2,0);tk('光晕');
 pass(`varying vec2 u;uniform sampler2D t,b;uniform float ex,vig,sat,bin;uniform vec3 tint;float hh(vec2 p){vec3 q=fract(vec3(floor(p).xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}void main(){vec2 px=1./vec2(1920.,1080.);vec3 c=texture2D(t,u).rgb;vec3 nb=(texture2D(t,u+vec2(px.x,0.)).rgb+texture2D(t,u-vec2(px.x,0.)).rgb+texture2D(t,u+vec2(0.,px.y)).rgb+texture2D(t,u-vec2(0.,px.y)).rgb)*.25;c=max(vec3(0.),c+clamp(c-nb,-.12,.12)*.45);c+=texture2D(b,u).rgb*.7;c*=ex*tint;c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);c=clamp(c,0.,1.);float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,sat);vec2 p=u-.5;c*=1.-vig*smoothstep(.25,.85,length(p*vec2(1.1,1.)));c=pow(c,vec3(1./2.2));c+=(hh(u*vec2(1920.,1080.)+.3)-.5)*.012;if(bin>0.){vec2 q=(u-.5)*vec2(1.7778,1.);float m=min(length(q-vec2(.27,0.)),length(q+vec2(.27,0.)));c*=smoothstep(.452,.436,m);}gl_FragColor=vec4(c,1.);}`,{t:D.texture,b:b2.texture,ex:o.ex||1,vig:o.vig??.55,sat:o.sat??1.08,bin:o.bin||0,tint:C(o.tint||0xffffff)},null)}
export function sun(sc,dir,c,i,ext=20,at=[0,0,0],sz=4096){const l=new T.DirectionalLight(c,i);l.position.set(...at).add(v(dir).normalize().multiplyScalar(ext*3));l.target.position.set(...at);l.castShadow=true;const s=l.shadow;s.mapSize.set(sz,sz);Object.assign(s.camera,{left:-ext,right:ext,top:ext,bottom:-ext,near:.1,far:ext*7});s.bias=-.0009;s.normalBias=ext*.0045;s.radius=3;sc.add(l,l.target);return l}
export function lamp(sc,p,c,i,d=0,sh=true){const l=new T.PointLight(c,i,d,2);l.position.set(...p);if(sh){l.castShadow=true;l.shadow.mapSize.set(2048,2048);l.shadow.bias=-.007;l.shadow.normalBias=.06;l.shadow.radius=4}sc.add(l);return l}

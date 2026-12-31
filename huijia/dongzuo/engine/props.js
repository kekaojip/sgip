// 贴图和道具。单位米，Y 向上。大量重复的东西一律合批(inst)。
import * as THREE from 'three';
import {rng,lerp,clamp} from './core.js';
import {merge} from './people.js';
const cv=(w,h=w)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d')]};
const tex=(c,rx=1,ry=rx,srgb=true)=>{const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(rx,ry);t.anisotropy=8;if(srgb)t.colorSpace=THREE.SRGBColorSpace;return t};
// 可循环噪声
function noise(n,seed,oct=6,base=4){const o=new Float32Array(n*n);let amp=1,sum=0;for(let k=0;k<oct;k++){const g=base<<k;if(g>n)break;const r=rng(seed+k*101),v=Float32Array.from({length:g*g},r);
  for(let y=0;y<n;y++)for(let x=0;x<n;x++){const fx=x/n*g,fy=y/n*g,ix=fx|0,iy=fy|0;let u=fx-ix,w=fy-iy;u=u*u*(3-2*u);w=w*w*(3-2*w);const a=v[iy*g+ix],b=v[iy*g+(ix+1)%g],c=v[(iy+1)%g*g+ix],d=v[(iy+1)%g*g+(ix+1)%g];o[y*n+x]+=amp*lerp(lerp(a,b,u),lerp(c,d,u),w)}sum+=amp;amp*=.55}
  for(let i=0;i<o.length;i++)o[i]/=sum;return o}
const rgb=h=>{const c=new THREE.Color(h);return[c.r,c.g,c.b].map(v=>Math.round((v<=.0031308?v*12.92:1.055*v**(1/2.4)-.055)*255))};
function speckle(size,color,seed,amt=60,grain=16){const[c,x]=cv(size),im=x.createImageData(size,size),n=noise(size,seed),m=noise(size,seed+9,4,3),r=rng(seed),b=rgb(color);
  for(let i=0;i<size*size;i++){const v=(n[i]-.5)*amt*1.6+(m[i]-.5)*amt+(r()-.5)*grain;im.data[i*4]=b[0]+v;im.data[i*4+1]=b[1]+v*.98;im.data[i*4+2]=b[2]+v*.93;im.data[i*4+3]=255}x.putImageData(im,0,0);return[c,x]}
export function clothBump(){const[c]=speckle(256,'#808080',5,150,20);return tex(c,2,2,false)}
// 水泥地：板缝、裂纹、污渍、落叶碎屑。kind: 'yard' 院坝 | 'road' 柏油
export function ground(w,d,{kind='yard',seed=3,slab=4,cx=0,cz=0,y=0}={}){
  const S=2048,mt=16,px=S/mt,[c,x]=speckle(S,kind==='yard'?'#94867a':'#4c4a4c',seed,kind==='yard'?92:60,30),r=rng(seed+7);
  for(let i=0;i<(kind==='yard'?60:24);i++){const X=r()*S,Y=r()*S,R=(.2+r()*.9)*px,g=x.createRadialGradient(X,Y,0,X,Y,R);g.addColorStop(0,`rgba(60,48,42,${.1+r()*.22})`);g.addColorStop(1,'rgba(60,48,42,0)');x.fillStyle=g;x.fillRect(X-R,Y-R,2*R,2*R)}
  if(kind==='yard'){for(let i=0;i<mt/slab;i++)for(const v of[0,1]){x.strokeStyle='rgba(58,46,42,.75)';x.lineWidth=3.2;x.beginPath();const q=i*slab*px+2;v?(x.moveTo(q,0),x.lineTo(q,S)):(x.moveTo(0,q),x.lineTo(S,q));x.stroke();x.strokeStyle='rgba(235,222,208,.28)';x.lineWidth=1.5;x.beginPath();v?(x.moveTo(q+3,0),x.lineTo(q+3,S)):(x.moveTo(0,q+3),x.lineTo(S,q+3));x.stroke()}}
  for(let i=0;i<(kind==='yard'?9:6);i++){let X=r()*S,Y=r()*S,a=r()*6.3;x.strokeStyle='rgba(45,36,34,.55)';x.lineWidth=1+r()*1.4;x.beginPath();x.moveTo(X,Y);for(let k=0;k<26;k++){a+=(r()-.5)*.9;X+=Math.cos(a)*16;Y+=Math.sin(a)*16;x.lineTo(X,Y)}x.stroke()}
  for(let i=0;i<150;i++){x.save();x.translate(r()*S,r()*S);x.rotate(r()*6);x.fillStyle=['#8a7440','#6e5a35','#a89a78','#5a4b3a'][r()*4|0];x.globalAlpha=.75;x.beginPath();x.ellipse(0,0,3+r()*4,1.5+r()*2,0,0,7);x.fill();x.restore()}
  const g=new THREE.PlaneGeometry(w,d);g.rotateX(-Math.PI/2);const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({map:tex(c,w/mt,d/mt),roughness:.93,bumpMap:tex(c,w/mt,d/mt,false),bumpScale:.9}));m.position.set(cx,y,cz);m.receiveShadow=true;return m}
let _brick;const brickTex=()=>{if(_brick)return _brick;const S=1024,[c,x]=cv(S),r=rng(4),bw=S/8,bh=S/24;x.fillStyle='#8f8378';x.fillRect(0,0,S,S);for(let j=0;j<24;j++)for(let i=-1;i<8;i++){const v=r();x.fillStyle=`rgb(${128+v*46|0},${66+v*26+r()*10|0},${50+v*20|0})`;x.fillRect(i*bw+(j%2)*bw/2+2,j*bh+2,bw-4,bh-4)}const n=noise(S,8,5,6),im=x.getImageData(0,0,S,S);for(let i=0;i<S*S;i++){const v=(n[i]-.5)*70;for(let k=0;k<3;k++)im.data[i*4+k]+=v}x.putImageData(im,0,0);return _brick=c};
export const uvBox=(w,h,d,s)=>{const g=new THREE.BoxGeometry(w,h,d),u=g.attributes.uv,q=[[d,h],[d,h],[w,d],[w,d],[w,h],[w,h]];for(let f=0;f<6;f++)for(let i=0;i<4;i++){const k=f*4+i;u.setXY(k,u.getX(k)*q[f][0]/s,u.getY(k)*q[f][1]/s)}return g};
const _m=new Map();export const mat=(c,o={})=>{const k=c+JSON.stringify(o);if(!_m.has(k))_m.set(k,new THREE.MeshStandardMaterial({color:c,roughness:.75,...o}));return _m.get(k)};
export const mesh=(g,m,x=0,y=0,z=0,p)=>{const o=new THREE.Mesh(g,typeof m==='string'?mat(m):m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;p&&p.add(o);return o};
export const box=(w,h,d,m,x,y,z,p)=>mesh(new THREE.BoxGeometry(w,h,d),m,x,y,z,p);
export const cyl=(r1,r2,h,m,x,y,z,p,n=14)=>mesh(new THREE.CylinderGeometry(r1,r2,h,n),m,x,y,z,p);
export function inst(g,m,list,p){ // list:[{x,y,z,rx,ry,rz,s|[sx,sy,sz],c}]
  const o=new THREE.InstancedMesh(g,typeof m==='string'?mat(m):m,list.length),d=new THREE.Object3D(),c=new THREE.Color();
  list.forEach((q,i)=>{d.position.set(q.x||0,q.y||0,q.z||0);d.rotation.set(q.rx||0,q.ry||0,q.rz||0);Array.isArray(q.s)?d.scale.set(...q.s):d.scale.setScalar(q.s||1);d.updateMatrix();o.setMatrixAt(i,d.matrix);if(q.c)o.setColorAt(i,c.set(q.c))});
  o.castShadow=o.receiveShadow=true;o.frustumCulled=false;p&&p.add(o);return o}
export const brick=()=>new THREE.MeshStandardMaterial({map:tex(brickTex(),1),bumpMap:tex(brickTex(),1,1,false),bumpScale:1.6,roughness:.92});
let _stain;const plaster=c=>{const k=speckle(512,c,31,48,10)[0];return new THREE.MeshStandardMaterial({map:tex(k,1),roughness:.95})};
// 砖房：人字瓦顶、绿窗、雨棚、水泥勒脚、落水管。正面朝 +Z。sign=门头字
export function house({w=9,h=3.4,d=5,wins=3,roof='#57504a',sign,awn='#7f8b74',door=false,flat=false}={}){
  const g=new THREE.Group(),b=brick();mesh(uvBox(w,h,d,1.6),b,0,h/2,0,g);mesh(uvBox(w+.08,.62,d+.08,3),plaster('#a59b8e'),0,.31,0,g);
  const n=wins+(door?1:0);for(let i=0;i<n;i++){const X=(i+.5)*w/n-w/2;
    if(door&&i===(n>>1)){box(1.3,2.3,.1,'#3d5244',X,1.17,d/2+.05,g);for(const s of[-1,1])box(.56,2.1,.05,'#4c6655',X+s*.31,1.12,d/2+.11,g);box(1.7,.16,.9,'#9b938a',X,.08,d/2+.45,g);continue}
    box(1.5,1.2,.08,'#cbbfa9',X,1.95,d/2+.03,g);box(1.36,1.06,.06,mat('#26343a',{roughness:.18,metalness:.3}),X,1.95,d/2+.06,g);for(const q of[-.68,-.23,.23,.68])box(.05,1.1,.07,'#3f5b4a',X+q,1.95,d/2+.09,g);for(const q of[-.53,.16,.53])box(1.4,.05,.07,'#3f5b4a',X,1.95+q,d/2+.09,g);
    box(1.75,.09,.32,'#b0a698',X,1.31,d/2+.15,g);if(awn){const a=box(1.8,.045,.8,awn,X,2.72,d/2+.36,g);a.rotation.x=.42}}
  if(flat){box(w+.3,.22,d+.3,'#8d857b',0,h+.1,0,g);for(const s of[-1,1]){box(w+.3,.5,.18,'#978e82',0,h+.42,s*(d/2+.06),g);box(.18,.5,d+.3,'#978e82',s*(w/2+.06),h+.42,0,g)}}
  else{const rise=d*.3,L=Math.hypot(d/2+.45,rise),a=Math.atan2(rise,d/2+.45),R=rng(w*31|0),list=[],rib=new THREE.CylinderGeometry(.068,.068,.36,7,1,true,-Math.PI/2,Math.PI);rib.rotateX(Math.PI/2);
    for(const s of[-1,1]){const p=box(w+.6,.08,L,roof,0,h+rise/2,s*(d/4+.22),g);p.rotation.x=s*a;const rows=Math.ceil(L/.32);
      for(let X=-w/2-.24;X<w/2+.28;X+=.2)for(let j=0;j<rows;j++){const k=(j+.5)/rows,v=.72+R()*.5;list.push({x:X,y:h+rise*(1-k)+.055,z:s*k*(d/2+.45),rx:s*a,s:[1,1,1],c:new THREE.Color(roof).multiplyScalar(v*1.25)})}}
    inst(rib,mat('#ffffff',{roughness:.9}),list,g);box(w+.7,.16,.22,'#6a625a',0,h+rise+.07,0,g);
    const tri=new THREE.Shape([[-d/2,0],[d/2,0],[0,rise]].map(q=>new THREE.Vector2(...q)));for(const s of[-1,1]){const e=new THREE.ExtrudeGeometry(tri,{depth:.1,bevelEnabled:false}),u=e.attributes.uv;for(let i=0;i<u.count;i++)u.setXY(i,u.getX(i)/1.6,u.getY(i)/1.6);const t=mesh(e,b,s*w/2-(s>0?.1:0),h,0,g);t.rotation.y=Math.PI/2}}
  cyl(.055,.055,h,'#6f6a63',w/2+.07,h/2,d/2+.09,g,8);
  if(sign)g.add(board(sign,Math.min(w*.7,sign.length*.85+.6),.8,0,h-.32,d/2+.2));return g}
// 招牌。中文字，红底白字或白底黑字
export function board(txt,w=3,h=.7,x=0,y=0,z=0,{bg='#9c2f27',fg='#f4e9d2',serif=true}={}){const[c,k]=cv(1024,Math.round(1024*h/w));k.fillStyle=bg;k.fillRect(0,0,c.width,c.height);k.strokeStyle=fg;k.lineWidth=8;k.strokeRect(12,12,c.width-24,c.height-24);let f=c.height*.66;k.font=`900 ${f}px "${serif?'Noto Serif CJK SC':'Noto Sans CJK SC'}"`;const m=k.measureText(txt).width;if(m>c.width*.88)f*=c.width*.88/m;k.font=`900 ${f}px "${serif?'Noto Serif CJK SC':'Noto Sans CJK SC'}"`;k.textAlign='center';k.textBaseline='middle';k.fillStyle=fg;k.fillText(txt,c.width/2,c.height/2+f*.04);
  const o=new THREE.Mesh(new THREE.BoxGeometry(w,h,.09),[...Array(4).fill(mat('#5b4a40')),new THREE.MeshStandardMaterial({map:tex(c),roughness:.7}),mat('#5b4a40')]);o.position.set(x,y,z);o.castShadow=true;return o}
// 树：刷白树干、几团叶子。叶子是几千片小菱形，地上会有碎光影
export function trees(list,parent){const lf=new THREE.BufferGeometry();lf.setAttribute('position',new THREE.Float32BufferAttribute([0,-.5,0,.32,0,.06,0,.5,0,-.32,0,.06],3));lf.setIndex([0,1,2,0,2,3]);lf.setAttribute('normal',new THREE.Float32BufferAttribute([0,0,1,0,0,1,0,0,1,0,0,1],3));
  const L=[],pal=['#6b7d3c','#7a8a42','#566a32','#8f944c','#4a5c2e','#a39a50'];
  list.forEach((t,ti)=>{const r=rng(ti*97+5),H=t.h||5,g=new THREE.Group();g.position.set(t.x,t.y||0,t.z);cyl(.1,.16,H*.55,'#6b5745',0,H*.275,0,g,9);if(!t.wild){cyl(.168,.175,1.1,'#d9d4c8',0,.55,0,g,9);box(1.3,.1,1.3,'#6a5a4a',0,.04,0,g)}/*wild:true 是野树，不刷白、没树坑*/
    const blobs=[[0,H*.74,0,H*.24]];for(let i=0;i<6;i++){const a=i*1.05+r();blobs.push([Math.cos(a)*H*.2,H*(.6+r()*.24),Math.sin(a)*H*.2,H*(.13+r()*.06)])}
    for(const b of blobs.slice(1)){const m=cyl(.03,.06,1,'#5f4d3d',0,0,0,g,6),A=new THREE.Vector3(0,H*.45,0),B=new THREE.Vector3(b[0],b[1],b[2]);m.position.copy(A).lerp(B,.5);m.scale.y=A.distanceTo(B);m.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),B.clone().sub(A).normalize())}
    parent.add(g);for(const b of blobs){const n=(t.n||6500)*b[3]*b[3]/(H*H*.2)|0;for(let i=0;i<n;i++){const u=r()*2-1,a=r()*6.283,q=Math.sqrt(1-u*u),k=b[3]*(.72+r()*.36);L.push({x:t.x+b[0]+q*Math.cos(a)*k,y:(t.y||0)+b[1]+u*k*.86,z:t.z+b[2]+q*Math.sin(a)*k,rx:-u*1.2+r()*.9-.45,ry:Math.atan2(Math.cos(a),Math.sin(a))+r()*.9-.45,rz:r()*3,s:.13+r()*.11,c:new THREE.Color(pal[r()*6|0]).multiplyScalar(.62+.38*clamp((u+1)/1.6))})}}});
  return inst(lf,new THREE.MeshStandardMaterial({side:THREE.DoubleSide,roughness:.72}),L,parent)}
// 菜摊：条纹棚布、木桌、一筐筐的菜。返回 group，用 stall.block(x,z) 给群演当障碍
let _wv;export const weave=()=>{if(!_wv){const[c,x]=cv(256),r=rng(6);for(let j=0;j<16;j++)for(let i=0;i<16;i++){const v=(i+j)%2;x.fillStyle=`hsl(${33+r()*6},${40+r()*10}%,${(v?46:33)+r()*9}%)`;x.fillRect(i*16,j*16,16,16);x.fillStyle='rgba(30,18,8,.4)';v?x.fillRect(i*16,j*16+13,16,3):x.fillRect(i*16+13,j*16,3,16)}_wv=c}return new THREE.MeshStandardMaterial({map:tex(_wv,3,1),bumpMap:tex(_wv,3,1,false),bumpScale:2,roughness:.85,side:THREE.DoubleSide})};
// 乱跑之后地上的零碎：菜叶、纸、鞋、秤砣。返回合批，用 .visible 控制何时出现
export function litter(n,x0,x1,z0,z1,seed,p){const r=rng(seed),l=[];for(let i=0;i<n;i++){const k=r();l.push({x:lerp(x0,x1,r()),y:.02,z:lerp(z0,z1,r()),ry:r()*6,rx:(r()-.5)*.3,s:k<.4?[.1+r()*.12,.012,.05+r()*.06]:k<.7?[.14,.01,.2]:[.09,.07,.24],c:k<.4?['#6d8a3c','#8fa24c','#5a7434'][r()*3|0]:k<.7?'#d8d0bf':['#2a2624','#4a3a2e'][r()*2|0]})}return inst(new THREE.BoxGeometry(1,1,1),mat('#ffffff',{roughness:.9}),l,p)}
export function stall(kind=0,seed=1){const g=new THREE.Group(),r=rng(seed*53),c=[['#b8473a','#e8dfcd'],['#3f7a6a','#e8dfcd'],['#c08a35','#e8dfcd'],['#47688c','#e6dfd2']][kind%4];
  for(const[X,Z,h]of[[-1.3,-.75,2.35],[1.3,-.75,2.35],[-1.3,.85,1.98],[1.3,.85,1.98]])cyl(.032,.032,h,'#7a5c3e',X,h/2,Z,g,7);
  const[k,x]=cv(512,64);for(let i=0;i<14;i++){x.fillStyle=c[i%2];x.fillRect(i*512/14,0,38,64)}const cl=new THREE.PlaneGeometry(3,2.05,28,10),p=cl.attributes.position;for(let i=0;i<p.count;i++){const X=p.getX(i),Y=p.getY(i);p.setZ(i,-.13*Math.cos(X*Math.PI/3)*Math.cos(Y*1.5)+Math.sin(X*5+seed)*.018)}cl.computeVertexNormals();const top=mesh(cl,new THREE.MeshStandardMaterial({map:tex(k),side:THREE.DoubleSide,roughness:.9}),0,2.27,.06,g);top.rotation.x=-Math.PI/2+.22;
  box(2.6,.07,1.15,'#8a6a47',0,.78,.05,g);for(const X of[-1.15,1.15])for(const Z of[-.42,.52])box(.07,.76,.07,'#75583a',X,.38,Z,g);
  const veg=[['#c8432f','#d45a38'],['#e39a2f','#eeb044'],['#6f9a3c','#86ad4c'],['#e6dfcf','#d6cfb8'],['#6b3b63','#7c4a72'],['#c7b13c','#d9c553']],pile=[],bk=[];
  for(let i=0;i<4;i++)for(let j=0;j<2;j++){const X=-.95+i*.63,Z=-.22+j*.52,q=veg[(r()*6)|0];bk.push({x:X,y:.89,z:Z});for(let n=0;n<16;n++){const a=r()*6.3,R=Math.sqrt(r())*.2;pile.push({x:X+Math.cos(a)*R,y:.98+(.2-R)*.45+r()*.03,z:Z+Math.sin(a)*R*.8,s:[1,.9+r()*.3,1],ry:r()*6,c:q[r()*2|0]})}}
  for(let i=0;i<3;i++)bk.push({x:-1+r()*2,y:.12,z:.98+r()*.15,ry:r()});
  inst((()=>{const a=new THREE.CylinderGeometry(.27,.21,.2,12,1,true);const b=new THREE.CircleGeometry(.24,12);b.rotateX(-Math.PI/2);b.translate(0,.02,0);return merge([a,b])})(),weave(),bk,g);inst(new THREE.SphereGeometry(.062,8,6),mat('#ffffff',{roughness:.5}),pile,g);return g}
stall.block=(x,z,ry=0)=>Math.abs(Math.sin(ry))>.7?{x0:x-1,x1:x+1,z0:z-1.45,z1:z+1.45}:{x0:x-1.45,x1:x+1.45,z0:z-1,z1:z+1};
// 三轮车：pose(路程,转向)，anchor 给出座位、把手、脚踏的世界坐标，接 People.put 的 ik
export function tricycle(color='#2f8f86'){const g=new THREE.Group(),wh=[],w=(x,z,r=.33)=>{const o=new THREE.Group();mesh(new THREE.TorusGeometry(r,.028,7,26),'#1d1c1c',0,0,0,o).rotation.y=Math.PI/2;mesh(new THREE.TorusGeometry(r-.035,.011,5,24),mat('#c9c9c6',{metalness:.7,roughness:.3}),0,0,0,o).rotation.y=Math.PI/2;for(let i=0;i<8;i++){const s=cyl(.004,.004,r*1.9,'#b9b9b6',0,0,0,o,4);s.rotation.x=i*Math.PI/8}o.position.set(x,r+.03,z);wh.push([o,r]);return o};
  const bar=(a,b,r=.022,c=color)=>{const A=new THREE.Vector3(...a),B=new THREE.Vector3(...b),m=cyl(r,r,A.distanceTo(B),c,0,0,0,g,8);m.position.copy(A).lerp(B,.5);m.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),B.sub(A).normalize());return m};
  const fr=new THREE.Group();fr.position.z=.78;g.add(fr);fr.add(w(0,0));for(const s of[-1,1]){const f=cyl(.016,.016,.72,color,s*.06,.68,-.07,fr,7);f.rotation.x=-.2}box(.56,.025,.025,mat('#c9c9c6',{metalness:.7,roughness:.3}),0,1.04,-.15,fr);for(const s of[-1,1])box(.13,.036,.036,'#2a2624',s*.25,1.04,-.17,fr);
  g.add(w(.5,-.82),w(-.5,-.82));bar([0,.92,.64],[0,.42,.1]);bar([0,.42,.1],[0,.85,-.12]);bar([0,.8,.62],[0,.72,-.08]);bar([0,.42,.1],[0,.36,-.82]);bar([-.5,.36,-.82],[.5,.36,-.82]);mesh(new THREE.SphereGeometry(.12,10,7),'#4a3528',0,.9,-.14,g).scale.set(1,.42,1.25);
  const bed=mat('#8d6b45');box(1.06,.05,1.32,bed,0,.6,-.98,g);for(const s of[-1,1]){box(.04,.26,1.32,color,s*.53,.74,-.98,g)}box(1.06,.26,.04,color,0,.74,-.33,g);box(1.06,.26,.04,color,0,.74,-1.64,g);
  const cr=new THREE.Group();cr.position.set(0,.42,.1);g.add(cr);box(.02,.34,.025,'#8b8b88',.09,0,0,cr);box(.02,.34,.025,'#8b8b88',-.09,0,0,cr);
  g.pose=(at,dist,steer=0)=>{g.position.set(at.x,0,at.z);g.rotation.y=at.yaw;wh.forEach(([o,r])=>o.rotation.x=dist/r);fr.rotation.y=steer;g.crank=dist*1.55;cr.rotation.x=g.crank;g.updateMatrixWorld(true)};
  const W=(x,y,z)=>g.localToWorld(new THREE.Vector3(x,y,z)).toArray();
  g.anchor=()=>{const a=g.crank,sh=fr.rotation.y;return{seat:W(0,.97,-.14),hL:W(.25+Math.sin(sh)*-.17,1.07,.62-.25*Math.sin(sh)),hR:W(-.25,1.07,.62+.25*Math.sin(sh)),fL:W(.13,.42+.17*Math.cos(a)+.08,.1+.17*Math.sin(a)),fR:W(-.13,.42-.17*Math.cos(a)+.08,.1-.17*Math.sin(a)),bed:W(0,.63,-1)}};return g}
// 院墙 + 栏杆机 + 电线杆
export function wall(x0,x1,z,h=1.5,p){const g=new THREE.Group(),L=x1-x0;mesh(uvBox(L,h,.26,1.6),brick(),(x0+x1)/2,h/2,z,g);box(L+.06,.12,.4,'#a79d90',(x0+x1)/2,h+.05,z,g);for(let x=x0;x<=x1+.01;x+=L/Math.max(1,Math.round(L/4)))mesh(uvBox(.42,h+.3,.42,1.6),brick(),x,h/2+.15,z,g);p&&p.add(g);return g}
export function barrier(len=5){const g=new THREE.Group();box(.4,.9,.4,'#a43c2c',0,.45,0,g);const a=new THREE.Group();a.position.set(0,.98,.0);for(let i=0;i<len/.35;i++)box(.34,.09,.09,i%2?'#e9e4da':'#c23428',.2+i*.35,0,0,a);box(.4,.24,.24,'#3a3d38',-.35,0,0,a);g.add(a);g.lift=k=>{a.rotation.z=k*1.2};return g}
export function pole(h=6.5,horn=true){const g=new THREE.Group();cyl(.085,.13,h,'#8b8278',0,h/2,0,g,9);box(1.5,.09,.09,'#6b5a48',0,h-.55,0,g);for(const x of[-.6,0,.6])cyl(.035,.045,.14,'#e2ddd2',x,h-.44,0,g,7);if(horn)for(const s of[-1,1]){const c=mesh(new THREE.CylinderGeometry(.06,.24,.42,14,1,true),mat('#8f9791',{side:THREE.DoubleSide}),s*.32,h-1.25,0,g);c.rotation.z=s*Math.PI/2}return g}
export function wire(a,b,sag=.4,p){const c=new THREE.QuadraticBezierCurve3(new THREE.Vector3(...a),new THREE.Vector3((a[0]+b[0])/2,(a[1]+b[1])/2-sag*2,(a[2]+b[2])/2),new THREE.Vector3(...b));return mesh(new THREE.TubeGeometry(c,24,.012,4),'#2a2727',0,0,0,p)}

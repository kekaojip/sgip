// 料子：全部代码现画，带凹凸。场景要真，人要平，这是整套画风的根子。
import * as T from 'three';
import {rng,clamp,lerp,HUA} from './core.js';
import {jie} from './guang.js';
const N=new Map();
function lattice(seed,p){const k=seed*8192+p;let q=N.get(k);if(q)return q;const r=rng(seed*131+p),a=new Float32Array(p*p);for(let i=0;i<a.length;i++)a[i]=r();N.set(k,a);return a}
export function noise(u,v,p,seed=1){const a=lattice(seed,p);u=(u-Math.floor(u))*p;v=(v-Math.floor(v))*p;const x=u|0,y=v|0;let fx=u-x,fy=v-y;fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);const x1=x+1<p?x+1:0,r0=y*p,r1=(y+1<p?y+1:0)*p,A=a[r0+x],B=a[r1+x],t=A+(a[r0+x1]-A)*fx;return t+(B+(a[r1+x1]-B)*fx-t)*fy}
export function fbm(u,v,p,seed=1,o=4){let s=0,w=.5,t=0;for(let i=0;i<o;i++){s+=noise(u,v,p<<i,seed+i)*w;t+=w;w*=.5}return s/t}
// 横竖密度不一样的噪声：木纹、水渍
export function nz2(u,v,pu,pv,seed=1){const k=seed*8192+pu*131+pv+7e8;let a=N.get(k);if(!a){const r=rng(seed*977+pu*31+pv);a=new Float32Array(pu*pv);for(let i=0;i<a.length;i++)a[i]=r();N.set(k,a)}u=(u-Math.floor(u))*pu;v=(v-Math.floor(v))*pv;const x=u|0,y=v|0;let f=u-x,g=v-y;f=f*f*(3-2*f);g=g*g*(3-2*g);const q=(i,j)=>a[(j%pv)*pu+i%pu];return lerp(lerp(q(x,y),q(x+1,y),f),lerp(q(x,y+1),q(x+1,y+1),f),g)}
const hex=h=>{const c=new T.Color(h);c.convertLinearToSRGB();return[c.r,c.g,c.b]};
const MT={};
const ZANG=`float hz(vec3 p){return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5453);}
float nz(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(hz(i),hz(i+vec3(1,0,0)),f.x),mix(hz(i+vec3(0,1,0)),hz(i+vec3(1,1,0)),f.x),f.y),mix(mix(hz(i+vec3(0,0,1)),hz(i+vec3(1,0,1)),f.x),mix(hz(i+vec3(0,1,1)),hz(i+vec3(1,1,1)),f.x),f.y),f.z);}
`;
export const zang=(m,k=1)=>{m.onBeforeCompile=s=>{jie(s);s.fragmentShader=ZANG+s.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
{vec3 w=transpose(mat3(viewMatrix))*(-vViewPosition)+cameraPosition;float a=nz(w*1.3)*.6+nz(w*3.7+7.)*.4,b=nz(w*vec3(9.,1.2,9.)),d=smoothstep(.55,.02,w.y+(a-.5)*.35);diffuseColor.rgb*=mix(1.,mix(.74,1.12,a)*mix(.9,1.04,b),float(${k.toFixed(2)}));diffuseColor.rgb*=mix(vec3(1.),vec3(.62,.58,.53),d*float(${k.toFixed(2)})*step(abs(inverseTransformDirection(normalize(vNormal),viewMatrix).y),.7));}`)};m.customProgramCacheKey=()=>'zang'+k;return m};
// fn(u,v)->[r,g,b,h]：颜色 0~1，h 高度；一张能无缝重复的图
// 手绘感：每点往周围平均色靠，只留大块深浅；比周围暗很多的（砖缝、板缝、裂纹）收成墨线
function huihua(C,n,o1){const B=(src,r)=>{const o=new Float32Array(src.length),t=new Float32Array(src.length);for(const[hx,A,Z]of[[1,src,t],[0,t,o]])for(let y=0;y<n;y++){let s=0;const at=k=>{k=(k%n+n)%n;return hx?y*n+k:k*n+y};for(let k=-r;k<=r;k++)s+=A[at(k)];for(let x=0;x<n;x++){Z[at(x)]=s/(2*r+1);s+=A[at(x+r+1)]-A[at(x-r)]}}return o};
  const ch=[0,1,2].map(c=>{const a=new Float32Array(n*n);for(let i=0;i<n*n;i++)a[i]=C[i*4+c];return a}),r=Math.max(3,n>>6),S=ch.map(a=>B(B(a,r),r)),Z=ch.map(a=>B(B(a,n>>3),n>>3)),l=(a,i)=>a[0][i]*.3+a[1][i]*.59+a[2][i]*.11;
  for(let i=0;i<n*n;i++){const d=l(ch,i)/Math.max(8,l(S,i))-1,k=clamp((-d-.2)/.16),m=l(S,i)/Math.max(8,l(Z,i))-1,q=Math.round(m*9)/9,p=clamp((Math.abs(m*9-Math.floor(m*9)-.5)-.08)*5),st=lerp(m,q,p);for(let c=0;c<3;c++){const b=Z[c][i]*(1+st*1.05)*.5+S[c][i]*.5,v=b*(1+clamp(d,-.25,.25)*.22);C[i*4+c]=clamp((v*(1-k*(o1??.72)))/255)*255}}}
function make(name,size,fn,{bump=1,rough=.92,metal=0,rep=1,dirt=.8,...o0}={}){if(MT[name])return MT[name];const n=size,C=new Uint8Array(n*n*4),H=new Float32Array(n*n),Q=new Uint8Array(n*n*4);
  for(let y=0;y<n;y++)for(let x=0;x<n;x++){const [r,g,b,h]=fn(x/n,y/n),i=y*n+x;C[i*4]=clamp(r)*255;C[i*4+1]=clamp(g)*255;C[i*4+2]=clamp(b)*255;C[i*4+3]=255;H[i]=h}
  if(HUA.k&&!o0.zhen){huihua(C,n,name.startsWith('shiban')?.5:undefined);bump*=.28;dirt*=.55}
  for(let y=0;y<n;y++)for(let x=0;x<n;x++){const i=y*n+x,dx=(H[y*n+(x+1)%n]-H[y*n+(x+n-1)%n])*bump*n/160,dy=(H[((y+1)%n)*n+x]-H[((y+n-1)%n)*n+x])*bump*n/160,l=Math.hypot(dx,dy,1);Q[i*4]=(-dx/l*.5+.5)*255;Q[i*4+1]=(-dy/l*.5+.5)*255;Q[i*4+2]=(1/l*.5+.5)*255;Q[i*4+3]=255}
  const t=(d,srgb)=>{const q=new T.DataTexture(d,n,n);q.wrapS=q.wrapT=T.RepeatWrapping;q.magFilter=T.LinearFilter;q.minFilter=T.LinearMipmapLinearFilter;q.generateMipmaps=true;q.anisotropy=8;if(srgb)q.colorSpace=T.SRGBColorSpace;q.repeat.set(rep,rep);q.needsUpdate=true;return q};
  return MT[name]=zang(new T.MeshStandardMaterial({map:t(C,1),normalMap:t(Q),roughness:rough,metalness:metal}),dirt)}
const shade=(c,k)=>[c[0]*k,c[1]*k,c[2]*k];
// 1 张图 = 1/rep 米见方；UV 都按米走
export const L={
  // 抹灰：有刷痕、水渍、掉皮露砖
  hui:(c=0xb5633c,name='hui')=>make(name+c,1024,(u,v)=>{const a=fbm(u,v,4,3),b=fbm(u,v,32,9,3),br=noise(u+fbm(u,v,4,14,2)*.06,v,96,4)*.5+noise(u,v+fbm(u,v,3,15,2)*.1,48,6)*.5,p=clamp((fbm(u,v,5,61,5)-.655)*26),cr=clamp(1-Math.abs(fbm(u,v,3,77,6)-.5)*85)*(a>.5?.6:.1),q=hex(c);
    const R=20,y=v*R,row=Math.floor(y),x=u*9+(row%2)*.5,fx=x%1,fy=y%1,m=clamp((Math.min(Math.min(fx,1-fx)*2.2,Math.min(fy,1-fy))-.06)/.06),k=(.8+a*.24+(b-.5)*.2+(br-.5)*.1)*(1-cr*.35),z=[lerp(.5,.34,m)*(.72+b*.55),lerp(.48,.37,m)*(.72+b*.55),lerp(.44,.4,m)*(.72+b*.55)];return[lerp(q[0]*k,z[0],p),lerp(q[1]*k,z[1],p),lerp(q[2]*k,z[2],p),lerp(a*.5+b*.35+br*.12-cr*.1,m*.16-.32,p)]},{bump:1.5,rep:.4}),
  // 朱漆：竖丝、细裂、掉漆露木
  qi:(c=0x8a2f24)=>make('qi'+c,768,(u,v)=>{const g=nz2(u,v,90,3,5)*.5+nz2(u,v,40,6,8)*.5,a=fbm(u,v,4,13),p=clamp((fbm(u,v*.5,8,91,4)-.63)*18),cr=clamp(1-Math.abs(nz2(u,v,26,5,17)-.5)*46)*.5,q=hex(c),k=(.74+a*.3+g*.2)*(1-cr*.4),w=.55+g*.35;return[lerp(q[0]*k,.42*w,p),lerp(q[1]*k,.31*w,p),lerp(q[2]*k,.22*w,p),g*.12-p*.35-cr*.2]},{bump:1,rough:.5,rep:.8}),
  // 石板地：大小不一，缝里塞雪，面上有磨痕
  shiban:(c=0x85888a,xue=1)=>make('shiban'+c+xue,1024,(u,v)=>{const R=5,y=v*R,row=Math.floor(y),n0=3+((row*7+R)%2),x=u*n0+(row%2)*.37,ix=Math.floor(x),fx=x-ix,fy=y-row,r=rng(row*19+((ix%n0+n0)%n0)*7+3)(),wv=(fbm(u,v,20,8,2)-.5)*.05,e=Math.min(Math.min(fx,1-fx)*(R/n0),Math.min(fy,1-fy))+wv,j=clamp((e-.03)/.03),n=fbm(u,v,24,8,4),st=fbm(u,v,5,40),cr=clamp(1-Math.abs(fbm(u,v,5,77,5)-.5)*120)*(r>.55?1:0),sn=clamp((fbm(u,v,6,23,4)-.6+(1-j)*.22)*9)*xue,k=(.66+r*.26+n*.28+st*.1)*(1-cr*.4),q=hex(c);return[lerp(q[0]*k*lerp(.35,1,j),.82,sn),lerp(q[1]*k*lerp(.35,1,j),.87,sn),lerp(q[2]*k*lerp(.35,1,j),.94,sn),j*.5+n*.25-cr*.25+sn*.35]},{bump:1.2,rough:.85,rep:.36}),
  qiang:(c=0xcdbd98)=>make('qiang'+c,512,(u,v)=>{const a=fbm(u,v,3,5),b=fbm(u,v,32,7,2),k=.86+a*.2+b*.05;return[...shade(hex(c),k),b*.4+a*.3]},{bump:.35,rep:.35}),
  // 砖：平的，靠颜色深浅，不靠浮雕；缝比砖浅
  zhuan:(c=0x8d4a36,seam=0x8a7a68,name='zhuan')=>make(name+c,1024,(u,v)=>{const R=12,wx=(fbm(u,v,24,3,2)-.5)*.012,y=v*R+wx*R*.7,row=Math.floor(y),x=(u+wx)*4+(row%2)*.5,ix=Math.floor(x),fx=x-ix,fy=y-row,id=((row%R+R)%R)*37+((ix%4+4)%4)*11+5,r=rng(id)(),r2=rng(id+900)(),e=Math.min(Math.min(fx,1-fx)*3.0,Math.min(fy,1-fy)),j=clamp((e-.045)/.045),n=fbm(u,v,24,8,4),n2=fbm(u,v,96,18,2),chip=clamp((fbm(u,v,40,55,3)-.7)*12)*clamp((.2-e)*8),J=j*(1-chip),k=(.7+r*.42)*(.82+n*.36)*(.93+n2*.14),b=hex(c),m=hex(seam),g=r2>.86?.72:1,st=.9+.2*fbm(u,v,3,4);
    return[lerp(m[0]*(.72+n*.42),b[0]*k*g,J)*st,lerp(m[1]*(.72+n*.42),b[1]*k*g*(1+(r2-.5)*.16),J)*st,lerp(m[2]*(.72+n*.42),b[2]*k*g*(1+(r2-.5)*.3),J)*st,J*.22+n*.2+n2*.08]},{bump:1.2,rep:name=='da'?.55:.95}),
  shuini:(c=0x8a8378,g=1)=>make('shuini'+c+g,1024,(u,v)=>{const x=u*2,y=v*2,fx=x%1,fy=y%1,e=Math.min(Math.min(fx,1-fx),Math.min(fy,1-fy)),j=g?clamp((e-.006)/.008):1,a=fbm(u,v,3,31),b=fbm(u,v,40,8,4),st0=clamp((fbm(u,v,5,91,4)-.55)*6)*.16,r=rng(Math.floor(x)*7+Math.floor(y)*3+2)(),cr=clamp(Math.abs(fbm(u,v,4,77,6)-.5)*130),k=(.72+a*.34+b*.16+(g?r*.1:0))*lerp(.5,1,j)*lerp(.9,1,cr)-st0;return[...shade(hex(c),k),j*.6+b*.2+cr*.05]},{bump:1,rough:.86,rep:.42}),
  zhuandi:(c=0x7c8288)=>make('zhuandi'+c,768,(u,v)=>{const R=8,y=v*R,row=Math.floor(y),x=u*4+(row%2)*.5,ix=Math.floor(x),fx=x-ix,fy=y-row,r=rng(row*17+((ix%4+4)%4)*5+1)(),e=Math.min(Math.min(fx,1-fx)*2,Math.min(fy,1-fy)),j=clamp((e-.035)/.05),n=fbm(u,v,24,8,3),k=(.62+r*.32+n*.3)*lerp(.4,1,j);return[...shade(hex(c),k),j*.8+n*.2]},{bump:1.3,rep:.95}),
  mu:(c=0x8a5a33)=>make('mu'+c,768,(u,v)=>{const pl=Math.floor(v*5),r=rng(pl+3)(),y=v*5%1,e=Math.min(y,1-y),w=nz2(u+r,v,3,20,4)*.05,g=nz2(u+r*.7,v+w,5,150,5)*.55+nz2(u+r*.3,v+w,9,320,6)*.45,kn=Math.hypot(((u+r)%1-.5)*4,(y-.5)*1.1),ring=kn<.42?Math.sin(kn*46)*.5*(1-kn/.42):0,k=(.7+g*.42+r*.2+ring*.18)*(e<.018?.45:1);return[...shade(hex(c),k),g*.4+(e<.018?-.6:0)]},{bump:.8,rough:.7,rep:.95}),
  tie:(c=0x3a4f55,rust=.5)=>make('tie'+c+rust,512,(u,v)=>{const a=fbm(u,v,4,12),s=clamp((fbm(u,v,6,40,5)-.66+rust*.1)*9),b=fbm(u,v,32,4,2),q=hex(c),r=[.42,.22,.12],sc=clamp((noise(u*1,v*1+a*.02,96,71)-.83)*8)*.35*(1-s),k=(.8+a*.26+b*.12)*(1+sc);return[lerp(q[0]*k,r[0]*(.7+b*.6),s),lerp(q[1]*k,r[1]*(.7+b*.6),s),lerp(q[2]*k,r[2]*(.7+b*.6),s),b*.15-s*.3]},{bump:.6,rough:.58,metal:.12,rep:1}),
  mabu:(c=0xb39a63)=>make('mabu'+c,512,(u,v)=>{const a=(Math.sin(u*402)*.5+.5)*(Math.sin(v*402)*.5+.5),n=fbm(u,v,6,3),f=fbm(u,v*.5,10,33,3),k=.72+n*.3+a*.07+(f-.5)*.3;return[...shade(hex(c),k),a*.03+f*1.2]},{bump:1.1,rep:1.6}),
  bu:(c=0xc9c6bd)=>make('bu'+c,512,(u,v)=>{const n=fbm(u,v,5,13),f=Math.abs(fbm(u,v,4,44,4)-.5)*2,b=fbm(u,v,64,3,2),k=.8+n*.2+b*.08-(f<.12?(.12-f)*1.1:0);return[...shade(hex(c),k),f*1.3+b*.1]},{bump:1.4,rep:1.2}),
  zhi:(c=0xb48a55)=>make('zhi'+c,256,(u,v)=>{const n=fbm(u,v,6,3),b=noise(u,v,64,2),k=.86+n*.2+b*.04;return[...shade(hex(c),k),b*.2]},{bump:.3,rep:1}),
  tu:(c=0x6b5238)=>make('tu'+c,768,(u,v)=>{const a=fbm(u,v,4,51),b=fbm(u,v,24,6,4),d=fbm(u,v,6,70),k=.55+a*.5+b*.32,g=clamp((d-.56)*6)*.35,q=hex(c);return[lerp(q[0]*k,.36,g),lerp(q[1]*k,.33,g),lerp(q[2]*k,.16,g),a*.8+b*.7]},{bump:1.8,rough:1,rep:.32}),
  xue:(c=0xdfe6ee)=>make('xue'+c,512,(u,v)=>{const a=fbm(u,v,3,51),b=fbm(u,v,24,6,3),k=.86+a*.14+b*.05;return[...shade(hex(c),k),a+b*.25]},{bump:1.5,rough:.9,rep:.3}),
  wa:(c=0x4a4d52)=>make('wa'+c,512,(u,v)=>{const x=u*10,y=v*7,fx=x%1,fy=y%1,r=rng(Math.floor(x)*3+Math.floor(y)*41)(),h=Math.sin(fx*Math.PI),k=(.5+h*.42+r*.16)*(fy<.08?.45:1)*(.85+.3*fbm(u,v,8,3));return[...shade(hex(c),k),h*.7+fy*.35]},{bump:2.4,rep:.55}),
  boli:()=>MT.boli||(MT.boli=new T.MeshStandardMaterial({color:0x9db8c4,transparent:true,opacity:.28,roughness:.1})),
};
const PC={};
// 纯色塑料、漆、陶
export const se=(c,rough=.6,metal=0,o={})=>{const k=c+'_'+rough+'_'+metal+JSON.stringify(o);return PC[k]||(PC[k]=new T.MeshStandardMaterial({color:c,roughness:rough,metalness:metal,...o}))};
export const guang=(c,i=1)=>{const k='g'+c+i;return PC[k]||(PC[k]=new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(i)}))};
const TX={};
// 印字的贴图：draw(g,w,h) 自己画
export function zi(key,w,h,draw,o={}){if(TX[key])return TX[key];const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return TX[key]=new T.MeshStandardMaterial({map:t,roughness:.85,...o})}
// 衣服的褶：只有法线
let ZH;export const zhou=()=>{if(ZH)return ZH;const n=512,H=new Float32Array(n*n),Q=new Uint8Array(n*n*4);for(let y=0;y<n;y++)for(let x=0;x<n;x++){const u=x/n,v=y/n,a=fbm(u,v,3,201,3)*.5,r=1-Math.abs(fbm(u+a*.12,v*1+a*.3,4,211,3)-.5)*2.6;H[y*n+x]=clamp(r)**2*.9+fbm(u,v,6,205,2)*.6}for(let y=0;y<n;y++)for(let x=0;x<n;x++){const i=y*n+x,dx=(H[y*n+(x+1)%n]-H[y*n+(x+n-1)%n])*4,dy=(H[((y+1)%n)*n+x]-H[((y+n-1)%n)*n+x])*4,l=Math.hypot(dx,dy,1);Q[i*4]=(-dx/l*.5+.5)*255;Q[i*4+1]=(-dy/l*.5+.5)*255;Q[i*4+2]=(1/l*.5+.5)*255;Q[i*4+3]=255}const q=new T.DataTexture(Q,n,n);q.wrapS=q.wrapT=T.RepeatWrapping;q.magFilter=T.LinearFilter;q.minFilter=T.LinearMipmapLinearFilter;q.generateMipmaps=true;q.needsUpdate=true;return ZH=q};
export const zib=(txt,{bg='#b48a55',fg='#3c2a1a',w=512,h=320,size=.32,font='"Noto Sans CJK SC","PingFang SC",sans-serif',box=0}={},o={})=>zi('zib'+txt+bg+fg+w+h+size,w,h,(g,W,H)=>{g.fillStyle=bg;g.fillRect(0,0,W,H);const r=rng(txt.length*7+W);for(let i=0;i<40;i++){g.fillStyle=`rgba(0,0,0,${r()*.035})`;g.fillRect(r()*W,r()*H,r()*W*.4,r()*H*.12)}if(box){g.strokeStyle=fg;g.lineWidth=H*.03;g.strokeRect(H*.07,H*.07,W-H*.14,H*.86)}g.fillStyle=fg;g.font=`900 ${H*size}px ${font}`;g.textAlign='center';g.textBaseline='middle';const L=txt.split('\n');L.forEach((s,i)=>g.fillText(s,W/2,H/2+(i-(L.length-1)/2)*H*size*1.15,W*.92))},o);

// 料子：全部代码现画，带凹凸。场景要真，人要平，这是整套画风的根子。
import * as T from 'three';
import {rng,clamp,lerp} from './core.js';
const N={};
function lattice(seed,p){const k=seed+'_'+p;if(N[k])return N[k];const r=rng(seed*131+p),a=new Float32Array(p*p);for(let i=0;i<a.length;i++)a[i]=r();return N[k]=a}
export function noise(u,v,p,seed=1){const a=lattice(seed,p);u=((u%1)+1)%1*p;v=((v%1)+1)%1*p;const x=Math.floor(u),y=Math.floor(v);let fx=u-x,fy=v-y;fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);const q=(i,j)=>a[(j%p)*p+i%p];return lerp(lerp(q(x,y),q(x+1,y),fx),lerp(q(x,y+1),q(x+1,y+1),fx),fy)}
export function fbm(u,v,p,seed=1,o=4){let s=0,w=.5,t=0;for(let i=0;i<o;i++){s+=noise(u,v,p<<i,seed+i)*w;t+=w;w*=.5}return s/t}
const hex=h=>{const c=new T.Color(h);c.convertLinearToSRGB();return[c.r,c.g,c.b]};
const MT={};
// fn(u,v)->[r,g,b,h]：颜色 0~1，h 高度；一张能无缝重复的图
function make(name,size,fn,{bump=1,rough=.92,metal=0,rep=1}={}){if(MT[name])return MT[name];const n=size,C=new Uint8Array(n*n*4),H=new Float32Array(n*n),Q=new Uint8Array(n*n*4);
  for(let y=0;y<n;y++)for(let x=0;x<n;x++){const [r,g,b,h]=fn(x/n,y/n),i=y*n+x;C[i*4]=clamp(r)*255;C[i*4+1]=clamp(g)*255;C[i*4+2]=clamp(b)*255;C[i*4+3]=255;H[i]=h}
  for(let y=0;y<n;y++)for(let x=0;x<n;x++){const i=y*n+x,dx=(H[y*n+(x+1)%n]-H[y*n+(x+n-1)%n])*bump*n/160,dy=(H[((y+1)%n)*n+x]-H[((y+n-1)%n)*n+x])*bump*n/160,l=Math.hypot(dx,dy,1);Q[i*4]=(-dx/l*.5+.5)*255;Q[i*4+1]=(-dy/l*.5+.5)*255;Q[i*4+2]=(1/l*.5+.5)*255;Q[i*4+3]=255}
  const t=(d,srgb)=>{const q=new T.DataTexture(d,n,n);q.wrapS=q.wrapT=T.RepeatWrapping;q.magFilter=T.LinearFilter;q.minFilter=T.LinearMipmapLinearFilter;q.generateMipmaps=true;q.anisotropy=4;if(srgb)q.colorSpace=T.SRGBColorSpace;q.repeat.set(rep,rep);q.needsUpdate=true;return q};
  return MT[name]=new T.MeshStandardMaterial({map:t(C,1),normalMap:t(Q),roughness:rough,metalness:metal})}
const shade=(c,k)=>[c[0]*k,c[1]*k,c[2]*k];
// 1 张图 = 1/rep 米见方；UV 都按米走
export const L={
  hui:(c=0xb5633c,name='hui')=>make(name+c,512,(u,v)=>{const a=fbm(u,v,4,3),b=fbm(u,v,16,9,3),s=clamp((fbm(u,v,3,21)-.52)*5),q=hex(c),k=.74+a*.36+b*.14-s*.2;return[...shade(q,k),a*.5+b*.5]},{bump:1.3,rep:.4}),
  qiang:(c=0xcdbd98)=>make('qiang'+c,512,(u,v)=>{const a=fbm(u,v,3,5),b=fbm(u,v,32,7,2),k=.86+a*.2+b*.05;return[...shade(hex(c),k),b*.4+a*.3]},{bump:.35,rep:.35}),
  zhuan:(c=0x8d4a36,seam=0x6f6459,name='zhuan')=>make(name+c,768,(u,v)=>{const R=12,y=v*R,row=Math.floor(y),x=u*4+(row%2)*.5,ix=Math.floor(x),fx=x-ix,fy=y-row,r=rng(row*37+((ix%4+4)%4)*11+5)(),e=Math.min(Math.min(fx,1-fx)*3.0,Math.min(fy,1-fy)),j=clamp((e-.05+(fbm(u,v,24,3,2)-.5)*.05)/.07),n=fbm(u,v,24,8,3),k=.8+r*.24+(n-.5)*.3,b=hex(c),m=hex(seam),st=.82+.3*fbm(u,v,3,4);return[lerp(m[0]*(.8+n*.4),b[0]*k,j)*st,lerp(m[1]*(.8+n*.4),b[1]*k*(1-r*.06),j)*st,lerp(m[2]*(.8+n*.4),b[2]*k,j)*st,j*.7+n*.2]},{bump:1.1,rep:name=='da'?.52:.95}),
  shuini:(c=0x8a8378,g=1)=>make('shuini'+c+g,768,(u,v)=>{const x=u*2,y=v*2,fx=x%1,fy=y%1,e=Math.min(Math.min(fx,1-fx),Math.min(fy,1-fy)),j=g?clamp((e-.006)/.008):1,a=fbm(u,v,3,31),b=fbm(u,v,24,8,3),r=rng(Math.floor(x)*7+Math.floor(y)*3+2)(),cr=clamp(Math.abs(fbm(u,v,4,77,5)-.5)*60),k=(.72+a*.34+b*.16+(g?r*.1:0))*lerp(.5,1,j)*lerp(.88,1,cr);return[...shade(hex(c),k),j*.6+b*.2+cr*.05]},{bump:1,rough:.86,rep:.42}),
  zhuandi:(c=0x7c8288)=>make('zhuandi'+c,768,(u,v)=>{const R=8,y=v*R,row=Math.floor(y),x=u*4+(row%2)*.5,ix=Math.floor(x),fx=x-ix,fy=y-row,r=rng(row*17+((ix%4+4)%4)*5+1)(),e=Math.min(Math.min(fx,1-fx)*2,Math.min(fy,1-fy)),j=clamp((e-.035)/.05),n=fbm(u,v,24,8,3),k=(.62+r*.32+n*.3)*lerp(.4,1,j);return[...shade(hex(c),k),j*.8+n*.2]},{bump:1.3,rep:.95}),
  mu:(c=0x8a5a33)=>make('mu'+c,512,(u,v)=>{const w=fbm(u,v,2,3)*.6,g=noise(u*1,v+w*.12,64,5)*.5+noise(u,v*1+w*.2,32,6)*.5,pl=Math.floor(v*4),r=rng(pl+3)(),e=Math.min(v*4%1,1-v*4%1),k=(.72+g*.4+r*.16)*(e<.02?.55:1);return[...shade(hex(c),k),g*.4+(e<.02?-.5:0)]},{bump:.7,rough:.72,rep:.9}),
  tie:(c=0x3a4f55,rust=.5)=>make('tie'+c+rust,512,(u,v)=>{const a=fbm(u,v,4,12),s=clamp((fbm(u,v,6,40,5)-.66+rust*.1)*9),b=fbm(u,v,32,4,2),q=hex(c),r=[.42,.22,.12],k=.82+a*.26+b*.1;return[lerp(q[0]*k,r[0]*(.7+b*.6),s),lerp(q[1]*k,r[1]*(.7+b*.6),s),lerp(q[2]*k,r[2]*(.7+b*.6),s),b*.15-s*.3]},{bump:.6,rough:.58,metal:.12,rep:1}),
  mabu:(c=0xb39a63)=>make('mabu'+c,384,(u,v)=>{const a=Math.sin(u*Math.PI*2*48)*Math.sin(v*Math.PI*2*48),n=fbm(u,v,8,3),k=.74+n*.34+a*.07;return[...shade(hex(c),k),a*.25+n*.5]},{bump:.8,rep:2}),
  bu:(c=0xc9c6bd)=>make('bu'+c,384,(u,v)=>{const n=fbm(u,v,5,13),b=fbm(u,v,48,3,2),k=.82+n*.25+b*.06;return[...shade(hex(c),k),n*.8+b*.1]},{bump:1.4,rep:1.2}),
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
export const zib=(txt,{bg='#b48a55',fg='#3c2a1a',w=512,h=320,size=.32,font='"Noto Sans CJK SC","PingFang SC",sans-serif',box=0}={},o={})=>zi('zib'+txt+bg+fg+w+h+size,w,h,(g,W,H)=>{g.fillStyle=bg;g.fillRect(0,0,W,H);const r=rng(txt.length*7+W);for(let i=0;i<40;i++){g.fillStyle=`rgba(0,0,0,${r()*.035})`;g.fillRect(r()*W,r()*H,r()*W*.4,r()*H*.12)}if(box){g.strokeStyle=fg;g.lineWidth=H*.03;g.strokeRect(H*.07,H*.07,W-H*.14,H*.86)}g.fillStyle=fg;g.font=`900 ${H*size}px ${font}`;g.textAlign='center';g.textBaseline='middle';const L=txt.split('\n');L.forEach((s,i)=>g.fillText(s,W/2,H/2+(i-(L.length-1)/2)*H*size*1.15,W*.92))},o);

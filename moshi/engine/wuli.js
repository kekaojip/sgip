// 照着 wuli.py 算好的数据摆东西，加上烟尘。用法见 references/wuli.md
import * as T from 'three';
import D,{G,put,box,cyl} from './daoju.js';import {L} from './liao.js';import {ss,lerp,rng} from './core.js';
const q0=new T.Quaternion(),q1=new T.Quaternion();
// 现成画法：名字就是 wuli.py 里 add 的第一个参数。东西的正中在原点
export const HUA={
  tong:(s,i)=>{const c=[0x35606b,0x8a3b2a,0x9a7a2c,0x46603c][i%4];return G(put(D.youtong(c,s[0],s[1]),0,-s[1]/2,0),...[-.012,.006].map((d,j)=>put(cyl(s[0]*.965,.016,L.tie(c,.6)),0,s[1]/2+d,0)))},
  tai:s=>put(D.luntai(s[0]),0,-s[0]*.28,0), dai:(s,i)=>put(D.madai(s[1]/.33,i),0,-s[1]*.63,0),
  guan:(s,i)=>put(D.guantou(i%3?'午餐肉':'黄桃',i%3?'#a8322a':'#b9821f'),0,-.05,0),
  xiang:(s,i)=>put(D.xiang(['方便面','毛巾','物资'][i%3],s[0],s[1],s[2]),0,-s[1]/2,0),
  ban:(s,i)=>box(s[0],s[1],s[2],L.mu([0xa07a4c,0x94703f,0xae8757][i%3]),.006), mu:s=>box(s[0],s[1],s[2],L.mu(0x6b4a30),.006),
  zhuan:(s,i)=>box(s[0],s[1],s[2],L.shuini([0x8a4a36,0x7c4231,0x965541,0x84503e][(Math.abs(Math.sin(i*12.9898)*43758.5)|0)%4],0),.006),
  men:s=>G(box(s[0],s[1],s[2],L.tie(0x4a5a58,.7),.01),put(box(s[0]*.8,.06,s[2]+.03,L.tie(0x35403f,.6),.01),0,s[1]*.28),put(box(s[0]*.8,.06,s[2]+.03,L.tie(0x35403f,.6),.01),0,-s[1]*.28)),
  jia:s=>G(...s.map(([w,h,d,x,y,z])=>put(box(w,h,d,L.tie(0x4d565a,.5),.004),x,y,z)))};
export class Wuli{
  // W：zhuang.js 的数据；hua：{种类:(尺寸,第几件)=>东西}，补上或盖掉现成画法
  constructor(W,hua={}){this.W=W;this.obj=new T.Group();const H={...HUA,...hua};this.o=W.w.map((w,i)=>{if(!H[w.k])throw Error('没有画法：'+w.k);const g=G(H[w.k](w.s,i));this.obj.add(g);return g})}
  // 第 s 秒（物理时间，从碰上那一刻算起；小于 0 就停在没撞的样子）。慢动作就传 t*.4
  set(s){const W=this.W,f=Math.min(W.n-1.001,Math.max(0,s*W.fps)),a=Math.floor(f),k=f-a;W.w.forEach((w,i)=>{const m=w.m,A=a*7,B=A+7,o=this.o[i];o.position.set(lerp(m[A],m[B],k),lerp(m[A+1],m[B+1],k),lerp(m[A+2],m[B+2],k));q0.set(m[A+3],m[A+4],m[A+5],m[A+6]);q1.set(m[B+3],m[B+4],m[B+5],m[B+6]);o.quaternion.copy(q0.slerp(q1,k))});this.obj.visible=true;return this}
}
let zt;const yanT=()=>{if(zt)return zt;const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d'),R=rng(7);for(let i=0;i<150;i++){const a=R()*6.283,r=R()**.7*78,x=128+Math.cos(a)*r,y=128+Math.sin(a)*r,s=14+R()*30,q=g.createRadialGradient(x,y,0,x,y,s),b=205+R()*50|0;q.addColorStop(0,`rgba(${b},${b},${b},.13)`);q.addColorStop(1,`rgba(${b},${b},${b},0)`);g.fillStyle=q;g.fillRect(0,0,256,256)}return zt=new T.CanvasTexture(c)};
// 细烟尘：一团 n 片，薄、会翻、会散。at(x,y,z).set(过了几秒)
export class Hui{
  constructor({n=26,c=0xa89a80,r=.5,hou=.34,chang=1.5,kuan=1.3,seed=1}={}){this.obj=new T.Group();this.p={hou,chang,kuan};const R=rng(seed);this.b=[...Array(n)].map(()=>{const m=new T.Sprite(new T.SpriteMaterial({map:yanT(),color:c,transparent:true,depthWrite:false,opacity:0,rotation:R()*6.28}));this.obj.add(m);return{m,a:R()*6.28,v:.25+R()*.9,u:.1+R()*.75,s:r*(.5+R()*.9),w:(R()-.5)*1.2,r0:R()*6.28,d:R()*.12}})}
  at(x,y,z){this.obj.position.set(x,y,z);return this}
  set(t){const{hou,chang,kuan}=this.p;this.obj.visible=t>0&&t<chang+.12;for(const b of this.b){const u=Math.max(0,t-b.d),k=1-Math.exp(-u*3.2);b.m.position.set(Math.cos(b.a)*b.v*k*kuan,b.u*k+.08,Math.sin(b.a)*b.v*k*kuan);b.m.scale.setScalar(b.s*(.35+k*1.3));b.m.material.rotation=b.r0+b.w*u;b.m.material.opacity=hou*ss(0,.1,u)*(1-ss(.25*chang,chang,u))}return this}
}

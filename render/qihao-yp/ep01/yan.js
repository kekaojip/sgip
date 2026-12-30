// 演员：每人一套动作。t 是本场时间，走位写成 [[时刻,x,z],…]，脚印自动钉在地上
import {T,LUO,XM,goose,R} from './ku.js';import {cl,ss,mix,mx,sp,key,blink,put,loc,wor,walk} from './dh.js';
// 一条走位拆成脚印。st 步长，sp 两脚间距
export function lu(way,st=.46,wd=.10){const F={},S=[];let foot='L';const p0=way[0],p1=way.find((q,i)=>i&&Math.hypot(q[1]-p0[1],q[2]-p0[2])>.05)||[0,p0[1],p0[2]+1];let ry=Math.atan2(p1[1]-p0[1],p1[2]-p0[2]);const pos=(x,z,r,s)=>[x+Math.cos(r)*(s=='L'?wd:-wd),z-Math.sin(r)*(s=='L'?wd:-wd)];F.L=pos(p0[1],p0[2],ry,'L');F.R=pos(p0[1],p0[2],ry,'R');
 for(let i=1;i<way.length;i++){const a=way[i-1],b=way[i],d=Math.hypot(b[1]-a[1],b[2]-a[2]);if(d<.05)continue;ry=Math.atan2(b[1]-a[1],b[2]-a[2]);const n=Math.max(1,Math.round(d/st)),dt=(b[0]-a[0])/n;for(let k=0;k<n;k++){const e=(k+1)/n;const q=pos(mix(a[1],b[1],e),mix(a[2],b[2],e),ry,foot);S.push([a[0]+k*dt,a[0]+(k+1.06)*dt,foot,...q]);foot=foot=='L'?'R':'L'}const q=pos(b[1],b[2],ry,foot);S.push([b[0],b[0]+Math.min(.3,dt),foot,...q]);foot=foot=='L'?'R':'L'}
 S.F=F;return S}
const dirAt=(way,t)=>{let r=null;for(let i=1;i<way.length;i++){const a=way[i-1],b=way[i];if(Math.hypot(b[1]-a[1],b[2]-a[2])<.05)continue;const q=Math.atan2(b[1]-a[1],b[2]-a[2]);if(r===null||t>=a[0]-.12)r=r===null?q:r+Math.atan2(Math.sin(q-r),Math.cos(q-r))*ss(t,a[0]-.12,a[0]+.2)}return r??0};
// 通用站、走、跑。o: way 走位, ry 朝向(不给就朝走的方向), run 0–1, y 地面高度函数, face, yaw, pitch, handL/handR(自己坐标), lean, crouch
export function yan(who,t,o){const s=o.s||(who=='man'?1.08:1),ST=o._||(o._=lu(o.way,o.st||(o.run?.62:.46))),w=walk(t,ST.F,ST,o.run?.2:.12),Y=o.y||(()=>0),yl=Y(w.f.L[1],w.f.L[0]),yr=Y(w.f.R[1],w.f.R[0]);
 const x=(w.f.L[0]+w.f.R[0])/2,z=(w.f.L[1]+w.f.R[1])/2,y=Math.min(yl,yr)*.6+Math.max(yl,yr)*.4,p=[x,y,z],ry=(o.ry??dirAt(o.way,t))+(o.dry||0);const mv=ST.some(q=>t>q[0]&&t<q[1])?1:0;let g=0;ST.forEach((q,i)=>{if(t>q[0])g=i+cl((t-q[0])/(q[1]-q[0]))});const sw=Math.sin(g*Math.PI+(0))*(o.run?.24:.15)*(ST.length?ss(t,ST[0]?.[0]??99,(ST[0]?.[0]??99)+.2)*(1-ss(t,(ST[ST.length-1]?.[1]??-9)-.2,(ST[ST.length-1]?.[1]??-9)+.1)):0);
 const l=q=>loc(q,p,ry,s),ft=k=>{const h=k=='L'?yl:yr,q=l([w.f[k][0],h,w.f[k][1]]);return [q[0],q[1]+.07+w.y[k],q[2]]};const br=Math.sin(t*2.4+(o.ph||0))*.006,cr=o.crouch||0,le=(o.lean||0)+(o.run?.16*mv:.03*mv);
 const hip=[0,.80-w.sink-.3*cr-(o.run?.04*mv:0),-.02-.12*cr],neck=[0,1.3-w.sink-.42*cr+br-(o.run?.03*mv:0),.03+le+.12*cr];
 const hl=o.handL||[.25,.68+br-.28*cr,.08-sw],hr=o.handR||[-.25,.68+br-.28*cr,.08+sw];
 const f={...(o.face||{})};if(o.bl&&blink(t,o.bl))f.eye='shut';if(o.talk&&o.talk.some(([a,b])=>t>a&&t<b)&&Math.sin(t*25)>-.4){f.mouth='open';f.mo=.3+.4*Math.abs(Math.sin(t*12))}
 const A={hip,neck,footL:ft('L'),footR:ft('R'),tiltL:w.tl.L,tiltR:w.tl.R,handL:hl,handR:hr,poleL:o.poleL,poleR:o.poleR,yaw:o.yaw||0,pitch:o.pitch||0,roll:o.roll||0,face:f,bareR:o.bare};const h=put(who=='man'?LUO(A):XM(A),p,ry,s);h.userData.p=p;h.userData.ry=ry;h.userData.s=s;return h}
export const shi=(g,l)=>wor(l,g.userData.p,g.userData.ry,g.userData.s); // 人身上的点换到世界
// 鹅。mode: zhan 站着, jiao 张翅膀叫, ting 伸脖子不动, yao 啄
const N={zhan:[[0,.42,.16],[0,.6,.25],[0,.82,.2],[0,.98,.26]],ting:[[0,.42,.16],[0,.64,.2],[0,.92,.22],[0,1.14,.34]],jiao:[[0,.42,.16],[0,.56,.32],[0,.64,.52],[0,.7,.7]],yao:[[0,.42,.16],[0,.55,.36],[0,.58,.6],[0,.55,.82]]};
export function e(t,p,ry,o={}){const a=N[o.a||'zhan'],b=N[o.b||'zhan'],k=o.k||0;let n=a.map((q,i)=>i?mx(q,b[i],k):q);const jk=o.call?Math.max(0,Math.sin(t*o.call*6.283)):0;n=n.map((q,i)=>[q[0]+(i>1?(o.sway||0)*Math.sin(t*3+i):0),q[1]+(i==3?jk*.03:0),q[2]+(i==3?jk*.05:0)]);
 return put(goose({neck:n,look:o.look||[Math.sin(t*.7)*.12,-.02,1],open:o.call&&jk>.25,wing:(o.wing||0)*(1+.12*Math.sin(t*15)),angry:o.angry,shut:blink(t,o.bl||[])}),p,ry,o.s||1.2)}

// 数学小工具。随机一律走 rng(种子)，不许用 Math.random，不然跳帧画面对不上。
import * as T from 'three';
// 画风开关。k:0 写实场景（原来那套）；1 描线：场景描黑线、料子手绘感、人是大眼睛灯笼身子。film.js 写 hua:'xian' 就打开
export const HUA={k:0};
// 描得淡一点的东西（草、松针、碎石）：给料子套一层，k .5 不描 ~ 1 全描
export const danxian=(m,k=.62)=>{if(!HUA.k)return m;const o=m.onBeforeCompile,y=m.customProgramCacheKey;m.onBeforeCompile=(s,r)=>{o.call(m,s,r);s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>','#include <opaque_fragment>\ngl_FragColor.a='+k.toFixed(3)+';')};const c=(y?y.call(m):'')+'dx'+k;m.customProgramCacheKey=()=>c;return m};
export const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const lerp=(a,b,k)=>a+(b-a)*k;
export const lin=(a,b,t)=>clamp((t-a)/(b-a));
export const ss=(a,b,t)=>{const k=lin(a,b,t);return k*k*(3-2*k)};                 // 缓入缓出
export const hit=(a,b,t)=>lin(a,b,t)**3;                                          // 越来越快：砸、扑
export const out=(a,b,t)=>1-(1-lin(a,b,t))**3;                                    // 一下到位再收住
export const back=(a,b,t)=>{const k=lin(a,b,t)-1;return 1+2.7*k**3+1.7*k**2};     // 冲过头再回来：抬手、转头
export const wob=(t,f=1,p=0)=>Math.sin(t*f*6.2832+p);
export const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);
export const v3=a=>Array.isArray(a)?new T.Vector3(...a):a.clone();
export const mixA=(a,b,k)=>a.map((x,i)=>lerp(x,b[i],k));
// 任意姿势对象按 k 混合（数字、数组、嵌套对象都行，其他取后者）
export function mix(a,b,k){if(k<=0)return a;if(k>=1)return{...a,...b};const o={...a};for(const q in b){const x=a[q],y=b[q];o[q]=typeof y=='number'&&typeof x=='number'?lerp(x,y,k):Array.isArray(y)&&Array.isArray(x)&&typeof y[0]=='number'?mixA(x,y,k):Array.isArray(y)&&Array.isArray(x)?y.map((v,i)=>{const w=x[i];return Array.isArray(v)&&Array.isArray(w)?Array.from({length:Math.max(v.length,w.length)},(_,j)=>lerp(w[j]||0,v[j]||0,k)):k<.5&&w!==undefined?w:v}):y&&x&&typeof y=='object'&&typeof x=='object'&&!Array.isArray(y)&&!y.isObject3D?mix(x,y,k):k<.5&&x!==undefined?x:y}return o}
// 按时间表取姿势：keys=[[秒,姿势],...]，每个姿势保持到下一个，过渡 d 秒
export function keys(t,ks,d=.28){let p=ks[0][1];for(let i=1;i<ks.length;i++){const D=ks[i][2]??d,q=ks[i][1],A=p.foot,B=q.foot,u=ss(ks[i][0],ks[i][0]+D,t);p=mix(p,q,u);
  // 换了站位就抬脚迈过去，不贴着地蹭
  if(u>0&&u<1&&A&&B)p={...p,foot:p.foot.map((v,j)=>{const m=Math.hypot(A[j][0]-B[j][0],A[j][2]-B[j][2]);return m<.04?v:[v[0],v[1]+Math.sin(u*Math.PI)*Math.min(.11,m*.45),v[2],v[3]||0]})}}return p}

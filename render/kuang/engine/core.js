// 数学小工具。所有随机都走 rng(种子)，不许用 Math.random，否则跳帧画面对不上。
export const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const lerp=(a,b,k)=>a+(b-a)*k;
export const ss=(a,b,t)=>{const k=clamp((t-a)/(b-a));return k*k*(3-2*k)};      // 缓入缓出
export const lin=(a,b,t)=>clamp((t-a)/(b-a));
export const hit=(a,b,t)=>{const k=clamp((t-a)/(b-a));return k*k*k};             // 越来越快：倒、砸
export const pop=(t,a,d=.18)=>{const k=clamp((t-a)/d);return k<=0?0:1+Math.sin(k*Math.PI)*.18*(1-k)-(1-k)**3}; // 弹出
export const lerpA=(a,b,k)=>{let d=(b-a)%(Math.PI*2);if(d>Math.PI)d-=Math.PI*2;if(d<-Math.PI)d+=Math.PI*2;return a+d*k};
// 折线路径，按路程取点（车和主角用；转角自动抹圆）
export function path(pts,step=.1){
  let p=pts.map(q=>[...q]);
  for(let n=0;n<4;n++){const o=[p[0]];for(let i=0;i<p.length-1;i++){const a=p[i],b=p[i+1];o.push([lerp(a[0],b[0],.25),lerp(a[1],b[1],.25)],[lerp(a[0],b[0],.75),lerp(a[1],b[1],.75)])}o.push(p.at(-1));p=o}
  const L=[0];for(let i=1;i<p.length;i++)L.push(L[i-1]+Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]));
  const at=s=>{s=clamp(s,0,L.at(-1));let i=1;while(i<L.length-1&&L[i]<s)i++;const k=(s-L[i-1])/(L[i]-L[i-1]||1);return[lerp(p[i-1][0],p[i][0],k),lerp(p[i-1][1],p[i][1],k)]};
  return{len:L.at(-1),at(s){const a=at(s),u=at(s-.35),v=at(s+.35);return{x:a[0],z:a[1],yaw:Math.atan2(v[0]-u[0],v[1]-u[1])}}};
}
// 匀加速起步后匀速：给 t 求路程
export const travel=(t,t0,v,acc=.6)=>{const d=t-t0;return d<=0?0:d<acc?v*d*d/(2*acc):v*(d-acc/2)};

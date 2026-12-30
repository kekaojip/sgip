// 做动作用的小工具，各场共用
import {sc,at} from './ku.js';
export const cl=x=>Math.min(1,Math.max(0,x)),ss=(t,a,b)=>{const x=cl((t-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,k)=>a+(b-a)*k,mx=(a,b,k)=>a.map((q,i)=>mix(q,b[i],k));
export const sp=(t,a,d,w=9,z=5)=>{const x=(t-a)/d;return x<=0?0:1-Math.exp(-z*x)*Math.cos(w*x)}; // 弹一下再停稳
export const key=(t,K)=>{if(t<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(t<K[i][0]){const k=ss(t,K[i-1][0],K[i][0]);const a=K[i-1][1],b=K[i][1];return Array.isArray(a)?mx(a,b,k):mix(a,b,k)}return K[K.length-1][1]};
export const blink=(t,a)=>a.some(q=>t>q&&t<q+.12);
let live=[];export const kill=()=>{live.forEach(g=>{g.parent.remove(g);g.traverse(q=>q.geometry&&q.geometry.dispose())});live=[]},put=(g,p,ry,s=1)=>{at(g,p,ry,s);live.push(g);return g};
export const loc=(w,p,ry,s)=>{const x=(w[0]-p[0])/s,y=(w[1]-p[1])/s,z=(w[2]-p[2])/s,c=Math.cos(-ry),n=Math.sin(-ry);return [x*c+z*n,y,-x*n+z*c]};
export const wor=(l,p,ry,s)=>{const c=Math.cos(ry),n=Math.sin(ry);return [p[0]+(l[0]*c+l[2]*n)*s,p[1]+l[1]*s,p[2]+(-l[0]*n+l[2]*c)*s]};
// 脚印钉在地上：每一步 [起,落,哪只脚,x,z]
export function walk(t,F0,ST,H=.16){const f={L:[...F0.L],R:[...F0.R]},y={L:0,R:0},tl={L:0,R:0};let sink=0;for(const [a,b,s,x,z] of ST){if(t>=b){f[s]=[x,z];const q=(t-b)/.16;if(q<1)sink=Math.max(sink,.03*Math.sin(Math.PI*q))}else if(t>a){const k=(t-a)/(b-a),e=k*k*(3-2*k);f[s]=[mix(f[s][0],x,e),mix(f[s][1],z,e)];y[s]=H*Math.sin(Math.PI*Math.pow(k,.85));tl[s]=k<.45?.75*Math.sin(Math.PI*k/.45*.5)*(1-k*.6):-.45*Math.sin(Math.PI*(k-.45)/.55)}}return {f,y,tl,sink}}
export const cut=(S,t)=>{const i=Math.max(0,S.findIndex(([a,b])=>t>=a&&t<b)),s=S[i];return [i,cl((t-s[0])/(s[1]-s[0])),s]};
// 太阳的影子范围跟着镜头走，近景才清楚
export const sunAt=(l,d,ext,p)=>{const n=Math.hypot(...d),c=l.shadow.camera;l.position.set(...p.map((q,i)=>q+d[i]/n*ext*3));l.target.position.set(...p);Object.assign(c,{left:-ext,right:ext,top:ext,bottom:-ext,far:ext*7});c.updateProjectionMatrix();l.shadow.normalBias=ext*.0045;l.target.updateMatrixWorld()};

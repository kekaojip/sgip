// 群演走位：开场前一次算完、整段存下来，之后任何时间直接取，跳到哪一帧都一样。
// agents:[{x,z,yaw}]  brain(a,t,i)=>{gx,gz,v,face?} 返回这一刻想去哪、多快；v=0 就站住
// blocks:[{x,z,r}] 或 [{x0,x1,z0,z1}]；movers(t)=>[{x,z,r}] 会动的障碍(车)
import {lerp,lerpA} from './core.js';
export function simCrowd({agents,T,brain,blocks=[],movers=()=>[],dt=1/30,gap=.62}){
  const N=agents.length,F=Math.ceil(T/dt)+2,d=new Float32Array(N*F*5),a=agents.map(o=>({...o,vx:0,vz:0,yaw:o.yaw||0,dist:o.dist||0,v:0}));
  for(let f=0;f<F;f++){const t=f*dt,grid=new Map(),key=(x,z)=>(Math.floor(x)+500)*2000+Math.floor(z)+500;
    a.forEach((p,i)=>{const o=(f*N+i)*5;d[o]=p.x;d[o+1]=p.z;d[o+2]=p.yaw;d[o+3]=p.dist;d[o+4]=p.v;const k=key(p.x,p.z);(grid.get(k)||grid.set(k,[]).get(k)).push(i)});
    const mv=movers(t);
    a.forEach((p,i)=>{const w=brain(p,t,i);if(w.fix)return;let dx=w.gx-p.x,dz=w.gz-p.z,L=Math.hypot(dx,dz)||1,v=Math.min(w.v,L*3);let tx=dx/L*v,tz=dz/L*v,px=0,pz=0;
      for(let cx=-1;cx<2;cx++)for(let cz=-1;cz<2;cz++)for(const j of grid.get(key(p.x+cx,p.z+cz))||[]){if(j===i)continue;const q=a[j],ex=p.x-q.x,ez=p.z-q.z,e=Math.hypot(ex,ez)||.01;if(e<gap){const k=(gap-e)/gap;px+=ex/e*k;pz+=ez/e*k}}
      tx+=px*3.2;tz+=pz*3.2;
      const push=(x,z,r)=>{const ex=p.x-x,ez=p.z-z,e=Math.hypot(ex,ez)||.01,R=r+1.1;if(e<R){const k=(R-e)/1.1,s=(ex*tz-ez*tx)>0?1:-1;const vv=Math.max(v,.6);tx+=ex/e*k*vv*1.1-(-ez/e)*0;tz+=ez/e*k*vv*1.1;tx+=ez/e*k*vv*.7*s;tz-=ex/e*k*vv*.7*s}};
      for(const b of blocks)if(b.r&&!b.x1)push(b.x,b.z,b.r);for(const b of mv)push(b.x,b.z,b.r);
      const k=Math.min(1,dt*7);p.vx+=(tx-p.vx)*k;p.vz+=(tz-p.vz)*k;let nx=p.x+p.vx*dt,nz=p.z+p.vz*dt;
      for(const b of blocks)if(b.x1!==undefined&&nx>b.x0-.3&&nx<b.x1+.3&&nz>b.z0-.3&&nz<b.z1+.3){ // 墙和摊子：贴边滑
        const o=[[nx-b.x0+.3,-1,0],[b.x1+.3-nx,1,0],[nz-b.z0+.3,0,-1],[b.z1+.3-nz,0,1]].sort((m,n)=>m[0]-n[0])[0];const go=(g,q,lo,hi)=>g>lo&&g<hi||Math.abs(g-q)<.8?(q-lo<hi-q?-1:1):Math.sign(g-q),k=Math.min(1,v*.12);if(o[1]){nx+=o[1]*o[0];if((w.gx-p.x)*o[1]<0)p.vz+=go(w.gz,p.z,b.z0-.3,b.z1+.3)*k}else{nz+=o[2]*o[0];if((w.gz-p.z)*o[2]<0)p.vx+=go(w.gx,p.x,b.x0-.3,b.x1+.3)*k}}
      const m=Math.hypot(nx-p.x,nz-p.z);p.x=nx;p.z=nz;p.v=lerp(p.v,m/dt,.25);p.dist+=m;
      const ty=p.v>.35?Math.atan2(p.vx,p.vz):w.face??p.yaw;p.yaw=lerpA(p.yaw,ty,Math.min(1,dt*(p.v>2?9:5)))});}
  return{N,at(i,t){const q=Math.max(0,Math.min(F-1.001,t/dt)),f=q|0,k=q-f,o=(f*N+i)*5,n=o+N*5;return{x:lerp(d[o],d[n],k),z:lerp(d[o+1],d[n+1],k),yaw:lerpA(d[o+2],d[n+2],k),dist:lerp(d[o+3],d[n+3],k),v:lerp(d[o+4],d[n+4],k)}}};
}

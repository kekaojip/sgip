// 火车撞路障样片：碰撞由 Bob 算好（zhuang.js），这里只照着摆。
import * as T3 from 'three';
import D,{G,put,box,cyl} from '/engine/daoju.js';import {L,se} from '/engine/liao.js';import {Chen} from '/engine/texiao.js';import {ss,lerp,rng} from '/engine/core.js';import * as H from '/engine/huo.js';
import W from './zhuang.js';
const PI=Math.PI,c=(p,p2,l,fov,l2,o)=>({p,p2,l,l2,fov,...o}),TC=.96;
let tr,dk,dui,chen;const wu=[],q0=new T3.Quaternion(),q1=new T3.Quaternion();
const tong=(c,r,h)=>G(D.youtong(c,r,h),...[h-.012,.006].map(y=>put(cyl(r*.965,.016,L.tie(c,.6)),0,y,0)));
const zuo=(w,i)=>{const s=w.s,R=rng(i+3);let o;
  if(w.k=='tong')o=put(tong([0x35606b,0x8a3b2a,0x9a7a2c,0x46603c,0x35606b,0x8a3b2a][i%6],s[0],s[1]),0,-s[1]/2,0);
  else if(w.k=='tai')o=put(D.luntai(s[0]),0,-s[0]*.28,0);
  else if(w.k=='dai')o=put(D.madai(.92,i),0,-.19,0);
  else if(w.k=='guan')o=put(D.guantou(i%3?'午餐肉':'黄桃',i%3?'#a8322a':'#b9821f'),0,-.05,0);
  else o=box(s[0],s[1],s[2],L.mu(w.k=='mu'?0x6b4a30:[0xa07a4c,0x94703f,0xae8757][i%3]),.006);
  return G(o)};
// 第 s 秒（模拟时间）
const bai=(st,s)=>{const f=Math.min(W.n-1.001,Math.max(0,s*W.fps)),a=Math.floor(f),k=f-a;W.w.forEach((w,i)=>{const A=a*7,B=A+7,m=w.m,o=wu[i];o.position.set(lerp(m[A],m[B],k),lerp(m[A+1],m[B+1],k),lerp(m[A+2],m[B+2],k));q0.set(m[A+3],m[A+4],m[A+5],m[A+6]);q1.set(m[B+3],m[B+4],m[B+5],m[B+6]);o.quaternion.copy(q0.slerp(q1,k))});
  st.show(dui);tr.position.set(0,.13,W.z0+W.v*s);st.show(tr);dk.position.set(0,0,0);st.show(dk);
  chen.forEach(([q,x,y,z,t0,v])=>{const t=(s-t0);q.at(x,y,z+v*Math.max(0,Math.min(t,1)));if(t>0&&t<1.1){q.set(t);const m=ss(.02,.2,t);q.b.forEach(b=>{b.m.material.opacity*=m*.8});st.show(q)}})};
export default{W:1920,H:1080,fps:24,duration:3.5,zimu:[],
  build(st){st.set('daoB',H.dao(1));tr=st.add(G(H.jiche(),put(H.chengwu(),0,0,-13.4),put(H.pingban(),0,0,-23),put(H.shouche(),0,0,-31.6)));dk=st.add(H.daokou());
    W.w.forEach((w,i)=>wu.push(zuo(w,i)));dui=st.add(G(...wu));
    chen=[[-1.3,.2,.1,.02,3],[1.3,.2,.1,.03,3],[0,.3,.3,.03,5],[-1.9,.3,.6,.1,4],[1.9,.3,.6,.1,4],[-2.3,.1,2.5,.22,3],[2.3,.1,2.5,.22,3],[-2.4,.1,5.5,.45,3],[2.4,.1,5.5,.45,3],[2.6,0,9,.7,2],[-2.6,0,9,.7,2],[2.6,0,13,.95,2],[-2.6,0,13,.95,2]].map(([x,y,z,t,v],i)=>[st.add(new Chen({n:14,r:.3,c:0xb3a486,seed:i+1})),x,y,z,t,v])},
  shots:[
   {t0:0,t1:1.12,set:'daoB',cam:c([1.75,1.75,5.6],[1.55,1.6,5.0],[-.35,1.35,-3],48),go(t,k,st,T){H.O.gun('daoB',11.5);bai(st,T-TC);st.shake=.004+.012*ss(.3,.95,t)+.05*Math.exp(-Math.max(0,t-TC)*8)*(t>TC)}},
   {t0:1.12,t1:2.72,set:'daoB',cam:c([6.0,1.35,4.6],[6.3,1.5,7.2],[0,1.2,.2],50,[0,1.3,4.6]),go(t,k,st){H.O.gun('daoB',11.5);bai(st,.01+t*.4);st.shake=.03*Math.exp(-t*3)}},
   {t0:2.72,t1:3.5,set:'daoB',cam:c([-3.2,.75,20.2],[-3.3,.8,20.6],[.3,1.4,8],46),go(t,k,st){H.O.gun('daoB',11.5);bai(st,.58+t);st.shake=.012+.02*k}}]};

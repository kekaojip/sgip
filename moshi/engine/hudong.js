// 互动：扒、爬、拽人、人群让开、带劲的动作。手脚都钉在真东西上，不靠凑坐标。
import {V,v3,lerp,ss,clamp,mix,rng,wob} from './core.js';
import {P,D,dz,DT} from './ren.js';
// 身子怎么扭、头怎么转，用真人录像；手脚另外钉在实物上
const lai=(t,D)=>{const u=((t%(2*D))+2*D)%(2*D);return u<D?u:2*D-u},shen=(n,t,a={},k=1.2)=>{const q=dz(n,lai(t,DT(n)),{yuan:1}).p;return{zr:{n,w:1},lean:clamp((a.lean||0)+q.lean*k,-.3,.6),side:clamp((a.side||0)+q.side*k,-.35,.35),twist:clamp((a.twist||0)+q.twist*k*.8,-.6,.6)}};
const at3=(a,b,k)=>a.map((x,i)=>lerp(x,b[i],k));
/* 扒在东西上。r 人；o:
   zhua:[[X,Y,Z],[X,Y,Z]] 左手、右手抓的点（栏杆、台沿、梯子横档的真实位置）
   cai:[..] 脚蹬的点，没有就两腿悬着乱蹬；yaw 他面朝哪（朝着那样东西）；li 身子离手多远；chui 胯在手下面多少
   jin 0~1 往上使了多大劲（1 = 胳膊收起来、胸口快到手那么高）；T 时间，seed 每人一个 */
export function ba(r,{zhua,cai=[null,null],yaw,li=.3,jin=0,T=0,seed=1,face,head,...more}){const s=r.o.scale,m=v3(zhua[0]||zhua[1]).lerp(v3(zhua[1]||zhua[0]),.5),w=Math.sin(T*3.1+seed*2),w2=Math.sin(T*4.7+seed);
  const sh=lerp(.47,.12,jin)*s,y=m.y-sh-(D.neck-.098)*s,f=[Math.sin(yaw),Math.cos(yaw)];const bx=m.x-f[0]*li*s,bz=m.z-f[1]*li*s,gy=r.st?.di?.(bx,bz,y);if(gy!=null&&y-gy<.2){const b=.07*Math.sin(T*5+seed)**2;r.at(bx,bz,yaw,gy);return r.set({hip:[.04*w,D.hip-.03-b,-.03],...shen(seed%2?'捶高处':'够高处',T*1.3+seed*1.9,{lean:.1}),foot:[[.11,0,.06],[-.11,0,-.1]],knee:[[.2,.1,1],[-.2,.1,1]],pole:[[.9,-.6,-.35],[-.9,-.6,-.35]],head:head||[.3*w,-.3+.1*w2,.18*w2],zhua,face,...more},T)}
  r.at(bx,bz,yaw,y);
  const kick=(i)=>{const q=Math.sin(T*6.2+seed*1.7+i*Math.PI);return[(i?-1:1)*.1,.1+.16*Math.max(0,q),-.1+.13*q,.5*Math.max(0,-q)]};
  return r.set({hip:[.03*w,D.hip+.02*w2,.02+.05*jin],...shen(seed%2?'捶高处':'够高处',T*1.3+seed*1.9,{lean:lerp(-.08,.12,jin),side:.05*w}),foot:[kick(0),kick(1)],knee:[[.25,.1,1],[-.25,.1,1]],pole:[[.9,-.6,-.35],[-.9,-.6,-.35]],di:0,head:head||[.25*w,-.3+.08*w2,.16*w2],zhua,cai,face,...more},T)}
/* 爬梯子：横档间隔 dang，第一档高 y0；s = 爬了多少米。手脚交替换档，抓着的那只一直钉在档上。
   X,Z 梯子位置，yaw 人面朝梯子，kuan 梯子半宽 */
export function pa(r,{X,Z,y0=0,dang=.3,s,yaw,kuan=.17,T=0,li=.3,face,top=99,...more}){const f=[Math.sin(yaw),Math.cos(yaw)],rt=[Math.cos(yaw),-Math.sin(yaw)],sc=r.o.scale,y=y0+s;
  const lun=(h,ph)=>{const c=(y+h-y0)/(dang*2)+ph,i=Math.floor(c),k=c-i,u=ss(.5,1,k);return{y:Math.min(top,y0+Math.round((i-ph)*2)/2*dang*2+u*dang*2),q:Math.sin(u*Math.PI),u}};                     // 一半时间抓着，一半时间换到上面第二档
  const pt=(sd,h,ph,o)=>{const a=lun(h,ph),v=[X+rt[0]*sd*kuan-f[0]*a.q*o,a.y,Z+rt[1]*sd*kuan-f[1]*a.q*o];v.kong=a.u>.02&&a.u<.98;return v};
  const Zh=[pt(1,1.22*sc,0,.12),pt(-1,1.22*sc,.5,.12)],sw=Math.sin(s/(dang*2)*Math.PI*2);r.at(X-f[0]*li*sc,Z-f[1]*li*sc,yaw,y);
  return r.set({hip:[.045*sw,D.hip-.06,.03],...shen('爬梯子',s*3+1,{lean:.02,side:-.07*sw,twist:.1*sw},.8),pole:[[.9,-.5,-.3],[-.9,-.5,-.3]],knee:[[.5,.2,1],[-.5,.2,1]],head:[.1*sw,-.38,-.06*sw],di:0,zhua:Zh,kong:Zh.map(v=>v.kong),cai:[pt(1,.02,.5,.1),pt(-1,.02,0,.1)].map(q=>[q[0]-f[0]*.05,q[1],q[2]-f[1]*.05]),face,...more},T)}
/* 拽人上来：shang 上面的人、xia 下面的人。k 0→1：伸手够 → 抓住 → 往后仰着拽 → 下面那人踩上台面、两人面对面站住，中间留一臂。
   bian:[X,Y,Z] 台沿那一点；yaw 上面的人面朝外的方向；xiaY 下面那人脚底高度；jiao 下面那人脚能蹬的点 [[..],[..]]（没有就蹬台沿下面 .45 米） */
export function zhuai(shang,xia,{bian,yaw,xiaY,k,T=0,jiao,f1,f2}){const f=[Math.sin(yaw),Math.cos(yaw)],rt=[Math.cos(yaw),-Math.sin(yaw)],[X,Y,Z]=bian,S=(a,b)=>ss(a,b,k),w=(d,s,y)=>[X+f[0]*d+rt[0]*s,y,Z+f[1]*d+rt[1]*s];
  const g=S(.3,.72),st=S(.7,.92),pullback=S(.28,.6)*(1-S(.8,1));
  // 手握在一起的那一点：先在台沿外面低处，越拽越高、越往里
  const H=at3(at3(w(.4,0,lerp((xiaY+Y+1.3)/2,Y+.14,S(.05,.3))),w(.16,0,Y+.86),g),w(-.34,0,Y+.92),st);
  const back=lerp(.26,.74,S(.25,.8)),p1=w(-back,0,Y);shang.at(p1[0],p1[2],yaw,Y);
  const reach=1-S(.3,.6),hd=[H[0]-f[0]*.03,H[1]+.02,H[2]-f[1]*.03];
  shang.set({hip:[0,lerp(D.hip-.02,.5,reach)-.16*pullback,lerp(0,-.1,reach)-.14*pullback],...shen('拽人',k*DT('拽人'),{lean:lerp(.0,.5,reach)-.34*pullback,twist:-.1*reach},.5),foot:[[.15,0,.17],[-.15,0,-.16]],knee:[[.3,.2,1],[-.3,.2,1]],toe:[.3,-.35],di:0,kong:[k<.3,k<.3],zhua:[k>.2&&st<.98?[H[0]-f[0]*.05+rt[0]*.03,H[1]+.07,H[2]-f[1]*.05+rt[1]*.03]:null,st<.98?hd:null],hand:[[.22,.9,.25],[-.2,.8,.2]],head:[0,.25*reach-.1*pullback,0],face:f1},T);
  const d2=lerp(lerp(.78,.44,g),-.0,st),y2=lerp(lerp(xiaY,Y-.42,S(.1,.48)),Y,st),p2=w(d2,0,y2);xia.at(p2[0],p2[2],yaw+Math.PI,y2);
  const wall=jiao||[w(.06,-.1,Y-.34),w(.06,.1,Y-.56)];const cai=g<.08?[null,null]:st<.25?[wall[0],wall[1]]:st<.7?[w(-.04,-.1,Y),wall[1]]:[null,null];
  xia.set({di:g<.08||st>.7?undefined:0,hip:[0,D.hip-.02-.14*S(.3,.5)*(1-st),0],...shen('被拽',k*DT('被拽'),{lean:lerp(.02,.16,g)*(1-st)},.4),foot:[[.09,0,.05],[-.09,0,-.03]],knee:[[.35,.3,1],[-.35,.3,1]],kong:[k<.3,0],zhua:[st<.98?[H[0]+f[0]*.03,H[1]-.02,H[2]+f[1]*.03]:null,null],hand:[[.2,.8,.15],g<.1?[-.2,.9,.25]:[-.24,1.2,.3]],head:[0,-.4*(1-st),0],face:f2},T)}
/* 人群让开：给一堆 [x,z]，互相挤开到至少 min 米，顺序不变；qiang:[[x0,z0,x1,z1],...] 是不能进去的方块（车、桌子） */
export function rang(ps,min=.5,qiang=[]){const Q=ps.map(p=>[...p]);for(let k=0;k<24;k++){for(let i=0;i<Q.length;i++)for(let j=i+1;j<Q.length;j++){let dx=Q[j][0]-Q[i][0],dz=Q[j][1]-Q[i][1],L=Math.hypot(dx,dz);if(L>=min)continue;if(L<1e-4){dx=Math.cos(i*2.4+j);dz=Math.sin(i*2.4+j);L=1}const m=(min-Math.min(L,min))/2*.9;Q[i][0]-=dx/L*m;Q[i][1]-=dz/L*m;Q[j][0]+=dx/L*m;Q[j][1]+=dz/L*m}
    for(const q of Q)for(const[a,b,c,d]of qiang){const g=.24;if(q[0]>a-g&&q[0]<c+g&&q[1]>b-g&&q[1]<d+g){const e=[q[0]-a+g,c+g-q[0],q[1]-b+g,d+g-q[1]],i=e.indexOf(Math.min(...e));q[i>1?1:0]+=(i%2?1:-1)*e[i]}}}return Q}
/* 带劲的关键帧：每次换姿势前先往反方向收一下（蓄力），冲过头，再落回来。ks=[[秒,姿势,过渡秒],...]，jin 劲头 0~1.5 */
export function jin(t,ks,k=1){let p=ks[0][1];for(let i=1;i<ks.length;i++){const[t0,q,d=.24]=ks[i],xu=Math.min(.16,d*.7),x=t-t0;if(x<-xu)break;let u;if(x<0)u=-.16*k*Math.sin((x+xu)/xu*Math.PI/2);else if(x<d){const a=x/d,b=a*a*(3-2*a);u=lerp(-.16*k,1+.13*k,b)}else u=1+.13*k*Math.exp(-(x-d)*9)*Math.cos((x-d)*13);const A=p.foot,B=q.foot;p=mixU(p,q,u);if(A&&B)p.foot=A.map((v,i)=>v.map((w,j)=>lerp(w,B[i][j]??0,clamp(x/d))));if(A&&B&&x>0&&x<d)p={...p,foot:p.foot.map((v,i)=>{const m=Math.hypot(A[i][0]-B[i][0],A[i][2]-B[i][2]);return m<.04?v:[v[0],v[1]+Math.sin(x/d*Math.PI)*Math.min(.11,m*.45),v[2],v[3]||0]})}}return p}
const mixU=(a,b,k)=>{const o={...a};for(const n in b){const x=a[n],y=b[n];o[n]=typeof y=='number'&&typeof x=='number'?lerp(x,y,k):Array.isArray(y)&&Array.isArray(x)&&typeof y[0]=='number'?y.map((v,i)=>lerp(x[i]??v,v,k)):Array.isArray(y)&&Array.isArray(x)&&Array.isArray(y[0])&&x.every(Array.isArray)?y.map((v,i)=>v.map((w,j)=>lerp(x[i][j]??w,w,k))):k<.5&&x!==undefined?x:y}return o};

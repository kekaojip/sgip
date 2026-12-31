// 示范片：24 秒，四个场景，走、听、搏斗、受惊都有。新片照着这个另写一份，故事别沿用。
import {Ren,P,D as K} from '/engine/ren.js';import {Shou} from '/engine/shou.js';import D from '/engine/daoju.js';import * as C from '/engine/changjing.js';import {Chen} from '/engine/texiao.js';
import {mix,keys,ss,lerp,hit,out,wob,V} from '/engine/core.js';
let a,b,c,z,gun,deng,gai,chen,gt;
const heng=t=>[[gun,{two:1}]];
export default{W:1920,H:1080,fps:24,duration:24,
 zimu:[[.3,2.0,'外头三天没动静了'],[3.1,4.9,'可铁门刚才响了一下'],[5.7,7.7,'俩人顺着砖道往上摸'],[8.5,10.3,'井盖顶开一条缝'],[10.8,12.7,'墙根底下站着一个'],[13.1,14.4,'闻着味就过来了'],[17.0,19.4,'回屋一数 罐头还剩四十一个'],[20.4,21.7,'那扇门 又响了']],
 build(st){st.set('dibao',C.dibao());st.set('zhuandao',C.zhuandao());st.set('yedi',C.yedi({gai:0}));
  a=st.add(new Ren({hair:'suifa',top:'yurong',color:0xb5562f,pants:0x2c3142,weijin:0x5a6b4a,seed:1}));b=st.add(new Ren({hair:'mawei',top:'dayi',color:0x4a5f40,pants:0x34303a,hujian:1,scale:.95,seed:2}));
  c=st.add(new Shou({kind:'mao',color:0xc07a35,belly:0xeadcc0,collar:0x2f6b8f}));z=st.add(new Ren({jiangshi:1,hair:'juan',top:'chenshan',color:0x8b93a3,pants:0x3a3632,zang:4,seed:5}));
  gun=D.qiaogun();deng=D.shoudian();gt=D.guantou('红烧肉');gai=st.add(D.tiegai(.62));chen=st.add(new Chen())},
 shots:[
 // 1 地堡双人中景，慢推
 {t0:0,t1:2.7,set:'dibao',fadeIn:.4,cam:{p:[.05,1.3,1.55],p2:[0,1.28,1.25],l:[.02,1.08,-1.5],fov:41},go(t,k,st,T){a.na(...heng()).at(-.42,-.6,.42).set({...P.duan(T),head:[.12,.02,0],face:{brow:'chou',mouth:'ping',talk:t>.3&&t<1.7}},T);
   b.na().at(.56,-1.05,-.45).set({...P.zhan(T,2),head:[-.1,0,0],face:{brow:'ping',mouth:'ping'}},T);c.at(.98,.02,-.7).set({pose:'zuo',head:[-.2,-.15,0]},T)}},
 // 2 特写：门响，转头
 {t0:2.7,t1:5.2,set:'dibao',cam:{p:[-.05,1.42,.75],p2:[-.08,1.43,.62],l:[-.3,1.36,-1],fov:40},go(t,k,st,T){const h=ss(.32,.5,t);a.at(-.42,-.6,.35).set({...P.duan(T),head:[lerp(.1,-.75,h),lerp(.02,-.08,h),0],face:h<.5?{brow:'ping'}:{brow:'jing',mouth:t<1.1?'o':'lang',han:t>1?1:0,look:[-.6,0]}},T);
   b.at(.6,-1.35,-.3).set({...P.zhan(T,2),head:[lerp(0,-.7,ss(.4,.62,t)),0,0],face:{brow:t>.5?'jing':'ping',mouth:t>.5?'o':'ping'}},T);st.shake=.006*Math.exp(-Math.max(0,t-.28)*9)*(t>.28)}},
 // 3 砖道：朝镜头走
 {t0:5.2,t1:8.1,set:'zhuandao',cam:{p:[.1,1.32,.62],l:[.06,1.2,-1.5],fov:42},go(t,k,st,T){const s=t*.62;a.na([deng,{hand:1,dir:[.05,.12,1]}]).at(-.13,-2.35+s,.03).set({...mix(P.zou(s,{v:1}),{hand:[P.zou(s).hand[0],[-.14,1.05,.36]]},1),head:[.12*wob(t,.4),.03,0],face:{brow:'ping',mouth:'ping'}},T);
   b.at(.3,-3.05+s,-.06).set({...P.zou(s+.33,{v:1}),head:[.2*wob(t,.5,1),0,0],face:{brow:'chou',mouth:'lang',han:1}},T)}},
 // 4 井口：盖子挪开，两个脑袋冒出来
 {t0:8.1,t1:10.5,set:'yedi',cam:{p:[-.95,.95,1.15],p2:[-1.0,.98,1.0],l:[-1.72,.62,-1.15],fov:40},go(t,k,st,T){const m=ss(.12,.7,t),j=t<.7?Math.sin(t*46)*.006*(t>.2):0;gai.position.set(-1.75+m*.82,.505+j+.05*Math.sin(m*3.14)-m*.0,-1.15-m*.42);gai.rotation.set(0,m*.5,-m*.16);gai.position.y-=m*.05;st.show(gai);
   const u=ss(.5,.85,t),q=ss(.85,1.2,t);a.na().at(-1.93,-1.1,.55,lerp(-1.75,-.83,u)).set({...P.zhan(T),head:[lerp(-.6,.55,ss(1.1,1.45,t)),-.05,0],face:{brow:'jing',mouth:'ping'}},T);b.at(-1.5,-1.02,.45,lerp(-1.75,-.8,q)).set({...P.zhan(T,2),head:[lerp(.2,.5,ss(1.7,2,t)),-.08,0],face:{brow:'chou',mouth:'o'}},T)}},
 // 5 过肩：丧尸站着，慢慢回头
 {t0:10.5,t1:12.9,set:'yedi',cam:{p:[-.95,1.62,2.3],p2:[-.85,1.6,2.05],l:[1.05,.98,-1.7],fov:36},go(t,k,st,T){const h=ss(1.15,1.6,t);a.na(...heng()).at(-.78,.95,2.5).set({...P.duan(T),head:[.05,0,0],face:{brow:'nu'}},T);z.at(1.7,-2.0,lerp(2.9,-.75,h)).set({...P.shi(.1+h*.15,T),head:[lerp(0,.1,h),-.05,.25+.05*wob(T,1.4)]},T);b.at(-.02,-.3,2.5).set({...P.dun(T),face:{}},T)}},
 // 6 扑过来，一棍砸倒
 {t0:12.9,t1:16.6,set:'yedi',cam:{p:[.3,1.12,3.2],p2:[.25,1.1,2.8],l:[.22,.86,-.6],fov:39},go(t,k,st,T){const s=lerp(0,1.75,hit(0,1.75,t)*.6+ss(0,1.75,t)*.4),q=1.62,f=ss(q,q+.42,t),bo=t>q?Math.abs(Math.sin((t-q-.42)*9))*Math.exp(-(t-q)*5)*.12:0;
   const J={...P.duan(T),...P.ju()},I=P.pi();a.na(...heng()).at(-.74,-.45,1.35).set({...keys(t,[[0,{...P.duan(T),twist:0,foot:[[.1,0,.1],[-.1,0,-.1]]}],[1.0,{...J,hip:[0,K.hip-.03,-.04]},.35],[1.5,{...I,twist:0},.14],[2.3,{...P.duan(T),twist:0,pole:P.duan().pole,foot:[[.1,0,.1],[-.1,0,-.1]]},.5]]),face:t<q?{brow:'nu',mouth:t>1?'ya':'ping'}:t<2.7?{brow:'nu',mouth:'da'}:{brow:'chou',mouth:'a',han:1}},T);
   const Z={...P.shi(s*1.7,T),lean:.3};if(t<q)z.at(1.9-s,-.45,-1.5).set(Z,T);else{z.at(.15+out(q,q+.5,t)*.42,-.45,-1.5,.115*f+bo).set({...mix(Z,{...P.tang(),head:[.5,-.1,0]},f),lie:-Math.PI/2*hit(q-.06,q+.42,t),face:{eye:t>q+.4?'jin':'kong',brow:'chou',mouth:'ya'}},T)}
   chen.at(1.05,0,-.4).set(t-q-.4);st.shake=.03*Math.exp(-Math.abs(t-q)*12)*(t>q-.02)+.022*Math.exp(-Math.max(0,t-q-.4)*10)*(t>q+.4);b.at(-1.4,-.2,1.2).set({...P.dou(P.zhan(T,2),T,t<q?.01:0),hand:[[.09,1.12,.17],[-.09,1.12,.17]],face:t<q?{eye:'deng',brow:'jing',mouth:'da'}:{brow:'jing',mouth:'o'}},T)}},
 // 7 地堡：蹲着数罐头，猫凑过来
 {t0:16.6,t1:19.7,set:'dibao',cam:{p:[-.25,.95,1.0],p2:[-.18,.93,.8],l:[.38,.66,-1.45],fov:42},go(t,k,st,T){b.na([gt,{hand:1,dir:[0,1,0]}]).at(.62,-1.35,.42).set({...P.gui(T),hand:[[.16,.5,.3],mix([-.12,.62,.36],[-.12,.86,.34],1)&&[-.1,lerp(.6,.88,ss(.3,.8,t)),.36]],head:[-.1,lerp(.25,.05,ss(.3,.8,t)),0],face:{brow:'chou',mouth:'ping',talk:t>.5&&t<2.6}},T);a.na(...heng()).at(-.12,-2.0,.5).set({...P.duan(T),head:[.35,.12,0],face:{brow:'chou',mouth:'bie'}},T);
   const s=Math.min(.62,t*.42);c.at(-.78+s*.9,-.55-s*.55,2.1).set({pose:t<1.48?'zou':'zuo',dist:s,v:1,head:[.1,-.25,0]},T)}},
 // 8 门又响：灯闪，三个一起扭头
 {t0:19.7,t1:24,set:'dibao',fadeOut:.5,light:{},cam:{p:[.0,1.22,1.5],p2:[.0,1.2,1.02],l:[.0,1.02,-1.5],fov:42},go(t,k,st,T){const h=ss(.75,.93,t),f=t>.65&&t<1.25?(Math.floor(t*17)%3?1:.32):1;st.cur.light={deng:f,ren:f,ding:f};const h2=ss(.82,1.02,t);
   a.na(...heng()).at(-.55,-.8,lerp(.4,.5,h)).set({...P.dou({...P.duan(T),head:[lerp(.3,1.9,0)*1-h*1.35,-.04*h,0],face:h<.5?{brow:'chou',mouth:'ping'}:{eye:'deng',brow:'jing',mouth:'lang',han:1}},T,t>1.3?.006:0)},T);b.na().at(.5,-1.1,lerp(-.4,-.45,h2)).set({...P.zhan(T,2),hand:t>1.2?[[.09,1.1,.17],[-.09,1.1,.17]]:[[.2,.74,.04],[-.2,.74,.04]],head:[-h2*.5,0,0],face:h2<.5?{brow:'chou',mouth:'talk',talk:t<.5}:{eye:'deng',brow:'jing',mouth:'o'}},T);
   c.at(-.02,-1.95,lerp(.5,2.6,h2)).set({pose:t>.95?'gong':'zuo',ear:t>.95?-1:1,deng:1},T);st.shake=.012*Math.exp(-Math.max(0,t-.65)*8)*(t>.65)+.014*Math.exp(-Math.max(0,t-2.3)*8)*(t>2.3)+.016*Math.exp(-Math.max(0,t-2.75)*8)*(t>2.75)}}]};

// 小人系统：主角和群演同一套模型，全部合批画。每帧 begin() → put(...)×N → end()
import * as THREE from 'three';
import {rng,lerp,clamp} from './core.js';
const V=THREE.Vector3,M=THREE.Matrix4;
export const D={thigh:.44,shin:.41,foot:.085,torso:.52,sh:.205,ua:.285,fa:.25,hip:.095};
const lathe=(pts,sx=1,sz=1,seg=12)=>{const g=new THREE.LatheGeometry(pts.map(p=>new THREE.Vector2(p[0],p[1])),seg);g.scale(sx,1,sz);g.computeVertexNormals();return g};
const limb=(l,a,b)=>lathe([[0,-l-b*.7],[b*.75,-l-b*.4],[b,-l],[(a+b)/2*1.04,-l*.5],[a,-.02],[a*.8,a*.6],[0,a*.85]].reverse().reverse());
const merge=gs=>{const pos=[],nor=[],uv=[],idx=[];let o=0;for(const g of gs){const p=g.attributes.position,n=g.attributes.normal,u=g.attributes.uv;for(let i=0;i<p.count;i++){pos.push(p.getX(i),p.getY(i),p.getZ(i));nor.push(n.getX(i),n.getY(i),n.getZ(i));uv.push(u?u.getX(i):0,u?u.getY(i):0)}
  if(g.index)for(let i=0;i<g.index.count;i++)idx.push(g.index.getX(i)+o);else for(let i=0;i<p.count;i++)idx.push(i+o);o+=p.count}
  const r=new THREE.BufferGeometry();r.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));r.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3));r.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));r.setIndex(idx);return r};
export {merge};
const sph=(r,x=0,y=0,z=0,sx=1,sy=1,sz=1,w=12,h=9)=>{const g=new THREE.SphereGeometry(r,w,h);g.scale(sx,sy,sz);g.translate(x,y,z);return g};
const box=(w,h,d,x=0,y=0,z=0)=>{const g=new THREE.BoxGeometry(w,h,d);g.translate(x,y,z);return g};
function geoms(){
  const hairCap=(()=>{const g=new THREE.SphereGeometry(.131,16,11,0,Math.PI*2,0,Math.PI*.52);const p=g.attributes.position;for(let i=0;i<p.count;i++){const a=Math.atan2(p.getZ(i),p.getX(i)),k=1+.028*Math.sin(a*5+1)+.02*Math.sin(a*9);p.setXYZ(i,p.getX(i)*k,p.getY(i),p.getZ(i)*k)}g.computeVertexNormals();g.rotateX(-.62);g.scale(.99,1.08,1.07);g.translate(0,.162,-.012);return g})();
  return{
    pelvis:lathe([[0,-.1],[.1,-.09],[.155,-.02],[.158,.05],[.14,.12],[0,.13]],1.05,.76),
    torso:lathe([[0,-.03],[.15,-.02],[.158,.05],[.15,.2],[.178,.34],[.185,.42],[.13,.495],[.06,.53],[0,.535]],1.12,.7,16),
    collar:lathe([[.075,.485],[.088,.51],[.07,.55],[.055,.53]],1,.95),
    head:merge([lathe([[0,-.03],[.052,-.03],[.05,.07],[0,.08]]),sph(.125,0,.155,.004,.96,1.1,1.02,14,11),sph(.02,0,.145,.132,.8,1.1,1,6,5),sph(.024,.122,.15,-.005,.5,1,.8,6,5),sph(.024,-.122,.15,-.005,.5,1,.8,6,5)]),
    eyes:merge([sph(.0105,.043,.17,.12,1,1.25,.6,6,5),sph(.0105,-.043,.17,.12,1,1.25,.6,6,5),box(.03,.005,.008,.044,.198,.117),box(.03,.005,.008,-.044,.198,.117)]),
    hair:hairCap,
    bun:merge([hairCap.clone(),sph(.058,0,.19,-.15),sph(.122,0,.125,-.045,1,1,.74)]),
    cap:merge([lathe([[.15,.17],[.155,.2],[.14,.27],[.08,.305],[0,.31]],1,1.06),(()=>{const g=new THREE.CylinderGeometry(.13,.13,.014,14,1,false,-Math.PI/2,Math.PI);g.scale(1,1,1.05);g.translate(0,.185,.085);return g})()]),
    strawhat:lathe([[.31,.2],[.3,.215],[.14,.25],[.13,.33],[.06,.36],[0,.36]]),
    uarm:limb(D.ua,.062,.05),farm:limb(D.fa,.05,.036),hand:sph(.043,0,-.05,0,.75,1.25,.95,8,6),
    thigh:limb(D.thigh,.092,.068),shin:limb(D.shin,.068,.052),
    shoe:merge([sph(.075,0,-.038,.055,.72,.62,1.75,10,6),box(.1,.022,.25,0,-.075,.055)]),
    pack:merge([sph(.17,0,.27,-.2,.95,1.15,.62),box(.2,.13,.05,0,.2,-.31),box(.03,.36,.02,.1,.3,.13),box(.03,.36,.02,-.1,.3,.13)]),
    apron:merge([box(.27,.34,.02,0,.2,.135),box(.31,.26,.02,0,-.08,.14)]),
    snowH:merge([sph(.128,0,.215,-.012,1.02,.62,1.06,14,8),sph(.05,.05,.27,.02,1.3,.6,1.2,8,6)]),
    snowS:merge([sph(.075,.155,.455,-.005,1.25,.42,1.05,10,6),sph(.075,-.155,.455,-.005,1.25,.42,1.05,10,6),sph(.07,.02,.47,-.075,1.7,.4,.8,10,6)]),
    soot:(()=>{const g=new THREE.SphereGeometry(.1265,56,42).toNonIndexed();g.scale(.96,1.1,1.02);const p=g.attributes.position,n=g.attributes.normal,o=[],q=[],N=(x,y,z)=>Math.sin(x*31+y*17+1.3)*Math.sin(y*37-z*23+.4)+.6*Math.sin(z*61+x*43)*Math.sin(y*71+x*29)+.35*Math.sin(x*131+z*97)*Math.sin(y*149);for(let i=0;i<p.count;i+=3){let x=0,y=0,z=0;for(let k=0;k<3;k++){x+=p.getX(i+k)/3;y+=p.getY(i+k)/3;z+=p.getZ(i+k)/3}const eye=Math.min(Math.hypot(x-.045,y-.012),Math.hypot(x+.045,y-.012));if(N(x,y,z)+(y<-.03?.12:0)>.3&&(z<0||eye>.03))for(let k=0;k<3;k++){o.push(p.getX(i+k),p.getY(i+k)+.155,p.getZ(i+k)+.004);q.push(n.getX(i+k),n.getY(i+k),n.getZ(i+k))}}const r=new THREE.BufferGeometry();r.setAttribute('position',new THREE.Float32BufferAttribute(o,3));r.setAttribute('normal',new THREE.Float32BufferAttribute(q,3));r.setAttribute('uv',new THREE.Float32BufferAttribute(new Float32Array(o.length/3*2),2));return r})(),
    wound:merge([sph(.034,-.118,.222,.012,.42,1.15,1,8,6),sph(.022,-.112,.248,.034,.42,1,1,7,5),sph(.02,-.121,.196,-.018,.42,1,1,7,5)]),
    bandage:(()=>{const g=new THREE.TorusGeometry(.128,.03,8,26);g.scale(1,1.02,1.25);g.rotateX(Math.PI/2+.12);g.translate(0,.222,.002);return g})(),
    hem:lathe([[.150,.19],[.168,.13],[.178,.05],[.186,-.07],[.200,-.19],[.196,-.215],[.186,-.21],[.16,-.05]].reverse(),1.08,.86,22),
    skirt:lathe([[.12,.14],[.165,.04],[.225,-.35],[.30,-.82],[.285,-.83],[.2,-.4],[.12,.0]].reverse(),1,.95,18),
    hood:merge([sph(.148,0,.165,-.022,1,1.12,1.02,14,10),lathe([[.075,.0],[.13,-.03],[.2,-.12],[.19,-.14],[.1,-.05]].reverse(),1.1,.85,14)]),
    leather:lathe([[.185,.185],[.18,.2],[.14,.215],[.132,.29],[.075,.325],[0,.33]],1,1.08,16),
    band:lathe([[.062,-.17],[.068,-.165],[.066,-.09],[.06,-.085]]),
    basket:merge([lathe([[0,-.42],[.1,-.42],[.14,-.27],[.132,-.27],[.095,-.4],[0,-.4]],1.25,.85),(()=>{const g=new THREE.TorusGeometry(.14,.009,5,14,Math.PI);g.scale(1.2,1.45,1);g.translate(0,-.27,0);return g})()]),
  };
}
export const REST={lean:0,side:0,twist:0,head:0,turn:0,tilt:0,aL:[0,.12,.15],aR:[0,.12,.15],lL:[0,.04,.02],lR:[0,.04,.02],up:0,roll:0,pitch:0};
export const pose=o=>({...REST,...o});
export const mix=(a,b,k)=>{const o={};for(const q in REST){const x=a[q]??REST[q],y=b[q]??REST[q];o[q]=Array.isArray(x)?x.map((v,i)=>lerp(v,y[i],k)):lerp(x,y,k)}return o};
const S=Math.sin,C=Math.cos;
// 动作库。ph=步相(弧度)=路程*2π/一个完整步幅；a 数组=[往前摆, 往外张, 弯曲]
export const P={
  stand:(t,s=0)=>pose({lean:.02+S(t*1.1+s)*.012,head:.05+S(t*.7+s*3)*.06,turn:S(t*.45+s*5)*.45,aL:[.03+S(t+s)*.03,.1,.18],aR:[.03-S(t+s)*.03,.1,.18]}),
  look:(t,s=0)=>pose({lean:.5,head:.25,turn:S(t*1.3+s)*.2,aL:[.75,.12,.6],aR:[.55,.16,.5],lL:[.1,.05,.18],lR:[.08,.05,.18]}),
  walk:ph=>pose({lean:.05,twist:S(ph)*.09,aL:[-S(ph)*.48,.09,.28],aR:[S(ph)*.48,.09,.28],lL:[S(ph)*.5,.02,Math.max(0,C(ph))*.85+.06],lR:[-S(ph)*.5,.02,Math.max(0,-C(ph))*.85+.06]}),
  run:ph=>pose({lean:.33,twist:S(ph)*.2,head:-.22,aL:[-S(ph)*1.15,.14,1.45],aR:[S(ph)*1.15,.14,1.45],lL:[.18+S(ph)*.92,.02,.28+Math.max(0,C(ph))*1.5],lR:[.18-S(ph)*.92,.02,.28+Math.max(0,-C(ph))*1.5],up:Math.abs(C(ph))*.06}),
  scare:(t,ph)=>{const r=P.run(ph);r.aL=[2.5+S(t*17)*.25,.3,.5];r.aR=[2.5+C(t*15)*.25,.3,.5];r.lean=.18;return r},
  stiff:(ph,s=0)=>{const r=P.run(ph);r.lean=.5;r.side=S(ph+s)*.13;r.tilt=S(s*7)*.4;r.aL=[1.75+S(ph*2+s)*.16,.05,.22];r.aR=[1.45-S(ph*2+s)*.16,.05,.4];r.lR[2]*=.5;return r},   // 不对劲的人：手往前伸、歪头、拖腿
  back:()=>pose({pitch:-1.53,aL:[.1,.55,.2],aR:[.25,.4,.5],lL:[.06,.16,.12],lR:[.12,.12,.4]}),  // 仰躺
  prone:()=>pose({pitch:1.5,head:-.25,turn:.6,aL:[2.5,.35,.6],aR:[.5,.5,.8],lL:[-.05,.14,.1],lR:[0,.14,.5]}),
  kneel:()=>pose({lean:.7,head:.2,aL:[.9,.1,.5],aR:[.9,.1,.5],lL:[1.35,.12,2.35],lR:[-.12,.1,1.5]}),
  sit:()=>pose({lean:.08,lL:[1.45,.08,1.45],lR:[1.45,.08,1.45],aL:[.6,.05,.7],aR:[.6,.05,.7]}),
  cower:t=>pose({lean:.95,head:.4,aL:[2.3,.1,2],aR:[2.3,.1,2],lL:[1.5+S(t*22)*.02,.1,2.3],lR:[1.45,.1,2.3]}),
  lunge:()=>pose({lean:1.05,head:-.6,aL:[2.1,.12,.12],aR:[2.05,.12,.12],lL:[-.75,.05,.3],lR:[.35,.05,.9]}),
  reach:ph=>{const r=P.run(ph);r.aR=[1.75,.05,.08];return r},
};
export const STRIDE={walk:1.45,run:2.9};
export const phase=(dist,kind='run')=>dist*Math.PI*2/STRIDE[kind];
const SKIN=['#e2b08c','#d9a27c','#cf9670','#e8bd9c','#c78c66'],HAIR=['#17130f','#211a15','#1b1918','#3a3633'];
export const DULL=['#4a5a6e','#5b6470','#6a6257','#77705f','#3d4654','#8b8c86','#c9c6ba','#58684f','#7a5a4c','#97a0a3','#494744','#b3a58c'];
export const PANTS=['#2a2d35','#353a45','#3b3833','#4b4a45','#23262e'];
// 群演长相：按编号固定，衣服灰暗，让主角的亮色跳出来
export function look(i,o={}){const r=rng(i*7919+13),k=a=>a[r()*a.length|0],w=r();
  return{shirt:k(DULL),pants:k(PANTS),skin:k(SKIN),hair:k(HAIR),shoe:'#1c1a19',size:.93+r()*.12,wide:.94+r()*.16,sleeve:r()<.6,style:w<.3?'bun':w<.42?'cap':w<.5?'strawhat':'hair',hat:k(['#3d4a3c','#4a4d55','#c9ab6a']),item:r()<.16?'basket':null,...o}}
const cols=new Map();const col=c=>{let v=cols.get(c);if(!v)cols.set(c,v=new THREE.Color(c));return v};
export class People{
  constructor(scene,cap=420,bump){
    this.m={};this.n={};const g=geoms();
    const mat=new THREE.MeshStandardMaterial({roughness:.82,bumpMap:bump||null,bumpScale:1.2}),skin=new THREE.MeshStandardMaterial({roughness:.6});
    for(const k in g){const two=/uarm|farm|hand|thigh|shin|shoe/.test(k)?2:1;
      const im=new THREE.InstancedMesh(g[k],/head|hand/.test(k)?skin:mat,cap*two);im.castShadow=im.receiveShadow=true;im.frustumCulled=false;im.count=0;
      im.setColorAt(0,col('#fff'));scene.add(im);this.m[k]=im;this.n[k]=0}
    const dg=new THREE.CircleGeometry(1,16);dg.rotateX(-Math.PI/2);
    const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),gr=x.createRadialGradient(32,32,2,32,32,32);gr.addColorStop(0,'rgba(20,16,18,.62)');gr.addColorStop(1,'rgba(20,16,18,0)');x.fillStyle=gr;x.fillRect(0,0,64,64);
    this.blob=new THREE.InstancedMesh(dg,new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(c),transparent:true,depthWrite:false}),cap);this.blob.frustumCulled=false;scene.add(this.blob);
  }
  begin(){for(const k in this.n)this.n[k]=0;this.b=0}
  add(k,mat,c){const i=this.n[k]++,m=this.m[k];if(i>=m.instanceMatrix.count)throw Error('小人超量，把 cap 调大: '+k);m.setMatrixAt(i,mat);m.setColorAt(i,col(c))}
  end(){for(const k in this.m){const m=this.m[k];m.count=this.n[k];m.instanceMatrix.needsUpdate=true;if(m.instanceColor)m.instanceColor.needsUpdate=true}this.blob.count=this.b;this.blob.instanceMatrix.needsUpdate=true}
  // at={x,y,z,yaw}；ik={hL,hR,fL,fR:[x,y,z]} 用世界坐标，手脚直接够到那个点；ground=false 时 y 就是胯的高度(骑车、坐)
  put(l,p,at,ik={},ground=true){
    const s=l.size||1,w=l.wide||1;
    if(l.skirt&&!p.pitch&&Math.max(Math.abs(p.lL[0]),Math.abs(p.lR[0]))<1.3){const q=g=>[.34*Math.tanh(g[0]/.34),g[1],.45*Math.tanh(g[2]/.45)];p={...p,lL:q(p.lL),lR:q(p.lR)}}
    const reach=q=>D.thigh*C(q[0])*C(q[1])+D.shin*C(q[0]-q[2])+D.foot;
    let hy=ground?(p.pitch?lerp(Math.max(reach(p.lL),reach(p.lR)),.15,clamp(Math.abs(p.pitch)/1.5)):Math.max(reach(p.lL),reach(p.lR)))+p.up:0;
    const R=new M().makeTranslation(at.x,(at.y||0),at.z).multiply(new M().makeRotationY(at.yaw||0)).multiply(new M().makeScale(s,s,s)).multiply(new M().makeTranslation(0,hy,0)).multiply(new M().makeRotationZ(p.roll)).multiply(new M().makeRotationX(p.pitch));
    const pel=R.clone().multiply(new M().makeRotationX(p.lean*.3));
    this.add('pelvis',pel.clone().scale(new V(w,1,w)),l.pants);
    if(l.hem){const a=p.lL[0],b=p.lR[0],hi=Math.max(a,b),lo=Math.min(a,b);if(hi<1.3)this.add('hem',pel.clone().multiply(new M().makeRotationX(-(hi+lo)*.16+p.lean*.42+(p.flap||0))).scale(new V(w,1,w*(1+Math.min(.45,(hi-lo)*.32)))),l.shirt)}
    if(l.skirt)this.add('skirt',pel.clone().scale(new V(w,1,w)),l.skirt);
    const tor=pel.clone().multiply(new M().makeTranslation(0,.1,0)).multiply(new M().makeRotationFromEuler(new THREE.Euler(p.lean*.7,p.twist,p.side)));
    const tw=tor.clone().scale(new V(w,1,w));
    this.add('torso',tw,l.shirt);this.add('collar',tor,l.collar||l.shirt);
    if(l.item==='pack')this.add('pack',tw,l.pack||'#3f8f3a');if(l.apron)this.add('apron',tw,l.apron);
    const hd=tor.clone().multiply(new M().makeTranslation(0,D.torso,0)).multiply(new M().makeRotationFromEuler(new THREE.Euler(p.head,p.turn,p.tilt,'YXZ'))).scale(new V(1.08,1.08,1.08));
    if(l.snow){this.add('snowH',hd,'#eef3f8');this.add('snowS',tw,'#eef3f8')}if(l.soot)this.add('soot',hd,l.soot);if(l.wound)this.add('wound',hd,'#4a1512');if(l.bandage)this.add('bandage',hd,'#efeade');this.add('head',hd,l.skin);this.add('eyes',hd,'#15110f');
    if(l.style==='hood'){const f=hd.clone();this.add('hood',f.multiply(new M().makeTranslation(0,.0,-.028)),l.hat||'#17161a')}else if(l.style==='cap'||l.style==='strawhat'||l.style==='leather'){this.add('hair',hd,l.hair);this.add(l.style,hd,l.hat||'#555')}else this.add(l.style||'hair',hd,l.hair);
    for(const [q,sg] of [['L',1],['R',-1]]){
      const a=p['a'+q],sh=tor.clone().multiply(new M().makeTranslation(sg*D.sh*w,.42,0));
      let u,f,h;
      if(ik['h'+q]){[u,f]=this.solve(sh,ik['h'+q],D.ua,D.fa+.05,s,new V(sg*.5,-.6,-.8).transformDirection(R))}
      else{u=sh.multiply(new M().makeRotationZ(sg*a[1])).multiply(new M().makeRotationX(-a[0]));f=u.clone().multiply(new M().makeTranslation(0,-D.ua,0)).multiply(new M().makeRotationX(-a[2]))}
      h=f.clone().multiply(new M().makeTranslation(0,-D.fa,0));
      this.add('uarm',u,l.shirt);const sk=l['skin'+q]||l.skin,sv=l['sleeve'+q]??l.sleeve;this.add('farm',f,sv?l.shirt:sk);this.add('hand',h,sk);
      if(l.band&&q==='L')this.add('band',u,l.band);if(l.item==='basket'&&q==='R')this.add('basket',f,'#b08a4e');
      const g=p['l'+q],hp=R.clone().multiply(new M().makeTranslation(sg*D.hip*w,-.02,0));let th,sn;
      if(ik['f'+q]){[th,sn]=this.solve(hp,ik['f'+q],D.thigh,D.shin,s,new V(0,.3,1).transformDirection(R))}
      else{th=hp.multiply(new M().makeRotationZ(sg*g[1])).multiply(new M().makeRotationX(-g[0]));sn=th.clone().multiply(new M().makeTranslation(0,-D.thigh,0)).multiply(new M().makeRotationX(g[2]))}
      this.add('thigh',th,l.pants);this.add('shin',sn,l.pants);
      const ft=sn.clone().multiply(new M().makeTranslation(0,-D.shin,0));if(!p.pitch){const e=clamp(g[0]-g[2],-1.1,.5);ft.multiply(new M().makeRotationX(ik['f'+q]?0:e*.55))}
      this.add('shoe',ft,l.shoe);
    }
    if(ground&&this.b<this.blob.instanceMatrix.count){const L=Math.abs(p.pitch)>1;this.blob.setMatrixAt(this.b++,new M().makeTranslation(at.x+(L?S(at.yaw)*.1:0),.012+(at.y||0),at.z).multiply(new M().makeRotationY(at.yaw||0)).scale(new V(L?.42:.36,1,L?1:.36)))}
    return{head:new V().setFromMatrixPosition(hd),shoulder:new V().setFromMatrixPosition(tor)};
  }
  // 两段骨头够目标点；够不着时只伸直，不拉长。reachErr 记录差多少，检查脚本会报
  solve(base,tgt,l1,l2,s,pole){
    const A=new V().setFromMatrixPosition(base),T=new V(...tgt);l1*=s;l2*=s;const d=T.clone().sub(A);let L=d.length();
    this.reachErr=Math.max(this.reachErr||0,L-(l1+l2));L=clamp(L,.05,(l1+l2)*.999);d.normalize();
    const x=(l1*l1-l2*l2+L*L)/(2*L),h=Math.sqrt(Math.max(0,l1*l1-x*x)),n=pole.clone().addScaledVector(d,-pole.dot(d)).normalize();
    const E=A.clone().addScaledVector(d,x).addScaledVector(n,h),B=A.clone().addScaledVector(d,L);
    const seg=(a,b)=>{const y=a.clone().sub(b).normalize(),X=new V().crossVectors(y,n).normalize(),z=new V().crossVectors(X,y);return new M().makeBasis(X,y,z).setPosition(a).scale(new V(s,s,s))};
    return[seg(A,E),seg(E,B)];
  }
}

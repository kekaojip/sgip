// 四条腿的：狗、猫。身子也是弯管子加黑边。
import * as T from 'three';
import {V,v3,lerp,clamp,wob,ss,rng} from './core.js';
import {Sweep,bend,ik,flat,outline} from './mian.js';
/* o: {kind:'gou'|'mao', color, belly 嘴爪肚皮色, collar 项圈色, scale, eye} */
export class Shou{
  constructor(o={}){this.o=o={kind:'gou',color:0x34364a,belly:0xc9a06a,collar:0xb8382f,scale:1,eye:0xf6f1dc,...o};const G=this.obj=new T.Group();G.rotation.order='YXZ';const cat=this.cat=o.kind=='mao';G.scale.setScalar(o.scale*(cat?.72:1));
    const a=flat(o.color),b=flat(o.belly),mk=(r,s,m,w=1)=>{const q=new Sweep(r,s,m,{ink:w});G.add(q.mesh);return q};this.body=mk(28,30,a);this.nk=mk(16,24,a);this.leg=[0,1,2,3].map(()=>mk(24,16,a));this.paw=[0,1,2,3].map(()=>mk(14,16,b));this.tail=mk(24,14,a);this.col=o.collar!=null?mk(12,26,flat(o.collar)):null;
    const H=this.head=new T.Group();H.rotation.order='YXZ';G.add(H);const add=(g,m,p,s=[1,1,1],r=[0,0,0],w=1,par=H)=>{const q=new T.Mesh(g,m);q.position.set(...p);q.scale.set(...s);q.rotation.set(...r);q.castShadow=q.receiveShadow=true;if(w)outline(q,w);par.add(q);return q};const S=new T.SphereGeometry(.1,32,24);
    add(S,a,[0,0,0],cat?[1.12,1,.98]:[.88,.84,1]);
    if(cat){add(S,b,[0,-.032,.068],[.5,.34,.42],[0,0,0],0);add(S,flat(0x8c4a44),[0,-.012,.108],[.11,.08,.08],[0,0,0],0)}
    else{this.sn=new Sweep(16,22,a);this.sn.set(u=>V(0,-.016-.014*u,lerp(.04,.185,u)),u=>[lerp(.064,.036,u),lerp(.055,.033,u)],{front:V(0,1,0)});H.add(this.sn.mesh);const jw=new Sweep(16,22,b,{ink:.8});jw.set(u=>V(0,-.04-.006*u,lerp(.02,.172,u)),u=>[lerp(.052,.031,u),lerp(.034,.02,u)],{front:V(0,1,0)});H.add(jw.mesh);add(S,flat(0x111014),[0,-.008,.212],[.2,.16,.14],[0,0,0],0)}
    const ear=new T.ConeGeometry(cat?.048:.04,cat?.1:.125,20);this.ear=[1,-1].map(s=>{const g=new T.Group();g.position.set(s*(cat?.064:.052),cat?.066:.06,-.015);H.add(g);const e=add(ear,a,[0,cat?.045:.055,0],[1,1,.5],[0,0,0],1,g);return g});
    const dk=flat(0x0d0a09),w=new T.MeshBasicMaterial({color:o.eye});this.eyes=[1,-1].map(s=>{const g=new T.Group();g.position.set(s*(cat?.044:.052),cat?.014:.026,cat?.082:.066);g.rotation.y=s*(cat?.42:.75);H.add(g);const c=(r,m,z)=>{const q=new T.Mesh(new T.CircleGeometry(r,26),m);q.position.z=z;g.add(q);return q};c(cat?.029:.026,dk,.008);const ww=c(cat?.024:.0205,w,.0105),pu=c(cat?.0105:.0095,dk,.013);if(cat)pu.scale.y=1.7;return{g,ww,pu}});
    if(!cat)[1,-1].forEach(s=>{const q=add(S,b,[s*.036,.066,.064],[.17,.1,.1],[0,0,0],0)});
    if(cat){const m=flat(new T.Color(o.color).multiplyScalar(.62));for(const x of[-.034,0,.034])add(S,m,[x,.083,.04],[.09,.1,.36],[-.75,0,0],0);const wm=flat(0xe9e2d0);for(const s of[1,-1])for(const r of[-.12,.1]){const q=add(new T.CylinderGeometry(.0014,.0014,.11,5),wm,[s*.1,-.03+r*.1,.07],[1,1,1],[0,0,Math.PI/2+s*r],0);q.castShadow=false}}
    this.seed=o.seed??3}
  at(x,z,yaw=0,y=0){this.obj.position.set(x,y,z);this.obj.rotation.set(0,yaw,0);return this}
  /* p: {pose:'zhan'|'zuo'|'pa'|'zou'|'gong'弓背炸毛, dist 走过的路程, v, head:[左右,低头,歪], ear:-1后压~1竖起, wag 摇尾巴快慢, bi 闭眼, look:[x,y]} */
  set(p={},t=0){const cat=this.cat,po=p.pose||'zhan',G=this.obj;G.visible=true;const h=cat?.3:.42;let hip=V(0,h,-.24),sh=V(0,h+.01,.2),ft=[[.07,0,.22],[-.07,0,.22],[.07,0,-.25],[-.07,0,-.25]],nk=V(0,h+.2,.3),bow=0;
    if(po=='zuo'){hip=V(0,.13,-.16);sh=V(0,h+.02,.1);ft=[[.055,0,.17],[-.055,0,.17],[.12,0,.0],[-.12,0,.0]];nk=V(0,h+.22,.15)}
    if(po=='pa'){hip=V(0,.12,-.26);sh=V(0,.15,.16);ft=[[.075,0,.42],[-.075,0,.42],[.14,0,-.08],[-.14,0,-.08]];nk=V(0,.33,.25)}
    if(po=='gong'){bow=.12;ft=[[.06,0,.16],[-.06,0,.16],[.06,0,-.18],[-.06,0,-.18]];nk=V(0,h+.12,.34)}
    if(po=='zou'){const v=p.v||1,L=lerp(.5,1.0,clamp((v-1)/2)),ph=(p.dist||0)/L*6.283;const f=(q,z)=>{const c=((q/6.283)%1+1)%1,st=.6,A=L*st*.8;return c<st?[A*(.5-c/st)+z,0]:[lerp(-A/2,A/2,ss(0,1,(c-st)/(1-st)))+z,Math.sin((c-st)/(1-st)*Math.PI)*.08]};[[0,.21],[Math.PI,.21],[Math.PI,-.24],[0,-.24]].forEach(([o,z],i)=>{const[a,b]=f(ph+o,z);ft[i]=[i%2?-.06:.06,b,a]});const b=Math.abs(Math.sin(ph))*.015;hip.y+=b;sh.y+=b*.7;nk.y+=Math.sin(ph*2)*.008;nk.z+=.03}
    const br=wob(t,.45,this.seed)*.004,rb=cat?.082:.1,mid=V().lerpVectors(sh,hip,.5).add(V(0,bow*2-.0,0));
    this.body.set(bend(sh.clone().add(V(0,.0,.02)),mid,hip,.45),u=>{const r=rb*(1-.2*ss(.35,.75,u)+.14*ss(.75,1,u))+br;return[r*.86,r*(po=='gong'?1.08:1)]},{front:V(0,1,.01),capA:.75,capB:.7});
    const hd=nk.clone().add(V(0,.055,.035));this.nk.set(bend(sh.clone().add(V(0,.0,.0)),V().lerpVectors(sh,hd,.55).add(V(0,.0,.02)),hd,.4),u=>{const r=lerp(rb*.86,cat?.062:.064,u);return[r,r]},{front:V(0,0,1),capA:.3,capB:.3});
    if(this.col){const d=V().subVectors(hd,sh).normalize(),c=V().lerpVectors(sh,hd,cat?.72:.64);this.col.set(u=>c.clone().addScaledVector(d,lerp(-.013,.013,u)),u=>[(cat?.076:.086),(cat?.076:.088)],{front:V(0,0,1),capA:.25,capB:.25})}
    const l1=h*.52,l2=h*.5;for(let i=0;i<4;i++){const fr=i<2,s=i%2?-1:1,A=(fr?sh:hip).clone().add(V(s*rb*.52,fr?-.03:-.01,fr?.0:.0)),F=v3(ft[i]).add(V(0,.035,0)),k=ik(A,F,l1,l2,V(s*.12,0,fr?-1:1));this.leg[i].set(bend(A,k.B,k.C.clone().lerp(k.B,.14),.3),u=>{const r=lerp(fr?.05:.062,.0255,Math.min(1,u*1.5));return[r,r]},{capB:.2});const D=V().subVectors(k.B,k.C).normalize();const T0=k.C.clone().addScaledVector(D,po=='pa'?.05:.045);this.paw[i].set(bend(T0,k.C.clone().add(V(0,-.008,0)),k.C.clone().add(V(0,-.012,.05)),.35),u=>[.029+.007*u,.029-.004*u],{capA:.1})}
    const w=Math.sin(t*(p.wag??1.2)*6.28)*(p.wag>2?.12:.05),tb=hip.clone().add(V(0,rb*.4,-.07));const up=po=='gong'?.36:cat?.3:.16,lo=po=='pa'||po=='zuo';this.tail.set(bend(tb,lo?V(w,.05,-.42).add(V(0,hip.y*.3,0)):tb.clone().add(V(w*.4,.04,-.17)),lo?V(w*2+.1,.06,-.62):tb.clone().add(V(w*2,up,cat?-.2:-.3)),.42),u=>{const r=lerp(cat?.024:.032,cat?.021:.017,u)*(po=='gong'?1.9:1);return[r,r]});
    const H=this.head,[y,x,r]=p.head||[0,0,0];H.position.copy(hd).add(V(0,.035,.02));H.rotation.set(x+.05,y,r||0);const e=p.ear??1;this.ear.forEach((g,i)=>{g.rotation.set(lerp(-1.0,-.05,(e+1)/2),0,(i?1:-1)*lerp(.75,.16,(e+1)/2)+(rng(Math.floor(t*1.3)+i*5)()>.86?Math.sin(t*50)*.08:0))});
    const ph=t%3.7,bl=p.bi||(ph>1.1&&ph<1.22),[lx,ly]=p.look||[0,0];for(const E of this.eyes){E.g.scale.y=bl?.14:1;E.pu.position.x=lx*.009;E.pu.position.y=ly*.009;const z=p.deng?.62:1;E.pu.scale.x=z}
    return this}
}

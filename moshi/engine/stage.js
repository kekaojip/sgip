// 摄影棚：灯、镜头、后期（墙角发暗、虚化、发光、调色、暗角）、字幕。
import * as T from 'three';
import {V,v3,lerp,ss,clamp,wob} from './core.js';
import {bake,use,pack} from './guang.js';
const tri=new T.BufferGeometry();tri.setAttribute('position',new T.Float32BufferAttribute([-1,-1,0,3,-1,0,-1,3,0],3));tri.setAttribute('uv',new T.Float32BufferAttribute([0,0,2,0,0,2],2));
const VS='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
const pass=(fs,u)=>new T.Mesh(tri,new T.ShaderMaterial({vertexShader:VS,fragmentShader:fs,uniforms:u,depthTest:false,depthWrite:false}));
const ZL='uniform float zn,zf;float lz(float d){float z=d*2.-1.;return 2.*zn*zf/(zf+zn-z*(zf-zn));}\n';
export const MOOD={exp:1,sat:1,con:1,tint:[1,1,1],vig:.55,bloom:.5,dof:1,ao:1.15,fog:null,haze:0};
export class Stage{
  constructor(film,canvas,{sub=1,scale=1}={}){this.film=film;this.w=Math.round((film.W||1920)*scale);this.h=Math.round((film.H||1080)*scale);const r=this.r=new T.WebGLRenderer({canvas,antialias:false,preserveDrawingBuffer:true,powerPreference:'high-performance'});r.setSize(this.w,this.h,false);r.shadowMap.enabled=true;r.shadowMap.type=T.PCFShadowMap;r.toneMapping=T.NoToneMapping;r.outputColorSpace=T.LinearSRGBColorSpace;
    this.scene=new T.Scene();this.cam=new T.PerspectiveCamera(40,this.w/this.h,.05,120);const w=this.w,h=this.h;
    this.rt=new T.WebGLRenderTarget(w,h,{type:T.HalfFloatType,samples:sub>1?4:0});this.rt.depthTexture=new T.DepthTexture(w,h,T.UnsignedIntType);const half=(k,t=T.HalfFloatType)=>new T.WebGLRenderTarget(Math.round(w/k),Math.round(h/k),{type:t,depthBuffer:false});this.ao=half(2,T.UnsignedByteType);this.ao2=half(2,T.UnsignedByteType);this.b1=half(5);this.b2=half(5);
    const D=this.rt.depthTexture,n={value:.05},f={value:120};
    this.pAO=pass(ZL+`uniform sampler2D d;uniform vec2 px,tf;varying vec2 v;vec3 P(vec2 u){float z=lz(texture2D(d,u).x);return vec3((u*2.-1.)*tf*z,-z);}
      void main(){vec3 p=P(v);if(-p.z>60.){gl_FragColor=vec4(1);return;}vec3 a=P(v+vec2(px.x,0.))-p,b=p-P(v-vec2(px.x,0.)),c=P(v+vec2(0.,px.y))-p,e=p-P(v-vec2(0.,px.y));vec3 n=normalize(cross(abs(a.z)<abs(b.z)?a:b,abs(c.z)<abs(e.z)?c:e));
      float r0=fract(52.9829*fract(dot(floor(gl_FragCoord.xy),vec2(.06711056,.00583715))))*6.2832,o=0.;for(int i=0;i<14;i++){float k=(float(i)+.5)/14.,an=r0+float(i)*2.4,R=.62*k;vec2 u=v+vec2(cos(an),sin(an))*R/(-p.z)/tf*.5;vec3 q=P(u)-p;float l=length(q);o+=max(0.,dot(q,n)/(l+1e-4)-.09)*smoothstep(.95,.15,l);}
      gl_FragColor=vec4(vec3(clamp(1.-o/14.*2.1,0.,1.)),1.);}`,{d:{value:D},zn:n,zf:f,px:{value:new T.Vector2(1/w,1/h)},tf:{value:new T.Vector2()}});
    this.pBA=pass(ZL+`uniform sampler2D a,d;uniform vec2 px;varying vec2 v;void main(){float z=lz(texture2D(d,v).x),s=0.,w=0.;for(int i=-2;i<=2;i++)for(int j=-2;j<=2;j++){vec2 u=v+vec2(i,j)*px;float q=exp(-abs(lz(texture2D(d,u).x)-z)*12./(1.+z*.2));s+=texture2D(a,u).x*q;w+=q;}gl_FragColor=vec4(vec3(s/w),1.);}`,{a:{value:this.ao.texture},d:{value:D},zn:n,zf:f,px:{value:new T.Vector2(2/w,2/h)}});
    this.pBr=pass(`uniform sampler2D c;varying vec2 v;uniform vec2 px;void main(){vec3 s=vec3(0);for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)s+=min(texture2D(c,v+vec2(i,j)*px*1.6).rgb,vec3(6.));s/=9.;float l=max(s.r,max(s.g,s.b));gl_FragColor=vec4(s*smoothstep(.75,1.6,l),1.);}`,{c:{value:this.rt.texture},px:{value:new T.Vector2(1/w,1/h)}});
    this.pBl=pass(`uniform sampler2D c;uniform vec2 dir;varying vec2 v;void main(){vec3 s=vec3(0);float w=0.;for(int i=-10;i<=10;i++){float k=exp(-float(i*i)/40.);s+=texture2D(c,v+dir*float(i)).rgb*k;w+=k;}gl_FragColor=vec4(s/w,1.);}`,{c:{value:null},dir:{value:new T.Vector2()}});
    this.pF=pass(ZL+`uniform sampler2D c,a,b,d;uniform vec2 px;uniform vec3 tint;uniform float exp0,sat,con,vig,blo,focus,dof,aoK,asp,fade,seed;varying vec2 v;
      vec3 tm(vec3 x){x=max(x,0.);return (x*(2.0*x+.12))/(x*(1.72*x+.72)+.16);}
      float coc(float z){return clamp((z-focus*1.25)/(z+.5)*6.,0.,3.6)*dof+clamp((focus*.42-z)/focus*14.,0.,5.)*dof;}
      vec3 g(vec2 u){return texture2D(c,u).rgb*mix(1.,texture2D(a,u).x,aoK);}
      void main(){float z=lz(texture2D(d,v).x),R=coc(z);vec3 s=g(v);float w=1.;if(R>.4){for(int i=0;i<18;i++){float k=sqrt((float(i)+.5)/18.),an=float(i)*2.39996;vec2 u=v+vec2(cos(an),sin(an))*k*R*px*(1080./1080.);float zz=lz(texture2D(d,u).x),q=zz>z-.25?1.:clamp(coc(zz)/R,0.,1.);s+=g(u)*q;w+=q;}s/=w;}
      s+=texture2D(b,v).rgb*blo;vec2 q=(v-.5)*vec2(asp*.62,1.);float e=1.-vig*smoothstep(.22,.95,length(q)*1.18);s*=e*exp0*tint;s=tm(s);float l=dot(s,vec3(.299,.587,.114));s=mix(vec3(l),s,sat);s=mix(vec3(.36),s,con);s=clamp(s,0.,1.);
      s=mix(s*12.92,1.055*pow(s,vec3(1./2.4))-.055,step(.0031308,s));float h=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453);gl_FragColor=vec4(s*fade+(h-.5)/255.,1.);}`,
      {c:{value:this.rt.texture},a:{value:this.ao2.texture},b:{value:this.b1.texture},d:{value:D},zn:n,zf:f,px:{value:new T.Vector2(h/1080/w,h/1080/h)},tint:{value:new T.Vector3(1,1,1)},exp0:{value:1},sat:{value:1},con:{value:1},vig:{value:.5},blo:{value:.5},focus:{value:3},dof:{value:1},aoK:{value:1},asp:{value:w/h},fade:{value:1},seed:{value:0}});
    this.oc=new T.OrthographicCamera(-1,1,1,-1,0,1);this.ov=document.createElement('canvas');this.ov.width=w;this.ov.height=h;this.mix=document.createElement('canvas');this.mix.width=w;this.mix.height=h;
    this.sets={};this.movers=[];film.build(this)}
  // 登记场景 / 会动的东西（人、动物、手边的道具）。会动的每帧先藏起来，这一镜里 set() 过或 show 过的才出现
  set(name,s){s.group.visible=false;this.sets[name]=s;this.scene.add(s.group);return s}
  add(o){const q=o.obj||o;if(o.chong){(this.ren=this.ren||[]).push(o);o.st=this}this.movers.push(q);this.scene.add(q);q.visible=false;return o}
  // 脚下那块地有多高：从 y 往下打一条线。人的两只脚默认自动贴上去（差 25 厘米以内），枕木、路基坡、台阶都不用自己算
  di(x,z,y){const C=this.cur,S=this.sets[C.set];if(!this._ray){this._ray=new T.Raycaster();this._hh=new T.Vector3(0,-1,0)}const mv=this.movers.filter(o=>o.visible&&!(this.ren||[]).some(r=>r.obj===o)),key=this._n+'|'+mv.length;if(this._dk!==key){this._dk=key;S.group.updateMatrixWorld(true);mv.forEach(o=>o.updateMatrixWorld(true));const L=[];const go=q=>{if(!q.visible)return;if(q.isMesh&&!q.userData.ink&&!q.userData.tian&&!q.userData.yuan){const m=q.material,g=q.geometry;if(m&&!Array.isArray(m)&&!m.transparent&&!m.isShaderMaterial&&m.side!==T.BackSide&&!g.userData.huo&&!(q.isInstancedMesh&&q.count>700)){if(!g.boundingBox)g.computeBoundingBox();const b=g.boundingBox;if(Math.max(b.max.x-b.min.x,b.max.y-b.min.y,b.max.z-b.min.z)>.35)L.push(q)}}q.children.forEach(go)};go(S.group);mv.forEach(go);this._dl=L}
    const one=(X,Z)=>{this._ray.ray.origin.set(X,y+.25,Z);this._ray.ray.direction.copy(this._hh);this._ray.far=.5;const h=this._ray.intersectObjects(this._dl,false);return h.length?h[0].point.y:null};const c=one(x,z);let g=c;for(const d of[-.26,-.13,.13,.26]){const q=one(x,z+d);if(q!==null&&(g===null||q>g)&&(c===null||q-c<.13))g=q}return g}
  show(...a){a.forEach(o=>(o.obj||o).visible=true)}
  // 烘弹射光：一个场景烘一次。hong(名) 现烘；cun(名) 拿出来存盘；qu(名,数据) 读回来
  hong(n){const S=this.sets[n];if(S.gi===undefined||S.hong)return;if(window.__hong?.[n])return this.qu(n,window.__hong[n]);for(const k in this.sets)this.sets[k].group.visible=k==n;this.movers.forEach(o=>o.visible=false);S.tick?.(0,this);for(const k in S.lights)if(S.lights[k].userData.i!==undefined)S.lights[k].intensity=S.lights[k].userData.i;this.scene.background=null;this.scene.fog=null;this.scene.updateMatrixWorld();try{S.hong=bake(this.r,this.scene,S.gi)}catch(e){S.gi=undefined;console.warn('这台设备烘不了弹射光',e)}}
  cun(n){const h=this.sets[n].hong;if(!h)return'';const u=new Uint8Array(new Uint16Array(Array.from(h.data,x=>T.DataUtils.toHalfFloat(x))).buffer);let s='';for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(s)}
  qu(n,b){const S=this.sets[n],u=Uint8Array.from(atob(b),c=>c.charCodeAt(0)),h=new Uint16Array(u.buffer);S.hong=pack(Float32Array.from(h,x=>T.DataUtils.fromHalfFloat(x)),S.gi)}
  shot(t){return this.film.shots.find(s=>t>=s.t0&&t<s.t1)||this.film.shots.at(-1)}
  update(t){this._n=(this._n||0)+1;const s=this.cur=this.shot(t),k=clamp((t-s.t0)/(s.t1-s.t0)),S=this.sets[s.set];for(const n in this.sets)this.sets[n].group.visible=n==s.set;this.movers.forEach(o=>o.visible=false);this.ren?.forEach(o=>o.chong());this.shake=0;this.mood={...MOOD,...S.mood,...s.mood};use(S.hong);
    S.tick?.(t,this);const L=S.lights,deng=()=>{for(const n in L)if(L[n].userData.i!==undefined)L[n].intensity=L[n].userData.i*(L[n].userData.f?L[n].userData.f(t):1)*(s.light?.[n]??1)},l0=s.light;deng();
    // 先把前一秒按帧走一遍，只录姿势，给惯性用；再正式摆这一帧
    const go=(u)=>s.go?.(u-s.t0,clamp((u-s.t0)/(s.t1-s.t0)),this,u),n=s.guan===0?0:Math.min(20,Math.floor((t-s.t0)*24+1e-4));this.ren?.forEach(o=>{o.lu=null;o.luzhi=n?[]:null});
    if(n&&this.ren){const sh=this.cur.light;for(let i=n;i>0;i--){go(t-i/24);this.shake=0}this.ren.forEach(o=>{o.lu=o.luzhi;o.luzhi=null});this.movers.forEach(o=>o.visible=false);this.ren.forEach(o=>o.chong());this.mood={...MOOD,...S.mood,...s.mood}}
    go(t);if(s.light!==l0)deng(); // go 里改了灯，这一帧就要算数，不然每镜头一帧会闪
    const c=s.cam,a=c.p,b=c.p2||c.p,la=c.l,lb=c.l2||c.l,e=c.ease?ss(...c.ease,t-s.t0):lerp(k,ss(0,1,k),.35),p=v3(a).lerp(v3(b),e),l=v3(la).lerp(v3(lb),e);
    // 手持感：很轻，原片几乎不晃；震动给 st.shake
    const h=(c.hand??1)*.004;p.x+=wob(t,.21)*h+wob(t,13)*this.shake;p.y+=wob(t,.17,2)*h+wob(t,17,1)*this.shake;l.x+=wob(t,.13,4)*h+wob(t,11,2)*this.shake;l.y+=wob(t,19,1)*this.shake*.7;
    this.cam.position.copy(p);this.cam.up.set(Math.sin(c.roll||0),Math.cos(c.roll||0),0);this.cam.lookAt(l);this.cam.fov=lerp(c.fov||38,c.fov2||c.fov||38,e);this.cam.updateProjectionMatrix();this.focus=c.focus||p.distanceTo(l);
    const m=this.mood;this.scene.background=m.bg?new T.Color(m.bg):null;this.scene.fog=m.fog?new T.FogExp2(m.fog,m.haze):null;return s}
  frame(t){const s0=this.shot(t);if(this.sets[s0.set].gi&&!this.sets[s0.set].hong)this.hong(s0.set);const s=this.update(t),r=this.r,m=this.mood,q=(p,o)=>{r.setRenderTarget(o);r.render(p,this.oc)};this.scene.updateMatrixWorld();r.setRenderTarget(this.rt);r.setClearColor(0x000000,1);r.clear();r.render(this.scene,this.cam);const a=r.shadowMap.autoUpdate;r.shadowMap.autoUpdate=false;
    const th=Math.tan(this.cam.fov*Math.PI/360);this.pAO.material.uniforms.tf.value.set(th*this.cam.aspect,th);q(this.pAO,this.ao);q(this.pBA,this.ao2);q(this.pBr,this.b1);const u=this.pBl.material.uniforms;for(let i=0;i<2;i++){u.c.value=this.b1.texture;u.dir.value.set((1.2+i)/this.b1.width,0);q(this.pBl,this.b2);u.c.value=this.b2.texture;u.dir.value.set(0,(1.2+i)/this.b1.height);q(this.pBl,this.b1)}
    const F=this.pF.material.uniforms;F.exp0.value=m.exp;F.sat.value=m.sat;F.con.value=m.con;F.vig.value=m.vig;F.blo.value=m.bloom;F.dof.value=m.dof;F.aoK.value=m.ao;F.focus.value=this.focus;F.tint.value.set(...m.tint);let fa=1;if(s.fadeIn)fa*=ss(0,s.fadeIn,t-s.t0);if(s.fadeOut)fa*=1-ss(s.t1-s.fadeOut,s.t1-.02,t);F.fade.value=fa;q(this.pF,null);r.shadowMap.autoUpdate=a;this.text(t)}
  // 字幕：宋体加粗、白字黑边、不带标点；角上可以放账号
  text(t){const g=this.ov.getContext('2d'),w=this.w,h=this.h;g.clearRect(0,0,w,h);g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';const z=(this.film.zimu||[]).find(z=>t>=z[0]&&t<z[1]);
    if(z){const s=h*.056;g.font=`900 ${s}px "Noto Serif CJK SC","Songti SC","SimSun",serif`;g.letterSpacing=s*.03+'px';g.lineWidth=s*.17;g.strokeStyle='rgba(12,10,9,.92)';g.fillStyle='#fdfcf7';const y=h*.932;g.strokeText(z[2],w/2,y);g.fillText(z[2],w/2,y);g.letterSpacing='0px'}
    if(this.film.shuiyin){g.font=`700 ${h*.036}px "Noto Sans CJK SC",sans-serif`;g.textAlign='right';g.fillStyle='rgba(255,255,255,.38)';g.fillText(this.film.shuiyin,w*.965,h*.065)}
    this.cur.over?.(g,t-this.cur.t0,w,h)}
  shotCanvas(){const g=this.mix.getContext('2d');g.drawImage(this.r.domElement,0,0);g.drawImage(this.ov,0,0);return this.mix}
}

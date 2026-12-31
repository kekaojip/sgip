// 舞台：灯光、机位、微缩虚化、字。film 接口见 references/yinqing.md
import * as THREE from 'three';
import {clamp,lerp,ss,pop} from './core.js';
const FS=`varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}`;
const DEP=`uniform sampler2D tD;uniform float n,f;float lz(vec2 u){float d=texture2D(tD,u).x;return n*f/(f-d*(f-n));}`;
export class Stage{
  constructor(film,canvas,{sub=1,scale=1}={}){
    this.film=film;this.sub=sub;this.W=film.W;this.H=film.H;this.scale=scale;const w=this.W*scale|0,h=this.H*scale|0;this.w=w;this.h=h;
    const r=this.r=new THREE.WebGLRenderer({canvas,antialias:false,preserveDrawingBuffer:true});r.setSize(w,h,false);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;r.toneMapping=THREE.NoToneMapping;r.outputColorSpace=THREE.LinearSRGBColorSpace;
    const L=this.look={sun:'#ffd9a8',sunI:4.3,sunDir:[-.62,.95,.5],sky:'#a9c3dd',gnd:'#8a7466',hemiI:1.35,fog:'#c3b9ac',fogD:[45,150],bg:'#b9b0a4',exposure:.8,dof:1,ao:1.1,vig:.28,...film.look};
    const s=this.scene=new THREE.Scene();s.background=new THREE.Color(L.bg);s.fog=new THREE.Fog(L.fog,...L.fogD);
    this.hemi=new THREE.HemisphereLight(L.sky,L.gnd,L.hemiI);s.add(this.hemi);const d=this.sun=new THREE.DirectionalLight(L.sun,L.sunI);d.castShadow=true;d.shadow.mapSize.set(4096,4096);d.shadow.bias=-.0003;d.shadow.normalBias=.008;d.shadow.radius=2;s.add(d,d.target);
    const FAR=L.far||260;this.cam=new THREE.PerspectiveCamera(30,w/h,.5,FAR);
    this.rt=new THREE.WebGLRenderTarget(w,h,{type:THREE.HalfFloatType});this.rt.depthTexture=new THREE.DepthTexture(w,h,THREE.UnsignedIntType);this.acc=new THREE.WebGLRenderTarget(w,h,{type:THREE.HalfFloatType});
    const U=o=>Object.fromEntries(Object.entries(o).map(([k,v])=>[k,{value:v}]));
    this.mA=new THREE.ShaderMaterial({uniforms:U({tC:this.rt.texture,tD:this.rt.depthTexture,n:.5,f:FAR,k:1,aS:1,aY:-1e4,iv:new THREE.Matrix4(),px:new THREE.Vector2(1/w,1/h),pj:1,sd:0,ao:L.ao}),vertexShader:FS,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneFactor,depthTest:false,depthWrite:false,fragmentShader:`varying vec2 v;uniform sampler2D tC;uniform float k,pj,sd,ao,aS,aY;uniform mat4 iv;uniform vec2 px;${DEP}
      void main(){vec3 c=texture2D(tC,v).rgb;float z=lz(v),o=0.;if(z<f*.77){float r0=fract(52.98*fract(dot(gl_FragCoord.xy+sd*5.6,vec2(.0671,.00583))))*6.283;
      vec2 gx=vec2(lz(v+vec2(px.x,0.))-z,z-lz(v-vec2(px.x,0.))),gy=vec2(lz(v+vec2(0.,px.y))-z,z-lz(v-vec2(0.,px.y)));vec2 g=vec2(abs(gx.x)<abs(gx.y)?gx.x:gx.y,abs(gy.x)<abs(gy.y)?gy.x:gy.y);
      for(int i=0;i<14;i++){float a=r0+float(i)*2.4,R=(float(i)+.6)/14.;vec2 s=vec2(cos(a),sin(a))*R*R*.62*aS*pj/z;s=clamp(s,-60.,60.);float e=z+dot(g,s)-lz(v+s*px);o+=smoothstep(.02,.12,e/aS)*(1.-smoothstep(.5,1.3,e/aS));}o/=14.;if(aY>-9e3){vec4 q=iv*vec4(v*2.-1.,texture2D(tD,v).x*2.-1.,1.);o*=smoothstep(aY,aY+4.,q.y/q.w);}}
      gl_FragColor=vec4(c*mix(vec3(1.),vec3(.16,.12,.13),clamp(o*ao,0.,.85))*k,1.);}`});
    this.mP=new THREE.ShaderMaterial({uniforms:U({tC:this.acc.texture,tD:this.rt.depthTexture,n:.5,f:FAR,px:new THREE.Vector2(1/w,1/h),fo:20,mx:h*.0135,dof:L.dof,ex:L.exposure,vig:L.vig,fade:0,tint:new THREE.Vector4(0,0,0,0),sd:0}),vertexShader:FS,depthTest:false,depthWrite:false,fragmentShader:`varying vec2 v;uniform sampler2D tC;uniform float fo,mx,dof,ex,vig,fade,sd;uniform vec2 px;uniform vec4 tint;${DEP}
      float coc(float z){return clamp((abs(z-fo)/fo-.05)*3.4,0.,1.)*mx*dof;}
      vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
      void main(){float z=lz(v),c0=coc(z);vec3 s=texture2D(tC,v).rgb;float w=1.;float r0=fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00583))))*6.283;
      for(int i=0;i<40;i++){float R=sqrt((float(i)+.5)/40.)*mx*dof,a=float(i)*2.4+r0*.35;vec2 u=v+vec2(cos(a),sin(a))*R*px;float zz=lz(u),c=coc(zz);c=zz>z?min(c,c0*1.3):c;float k=smoothstep(R-1.,R+1.,c);s+=texture2D(tC,u).rgb*k;w+=k;}
      s=aces(s/w*ex);s=pow(s,vec3(1./2.2));float l=dot(s,vec3(.3,.59,.11));s=mix(vec3(l),s,1.1);s=mix(s,s*vec3(.93,.98,1.06),(1.-smoothstep(0.,.5,l))*.7);
      vec2 q=v-.5;s*=1.-vig*smoothstep(.18,.75,dot(q,q)*1.7);s=mix(s,tint.rgb,tint.a);s+=(fract(sin(dot(gl_FragCoord.xy+sd,vec2(12.98,78.23)))*43758.5)-.5)*.018;gl_FragColor=vec4(s*(1.-fade),1.);}`});
    this.q=new THREE.Mesh(new THREE.PlaneGeometry(2,2),this.mA);this.q.frustumCulled=false;this.qs=new THREE.Scene();this.qs.add(this.q);this.qc=new THREE.OrthographicCamera(-1,1,1,-1,0,1);
    this.ov=document.createElement('canvas');this.ov.width=w;this.ov.height=h;this.user={yaw:0,pitch:0,zoom:1};film.build(this);
  }
  shot(t){const S=this.film.shots;return S.find(s=>t>=s.t0&&t<s.t1)||S.at(-1)}
  aim(s,t){const c=s.cam(t,lerp(0,1,clamp((t-s.t0)/(s.t1-s.t0)))),u=this.user,cam=this.cam,p=clamp((c.pitch??.8)+u.pitch,-1.4,1.5),y=(c.yaw||0)+u.yaw,d=c.dist*u.zoom;
    const sh=c.shake||0,j=q=>(Math.sin(t*37+q)+Math.sin(t*23.3+q*3))*sh*.5,A=[c.at[0]+j(1),c.at[1]+j(4),c.at[2]+j(8)];
    cam.fov=c.fov||24;cam.position.set(A[0]+Math.sin(y)*Math.cos(p)*d,A[1]+Math.sin(p)*d,A[2]+Math.cos(y)*Math.cos(p)*d);this.aoS=c.ao||this.look.aoS||1;cam.up.set(0,1,0);cam.lookAt(...A);cam.rotateZ(c.roll||0);cam.updateMatrixWorld();
    this.mP.uniforms.fo.value=(c.focus??d)*(c.focus?u.zoom:1);this.mP.uniforms.dof.value=(c.dof??1)*this.look.dof;
    const R=c.shadow||clamp(d*.62,7,42),l=new THREE.Vector3(...this.look.sunDir).normalize(),sc=this.sun.shadow.camera;if(sc.right!==R){sc.left=sc.bottom=-R;sc.right=sc.top=R;sc.near=1;sc.far=Math.max(160,R*5);sc.updateProjectionMatrix()}
    const g=R*2/4096*16,tx=Math.round(A[0]/g)*g,tz=Math.round(A[2]/g)*g;const ty=this.look.sunY?A[1]:0;this.sun.target.position.set(tx,ty,tz);const sd=Math.max(70,R*2.4);this.sun.position.set(tx+l.x*sd,ty+l.y*sd,tz+l.z*sd);this.sun.target.updateMatrixWorld()}
  // 任意时刻直接出图。曝光时间=半帧，拍 sub 次叠起来，既有动态模糊又抗锯齿
  frame(t){const f=this.film,s=this.shot(t),r=this.r,n=this.sub;r.setRenderTarget(this.acc);r.setClearColor(0,1);r.clear();r.autoClear=false;
    for(let i=0;i<n;i++){const o=(n-1-i)/n*.5/f.fps,tt=Math.max(s.t0,t-o);f.update(tt,s,this);this.aim(s,tt);
      const jx=((i*.7549)%1)-.5,jy=((i*.5698)%1)-.5;this.cam.setViewOffset(this.w,this.h,n>1?jx:0,n>1?jy:0,this.w,this.h);
      r.setRenderTarget(this.rt);r.autoClear=true;r.render(this.scene,this.cam);r.autoClear=false;
      const u=this.mA.uniforms;u.k.value=1/n;u.sd.value=i;u.aS.value=this.aoS||1;u.aY.value=this.look.aoY??-1e4;u.iv.value.multiplyMatrices(this.cam.matrixWorld,this.cam.projectionMatrixInverse);u.pj.value=this.h/(2*Math.tan(this.cam.fov*Math.PI/360));this.q.material=this.mA;r.setRenderTarget(this.acc);r.render(this.qs,this.qc)}
    const fx=f.fx?.(t,s)||{},P=this.mP.uniforms;P.fade.value=fx.fade||0;P.tint.value.set(...(fx.tint||[0,0,0,0]));P.sd.value=Math.round(t*f.fps)%97;
    this.q.material=this.mP;r.setRenderTarget(null);r.render(this.qs,this.qc);this.text(t,s)}
  text(t,s){const x=this.ov.getContext('2d'),k=this.h/720;this.ov.width=this.w;/*整张重置：只 clearRect 的话，有的 Chrome 会把上一帧的字留在画面上*/this.hasText=(this.film.texts||[]).some(o=>t>=o.t0&&t<o.t1);
    for(const o of this.film.texts||[]){if(t<o.t0||t>=o.t1)continue;const a=Math.min(ss(o.t0,o.t0+.3,t),1-ss(o.t1-.25,o.t1,t));
      if(o.kind==='title'){x.globalAlpha=a;const L=o.text.split('\n');x.textAlign='left';x.textBaseline='alphabetic';L.forEach((l,i)=>{const z=(i?46:34)*k;x.font=`700 ${z}px "Noto Serif CJK SC"`;x.shadowColor='rgba(0,0,0,.85)';x.shadowBlur=9*k;x.shadowOffsetY=2*k;x.fillStyle='#f6eddc';if('letterSpacing'in x)x.letterSpacing=4*k+'px';for(let q=0;q<2;q++)x.fillText(l,.058*this.w,this.h*(o.y??.8)+i*56*k)});x.shadowBlur=x.shadowOffsetY=0;if('letterSpacing'in x)x.letterSpacing='0px';x.globalAlpha=1}
      if(o.kind==='tag'){x.globalAlpha=a*.85;x.font=`700 ${(o.fs||22)*k}px "Noto Sans CJK SC"`;x.textAlign=o.right?'right':'left';x.textBaseline='alphabetic';x.shadowColor='rgba(0,0,0,.9)';x.shadowBlur=6*k;x.fillStyle='#f2ead8';const tx=typeof o.text==='function'?o.text(t):o.text;for(let q=0;q<2;q++)x.fillText(tx,o.right?this.w*.965:this.w*.04,this.h*.075);x.shadowBlur=0;x.globalAlpha=1}
      if(o.kind==='line'){x.globalAlpha=a;x.font=`900 ${34*k}px "Noto Sans CJK SC"`;x.textAlign='center';x.lineJoin='round';x.lineWidth=8*k;x.strokeStyle='#17120f';x.strokeText(o.text,this.w/2,this.h*.88);x.fillStyle='#fff6e0';x.fillText(o.text,this.w/2,this.h*.88);x.globalAlpha=1}
      if(o.kind==='bubble'){const w=o.at(t);if(!w)continue;const p=new THREE.Vector3(...w).project(this.cam);if(p.z>1)continue;const z=pop(t,o.t0)*(1-ss(o.t1-.12,o.t1,t));if(z<=0)continue;const X=(p.x*.5+.5)*this.w,Y=(-p.y*.5+.5)*this.h,fs=36*k*(o.size||1);
        x.save();x.translate(X,Y);x.scale(z,z);x.font=`900 ${fs}px "Noto Sans CJK SC"`;const tw=x.measureText(o.text).width,bw=tw+fs*.9,bh=fs*1.75,ox=clamp((o.dx??.35)*bw,-X+bw/2+12*k,this.w-X-bw/2-12*k),oy=-bh/2-fs*1.15;
        x.beginPath();const l=ox-bw/2,tp=oy-bh/2,rr=fs*.42;x.roundRect(l,tp,bw,bh,rr);const q=clamp(0,l+rr+fs*.4,l+bw-rr-fs*.4);const tail=()=>{x.beginPath();x.moveTo(q-fs*.32,tp+bh-2*k);x.lineTo(0,-fs*.28);x.lineTo(q+fs*.32,tp+bh-2*k)};
        x.lineWidth=5.5*k;x.lineJoin='round';x.strokeStyle='#1a1613';x.fillStyle='#fbf7ea';x.stroke();x.fill();tail();x.stroke();x.fill();x.fillStyle='#fbf7ea';x.fillRect(q-fs*.3,tp+bh-6*k,fs*.6,5*k);x.fillStyle='#1a1613';x.textAlign='center';x.textBaseline='middle';x.fillText(o.text,ox,oy+fs*.04);x.restore()}}}
  shotCanvas(){const c=this._o||(this._o=Object.assign(document.createElement('canvas'),{width:this.w,height:this.h})),x=c.getContext('2d');x.drawImage(this.r.domElement,0,0);if(this.hasText)x.drawImage(this.ov,0,0);return c}
}

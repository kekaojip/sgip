// 写实星球：从一颗小点一路放大到离地几公里，细节跟着放大一层层长出来。整屏着色，不建模型。
import * as THREE from 'three';
const G=`
precision highp float;precision highp int;varying vec2 v;
uniform vec3 T,U,S,cp,cr,cu,cf;uniform float alt,tf,asp,px,mode,cz,seed,cloudK,fs,rw,two,deng,bk;uniform vec3 rn,b1,b2;
uvec3 h3(uvec3 x){x=((x>>8U)^x.yzx)*1103515245U;x=((x>>8U)^x.yzx)*1103515245U;x=((x>>8U)^x.yzx)*1103515245U;return x;}
vec3 gr(ivec3 p){return vec3(h3(uvec3(p+ivec3(4096+int(seed)))))*(2./4294967295.)-1.;}
float n3(vec3 x){x*=fs;vec3 i=floor(x),f=x-i,u=f*f*f*(f*(f*6.-15.)+10.);ivec3 p=ivec3(i);
#define Q(a,b,c) dot(gr(p+ivec3(a,b,c)),f-vec3(a,b,c))
return mix(mix(mix(Q(0,0,0),Q(1,0,0),u.x),mix(Q(0,1,0),Q(1,1,0),u.x),u.y),mix(mix(Q(0,0,1),Q(1,0,1),u.x),mix(Q(0,1,1),Q(1,1,1),u.x),u.y),u.z);}
// 细到像素就停，最后一层淡进来，放大时不会突然跳出细节
float fbm(vec3 p,float f,float g,int N,float w){float s=0.,a=1.;for(int i=0;i<N;i++){float k=1.-smoothstep(.22,.55,f*w*fs);if(k<=0.)break;s+=a*k*n3(p*f+float(i)*7.3);f*=2.07;a*=g;}return s;}
float ridge(vec3 p,float f,float w){float s=0.,a=1.,q=1.;for(int i=0;i<11;i++){float k=1.-smoothstep(.22,.55,f*w*fs);if(k<=0.)break;float r=1.-abs(n3(p*f+float(i)*3.1))*2.1;r*=r;s+=a*k*r*q;q=clamp(r*1.4,0.,1.);f*=2.11;a*=.5;}return s;}
vec3 warp(vec3 p){return vec3(n3(p*1.7+11.),n3(p*1.7+23.),n3(p*1.7+37.));}
// 两块大陆隔一片大洋：sq=离大洋中线多远(左负右正)，rw=大洋半宽
float sq(vec3 p){return dot(p,rn)+.05*n3(p*.8+61.);}
float cont(vec3 p,float w){float c=fbm(p+.32*warp(p),1.25,.53,16,w)+.02;if(rw>0.){float d=abs(sq(p))-rw;c=c*.62+clamp(d*1.5,-.42,.17);}return c;}
float hgt(vec3 p,float w,out float m){float c=cont(p,w);float k=smoothstep(.02,.2,c)*smoothstep(-.12,.28,n3(p*2.3+51.)+.35*n3(p*5.+9.));m=k*ridge(p+.05*warp(p*3.),5.5,w);return c*.55+m*.17;}
float cloud(vec3 p,float w){vec3 q=p+.22*vec3(n3(p*2.2+3.),n3(p*2.2+8.)*.4,n3(p*2.2+15.));q+=.05*vec3(n3(q*9.),n3(q*9.+5.),n3(q*9.+9.));float b=fbm(q*vec3(1.,1.9,1.),2.1,.6,9,w);float la=abs(p.y);b+=.13*exp(-pow(la*7.,2.))+.12*exp(-pow((la-.68)*5.,2.))-.12*exp(-pow((la-.36)*6.,2.));if(rw>0.){float s=sq(p);b+=.62*exp(-pow((s+.02*n3(p*4.+9.))/.040,2.))*(.85+.35*n3(p*7.+40.))-.16*smoothstep(.05,.10,abs(s))*(1.-smoothstep(rw*.8,rw,abs(s)));}return b;}
vec3 surf(vec3 p,float w,vec3 V,out vec3 N,out float wat){
  float m,m2;float h=hgt(p,w,m);vec3 a=normalize(cross(p,abs(p.y)<.95?vec3(0,1,0):vec3(1,0,0))),b=cross(p,a);float e=max(w*1.4,2e-6);
  float hx=hgt(normalize(p+a*e),w,m2),hy=hgt(normalize(p+b*e),w,m2);
  float la=abs(p.y)+.10*n3(p*4.+70.);float wet=fbm(p+3.,1.9,.55,6,w)+.30*exp(-pow(la*4.2,2.))-.34*exp(-pow((la-.40)*5.5,2.))+.14*exp(-pow((la-.76)*5.,2.));
  float d1=fbm(p+5.,38.,.68,12,w),d2=fbm(p+9.,420.,.7,9,w);
  float land=smoothstep(-.0012-w*.4,.0012+w*.4,h);
  if(two>0.)wet+=sq(p)<0.?.13:-.01;vec3 des=mix(vec3(.50,.335,.185),vec3(.36,.20,.105),smoothstep(-.3,.5,d1)),gra=mix(vec3(.17,.175,.062),vec3(.105,.14,.045),smoothstep(-.4,.4,d1)),jun=mix(vec3(.026,.066,.022),vec3(.055,.095,.03),smoothstep(-.4,.5,d1+d2*.4)),tun=mix(vec3(.17,.15,.105),vec3(.10,.11,.075),smoothstep(-.3,.4,d1));
  float W=wet+d1*.10;vec3 c=mix(des,gra,smoothstep(-.12,.04,W));c=mix(c,jun,smoothstep(.05,.2,W+d1*.05));c=mix(c,tun,smoothstep(.72,.82,la));
  c=mix(c,vec3(.19,.15,.115)*(1.+d2*.4),smoothstep(.10,.32,m+d1*.05)*.85);
  float riv=abs(n3(p*9.+.10*vec3(n3(p*31.),n3(p*31.+4.),n3(p*31.+8.))+.022*vec3(n3(p*140.),n3(p*140.+3.),n3(p*140.+6.))+.005*n3(p*700.)))-.0;float rw=.0035+w*1.5;float R=(1.-smoothstep(rw*.35,rw,riv))*step(.004,h)*(1.-smoothstep(.02,.12,m))*smoothstep(-.1,.05,W)*(1.-smoothstep(.004,.02,w));
  c=mix(c,jun*1.05,(1.-smoothstep(rw,rw*7.,riv))*.6*step(R,.5)*(1.-smoothstep(.004,.02,w)));
  c=mix(c,vec3(.025,.07,.085),R);
  c=mix(c,vec3(.44,.37,.25),(1.-smoothstep(.0,.0035,h))*.55);
  c*=1.+d2*.38+d1*.18;
  float snow=max(smoothstep(.86,.93,la),smoothstep(.95-la*.6,1.1-la*.6,m+d1*.05));c=mix(c,vec3(.80,.84,.89),snow);
  vec3 sea=mix(vec3(.018,.12,.14),vec3(.008,.034,.075),smoothstep(0.,.022,-h));sea=mix(sea,vec3(.004,.014,.042),smoothstep(.02,.16,-h));sea=mix(sea,vec3(.72,.78,.84),smoothstep(.90,.93,la+d1*.03));
  N=normalize(p-(a*(hx-h)+b*(hy-h))/e*.115*clamp(pow(w/6e-4,.30),.10,1.)*(1.+snow*.3));N=mix(p,N,land*(1.-R));wat=max(1.-land,R)*(1.-smoothstep(.9,.93,la));return mix(sea,c,land);}
vec3 stars(vec3 d){vec3 c=vec3(0);for(int k=0;k<2;k++){float q=k==0?95.:210.;vec3 g=d*q,i=floor(g);vec3 r=gr(ivec3(i)+k*77)*.5+.5;float b=pow(r.x,k==0?70.:34.);vec3 s=(i+.25+.5*r.yzx)/q;float D=length(normalize(s)-d)/(px0());c+=b*exp(-D*D*1.1)*mix(vec3(1.,.8,.6),vec3(.7,.82,1.),r.z)*(k==0?4.:.7);}
  float mw=exp(-pow(dot(d,normalize(vec3(.35,.8,-.45)))*3.2,2.));float f=fbm(d,3.,.6,6,.004);c+=mw*vec3(.030,.027,.032)*smoothstep(-.25,.7,f)+vec3(.0012,.0016,.003);return c;}
void main(){vec2 q=(v*2.-1.)*vec2(asp,1.)*tf;vec3 rd=normalize(cf+cr*q.x+cu*q.y);
 if(mode>.5){float lo=(v.x*2.-1.)*3.14159,l=(v.y-.5)*3.14159;vec3 p=vec3(cos(l)*sin(lo),sin(l),cos(l)*cos(lo)),N;float wt;vec3 c=surf(p,.003,p,N,wt);c*=.35+1.6*max(0.,dot(N,normalize(p+.6*normalize(cross(vec3(0,1,0),p)))));vec2 g=abs(fract(vec2(lo,l)/3.14159*18.+.5)-.5);if(min(g.x,g.y)<.02)c+=.08;gl_FragColor=vec4(c*2.2,1.);return;}
 float b=dot(cp,rd),D=b*b-cz;vec3 c;float near=length(cp-b*rd);
 if(D>0.&&b<0.){float t=cz/(-b+sqrt(D));vec3 p=normalize(cp+rd*t);float mu=max(.04,-dot(rd,p)),w=px*max(t,1e-6)/sqrt(mu);
  vec3 N;float wat;vec3 al=surf(p,w,-rd,N,wat);float s0=dot(p,S),day=smoothstep(-.10,.16,s0);
  float cl=0.,sh=0.;if(cloudK>0.){float clr=smoothstep(.012,.16,length(p-T));float k=cloudK*mix(smoothstep(.5,1.6,alt),1.,clr);cl=smoothstep(.06,.52,cloud(p,w))*k;sh=smoothstep(.06,.52,cloud(normalize(p+(S-p*s0)*.010),w*2.))*k;}
  vec3 sun=mix(vec3(1.,.42,.17),vec3(1.,.955,.88),smoothstep(-.04,.22,s0))*1.9;
  float nl=max(0.,dot(N,S))*smoothstep(-.06,.1,s0);c=al*(sun*nl*(1.-sh*.72)+vec3(.07,.11,.18)*day*1.1);
  if(two>0.){float s=sq(p),nt=1.-smoothstep(-.05,.16,s0),lk=(1.-wat)*(1.-cl*.85)*deng;
   if(s>0.){float u=smoothstep(-.12,.45,fbm(p+13.,4.,.62,7,w)),z=fbm(p+3.,70.,.8,8,w),ro=pow(1.-min(1.,abs(n3(p*24.+.2*warp(p*9.)))*2.8),40.)*.9+pow(1.-min(1.,abs(n3(p*66.+5.))*2.5),30.)*.7;float li=u*(pow(smoothstep(-.2,1.05,z),4.5)*13.+ro*.75);c+=lk*nt*li*mix(vec3(1.,.62,.27),vec3(.62,.82,1.),smoothstep(.1,.5,n3(p*7.+3.)))*1.3;}
   else{float ve=pow(1.-min(1.,abs(n3(p*7.+.4*warp(p*4.)))*2.3),44.)+.55*pow(1.-min(1.,abs(n3(p*19.+9.))*2.3),36.);float sp=pow(smoothstep(.28,.75,fbm(p+21.,9.,.55,6,w)),2.);c+=lk*(ve*1.25+sp*2.4)*vec3(.16,1.,.70)*(.5+.9*nt);}}
  vec3 H=normalize(S-rd);c+=wat*(1.-cl)*sun*day*(pow(max(0.,dot(N,H)),220.)*.85+pow(max(0.,dot(N,H)),26.)*.06);
  float cg=max(0.,s0);vec3 cc=vec3(.86,.88,.91)*(sun*(cg*.82+.05*day)+vec3(.05,.08,.14)*day);cc*=.82+.35*clamp(cl-sh+.4,0.,1.);c=mix(c,cc,cl*.96);
  float far=smoothstep(.0,.6,alt),rim=pow(1.-mu,3.2);vec3 hz=mix(vec3(.9,.36,.13),vec3(.17,.40,.95),smoothstep(-.02,.3,s0));c=mix(c,hz*day*1.05,clamp(rim*.85+.075*far+.035,0.,.92));
 }else{c=stars(rd);}
 float o=near-1.;if(o>0.&&b<0.){vec3 e=normalize(cp-b*rd);float s=dot(e,S);vec3 g=mix(vec3(1.,.36,.12),vec3(.22,.50,1.),smoothstep(-.05,.3,s));float k=smoothstep(-.22,.25,s);float ew=max(.0075,px*max(alt,.001)*.8);c+=g*k*(exp(-o/ew)*1.35+exp(-o/.028)*.16);}
 if(bk>0.){for(int i=0;i<2;i++){vec3 d=i==0?b1:b2;/*光柱：从地面点往外射*/vec3 w0=cp-d;float bb=dot(rd,d),dd=dot(rd,w0),ee=dot(d,w0),k=1.-bb*bb,sc=(bb*ee-dd)/k,tc=clamp((ee-bb*dd)/k,0.,1.4);sc=max(0.,dot(cp*0.+d*(1.+tc)-cp,rd));float ds=length(cp+rd*sc-d*(1.+tc));vec3 col=i==0?vec3(.35,1.,.72):vec3(1.,.62,.28);float a=exp(-pow(ds/.010,2.))*2.6+exp(-ds/.035)*.5;c+=col*a*bk*(1.-tc/1.45);float g=length(cp+rd*sc-d);c+=col*bk*exp(-g/.06)*1.4;}}
 gl_FragColor=vec4(c,1.);}`;
export class Xingqiu{
  // target:[经度,纬度] 要落下去的地方；sun：太阳相对目标点的方向（东,北,上）
  constructor(scene,{target=[0,20],sun=[-.75,.25,.6],seed=0,fs=1,ocean=0,oceanTilt=0,two=0,b1=[-40,0],b2=[40,0]}={}){const r=Math.PI/180,lo=target[0]*r,la=target[1]*r,T=this.T=new THREE.Vector3(Math.cos(la)*Math.sin(lo),Math.sin(la),Math.cos(la)*Math.cos(lo));this.E=new THREE.Vector3(0,1,0).cross(T).normalize();this.Nn=T.clone().cross(this.E);
    const S=this.E.clone().multiplyScalar(sun[0]).addScaledVector(this.Nn,sun[1]).addScaledVector(T,sun[2]).normalize(),V=()=>({value:new THREE.Vector3()});
    this.m=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({depthTest:false,depthWrite:false,fog:false,uniforms:{T:{value:T},U:V(),S:{value:S},cp:V(),cr:V(),cu:V(),cf:V(),alt:{value:1},tf:{value:1},asp:{value:16/9},px:{value:.001},mode:{value:0},cz:{value:1},seed:{value:seed},fs:{value:fs},rw:{value:ocean},two:{value:two},deng:{value:1},bk:{value:0},b1:{value:this.dir(b1)},b2:{value:this.dir(b2)},rn:{value:this.E.clone().multiplyScalar(Math.cos(oceanTilt)).addScaledVector(this.Nn,Math.sin(oceanTilt)).normalize()},cloudK:{value:1}},vertexShader:'varying vec2 v;uniform vec2 jit;void main(){v=uv+jit;gl_Position=vec4(position.xy,.9999,1.);}',fragmentShader:G.replace('vec3 stars(','float px0(){return px*1.1;}\nvec3 stars(')}));
    this.m.material.uniforms.jit={value:new THREE.Vector2()};this.m.frustumCulled=false;this.m.renderOrder=-10;scene.add(this.m)}
  dir([e,n]){const r=Math.PI/180;return this.T.clone().addScaledVector(this.E,Math.tan(e*r)).addScaledVector(this.Nn,Math.tan(n*r)).normalize()}
  // alt=离地高度(星球半径为1)；swing=还没转到目标正上方的角度；roll 滚转；off=画面偏移
  set(st,{alt,swing=0,swingN=0,roll=0,fov=30,off=[0,0],map=false,cloud=1}){const u=this.m.material.uniforms,d=this.T.clone().addScaledVector(this.E,Math.tan(swing)).addScaledVector(this.Nn,Math.tan(swingN)).normalize(),f=d.clone().negate(),R=new THREE.Vector3(0,1,0).cross(d).normalize(),Up=d.clone().cross(R);
    const c=Math.cos(roll),s=Math.sin(roll),r2=R.clone().multiplyScalar(c).addScaledVector(Up,s),u2=Up.clone().multiplyScalar(c).addScaledVector(R,-s);const tf=Math.tan(fov*Math.PI/360);
    u.cp.value.copy(d).multiplyScalar(1+alt);u.cz.value=alt*(2+alt);u.cf.value.copy(f).addScaledVector(r2,off[0]*tf).addScaledVector(u2,off[1]*tf);u.cr.value.copy(r2);u.cu.value.copy(u2);u.alt.value=alt;u.tf.value=tf;u.asp.value=st.W/st.H;u.px.value=2*tf/st.h;u.mode.value=map?1:0;u.cloudK.value=cloud;const i=(this.k=(this.k||0)+1);u.jit.value.set((((i%st.sub)*.7549)%1-.5)/st.w,(((i%st.sub)*.5698)%1-.5)/st.h)}
}
// 穿云：盖在画面最上面，云丝从中间往外冲。k=浓度0~1，z=越变越小就是在往前冲
export class Yunwu{constructor(scene){this.m=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({transparent:true,depthTest:false,depthWrite:false,uniforms:{k:{value:0},z:{value:1},asp:{value:16/9}},vertexShader:'varying vec2 v;void main(){v=uv*2.-1.;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`varying vec2 v;uniform float k,z,asp;float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float f(vec2 p){float s=0.,a=.5;for(int i=0;i<6;i++){s+=a*n(p);p=p*2.03+7.1;a*=.52;}return s;}
void main(){vec2 q=v*vec2(asp,1.);float A=0.,L=0.;for(int i=0;i<3;i++){float e=fract(z+float(i)/3.),s=mix(3.4,.35,e),w=sin(e*3.1416);vec2 p=q*s+float(i)*19.7;p+=.5*f(p*1.3);float d=smoothstep(.62-.45*k,.98-.45*k,f(p))*w;A=1.-(1.-A)*(1.-d);L+=d*(.75+.5*f(p+.35));}A=mix(A*min(1.,k*2.2),1.,smoothstep(.72,1.,k));gl_FragColor=vec4(mix(vec3(.62,.70,.80),vec3(1.12,1.12,1.10),clamp(L*.55,0.,1.)),A);}`}));this.m.frustumCulled=false;this.m.renderOrder=999;scene.add(this.m)}
 set(k,z){this.m.visible=k>.001;this.m.material.uniforms.k.value=k;this.m.material.uniforms.z.value=z}}

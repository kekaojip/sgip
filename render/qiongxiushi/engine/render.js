// The film's own renderer: solids in, a drawn picture out. Geometry buffers, one crisp shadow, gouache paint, ink with pressure, print.
import { V, M4, program, target, FSQ, rng } from './gl.js';
import { ATLAS } from './mesh.js';

const VS = `#version 300 es
precision highp float; precision highp int;
layout(location=0) in vec3 aP; layout(location=1) in vec4 aN; layout(location=2) in vec4 aC; layout(location=3) in vec4 aK; layout(location=4) in vec2 aU; layout(location=5) in uint aF;
layout(location=6) in vec4 i0; layout(location=7) in vec4 i1; layout(location=8) in vec4 i2; layout(location=9) in vec4 i3;
uniform mat4 uM, uVP, uN; uniform float uNk; uniform sampler2D uPan; uniform float uFold, uT, uSway, uGrow; uniform vec4 uSm;
out vec3 vN; out vec4 vC; flat out vec4 vK; out vec2 vU; out vec3 vW; flat out float vI; out float vE;
void main(){
  vec3 p=aP, n=aN.xyz; vE=1.;
  if(uFold>.5){ int k=int(aF)*3; vec4 a=texelFetch(uPan,ivec2(k%1536,k/1536),0), b=texelFetch(uPan,ivec2((k+1)%1536,(k+1)/1536),0), c=texelFetch(uPan,ivec2((k+2)%1536,(k+2)/1536),0);
    // rows of a 3x4 matrix; the openness of the panel travels in the length of the first row
    float s=length(a.xyz); vE=s-1.; a.xyz/=s; p=vec3(dot(a.xyz,p),dot(b.xyz,p),dot(c.xyz,p))+vec3(a.w,b.w,c.w); n=vec3(dot(a.xyz,n),dot(b.xyz,n),dot(c.xyz,n)); }
  if(uSway>0.) p.xz+=aK.w*uSway*vec2(sin(uT*2.1+p.x*1.7+p.y*1.1+i3.w*3.),cos(uT*1.7+p.z*1.9+i3.w*5.));
  vec4 q=vec4(p,1.); vec3 w=vec3(dot(i0,q),dot(i1,q),dot(i2,q)); vec3 m=vec3(dot(i0.xyz,n),dot(i1.xyz,n),dot(i2.xyz,n));
  w=(uM*vec4(w,1.)).xyz; m=normalize((uNk>.5?mat3(uN):mat3(uM))*m); // uN: a drawing keeps the light of the thing it shows
  if(uSm.w>0.){ float b=max(0.,-dot(m,normalize(uSm.xyz+1e-6))); float r=fract(sin(dot(floor(w.yz*uSm.w*9.+w.xy*5.),vec2(12.9,78.2)))*43758.5); w-=uSm.xyz*b*b*(.25+r); }
  vW=w; vN=m; vC=vec4(aC.rgb*i3.rgb,aC.a); vK=aK; vU=aU; vI=i3.w; gl_Position=uVP*vec4(w,1.); }`;
const FSG = `#version 300 es
precision highp float; precision highp int;
in vec3 vN; in vec4 vC; flat in vec4 vK; in vec2 vU; in vec3 vW; flat in float vI; in float vE;
uniform sampler2D uAtlas; uniform vec4 uTint, uPaper; uniform vec3 uEye; uniform float uFold, uId, uInk; uniform vec4 uClip, uSay;
layout(location=0) out vec4 o0; layout(location=1) out vec4 o1; layout(location=2) out vec4 o2;
void main(){
  if(dot(vec4(vW,1.),uClip)<0.) discard;
  vec3 n=normalize(vN); bool back=dot(n,uEye-vW)<0.; vec3 c=vC.rgb; float mt=vC.a*255.;
  if(vU.x+vU.y>0.){ vec4 t=texture(uAtlas,vU); c=mix(c,t.rgb/max(t.a,.001),t.a); }
  c=mix(c,c*uTint.rgb,uTint.a);
  if(uFold>.5){ float e=clamp(vE,0.,1.); c=back?uPaper.rgb*.96:mix(uPaper.rgb,c,smoothstep(.25,.95,e)); if(e<.6) mt=4.; }
  if(uPaper.w>0.){ float l=dot(c,vec3(.3,.59,.11)); c=mix(c,uPaper.rgb*mix(.70,1.02,smoothstep(.02,.50,l)),uPaper.w); }
  if(back) n=-n;
  float id=mod(vK.x*255.+vK.y*65280.+uId+floor(vI*64.),65535.);
  o0=vec4(c,mt/255.); if(uSay.w>.5) o0=vec4(uSay.rgb,1.); o1=vec4(n,1.); o2=vec4(mod(id,256.)/255.,floor(id/256.)/255.,vK.z*uInk,vK.w); }`;
const FSD = `#version 300 es
precision highp float; in vec3 vW; uniform vec4 uClip; void main(){ if(dot(vec4(vW,1.),uClip)<0.) discard; }`;

const NOISE = `
float N(vec2 p){ return texture(tNo,p).r; }
float fbm(vec2 p){ return texture(tNo,p).r*.5+texture(tNo,p*2.03+.17).g*.27+texture(tNo,p*4.1+.41).b*.15+texture(tNo,p*8.3+.73).a*.08; }
float hash(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }`;
const SKY = `
uniform vec3 uZen,uMid,uHor,uSunC,uCloL,uCloM,uCloD; uniform vec4 uClo; uniform vec4 uSunP;
float billow(vec2 p){ float a=0.,w=.5; for(int i=0;i<5;i++){ a+=w*(1.-abs(texture(tNo,p).r*2.-1.)); p=p*2.07+vec2(.31,.17); w*=.52; } return a; }
// the angle around the horizon jumps by a full turn behind the city (-x). There a second reading of the angle takes over, and the two cloud fields are mixed before they are cut, so no edge shows
float cloD(float az,float y,vec2 L,float env){ vec2 p=vec2((az+uClo.z)*.62,y*1.05)*uClo.y; vec2 q=p+vec2(.012,.02)*(fbm(p*5.)-.5)+L; return billow(q*.55+.2)*.92+.32*billow(q*1.9+.6)-1.12+uClo.x*.62*env-.10*smoothstep(.0,.5,y); }
// deep space, painted: the band of the galaxy in flat steps, dust lanes over it, stars that keep their size on every screen. uSpc: amount, turn, tilt, one pixel as an angle
uniform vec4 uSpc,uAtm,uAtmK; uniform vec3 uAtmC,uG0,uG1,uG2;
float tf(vec3 d,float s){ vec3 a=d*d; a*=a; a/=a.x+a.y+a.z; return fbm(d.zy*s+.13)*a.x+fbm(d.xz*s+.37)*a.y+fbm(d.xy*s+.71)*a.z; }
float h2(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
vec3 space(vec3 d){ float c=cos(uSpc.y),s=sin(uSpc.y); d.xz=vec2(c*d.x-s*d.z,s*d.x+c*d.z); c=cos(uSpc.z); s=sin(uSpc.z); d.xy=vec2(c*d.x-s*d.y,s*d.x+c*d.y);
  float w=tf(d,.19)-.5,w2=tf(d+3.,.47)-.5,w3=tf(d-2.,1.3)-.5,b=abs(d.y+w*.34+w2*.10), g=b+w3*.05; vec3 o=mix(vec3(.034,.046,.118),vec3(.010,.013,.040),smoothstep(.05,.95,b+w2*.25));
  o=mix(o,vec3(.050,.068,.170),smoothstep(.40,.30,g)); o=mix(o,vec3(.090,.092,.225),smoothstep(.265,.195,g)); o=mix(o,vec3(.165,.130,.275),smoothstep(.165,.115,g)); o=mix(o,vec3(.330,.225,.330),smoothstep(.090,.055,g)); o=mix(o,vec3(.640,.470,.440),smoothstep(.040,.012,g)*.85);
  float q=tf(d+5.,.29); o=mix(o,o*vec3(.72,1.30,1.32)+vec3(0.,.006,.012),smoothstep(.54,.64,q)*.8);
  float du=tf(d*vec3(1.,2.6,1.)+9.,.55)+.30*(tf(d-6.,1.6)-.5), ri=abs(d.y+w*.34+w2*.16+.012); o=mix(o,o*vec3(.30,.32,.42)+vec3(.006,.007,.020),smoothstep(.485,.565,du+.08*smoothstep(.08,.0,ri))*smoothstep(.24,.05,b)*.85);
  vec3 a=abs(d); vec2 f; float fc; if(a.x>a.y&&a.x>a.z){ f=d.yz/a.x; fc=d.x>0.?1.:2.; } else if(a.y>a.z){ f=d.xz/a.y; fc=d.y>0.?3.:4.; } else { f=d.xy/a.z; fc=d.z>0.?5.:6.; } float sq=1./(1.+dot(f,f)*.55);
  for(int l=0;l<4;l++){ float n=l==0?9.:l==1?31.:l==2?83.:171.; vec2 g=f*n,i=floor(g),k=i+vec2(fc*311.,float(l)*97.+500.); float h=h2(k),den=(l==0?.24:l==1?.30:l==2?.34:.40)*mix(1.5,.55,smoothstep(.0,.55,b)); if(h>den) continue;
    vec2 v=(g-i-.18-.64*vec2(h2(k+19.7),h2(k+71.3)))/n*sq/uSpc.w; float u=h2(k+137.1),r=l==0?mix(1.25,2.5,u*u*u):l==1?mix(.80,1.35,u*u):l==2?mix(.52,.86,u):mix(.34,.56,u), m=length(v); float on=smoothstep(r+.55,r-.35,m)*min(1.,r*1.25); vec3 sc=mix(vec3(.62,.76,1.),mix(vec3(1.,.97,.90),vec3(1.,.70,.46),step(.86,u)),smoothstep(.25,.60,h2(k+211.9)));
    if(l==0&&u>.45){ vec2 e=abs(v); on=max(on,.85*max(smoothstep(1.,0.,e.x/(r*5.5)+e.y/(r*.62)),smoothstep(1.,0.,e.y/(r*5.5)+e.x/(r*.62)))); on+=.16*exp(-m*m/(r*r*16.)); }
    o=mix(o,sc*(l==0?1.35:l==1?1.12:l==2?.80:.56),clamp(on,0.,1.)); }
  return o; }
// the air of a planet seen from outside: a bright line on the limb, then a soft blue that thins out
vec3 halo(vec3 c,vec3 eye,vec3 d){ vec3 oc=uAtm.xyz-eye; float tr=dot(oc,d), tc=max(tr,0.); vec3 cp=oc-d*tc; float h=length(cp)/uAtm.w-1.; if(h<0.) h=0.; float day=smoothstep(-.42,.30,dot(-normalize(cp),uSun)); return c+uAtmC*day*(uAtmK.y*exp(-h*uAtmK.x)+uAtmK.z*exp(-h*uAtmK.x*.22))*exp(min(tr,0.)/uAtm.w*2.2); }
vec3 sky(vec3 d){ float A=atan(d.z,d.x), A2=A<0.?A+6.2831853:A, Aw=A<0.?smoothstep(-3.05,-2.65,A):1.;
  float y=d.y; vec3 c=mix(uHor,uMid,smoothstep(-.02,.22,y)); c=mix(c,uZen,smoothstep(.16,.85,y));
  c*=1.+.035*(mix(fbm(vec2(A2*.7,y*2.4)),fbm(vec2(A*.7,y*2.4)),Aw)-.5)*2.;
  float s=dot(d,uSun); c+=uSunC*(.55*pow(max(s,0.),18.)+.25*pow(max(s,0.),4.))*uSunP.y;
  float r=acos(clamp(s,-1.,1.)); if(uSunP.x>0.) c=mix(c,uSunC*1.6,smoothstep(uSunP.x*1.03,uSunP.x*.97,r));
  if(uClo.x>0.){ 
    float base=uClo.w, env=smoothstep(base-.05,base+.03,y)*(1.-smoothstep(base+.10,base+.62,y));
    vec2 L=normalize(vec2(dot(uSun,vec3(-sin(A),0.,cos(A))),max(uSun.y,.25)))*.034*uClo.y; float D=cloD(A,y,vec2(0.),env), E=cloD(A,y,L,env); if(Aw<1.){ D=mix(cloD(A2,y,vec2(0.),env),D,Aw); E=mix(cloD(A2,y,L,env),E,Aw); }
    float a=smoothstep(.0,.022,D); float l=smoothstep(-.012,.02,D-E); vec3 cc=mix(uCloM,uCloL,l); cc=mix(cc,uCloD,(1.-l)*smoothstep(.10,.30,D)*.8); cc=mix(cc,mix(uHor,uMid,.35),.55*(1.-smoothstep(base,base+.14,y)));
    cc+=uSunC*(.42*exp(-r*r*55.)+.30*exp(-r*r*700.))*uSunP.y; c=mix(c,cc,a); }
  if(uSpc.x>0.){ c=mix(c,space(d),uSpc.x); if(uSunP.x>0.){ c=mix(c,uSunC*1.6,smoothstep(uSunP.x*1.04,uSunP.x*.96,r)); float e=max(0.,r-uSunP.x); c+=uSunC*(.55*exp(-e*26.)+.13*exp(-e*6.))*uSunP.y; } } return c; }`;
const PAINT = `#version 300 es
precision highp float; precision highp int; precision highp sampler2DShadow;
in vec2 uv; layout(location=0) out vec4 o; layout(location=1) out vec4 oT;
uniform sampler2D tA,tN,tK,tD,tNo; uniform sampler2DShadow tS;
uniform mat4 uIVP,uVP,uLVP; uniform vec3 uEye,uSun,uLampP,uKey,uAmb,uSkyA,uBou,uFog,uRimC,uDeep; uniform vec4 uTone,uFogP,uRim; uniform float uSeed,uLampOn,uT,uNear,uFar,uAO; uniform vec2 uRes;
uniform vec4 uLP[8], uLC[8]; uniform vec4 uLampK;
uniform vec3 uWa,uWb,uWc,uWd,uPapC,uPapS; uniform vec4 uWh; uniform float uWhK;
${NOISE}${SKY}
vec3 wp(vec2 q,float z){ vec4 h=uIVP*vec4(vec3(q,z)*2.-1.,1.); return h.xyz/h.w; }
float tri(vec3 p,vec3 n,vec2 s){ vec3 a=abs(n); a/=a.x+a.y+a.z; return fbm(p.zy*s.yx)*a.x+fbm(p.xz*s)*a.y+fbm(p.xy*s)*a.z; }
void main(){
  float z=texture(tD,uv).r; vec4 A=texture(tA,uv); vec4 K=texture(tK,uv);
  vec3 P=wp(uv,min(z,.9999999)); vec3 rd=normalize(P-uEye); float mt=floor(A.a*255.+.5);
  if(z>=1.){ vec3 sk=sky(rd); if(uAtm.w>0.) sk=halo(sk,uEye,rd); if(uWhK>0.) sk=mix(sk,uPapC*1.02,uWhK*smoothstep(.82,1.0,uWh.w/900.+(fbm(rd.xy*.6)-.5)*.3)); o=vec4(sk,0.); oT=vec4(1.,0.,0.,0.); return; }
  vec3 N=normalize(texture(tN,uv).xyz), b=A.rgb; float dist=length(P-uEye);
  vec3 L=uLampOn>.5?normalize(uLampP-P):uSun; float ndl=dot(N,L);
  float soft=mt==1.?.42:.35; float br=tri(P,N,vec2(.11,.23)*(mt==1.?1.:.6)); float br2=tri(P+7.,N,vec2(.9,.16));
  // shadow with a brushed edge
  vec4 q=uLVP*vec4(P+N*(.004+dist*.0006)+ (br-.5)*uTone.z*.10*clamp(dist*.07,.015,1.)*vec3(1.,0.,1.),1.); q.xyz=q.xyz/q.w*.5+.5; float sh=uLampOn>.5&&q.w>0.?1.:1.; if(all(greaterThan(q.xyz,vec3(.001)))&&all(lessThan(q.xyz,vec3(.999)))){ vec2 px=1./vec2(textureSize(tS,0)); sh=0.; for(int i=0;i<9;i++) sh+=texture(tS,vec3(q.xy+px*(vec2(i%3,i/3)-1.)*1.1,q.z-.00035)); sh/=9.; if(uLampOn<.5){ vec2 bd=abs(q.xy-.5)*2.; sh=mix(sh,1.,smoothstep(.90,.99,max(bd.x,bd.y))); } }
  float lf=1.; if(uLampOn>.5){ if(q.w<=0.) sh=0.; float cr=length(q.xy*2.-1.)+(br-.5)*.10; sh*=smoothstep(uLampK.y,uLampK.y-.05,cr); if(uLampK.x>0.){ float fd=1.-length(uLampP-P)/uLampK.x+(br-.5)*.20; lf=smoothstep(.0,.05,fd)*.36+smoothstep(.34,.39,fd)*.30+smoothstep(.60,.65,fd)*.34; } }
  float th=uTone.x+(br-.5)*uTone.z*soft, wd=uTone.y*(mt==1.?2.2:1.);
  float lit=smoothstep(th-wd,th+wd,ndl)*smoothstep(.35,.65,sh)*lf;
  // corners go one tone deeper
  float ao=0.; if(uAO>0.){ float R=clamp(uAO/dist,.0025,.10), a0=hash(uv*uRes+uSeed)*6.283; float asp=uRes.x/uRes.y; for(int i=0;i<12;i++){ float f=(float(i)+.5)/12., a=a0+float(i)*2.39996; vec2 d=vec2(cos(a),sin(a)*asp)*R*sqrt(f); vec3 S=wp(uv+d,texture(tD,uv+d).r)-P; float l=length(S); ao+=max(0.,dot(N,S/max(l,1e-4))-.12)*smoothstep(uAO*2.4,uAO*.4,l); } ao=clamp(ao/12.*2.6,0.,1.); }
  float dk=smoothstep(.22,.36,ao+(br2-.5)*.25*soft);
  vec3 amb=mix(uBou,uSkyA,N.y*.5+.5)*uAmb; vec3 shd=b*amb; shd=mix(shd,shd*uDeep,max(dk*.85,smoothstep(.05,-.75,ndl)*.35)); vec3 lt=b*uKey; vec3 c=mix(shd,lt,lit*(1.-dk*.55));
  // small lamps: two flat steps each
  float ll=0.; for(int i=0;i<8;i++){ if(uLC[i].a<=0.) continue; vec3 d=uLP[i].xyz-P; float l=length(d); float f=max(0.,1.-l/uLP[i].w); f*=.35+.65*clamp(dot(N,d/l)*1.2+.15,0.,1.); f+=(br-.5)*.16*soft; float s=smoothstep(.10,.13,f)*.34+smoothstep(.34,.37,f)*.33+smoothstep(.62,.65,f)*.33; c+=b*uLC[i].rgb*uLC[i].a*s; ll=max(ll,s); }
  // gloss, a hard painted shape
  vec3 H=normalize(L-rd); float sp=pow(max(dot(N,H),0.),mix(18.,140.,K.a)); if(K.a>.02&&mt!=2.) c=mix(c,mix(uKey,vec3(1.),.6),smoothstep(.5,.56,sp*(.6+.7*br))*lit*min(1.,K.a*1.6));
  float fr=1.-max(dot(N,-rd),0.); if(uRim.w>0.) c+=uRimC*b*smoothstep(.62,.70,fr)*smoothstep(.0,.25,dot(N,uRim.xyz))*uRim.w;
  if(mt==1.){ c*=1.+(br2-.5)*.17+(br-.5)*.13; c=mix(c,c*vec3(1.05,.99,.93),smoothstep(.45,.62,br)*.7); }
  if(mt==4.){ float g=N_paper(P); c*=1.; c+=g*0.; }
  if(mt==2.){ c=b*(1.+K.a*1.2); lit=1.; }
  if(mt==3.){ // sea: depth tones from the slope, light coming through the lip, foam drawn as cells
    float lip=smoothstep(.25,.95,K.a); float s=N.y; vec3 w=mix(uWa,uWb,smoothstep(.25,.62,1.-s+.25*lip+(br-.5)*.35)); w=mix(w,uWc,smoothstep(.55,.62,lip+(br2-.5)*.5)); w=mix(w,mix(w,uWc,.42),smoothstep(.45,.55,A.g+(br-.5)*.25)*(1.-.6*lip)); w=mix(w*.80,w,lit); float rf=smoothstep(.86,.9,pow(max(dot(N,H),0.),22.)*(.55+.9*br2)); w=mix(w,uWd,rf*lit); c=mix(w,uWd*mix(.86,1.,lit),step(.5,A.r)*0.); c=mix(w,uWd*mix(vec3(.72,.80,.90),vec3(1.),lit),smoothstep(.48,.52,A.r)); }
  if(mt==7.){ vec3 bc=c; float vl=(K.a-.55)*1.5, up=N.y*.30+ndl*.70*(.25+.75*smoothstep(.35,.65,sh))+vl*.62+(br-.5)*.42; vec3 dk=mix(uCloD*.93,mix(uCloD,uCloM,.42),smoothstep(-.34,-.29,up)); dk=mix(dk,mix(uCloD,uCloM,.62),smoothstep(-.20,-.165,up)*.8); c=mix(dk,uCloM,smoothstep(-.10,-.05,up)); c=mix(c,mix(uCloM,uCloL,.42),smoothstep(.20,.25,up)); c=mix(c,mix(uCloM,uCloL,.85),smoothstep(.44,.48,up)); c=mix(c,uCloL*1.04,smoothstep(.70,.74,up)); c*=bc; lit*=.35; }
  if(mt==8.&&uAtm.w>0.){ // the Earth close by: relief, woods, weather with its shadow on the ground, the sun on the water
    vec3 n0=normalize(P-uAtm.xyz), g=vec3(dot(uG0,n0),dot(uG1,n0),dot(uG2,n0)), so=vec3(dot(uG0,uSun),dot(uG1,uSun),dot(uG2,uSun)); float oc=step(b.r*1.5,b.b);
    float n1=tf(g+3.,.55),n2=tf(g+6.,2.1),n4=tf(g+7.,7.), r1=tf(g+1.,1.5)-tf(normalize(g+so*.030)+1.,1.5), r2=tf(g+2.,5.2)-tf(normalize(g+so*.0095)+2.,5.2), rl=r1*3.6+r2*2.1; float hi=smoothstep(.50,.60,tf(g+11.,.42));
    vec3 l=b; l=mix(l,l*vec3(.60,.80,.62),smoothstep(.51,.56,n2*.7+n1*.3)*.85); l=mix(l,l*vec3(1.20,1.10,.84),smoothstep(.47,.43,n1)); l=mix(l,l*vec3(1.02,.88,.78),hi*.6); float e=rl*(.55+1.5*hi)+(n4-.5)*.10; l*=1.+.16*smoothstep(.05,.10,e)+.16*smoothstep(.17,.23,e)-.15*smoothstep(-.05,-.10,e)-.16*smoothstep(-.17,-.23,e); l=mix(l,vec3(.96,.97,1.),smoothstep(.12,.18,e)*hi);
    vec3 w=b*(1.+(n1-.5)*.7+(n2-.5)*.25); w=mix(w,b*vec3(1.22,1.32,1.16),smoothstep(.55,.60,n2)*.35); w+=vec3(1.,.86,.62)*smoothstep(.40,.60,pow(max(dot(N,H),0.),22.)*(.6+.8*n4))*.70; b=mix(l,w,oc);
    vec3 q0=(vec3(tf(g+1.,.20),tf(g+5.,.20),tf(g+8.,.20))-.5)*1.7, qa=(g+q0)*vec3(1.,1.8,1.), qb=(normalize(g+so*.020)+q0)*vec3(1.,1.8,1.); float ca=tf(qa,.40)*.60+tf(qa+3.,1.5)*.27+tf(qa+6.,5.6)*.13, cb=tf(qb,.40)*.60+tf(qb+3.,1.5)*.27+tf(qb+6.,5.6)*.13;
    b*=mix(vec3(1.),vec3(.46,.54,.76),smoothstep(.530,.552,cb)*.85); float cv=smoothstep(.532,.543,ca), rr=(ca-cb); vec3 cc=mix(vec3(.70,.79,.95),vec3(.90,.94,1.),smoothstep(-.016,-.006,rr)); cc=mix(cc,vec3(1.03,1.02,1.0),smoothstep(.000,.009,rr)); cc=mix(cc,vec3(1.06,1.05,1.02),smoothstep(.56,.58,ca)*.6); b=mix(b,cc,cv); }
  if(mt==8.){ float dy=dot(N,uSun),s1=smoothstep(-.16,-.05,dy+(br-.5)*.14),s2=smoothstep(.02,.10,dy+(br-.5)*.16),s3=smoothstep(.30,.42,dy+(br-.5)*.20); c=mix(b*uAtmK.w*vec3(.30,.42,1.),b*vec3(.34,.38,.62),s1); c=mix(c,b*vec3(.74,.76,.88),s2); c=mix(c,b*uKey,s3); float f=1.-max(dot(N,-rd),0.); f=f*f*f; c=mix(c,uAtmC*(.05+.95*smoothstep(-.20,.40,dy)),clamp(f,0.,1.)*.86); lit=s2; }
  float wk=0.; if(uWhK>0.&&mt!=9.){ float wr=length(P-uWh.xyz)+(br-.5)*uWh.w*.10+(br2-.5)*1.2; float bw=.35+uWh.w*.010; wk=smoothstep(uWh.w,uWh.w-bw*.35,wr)*uWhK; vec3 pc=uPapC*mix(uPapS,vec3(1.03),lit*.8+.2); c=mix(c,pc,wk); float ra=smoothstep(bw*.5,bw*.3,abs(wr-uWh.w-bw*.9)), rb=smoothstep(bw*.5,bw*.3,abs(wr-uWh.w-bw*2.3)); c=mix(c,vec3(.85,.25,.18),ra*uWhK); c=mix(c,vec3(.18,.38,.77),rb*uWhK); }
  float fg=1.-exp(-max(0.,dist-uFogP.x)*uFogP.y); fg*=mix(1.,exp(-max(0.,P.y-uFogP.w)*.02),.6); fg=min(fg,uFogP.z); vec3 fc=mix(uFog,uFog+uSunC*.25,pow(max(dot(rd,uSun),0.),6.)*uSunP.y); c=mix(c,fc,fg);
  o=vec4(c,(mt==1.||mt==7.||mt==3.||mt==8.)?1.:0.); oT=vec4(lit,max(fg*(1.-wk),0.),mt==2.?1.-wk:0.,1.); }`.replace('N_paper(P)', '0.');
// brushwork: every painted pixel takes the calmest of four neighbourhoods, so edges stay and noise becomes strokes
const KUWA = `#version 300 es
precision highp float; in vec2 uv; out vec4 o; uniform sampler2D tC; uniform vec2 uPx; uniform float uR;
void main(){ vec4 c0=texture(tC,uv); if(c0.a<.5||uR<=0.){ o=c0; return; } vec3 best=c0.rgb; float mv=1e9;
 for(int k=0;k<4;k++){ vec2 s=vec2(k%2==0?1.:-1.,k/2==0?1.:-1.); vec3 m=vec3(0.),v=vec3(0.); for(int i=0;i<4;i++) for(int j=0;j<4;j++){ vec3 c=texture(tC,uv+s*vec2(i,j)*uPx*uR).rgb; m+=c; v+=c*c; } m/=16.; v=abs(v/16.-m*m); float q=v.r+v.g+v.b; if(q<mv){ mv=q; best=m; } } o=vec4(best,c0.a); }`;
const EDGE = `#version 300 es
precision highp float; in vec2 uv; out vec4 o; uniform sampler2D tN,tK,tD,tL,tNo; uniform vec2 uPx; uniform float uSeed,uNear,uFar,uWob; uniform vec4 uEd;
float lz(float z){ return uNear*uFar/(uFar-z*(uFar-uNear)); }
float ID(vec4 k){ return floor(k.r*255.+.5)+floor(k.g*255.+.5)*256.; }
void main(){ vec2 w=(vec2(texture(tNo,uv*vec2(3.1,1.9)+uSeed*.371).r,texture(tNo,uv*vec2(2.7,2.1)+.5+uSeed*.219).g)-.5)*2.*uWob*uPx; vec2 p=uv+w;
  float z0=texture(tD,p).r,d0=lz(z0); vec4 k0=texture(tK,p); vec3 n0=texture(tN,p).xyz; float i0=ID(k0),e=0.,cr=0.,sh=0.,t0=texture(tL,p).r; if(z0>=1.) k0.b=0.;
  for(int q=0;q<2;q++){ vec2 u=p+(q==0?vec2(uPx.x,0.):vec2(0.,uPx.y)), m=p-(q==0?vec2(uPx.x,0.):vec2(0.,uPx.y)); float z1=texture(tD,u).r,d1=lz(z1); vec4 k1=texture(tK,u); if(z1>=1.) k1.b=0.; float own=d1<d0?k1.b:k0.b;
    if(abs(ID(k1)-i0)>.5||(z0>=1.)!=(z1>=1.)) e=max(e,own);
    else { float dm=lz(texture(tD,m).r); float curv=abs(d1+dm-2.*d0); if(curv>uEd.x*min(d0,min(d1,dm))+.0015) e=max(e,own*.92); float c=dot(n0,texture(tN,u).xyz); if(c<uEd.y) cr=max(cr,k0.b*uEd.z*smoothstep(uEd.y,uEd.y-.35,c)); }
    if(abs(texture(tL,u).r-t0)>.5) sh=1.; }
  o=vec4(e,cr,sh,clamp(log2(1.+min(d0,lz(texture(tD,p+uPx).r)))/12.,0.,1.)); }`;
const INK = `#version 300 es
precision highp float; in vec2 uv; layout(location=0) out vec4 o; uniform sampler2D tC,tE,tL,tNo,tD; uniform vec2 uPx; uniform vec4 uLine; uniform vec3 uInkC; uniform float uSeed,uGen,uLit; uniform vec3 uPap;
void main(){ vec4 c=texture(tC,uv); float a=0.,ac=0.,as=0.; float n=texture(tNo,uv*vec2(5.3,3.1)+uSeed*.13).r;
  for(int i=-4;i<=4;i++) for(int j=-4;j<=4;j++){ vec2 d=vec2(i,j); vec4 e=texture(tE,uv+d*uPx); if(e.r+e.g+e.b<=0.) continue; float l=length(d+.5); float dist=exp2(e.a*12.)-1.; float w=uLine.x*mix(1.,uLine.y,clamp(dist/uLine.z,0.,1.))*(.50+1.0*n);
    a=max(a,(e.r>0.?1.:0.)*clamp(w*e.r-l+.7,0.,1.)); ac=max(ac,(e.g>0.?1.:0.)*clamp(w*e.g-l+.55,0.,1.)); as=max(as,(e.b>0.?1.:0.)*clamp(w*.62-l+.5,0.,1.)); }
  vec4 T=texture(tL,uv); float fade=1.-T.g*.92; vec3 ink=mix(uInkC,c.rgb*c.rgb*.55,uLine.w); vec3 r=mix(c.rgb,ink,max(a,ac*.85)*fade*(1.-.35*T.r*uLit));
  if(uGen>0.){ float hat=smoothstep(.55,.2,abs(fract((uv.x*1.78+uv.y)*150.+n*.6)-.5)); vec3 g=uPap*(1.-.04*texture(tNo,uv*9.).g); g=mix(g,vec3(.33,.52,.86),(1.-T.r)*T.a*hat*.42); g=mix(g,vec3(.25,.42,.85),as*.8); g=mix(g,vec3(.86,.22,.18),ac*.9); g=mix(g,vec3(.17,.16,.19),a*(.75+.25*n)); r=mix(r,g,uGen); }
  o=vec4(r,T.b); }`;
// light standing in the air: the shadow picture walked along every ray, a quarter of the size, then softened
const SHAFT = `#version 300 es
precision highp float; precision highp sampler2DShadow; in vec2 uv; out vec4 o; uniform sampler2D tD,tNo; uniform sampler2DShadow tS; uniform mat4 uIVP,uLVP; uniform vec3 uEye,uLampP; uniform vec4 uSh,uLampK,uShB; uniform float uLampOn,uSeed; uniform vec2 uRes;
float hash(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
void main(){ float z=texture(tD,uv).r; vec4 h=uIVP*vec4(vec3(uv,min(z,.99999))*2.-1.,1.); vec3 P=h.xyz/h.w, d=P-uEye; float L=min(length(d),uSh.y); d=normalize(d); float j=hash(floor(uv*uRes)), s=0.; for(int i=0;i<44;i++){ float t=(float(i)+j)/44.*L; vec3 p=uEye+d*t; if(p.z<uShB.x||p.z>uShB.y||p.y<uShB.z||p.y>uShB.w) continue; vec4 q=uLVP*vec4(p,1.); if(q.w<=0.) continue; q.xyz=q.xyz/q.w*.5+.5; float v=0.; if(all(greaterThan(q.xyz,vec3(.001)))&&all(lessThan(q.xyz,vec3(.999)))) v=texture(tS,vec3(q.xy,q.z-.0006)); if(uLampOn>.5){ float r=length(q.xy*2.-1.); v*=smoothstep(uLampK.y,uLampK.y-.12,r); float l=length(uLampP-p); v*=1./(1.+l*l*uSh.w); } float du=texture(tNo,p.xy*uSh.z+p.z*.3+vec2(0.,uSeed*.0006)).r*texture(tNo,p.zy*uSh.z*1.7+vec2(uSeed*.0009,0.)).g; s+=v*(.45+2.2*du); } o=vec4(1.-exp(-s/44.*L*uSh.x)); }`;
// focus: what is not looked at goes soft, the way a painted background sits behind a cel
const DOF = `#version 300 es
precision highp float; in vec2 uv; out vec4 o; uniform sampler2D tC,tD; uniform vec2 uPx; uniform vec4 uF; uniform float uNear,uFar,uSeed;
float lz(float z){ return uNear*uFar/(uFar-z*(uFar-uNear)); }
float coc(float d){ float c=(d-uF.x)/d; float a=max(0.,abs(c)-uF.w); return min(a*uF.y,uF.z)*sign(c); }
void main(){ float d0=lz(texture(tD,uv).r), c0=coc(d0); vec4 s=textureLod(tC,uv,0.); float w=1.; vec4 a=s; const float K=120.; for(int i=1;i<120;i++){ float r=sqrt(float(i)/K)*uF.z, an=float(i)*2.39996+uSeed*.7; vec2 q=uv+vec2(cos(an),sin(an))*r*uPx; float d=lz(texture(tD,q).r), c=coc(d); float k=(c<0.||d<d0)?abs(c):min(abs(c),abs(c0)+.0); float g=smoothstep(r-1.,r+1.,k+.001); float L=log2(max(1.,min(uF.z,k*1.15)*.162*.95)); /* the gap between two samples is read from a softer copy of the picture: no edge comes back twice */ a+=textureLod(tC,q,L)*g; w+=g; } o=a/w; }`;
const DOWN = `#version 300 es
precision highp float; in vec2 uv; out vec4 o; uniform sampler2D tC; uniform vec2 uPx; uniform vec4 uB;
void main(){ vec4 s=vec4(0.); for(int i=0;i<4;i++) s+=texture(tC,uv+uPx*(vec2(i%2,i/2)*2.-1.)); s*=.25; if(uB.x>0.){ float l=max(s.r,max(s.g,s.b)); s.rgb*=smoothstep(uB.x,uB.x+.25,l)+s.a*uB.y; } o=vec4(s.rgb,s.a); }`;
const UP = `#version 300 es
precision highp float; in vec2 uv; out vec4 o; uniform sampler2D tC,tB; uniform vec2 uPx; uniform float uK;
void main(){ vec3 s=vec3(0.); for(int i=0;i<9;i++){ vec2 d=vec2(i%3,i/3)-1.; s+=texture(tC,uv+d*uPx).rgb*(d.x==0.?2.:1.)*(d.y==0.?2.:1.); } o=vec4(s/16.*uK+texture(tB,uv).rgb,1.); }`;
const POST = `#version 300 es
precision highp float; in vec2 uv; out vec4 o; uniform sampler2D tC,tB,tNo,tSh; uniform vec3 uAir; uniform vec2 uRes; uniform float uSeed,uBloom,uGrain,uVig,uCA,uFade,uImp,uImpS,uSpd,uFlash; uniform vec3 uFlashC,uImpA,uImpB,uLift,uGain; uniform vec4 uRot,uSpC; uniform vec2 uWeave;
${NOISE}
precision highp int; uint pcg(uint v){ uint a=v*747796405u+2891336453u; uint b=((a>>((a>>28u)+4u))^a)*277803737u; return (b>>22u)^b; } float gr(int k){ ivec2 p=ivec2(gl_FragCoord.xy); return float(pcg(uint(p.x)+pcg(uint(p.y)+pcg(uint(k)))))/4294967295.; }
vec3 S(vec2 p){ return texture(tC,p).rgb; }
void main(){ vec2 a=vec2(uRes.x/uRes.y,1.); vec2 q=(uv-.5)*a; float c0=cos(uRot.x),s0=sin(uRot.x); q=mat2(c0,-s0,s0,c0)*q*uRot.y; vec2 p=q/a+.5+uWeave;
  vec2 d=(p-.5); float r2=dot(d*a,d*a); vec3 c; if(uCA>0.){ c=vec3(S(p+d*uCA*r2).r,S(p).g,S(p-d*uCA*r2).b); } else { vec2 h=.25/uRes; c=(S(p+h)+S(p-h)+S(p+vec2(h.x,-h.y))+S(p+vec2(-h.x,h.y)))*.25; }
  if(uAir.r+uAir.g+uAir.b>0.){ float a1=texture(tSh,p).r; c=1.-(1.-clamp(c,0.,1.))*(1.-clamp(uAir*a1,0.,1.)); }
  vec3 b=texture(tB,p).rgb; c=1.-(1.-clamp(c,0.,1.))*(1.-clamp(b*uBloom,0.,1.));
  if(uSpd>0.){ vec2 v=(p-uSpC.xy)*a; float an=atan(v.y,v.x), rr=length(v); float k=texture(tNo,vec2(an*2.9+uSeed*.37,uSeed*.11)).r*.6+texture(tNo,vec2(an*9.1+uSeed*.7,.3)).g*.4; float l=smoothstep(.60,.66,k)*smoothstep(uSpC.z,uSpC.z+.45,rr); c=mix(c,uFlashC,l*uSpd); }
  if(uImp>0.){ float l=dot(c,vec3(.3,.59,.11)); vec2 v=(p-uSpC.xy)*a; float an=atan(v.y,v.x); float h=texture(tNo,vec2(an*6.3+uSeed*.7,length(v)*.05)).r; float t=smoothstep(uImpS-.02,uImpS+.02,l+(h-.5)*.55*smoothstep(.05,.5,length(v))); vec3 m=mix(uImpA,uImpB,t); c=mix(c,m,uImp); }
  c=c*uGain+uLift*(1.-c); c=mix(c,uFlashC,uFlash);
  float g=gr(int(uSeed)*2)+gr(int(uSeed)*2+1)-1.; c+=g*uGrain*(1.-.5*c); c*=1.-uVig*smoothstep(.35,1.05,length(q)); c*=1.-uFade; o=vec4(c,1.); }`;

const ID12 = new Float32Array([1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 1, 1, 0]);
export class Renderer {
  constructor(cv, w, h, ss = 2, { shadow = 4096 } = {}) {
    const gl = this.gl = cv.getContext('webgl2', { antialias: false, alpha: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' }); if (!gl) throw new Error('no WebGL2'); if (!gl.getExtension('EXT_color_buffer_float')) throw new Error('no float targets'); gl.getExtension('OES_texture_float_linear'); this.aniso = gl.getExtension('EXT_texture_filter_anisotropic');
    this.w = w; this.h = h; this.W = Math.round(w * ss); this.H = Math.round(h * ss); this.ss = ss; const W = this.W, H = this.H;
    this.G = target(gl, W, H, ['rgba8', 'rgba16f', 'rgba8'], true); this.SM = target(gl, shadow, shadow, [], 'compare'); this.Pt = target(gl, W, H, ['rgba16f', 'rgba8']); this.K = target(gl, W, H, ['rgba16f']); this.E = target(gl, W, H, ['rgba8']); this.I = target(gl, W, H, ['rgba16f']);
    gl.bindTexture(gl.TEXTURE_2D, this.E.tex[0]); for (const q of [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER]) gl.texParameteri(gl.TEXTURE_2D, q, gl.NEAREST);
    this.B = []; let bw = W, bh = H; for (let i = 0; i < 7; i++) { bw = Math.max(2, bw >> 1); bh = Math.max(2, bh >> 1); this.B.push([target(gl, bw, bh, ['rgba16f']), target(gl, bw, bh, ['rgba16f'])]); }
    this.S1 = target(gl, W >> 2, H >> 2, ['rgba16f']); this.S2 = target(gl, W >> 2, H >> 2, ['rgba16f']); this.Q = target(gl, w, h, ['rgba16f']);
    const P = (v, f, n) => program(gl, v, f, n); this.p = { g: P(VS, FSG, 'gbuffer'), d: P(VS, FSD, 'shadow'), paint: P(FSQ, PAINT, 'paint'), kuwa: P(FSQ, KUWA, 'brush'), edge: P(FSQ, EDGE, 'edge'), ink: P(FSQ, INK, 'ink'), shaft: P(FSQ, SHAFT, 'shaft'), dof: P(FSQ, DOF, 'focus'), down: P(FSQ, DOWN, 'down'), up: P(FSQ, UP, 'up'), post: P(FSQ, POST, 'post') };
    this.no = this.noise(); this.empty = gl.createVertexArray(); this.white = this.tex(1, 1, new Uint8Array([0, 0, 0, 0])); this.atlas = this.white; this.idb = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, this.idb); gl.bufferData(gl.ARRAY_BUFFER, ID12, gl.STATIC_DRAW); gl.enable(gl.DEPTH_TEST); gl.vertexAttribI4ui(5, 0, 0, 0, 0);
  }
  tex(w, h, data) { const gl = this.gl, t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, w, h, 0, gl.RGBA, gl.UNSIGNED_BYTE, data); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); return t; }
  // smooth noise that tiles, four independent fields
  noise() { const n = 256, r = rng(77), D = new Uint8Array(n * n * 4); for (let c = 0; c < 4; c++) { const g = 16 << (c % 2), G = [...Array(g * g)].map(() => r()); for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const u = x / n * g, v = y / n * g, i = Math.floor(u), j = Math.floor(v), f = u - i, k = v - j, s = f * f * (3 - 2 * f), t = k * k * (3 - 2 * k), a = (p, q) => G[(q % g) * g + p % g]; D[(y * n + x) * 4 + c] = 255 * ((a(i, j) * (1 - s) + a(i + 1, j) * s) * (1 - t) + (a(i, j + 1) * (1 - s) + a(i + 1, j + 1) * s) * t); } } const t = this.tex(n, n, D), gl = this.gl; for (const q of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T]) gl.texParameteri(gl.TEXTURE_2D, q, gl.REPEAT); gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); return t; }
  loadAtlas() { if (!ATLAS.cv) return; const gl = this.gl, t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, gl.RGBA, gl.UNSIGNED_BYTE, ATLAS.cv); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false); gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); if (this.aniso) gl.texParameterf(gl.TEXTURE_2D, this.aniso.TEXTURE_MAX_ANISOTROPY_EXT, 8); this.atlas = t; }
  model(mesh, dyn = false) {
    const gl = this.gl, n = mesh.nv, B = new ArrayBuffer(n * 28), f = new Float32Array(B), b = new Int8Array(B), u = new Uint8Array(B), s = new Uint16Array(B);
    for (let i = 0; i < n; i++) { const o = i * 28; f[i * 7] = mesh.P[i * 3]; f[i * 7 + 1] = mesh.P[i * 3 + 1]; f[i * 7 + 2] = mesh.P[i * 3 + 2]; for (let k = 0; k < 3; k++) b[o + 12 + k] = Math.round(Math.max(-1, Math.min(1, mesh.N[i * 3 + k])) * 127); for (let k = 0; k < 4; k++) u[o + 16 + k] = mesh.C[i * 4 + k]; const id = mesh.K[i * 3]; u[o + 20] = id & 255; u[o + 21] = id >> 8; u[o + 22] = Math.min(255, mesh.K[i * 3 + 1] * 127); u[o + 23] = Math.min(255, mesh.K[i * 3 + 2] * 255); s[i * 14 + 12] = Math.min(65535, mesh.U[i * 2] * 65535); s[i * 14 + 13] = Math.min(65535, mesh.U[i * 2 + 1] * 65535); }
    const vb = gl.createBuffer(), ib = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, vb); gl.bufferData(gl.ARRAY_BUFFER, B, dyn ? gl.DYNAMIC_DRAW : gl.STATIC_DRAW); const m = { vb, ib, n: mesh.I.length, nv: n, ad: mesh.ad, bounds: mesh.bounds() }; if (this.say) { const K = mesh.ad || '?', S = this.sayM || (this.sayM = {}); (S[K] || (S[K] = { iz: new Set(), dyn: false })); if (dyn) S[K].dyn = true; else S[K].iz.add(m.fin = Renderer.finger(mesh)); } gl.bindVertexArray(null); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ib); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint32Array(mesh.I), gl.STATIC_DRAW);
    if (mesh.F) { m.fb = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, m.fb); gl.bufferData(gl.ARRAY_BUFFER, new Uint16Array(mesh.F), gl.STATIC_DRAW); }
    m.vao = this.vao(m, this.idb); m.count = 1; return m;
  }
  vao(m, inst) { const gl = this.gl, v = gl.createVertexArray(); gl.bindVertexArray(v); gl.bindBuffer(gl.ARRAY_BUFFER, m.vb); const A = (l, n, t, nm, o) => { gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, n, t, nm, 28, o); }; A(0, 3, gl.FLOAT, false, 0); A(1, 4, gl.BYTE, true, 12); A(2, 4, gl.UNSIGNED_BYTE, true, 16); A(3, 4, gl.UNSIGNED_BYTE, true, 20); A(4, 2, gl.UNSIGNED_SHORT, true, 24); if (m.fb) { gl.bindBuffer(gl.ARRAY_BUFFER, m.fb); gl.enableVertexAttribArray(5); gl.vertexAttribIPointer(5, 1, gl.UNSIGNED_SHORT, 2, 0); } gl.bindBuffer(gl.ARRAY_BUFFER, inst); for (let i = 0; i < 4; i++) { gl.enableVertexAttribArray(6 + i); gl.vertexAttribPointer(6 + i, 4, gl.FLOAT, false, 64, i * 16); gl.vertexAttribDivisor(6 + i, 1); } gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, m.ib); gl.bindVertexArray(null); return v; }
  // a drawing for one frame only: its buffers go when the next frame begins
  temp(mesh) { const m = this.model(mesh, true); (this.tmp || (this.tmp = [])).push(m); return m; }
  sweep() { const gl = this.gl; for (const m of this.old || []) { gl.deleteBuffer(m.vb); gl.deleteBuffer(m.ib); if (m.fb) gl.deleteBuffer(m.fb); if (m.ibuf) gl.deleteBuffer(m.ibuf); gl.deleteVertexArray(m.vao); } this.old = this.tmp || []; this.tmp = []; }
  tinst(m, L) { const gl = this.gl, ib = gl.createBuffer(), o = { ...m, ibuf: ib, count: 0 }; gl.bindBuffer(gl.ARRAY_BUFFER, ib); this.fill(o, L, true); o.vao = this.vao(m, ib); (this.tmp || (this.tmp = [])).push({ vb: null, ib: null, ibuf: ib, vao: o.vao }); return o; }
  // many copies: list of {M, tint:[r,g,b]}; dyn: refill every frame with fill()
  inst(m, L, dyn = false) { const gl = this.gl, ib = gl.createBuffer(), o = { ...m, ibuf: ib, count: 0 }; gl.bindBuffer(gl.ARRAY_BUFFER, ib); this.fill(o, L, dyn); o.vao = this.vao(m, ib); return o; }
  fill(o, L, dyn = true) { const gl = this.gl, F = L instanceof Float32Array ? L : Renderer.pack(L); gl.bindBuffer(gl.ARRAY_BUFFER, o.ibuf); gl.bufferData(gl.ARRAY_BUFFER, F, dyn ? gl.DYNAMIC_DRAW : gl.STATIC_DRAW); o.count = F.length / 16; return o; }
  static pack(L) { const F = new Float32Array(L.length * 16); L.forEach((q, i) => { const m = q.M, o = i * 16, t = q.tint || [1, 1, 1]; F.set([m[0], m[4], m[8], m[12], m[1], m[5], m[9], m[13], m[2], m[6], m[10], m[14], t[0], t[1], t[2], q.k ?? (i * 7 % 997) / 64], o); }); return F; }
  panels(A) { const gl = this.gl, h = Math.ceil(A.length / 4 / 1536), D = new Float32Array(1536 * h * 4); D.set(A); if (!this.pt) this.pt = []; const t = this.pt[this.pu] || (this.pt[this.pu] = gl.createTexture()); this.pu++; gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA32F, 1536, h, 0, gl.RGBA, gl.FLOAT, D); for (const q of [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER]) gl.texParameteri(gl.TEXTURE_2D, q, gl.NEAREST); return t; }
  pass(p, T, u) { const gl = this.gl; gl.bindFramebuffer(gl.FRAMEBUFFER, T ? T.fb : null); gl.viewport(0, 0, T ? T.w : this.w, T ? T.h : this.h); gl.disable(gl.DEPTH_TEST); gl.disable(gl.CULL_FACE); p.use().set(u); gl.bindVertexArray(this.empty); gl.drawArrays(gl.TRIANGLES, 0, 3); }
  items(p, L, vp, sh) { const gl = this.gl; gl.enable(gl.DEPTH_TEST); gl.disable(gl.CULL_FACE); p.use(); p.set({ uVP: vp, uAtlas: this.atlas }); for (const q of L) { if (!q || q.hide || (sh && q.noSh) || (!sh && q.shOnly)) continue; p.set({ uM: q.M || M4.id(), uN: q.N || M4.id(), uNk: q.N ? 1 : 0, uFold: q.fold ? 1 : 0, uPan: q.fold ? q._pt : this.white, uT: q.t || 0, uSway: q.sway || 0, uSm: q.smear || [0, 0, 0, 0], uPaper: q.paper ? (q.paper.length > 3 ? q.paper : [...q.paper, q.white || 0]) : [.97, .955, .92, q.white || 0], uTint: q.tint || [1, 1, 1, 0], uId: q.id || 0, uInk: q.ink ?? 1, uClip: q.clip || [0, 0, 0, 1], uSay: this.say ? [this.code(q.m) / 255, 0, 0, 1] : [0, 0, 0, 0] }); gl.bindVertexArray(q.m.vao); gl.drawElementsInstanced(gl.TRIANGLES, q.m.n, gl.UNSIGNED_INT, 0, q.m.count); if (this.say && !sh) { const K = q.m.ad || '?', c = this.cnt || (this.cnt = {}), o = c[K] || (c[K] = { adet: 0, same: new Map() }); o.adet += q.m.count; o.same.set(q.m.vb, (o.same.get(q.m.vb) || 0) + q.m.count); } } }
  // S: { cam:{eye,at,fov,roll,up,near,far}, env, items, post, seed }
  // counting: how much of the picture each asset holds, and how tall it stands
  static finger(mesh) { let h = 2166136261; const F = new Float32Array(1), U = new Uint32Array(F.buffer), eat = x => { h = Math.imul(h ^ x, 16777619) >>> 0; }; for (const k of ['P', 'C', 'I', 'U']) { const A = mesh[k]; for (let i = 0; i < A.length; i++) { F[0] = Math.fround(Math.round(A[i] * 1e4) / 1e4); eat(U[0]); } eat(A.length); } return h.toString(16); }
  code(m) { const n = m.ad || '?'; let i = this.say.indexOf(n); if (i < 0) { this.say.push(n); i = this.say.length - 1; } return i + 1; }
  tally() { const gl = this.gl, W = this.W, H = this.H, D = new Uint8Array(W * H * 4); gl.readBuffer(gl.COLOR_ATTACHMENT0); gl.readPixels(0, 0, W, H, gl.RGBA, gl.UNSIGNED_BYTE, D); const o = {}; for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const c = D[(y * W + x) * 4]; if (!c) continue; const q = o[c] || (o[c] = [0, H, -1]); q[0]++; if (y < q[1]) q[1] = y; if (y > q[2]) q[2] = y; } const C = this.cnt || {}; this.cnt = null; this.last = Object.entries(o).map(([c, q]) => ({ ad: this.say[c - 1], adet: C[this.say[c - 1]]?.adet || 1, ayni: Math.max(1, ...(C[this.say[c - 1]]?.same.values() || [])), pay: +(100 * q[0] / W / H).toFixed(3), boy: +(100 * (q[2] - q[1] + 1) / H).toFixed(1) })); }
  frame(S, out = null) {
    const gl = this.gl, e = { ...ENV, ...S.env }, c = S.cam, asp = this.w / this.h, W = this.W, H = this.H, px = [1 / W, 1 / H], seed = S.seed || 0, near = c.near || .05, far = c.far || 4000; this.pu = 0; for (const q of S.items) if (q && q.fold) q._pt = this.panels(q.fold);
    let up = c.up || [0, 1, 0]; if (c.roll) { const f = V.norm(V.sub(c.at, c.eye)); up = M4.d(M4.axis(f, c.roll), up); } const view = M4.look(c.eye, c.at, up), pr = M4.persp(c.fov * Math.PI / 180, asp, near, far); if (c.shift) { pr[8] += c.shift[0]; pr[9] += c.shift[1]; } const VP = M4.mul(pr, view), IVP = M4.inv(VP); this.VP = VP;
    const sun = V.norm(e.sun); let LVP; if (e.lamp) LVP = M4.mul(M4.persp((e.lampFov || 120) * Math.PI / 180, 1, e.lampNear || .05, e.lampFar || 14), M4.look(e.lamp, e.lampAt || V.add(e.lamp, [0, -1, 0]), Math.abs(V.norm(V.sub(e.lampAt || [0, -1, 0], e.lamp))[1]) > .98 ? [0, 0, 1] : [0, 1, 0])); else { const r = e.shR, o = e.shC || c.at; LVP = M4.mul(M4.ortho(-r, r, -r, r, .1, e.shD || r * 8), M4.look(V.add(o, V.mul(sun, (e.shD || r * 8) * .5)), o, Math.abs(sun[1]) > .98 ? [0, 0, 1] : [0, 1, 0])); }
    gl.bindFramebuffer(gl.FRAMEBUFFER, this.SM.fb); gl.viewport(0, 0, this.SM.w, this.SM.h); gl.clearDepth(1); gl.clear(gl.DEPTH_BUFFER_BIT); gl.enable(gl.POLYGON_OFFSET_FILL); gl.polygonOffset(1.5, 2); this.items(this.p.d, S.items, LVP, true); gl.disable(gl.POLYGON_OFFSET_FILL);
    gl.bindFramebuffer(gl.FRAMEBUFFER, this.G.fb); gl.viewport(0, 0, W, H); gl.clearBufferfv(gl.COLOR, 0, [0, 0, 0, 0]); gl.clearBufferfv(gl.COLOR, 1, [0, 0, 0, 0]); gl.clearBufferfv(gl.COLOR, 2, [0, 0, 0, 0]); gl.clearBufferfv(gl.DEPTH, 0, [1]); this.p.g.use().set({ uEye: c.eye }); this.items(this.p.g, S.items, VP, false); if (this.say) this.tally();
    const [A, N, K] = this.G.tex, D = this.G.depth, LP = new Float32Array(32), LC = new Float32Array(32); (e.lamps || []).slice(0, 8).forEach((l, i) => { LP.set([...l.p, l.r], i * 4); LC.set([...l.c, l.a ?? 1], i * 4); });
    this.pass(this.p.paint, this.Pt, { tA: A, tN: N, tK: K, tD: D, tNo: this.no, tS: this.SM.depth, uIVP: IVP, uVP: VP, uLVP: LVP, uEye: c.eye, uSun: sun, uLampP: e.lamp || [0, 0, 0], uLampOn: e.lamp ? 1 : 0, uLampK: [e.lampR || 0, e.lampCone || 1.5, 0, 0], uKey: e.key, uAmb: e.amb, uSkyA: e.skyA, uBou: e.bounce, uDeep: e.deep, uFog: e.fog, uFogP: e.fogP, uRim: e.rim, uRimC: e.rimC, uTone: e.tone, uSeed: seed, uT: S.t || 0, uNear: near, uFar: far, uAO: e.ao, uRes: [W, H], uLP: LP, uLC: LC, uZen: e.zen, uMid: e.mid, uHor: e.hor, uSunC: e.sunC, uSunP: e.sunP, uClo: e.clo, uCloL: e.cloL, uCloM: e.cloM, uCloD: e.cloD, uWa: e.wa, uWb: e.wb, uWc: e.wc, uWd: e.wd, uWh: e.white, uWhK: e.whiteK, uPapC: e.paperC, uPapS: e.paperS, uSpc: [e.space[0], e.space[1], e.space[2], (e.space[3] || c.fov) * Math.PI / 180 / 1080], uAtm: e.globe, uG0: e.globeR[0], uG1: e.globeR[1], uG2: e.globeR[2], uAtmC: e.globeC, uAtmK: e.globeK });
    this.pass(this.p.kuwa, this.K, { tC: this.Pt.tex[0], uPx: px, uR: e.brush * this.ss / 2 * (this.h / 1080) });
    const lw = e.line[0] * this.H / 2160; this.pass(this.p.edge, this.E, { tN: N, tK: K, tD: D, tL: this.Pt.tex[1], tNo: this.no, uPx: px, uSeed: seed, uNear: near, uFar: far, uWob: e.wob * this.H / 2160, uEd: e.edge });
    const po = { ...POSTD, ...S.post }; this.pass(this.p.ink, this.I, { tC: this.K.tex[0], tE: this.E.tex[0], tL: this.Pt.tex[1], tNo: this.no, tD: D, uPx: px, uLine: [lw, e.line[1], e.line[2], e.line[3]], uInkC: e.ink, uSeed: seed, uGen: po.genga, uLit: e.lineLit, uPap: e.paper });
    let sheet = this.I.tex[0]; if (po.dof) { const gd = this.gl; gd.bindTexture(gd.TEXTURE_2D, this.I.tex[0]); const mf = gd.getTexParameter(gd.TEXTURE_2D, gd.TEXTURE_MIN_FILTER); gd.generateMipmap(gd.TEXTURE_2D); gd.texParameteri(gd.TEXTURE_2D, gd.TEXTURE_MIN_FILTER, gd.LINEAR_MIPMAP_LINEAR); this.pass(this.p.dof, this.Q, { tC: this.I.tex[0], tD: D, uPx: [1 / this.w, 1 / this.h], uF: [po.dof[0], po.dof[1] * this.h / 1080, po.dof[2] * this.h / 1080, po.dof[3] ?? .04], uNear: near, uFar: far, uSeed: seed }); gd.bindTexture(gd.TEXTURE_2D, this.I.tex[0]); gd.texParameteri(gd.TEXTURE_2D, gd.TEXTURE_MIN_FILTER, mf); sheet = this.Q.tex[0]; }
    if (e.air > 0) { this.pass(this.p.shaft, this.S1, { tD: D, tNo: this.no, tS: this.SM.depth, uIVP: IVP, uLVP: LVP, uEye: c.eye, uLampP: e.lamp || [0, 0, 0], uSh: [e.air, e.airD || 30, e.airN || .35, e.airF || 2.5], uShB: e.airB || [-1e6, 1e6, -1e6, 1e6], uLampK: [e.lampR || 0, e.lampCone || 1.5, 0, 0], uLampOn: e.lamp ? 1 : 0, uSeed: seed, uRes: [this.S1.w, this.S1.h] }); for (let i = 0; i < 2; i++) { this.pass(this.p.up, this.S2, { tC: this.S1.tex[0], tB: this.white, uPx: [1.5 / this.S1.w, 1.5 / this.S1.h], uK: 1 }); this.pass(this.p.up, this.S1, { tC: this.S2.tex[0], tB: this.white, uPx: [2.5 / this.S1.w, 2.5 / this.S1.h], uK: 1 }); } }
    let src = sheet, sp = px; this.B.forEach(([a], i) => { this.pass(this.p.down, a, { tC: src, uPx: sp, uB: i ? [0, 0, 0, 0] : [po.bright, po.glow, 0, 0] }); src = a.tex[0]; sp = [1 / a.w, 1 / a.h]; });
    for (let i = this.B.length - 2; i >= 0; i--) { const lo = i === this.B.length - 2 ? this.B[i + 1][0] : this.B[i + 1][1]; this.pass(this.p.up, this.B[i][1], { tC: lo.tex[0], tB: this.B[i][0].tex[0], uPx: [1 / lo.w, 1 / lo.h], uK: .92 }); }
    this.pass(this.p.post, out, { tC: sheet, tSh: this.S1.tex[0], uAir: e.air > 0 ? e.airC : [0, 0, 0], tB: this.B[0][1].tex[0], tNo: this.no, uRes: [this.w, this.h], uSeed: seed, uBloom: po.bloom / 6, uGrain: po.grain, uVig: po.vig, uCA: po.ca, uFade: po.fade, uImp: po.impact, uImpS: po.impS, uImpA: po.impA, uImpB: po.impB, uSpd: po.speed, uSpC: [...po.focus, po.speedR, 0], uFlash: po.flash, uFlashC: po.flashC, uLift: po.lift, uGain: po.gain, uRot: [po.tilt, po.zoom, 0, 0], uWeave: po.weave });
    this.sweep(); const err = gl.getError(); if (err && !this.warned) { this.warned = true; throw new Error('gl error ' + err); }
  }
}
// daylight, the neutral light every object is judged in
export const ENV = {
  sun: [.55, .75, .45], shR: 6, shC: null, shD: 0, lamp: null, lamps: [], key: [1.06, 1.0, .90], amb: [.62, .64, .78], skyA: [.98, 1.02, 1.16], bounce: [1.0, .90, .84], deep: [.62, .56, .72], tone: [.12, .035, .55, 0], ao: .22, rim: [0, 0, 0, 0], rimC: [1, 1, 1],
  fog: [.80, .87, .93], fogP: [30, .004, .85, 20], zen: [.16, .42, .78], mid: [.42, .70, .92], hor: [.86, .93, .95], sunC: [1, .93, .72], sunP: [0, .5, 0, 0], clo: [1, 1, 0, .04], cloL: [1, .985, .95], cloM: [.80, .87, .94], cloD: [.60, .70, .84], wa: [.05, .25, .38], wb: [.08, .45, .55], wc: [.42, .80, .74], wd: [.98, .99, .96],
  brush: 1.6, line: [2.3, .45, 60, .35], wob: 1.4, edge: [.012, .72, .62, 0], ink: [.11, .08, .14], lineLit: .5, paper: [.965, .95, .91], air: 0, airC: [1, .9, .7], airD: 30, airN: .35, white: [0, 0, 0, 0], whiteK: 0, paperC: [.975, .965, .94], paperS: [.80, .83, .95], space: [0, 0, 0, 0], globe: [0, 0, 0, 0], globeC: [.30, .62, 1.0], globeR: [[1, 0, 0], [0, 1, 0], [0, 0, 1]], globeK: [60, .9, .25, .12],
};
export const POSTD = { bloom: .55, bright: .82, glow: .9, grain: .030, vig: .16, ca: 0, fade: 0, impact: 0, impS: .45, impA: [.05, .03, .08], impB: [1, .98, .94], speed: 0, speedR: .35, focus: [.5, .5], flash: 0, flashC: [1, 1, 1], lift: [.012, .008, .02], gain: [1, 1, 1], tilt: 0, zoom: 1, weave: [0, 0], genga: 0 };

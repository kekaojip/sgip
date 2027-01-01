// 弹射光：灯打到墙、地、箱子上会再弹出去，暗处带着旁边东西的颜色。
// 做法：在屋里摆一格一格的探点，每点往六个方向看一眼，记下亮度颜色，存成立体图，画的时候按位置取。烘一次能存盘。
import * as T from 'three';
export const GIU={giT:{value:null},giMin:{value:new T.Vector3()},giMax:{value:new T.Vector3(1,1,1)},giN:{value:new T.Vector3(1,1,1)},giK:{value:0}};
const C=T.ShaderChunk;
C.lights_pars_begin=`uniform highp sampler3D giT;uniform vec3 giMin,giMax,giN;uniform float giK;
vec3 giF(vec3 q,float f){return texture(giT,vec3(q.xy,(f*giN.z+clamp(q.z*giN.z,.5,giN.z-.5))/(giN.z*6.))).rgb;}
vec3 giIrr(vec3 vp,vec3 vn){if(giK<=0.)return vec3(0.);vec3 n=normalize(transpose(mat3(viewMatrix))*vn),w=transpose(mat3(viewMatrix))*vp+cameraPosition+n*.12;vec3 q=clamp((w-giMin)/(giMax-giMin),0.,1.);q=(q*(giN-1.)+.5)/giN;vec3 s=n*n;
return giK*(s.x*giF(q,n.x>0.?0.:1.)+s.y*giF(q,n.y>0.?2.:3.)+s.z*giF(q,n.z>0.?4.:5.));}
`+C.lights_pars_begin;
{const a='vec3 irradiance = getAmbientLightIrradiance( ambientLightColor );';if(!C.lights_fragment_begin.includes(a))throw Error('three 版本变了，弹射光接不上');C.lights_fragment_begin=C.lights_fragment_begin.replace(a,a+'\n\tirradiance += giIrr( - vViewPosition, geometryNormal );')}
// 所有标准料子自动接上；自己写 onBeforeCompile 的料子要在里面调一次 jie(s)
export const jie=s=>Object.assign(s.uniforms,GIU);
T.MeshStandardMaterial.prototype.onBeforeCompile=function(s){jie(s)};
const F=16,DIR=[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]];
export function use(g){if(!g){GIU.giK.value=0;return}GIU.giT.value=g.tex;GIU.giMin.value.set(...g.min);GIU.giMax.value.set(...g.max);GIU.giN.value.set(...g.n);GIU.giK.value=g.k??1}
export function pack(data,o){const[a,b,c]=o.n,h=new Uint16Array(data.length);for(let i=0;i<h.length;i++)h[i]=T.DataUtils.toHalfFloat(data[i]);const t=new T.Data3DTexture(h,a,b,c*6);t.type=T.HalfFloatType;t.format=T.RGBAFormat;t.minFilter=t.magFilter=T.LinearFilter;t.unpackAlignment=1;t.needsUpdate=true;return{...o,data,tex:t}}
export function bake(r,scene,o,times=3){const[nx,ny,nz]=o.n,N=nx*ny*nz,ROW=16,rt=new T.WebGLRenderTarget(F*6,F*ROW,{type:T.FloatType,minFilter:T.NearestFilter,magFilter:T.NearestFilter});rt.scissorTest=true;const cam=new T.PerspectiveCamera(90,1,.03,120),buf=new Float32Array(F*6*F*ROW*4);
  const dirs=DIR.map(d=>{cam.position.set(0,0,0);cam.up.set(0,Math.abs(d[1])>.5?0:1,Math.abs(d[1])>.5?1:0);cam.lookAt(...d);cam.updateMatrixWorld();const m=cam.matrixWorld,A=[];for(let y=0;y<F;y++)for(let x=0;x<F;x++){const u=(x+.5)/F*2-1,v=(y+.5)/F*2-1,q=new T.Vector3(u,v,-1).normalize().transformDirection(m),w=4/(F*F*Math.pow(1+u*u+v*v,1.5));A.push([DIR.map(a=>Math.max(0,q.x*a[0]+q.y*a[1]+q.z*a[2])*w)])}return A});
  let res=null;const au=r.shadowMap.autoUpdate;for(let b=0;b<times;b++){use(res);const D=new Float32Array(N*6*4);r.shadowMap.autoUpdate=b==0;let first=1;
    for(let s=0;s<N;s+=ROW){for(let j=0;j<ROW&&s+j<N;j++){const i=s+j,x=i%nx,y=Math.floor(i/nx)%ny,z=Math.floor(i/nx/ny);cam.position.set(...[x,y,z].map((v,k)=>o.min[k]+(o.max[k]-o.min[k])*(o.n[k]>1?v/(o.n[k]-1):.5)));DIR.forEach((d,f)=>{cam.up.set(0,Math.abs(d[1])>.5?0:1,Math.abs(d[1])>.5?1:0);cam.lookAt(cam.position.x+d[0],cam.position.y+d[1],cam.position.z+d[2]);rt.viewport.set(f*F,j*F,F,F);rt.scissor.set(f*F,j*F,F,F);r.setRenderTarget(rt);r.setClearColor(0,1);r.clear();r.render(scene,cam);if(first){first=0;r.shadowMap.autoUpdate=false}})}
      r.readRenderTargetPixels(rt,0,0,F*6,F*ROW,buf);
      for(let j=0;j<ROW&&s+j<N;j++)for(let f=0;f<6;f++)for(let y=0;y<F;y++)for(let x=0;x<F;x++){const p=((j*F+y)*F*6+f*F+x)*4,W=dirs[f][y*F+x][0],R=buf[p]>0?Math.min(buf[p],6):0,G=buf[p+1]>0?Math.min(buf[p+1],6):0,B=buf[p+2]>0?Math.min(buf[p+2],6):0;for(let a=0;a<6;a++){const k=(a*N+s+j)*4,w=W[a];D[k]+=R*w;D[k+1]+=G*w;D[k+2]+=B*w}}}
    // 卡在东西里头的探点是黑的，用旁边的补上，免得墙角冒黑斑
    const lum=i=>{let q=0;for(let a=0;a<6;a++){const k=(a*N+i)*4;q+=D[k]+D[k+1]+D[k+2]}return q},Lm=Array.from({length:N},(_,i)=>lum(i));for(let pass=0;pass<2;pass++)for(let i=0;i<N;i++){const x=i%nx,y=Math.floor(i/nx)%ny,z=Math.floor(i/nx/ny),nb=[];for(const[a,b,c]of DIR){const X=x+a,Y=y+b,Z=z+c;if(X>=0&&Y>=0&&Z>=0&&X<nx&&Y<ny&&Z<nz)nb.push(Z*nx*ny+Y*nx+X)}const m=nb.reduce((s,j)=>s+Lm[j],0)/nb.length;if(Lm[i]<m*.3){for(let a=0;a<6;a++)for(let q=0;q<3;q++)D[(a*N+i)*4+q]=nb.reduce((s,j)=>s+D[(a*N+j)*4+q],0)/nb.length;Lm[i]=m}}
    res=pack(D,o)}
  r.shadowMap.autoUpdate=au;r.setRenderTarget(null);rt.dispose();return res}

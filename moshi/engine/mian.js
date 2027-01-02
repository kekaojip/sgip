// 面：会弯的管子（身子、胳膊、腿、尾巴全是它）和描边。
import * as T from 'three';
import {clamp,V} from './core.js';
import {jie} from './guang.js';
export const INK=0x0b0908;
// 描边：把同一个形状往外撑一圈、只画背面。近粗远细，跟原片一样。
export const xian={k:1};
const inkMats={};
export function ink(w=1,color=INK){const key=w+'_'+color;if(inkMats[key])return inkMats[key];
  const m=new T.ShaderMaterial({side:T.BackSide,uniforms:{w:{value:w},c:{value:new T.Color(color)}},
    vertexShader:`uniform float w;void main(){vec3 n=normalize(normalMatrix*normal);vec4 p=modelViewMatrix*vec4(position,1.);float d=-p.z;p.xyz+=n*w*(.006+.0027*d);gl_Position=projectionMatrix*p;}`,
    fragmentShader:`uniform vec3 c;void main(){gl_FragColor=vec4(c,0.);}`/* 透明度 0 是记号：这儿已经有黑边了，出图时不再描一遍 */});return inkMats[key]=m}
// 有棱角的东西先把同一点的法线抹平，黑边才不会在角上断开
const HU=new WeakMap();function hull(g){if(HU.has(g))return HU.get(g);const p=g.attributes.position,n=g.attributes.normal,M=new Map(),K=i=>[p.getX(i),p.getY(i),p.getZ(i)].map(x=>Math.round(x*2e4)).join();for(let i=0;i<p.count;i++){const k=K(i),a=M.get(k)||[0,0,0,[]];const v=[n.getX(i),n.getY(i),n.getZ(i)];if(!a[3].some(q=>q[0]*v[0]+q[1]*v[1]+q[2]*v[2]>.999)){a[3].push(v);a[0]+=v[0];a[1]+=v[1];a[2]+=v[2]}M.set(k,a)}const N=new Float32Array(p.count*3);for(let i=0;i<p.count;i++){const a=M.get(K(i)),l=Math.hypot(a[0],a[1],a[2])||1;N[i*3]=a[0]/l;N[i*3+1]=a[1]/l;N[i*3+2]=a[2]/l}const h=new T.BufferGeometry();h.setAttribute('position',p);h.setAttribute('normal',new T.BufferAttribute(N,3));if(g.index)h.setIndex(g.index);HU.set(g,h);return h}
export function outline(mesh,w=1,live=0){const o=new T.Mesh(live?mesh.geometry:hull(mesh.geometry),ink(w));o.castShadow=false;o.frustumCulled=false;o.userData.ink=1;mesh.add(o);return mesh}
// 人物用的料子：基本平涂，带一点柔和的明暗；自己发一点点光，暗处也认得清脸。
export function flat(color,o={}){const c=new T.Color(color);const m=new T.MeshStandardMaterial({color:o.map?0xffffff:c,roughness:1,metalness:0,map:o.map||null,...(o.p||{})});if(o.zhou){m.normalMap=o.zhou;m.normalScale.set(o.zs??.55,o.zs??.55)}
  m.emissive=o.map?new T.Color(0xffffff):c.clone();m.emissiveMap=o.map||null;m.emissiveIntensity=o.e??.10;
  m.onBeforeCompile=s=>{jie(s);// 压住打在人身上的光：再亮不糊、再暗不黑，灯的颜色只染一半
    s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>',`vec3 dc=max(diffuseColor.rgb,vec3(.012));vec3 ir=max(outgoingLight,vec3(0.))/dc;float il=dot(ir,vec3(.35,.45,.2));float rim=smoothstep(0.,.62,abs(dot(normal,normalize(vViewPosition))));ir=mix(vec3(il),ir,.62);ir=ir*1.5/(1.+.66*il)+.045;float ma=max(ir.r,max(ir.g,ir.b));ir/=pow(1.+pow(ma/1.18,4.),.25);/* 离灯再近脸也不糊白 */outgoingLight=dc*ir*mix(vec3(.6,.56,.6),vec3(1.),rim);\n#include <opaque_fragment>\ngl_FragColor.a=0.;`)};return m}
export class Sweep{
  constructor(rings,seg,mat,{ink:w=1,shadow=true}={}){this.n=rings;this.m=seg;const g=this.g=new T.BufferGeometry();g.userData.huo=1;const N=rings*(seg+1);this.P=new Float32Array(N*3);this.N=new Float32Array(N*3);const uv=new Float32Array(N*2),ix=[];
    for(let i=0;i<rings;i++)for(let j=0;j<=seg;j++){const q=i*(seg+1)+j;uv[q*2]=j/seg;uv[q*2+1]=1-i/(rings-1);if(i<rings-1&&j<seg)ix.push(q,q+seg+1,q+1,q+1,q+seg+1,q+seg+2)}
    g.setAttribute('position',new T.BufferAttribute(this.P,3));g.setAttribute('normal',new T.BufferAttribute(this.N,3));g.setAttribute('uv',new T.BufferAttribute(uv,2));g.setIndex(ix);
    this.uv=uv;this.mesh=new T.Mesh(g,mat);this.mesh.castShadow=shadow;this.mesh.receiveShadow=true;this.mesh.frustumCulled=false;if(w)outline(this.mesh,w,1)}
  // pos(u) 中线，rad(u)->[横,纵]，front：横截面朝前的方向；capA/capB 两头圆帽的鼓度（0 平头，1 半球）
  set(pos,rad,{front=V(0,0,1),capA=1,capB=1,caps=4}={}){const n=this.n,m=this.m,e=1e-3,t=V(),s=V(),f=V(),p=V(),q=V();let k=0;
    for(let i=0;i<n;i++){let u,sn=1,cs=0,end=0;
      if(i<caps){u=0;const a=i/caps*Math.PI/2;sn=Math.sin(a);cs=Math.cos(a);end=-1}else if(i>=n-caps){u=1;const a=(n-1-i)/caps*Math.PI/2;sn=Math.sin(a);cs=Math.cos(a);end=1}else u=(i-caps)/(n-1-2*caps);
      const a=pos(clamp(u-e)),b=pos(clamp(u+e));t.copy(b).sub(a).normalize();s.crossVectors(front,t);if(s.lengthSq()<1e-6)s.set(1,0,0);s.normalize();f.crossVectors(t,s).normalize();
      p.copy(pos(u));let [rx,ry]=rad(u);const r0=(rx+ry)/2,cap=end<0?capA:capB;if(end)p.addScaledVector(t,end*cs*r0*cap);const r1=rad(clamp(u-.02)),r2=rad(clamp(u+.02)),L=q.copy(b).sub(a).length()/(2*e||1),slope=end?0:-((r2[0]+r2[1]-r1[0]-r1[1])/2)/(.04*Math.max(L*(u<=e||u>=1-e?2:1),1e-3));
      rx*=sn;ry*=sn;const cc=cap>.05?cs:cs*3;
      for(let j=0;j<=m;j++){const a=j/m*Math.PI*2,sx=-Math.sin(a),cz=-Math.cos(a);          // j=m/2 正对前面，接缝在背后
        this.P[k]=p.x+s.x*sx*rx+f.x*cz*ry;this.P[k+1]=p.y+s.y*sx*rx+f.y*cz*ry;this.P[k+2]=p.z+s.z*sx*rx+f.z*cz*ry;
        const w=(sn||.001);let nx=sx*w,nz=cz*w,nt=end?end*cc:slope;const l=Math.hypot(nx,nz,nt)||1;nx/=l;nz/=l;nt/=l;
        this.N[k]=s.x*nx+f.x*nz+t.x*nt;this.N[k+1]=s.y*nx+f.y*nz+t.y*nt;this.N[k+2]=s.z*nx+f.z*nz+t.z*nt;k+=3}}
    this.g.attributes.position.needsUpdate=true;this.g.attributes.normal.needsUpdate=true;return this}
}
// 三点弯管：A→B→C，拐角抹圆 b（0~.5）
export function bend(A,B,C,b=.28){const P=V().lerpVectors(B,A,b),Q=V().lerpVectors(B,C,b),l1=A.distanceTo(P),l3=Q.distanceTo(C),l2=(P.distanceTo(B)+B.distanceTo(Q))*.85,L=l1+l2+l3||1;
  return u=>{let s=u*L;if(s<l1)return V().lerpVectors(A,P,s/l1);s-=l1;if(s<l2){const k=s/l2,a=V().lerpVectors(P,B,k),c=V().lerpVectors(B,Q,k);return a.lerp(c,k)}s-=l2;return V().lerpVectors(Q,C,clamp(s/l3))}}
// 两节骨头找关节位置；pole 是关节往哪边鼓
export function ik(A,C,l1,l2,pole){const d=V().subVectors(C,A);let L=d.length();const mx=(l1+l2)*.999;const E=C.clone();if(L>mx){E.copy(A).addScaledVector(d,mx/L);L=mx}d.normalize();
  const a=(l1*l1-l2*l2+L*L)/(2*L||1),h=Math.sqrt(Math.max(0,l1*l1-a*a)),q=pole.clone().addScaledVector(d,-pole.dot(d));if(q.lengthSq()<1e-6)q.set(0,0,1);q.normalize();return{B:A.clone().addScaledVector(d,a).addScaledVector(q,h),C:E}}

// 一圈会变粗细的东西：领子、帽兜。c(a) 圈上的中心，r(a)->[厚,高,外翻角]，a=0 正前；gap 前面开口多宽
export function quan(c,r,mat,{gap=0,n=72,m=14,ink:w=.8}={}){const P=[],N=[],U=[],I=[];const e=.002,at=k=>-Math.PI+gap*0+k;for(let i=0;i<=n;i++){const k=i/n,a=gap/2+k*(2*Math.PI-gap),p=c(a),d=c(a+e).sub(c(a-e)).normalize();let o=V(Math.sin(a),0,Math.cos(a));const up=V(0,1,0);const[h,g,t]=r(a);const cap=gap?Math.min(1,Math.min(k,1-k)*n/3):1,q=Math.sqrt(Math.max(0,1-(1-cap)**2));const X=o.clone().multiplyScalar(Math.cos(t)).addScaledVector(up,-Math.sin(t)),Y=up.clone().multiplyScalar(Math.cos(t)).addScaledVector(o,Math.sin(t));
    for(let j=0;j<=m;j++){const b=j/m*Math.PI*2,x=Math.cos(b),y=Math.sin(b);const v=p.clone().addScaledVector(X,x*h*q).addScaledVector(Y,y*g*(gap?Math.max(q,.02):1)),nn=X.clone().multiplyScalar(x/h).addScaledVector(Y,y/g).normalize();P.push(v.x,v.y,v.z);N.push(nn.x,nn.y,nn.z);U.push(k*3,j/m);if(i<n&&j<m){const z=i*(m+1)+j;I.push(z,z+m+1,z+1,z+1,z+m+1,z+m+2)}}}
  const G=new T.BufferGeometry();G.setAttribute('position',new T.Float32BufferAttribute(P,3));G.setAttribute('normal',new T.Float32BufferAttribute(N,3));G.setAttribute('uv',new T.Float32BufferAttribute(U,2));G.setIndex(I);const q=new T.Mesh(G,mat);q.castShadow=q.receiveShadow=true;if(w)outline(q,w);return q}

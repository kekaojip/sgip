// 小特效：尘土、雪雨。都登记成会动的（st.add），show 了才出现。
import * as T from 'three';
import {rng,clamp,ss,HUA} from './core.js';
import {jie} from './guang.js';
const pm=(c,a)=>{const m=new T.MeshStandardMaterial({color:c,roughness:1,transparent:true,opacity:a,depthWrite:false});m.onBeforeCompile=s=>{jie(s);s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>','diffuseColor.a*=pow(clamp(dot(normalize(vNormal),normalize(vViewPosition)),0.,1.),1.8);\n#include <opaque_fragment>')};return m};
// 扬尘：set(过了几秒)
export class Chen{constructor({n=9,c=0xb9a98a,r=.12,seed=1}={}){this.obj=new T.Group();const R=rng(seed);this.b=[...Array(n)].map((_,i)=>{const m=new T.Mesh(new T.SphereGeometry(r,16,12),pm(c,.5));this.obj.add(m);return{m,a:i/n*6.28+R(),v:.5+R()*.7,s:.6+R()*.8,u:.1+R()*.35}})}
  at(x,y,z){this.obj.position.set(x,y,z);return this}
  set(t){this.obj.visible=t>0&&t<1.1;const k=1-Math.exp(-t*4.5);for(const b of this.b){b.m.position.set(Math.cos(b.a)*b.v*k,b.u*k+.05,Math.sin(b.a)*b.v*k*.6);b.m.scale.setScalar(b.s*(.4+k*1.2));b.m.material.opacity=.75*(1-ss(.15,1,t))}return this}}
// 贴着镜头的雨点会变成一根粗白棍，离镜头 1 米内的淡掉
const yuan2=m=>{m.onBeforeCompile=s=>{s.vertexShader='varying float vD;\n'+s.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\nvD=-mvPosition.z;');s.fragmentShader='varying float vD;\n'+s.fragmentShader.replace('#include <opaque_fragment>','diffuseColor.a*=smoothstep(.9,2.4,vD);\n#include <opaque_fragment>')};return m};
// 雪 / 雨：kind 'xue'|'yu'，范围 w×h×d
export class Luo{constructor({kind='xue',n=500,w=9,h=4.5,d=7,seed=2}={}){const xu=kind=='xue';this.k={w,h,d,xu,n};const g=xu?new T.SphereGeometry(.011,6,5):new T.CylinderGeometry(.0022,.0022,.26,4);this.obj=new T.Group();this.m=new T.InstancedMesh(g,yuan2(new T.MeshBasicMaterial({color:xu?0xeef3f8:0xaab8c4,transparent:true,opacity:xu?.9:.4,depthWrite:!HUA.k})),n);this.m.frustumCulled=false;this.obj.add(this.m);const R=rng(seed);this.p=[...Array(n)].map(()=>[R(),R(),R(),.7+R()*.6,R()*6.28]);this.o=new T.Object3D()}
  set(t){this.obj.visible=true;const{w,h,d,xu}=this.k;this.p.forEach(([x,y,z,v,a],i)=>{const f=((y-t*v*(xu?.16:1.9))%1+1)%1;this.o.position.set((x-.5)*w+(xu?Math.sin(t*.9+a)*.18+t*.0:0),f*h,(z-.5)*d);this.o.scale.setScalar(xu?.6+v*.8:1);this.o.rotation.z=xu?0:.06;this.o.updateMatrix();this.m.setMatrixAt(i,this.o.matrix)});this.m.instanceMatrix.needsUpdate=true;return this}}

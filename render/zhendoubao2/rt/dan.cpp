#include "rt.h"
#include "run.h"
enum{FL=1,WAL,BRZ,WD,JAR,ROPE,COAL,LIQ,GLS,FLAME=90};
static F jar(V p,F r){F d=len(V(p.x,(p.y-r)*.85f,p.z))-r;d=smin(d,cyl(p-V(0,r*2.05f,0),r*.45f,r*.25f),r*.25f);return d*.8f;}
static F gourd(V p){F d=smin(len(p)-.11f,len(p-V(0,.17,0))-.065f,.05f);return min(d,cyl(p-V(0,.27,0),.012f,.05f));}
static H map(V p){H h{p.y+.03f*fbm(p*2.f,2),FL};
 // 石室：粗糙岩壁
 F rk=.35f*fbm(p*.9f,3)+.07f*fbm(p*4.f,2);F room=-(rbox(p-V(0,1.6,-1.5),V(4.3,2.6,4.6),1.4f)+rk-.25f);h=U(h,room*.6f,WAL);
 // 丹炉
 V d=p-V(0,0,-2.5);F b=len(V(d.x,(d.y-1.25f)*1.18f,d.z))-.92f;b=max(b,d.y-1.72f);b=max(b,-(len(V(d.x,(d.y-1.25f)*1.18f,d.z))-.84f));b=min(b,torus(d-V(0,1.72,0),.80f,.07f));b=min(b,torus(d-V(0,1.28,0),.925f,.035f));for(int i=0;i<3;i++){V q=ry(d,i*2.0944f+.52f);b=smin(b,cap(q,V(.62,.75,0),V(.80,.02,0),.11f),.06f);}for(int s=-1;s<2;s+=2){V q=d-V(s*.72f,1.98,0);b=min(b,max(rbox(q,V(.045,.24,.15),.03f),-rbox(q,V(.2,.13,.075),.02f)));}h=U(h,b*.8f,BRZ);
 h=U(h,max(len(V(d.x,0,d.z))-.80f,fabsf(d.y-1.55f)-.02f),LIQ);
 // 火塘
 F co=len(V(d.x*.9f,(d.y+.08f)*2.3f,d.z*.9f))-.52f+.10f*fbm(p*9.f,2);h=U(h,co*.4f,COAL);h=U(h,max(torus(d-V(0,.04,0),.92f,.13f)+.05f*fbm(p*6.f,2),-1.f)*.7f,WAL);
 // 架子和罐子
 for(int s=-1;s<2;s+=2){V q=p-V(s*3.0f,0,-3.9);for(int k=0;k<3;k++)h=U(h,rbox(q-V(0,.72f+k*.72f,0),V(.95,.03,.24),.01f),WD);h=U(h,rbox(V(fabsf(q.x)-.92f,q.y-1.2f,fabsf(q.z)-.2f),V(.035,1.2,.035),.01f),WD);for(int k=0;k<3;k++){F id=roundf((q.x+.02f)/.42f);id=cl(id,-1,1);V r=q-V(id*.42f,.75f+k*.72f,.02);F rr=.11f+.05f*h3(id+2,k,s+3);h=U(h,jar(r,rr),(int)(h3(id,k,s+7)*3)==0?GLS:JAR);}}
 // 吊着的葫芦、铃
 for(int i=0;i<5;i++){V q=p-V(-1.9f+i*.95f,2.45f-.22f*(i&1),-2.0f-.5f*(i%3));h=U(h,gourd(q),i&1?JAR:WD);h=U(h,cyl(q-V(0,1.2,0),.008f,.95f),ROPE);}
 // 案几和药碾
 {V q=ry(p-V(1.9,0,-1.0),-.35f);F t=rbox(q-V(0,.55,0),V(.62,.035,.32),.015f);t=min(t,rbox(V(fabsf(q.x)-.5f,q.y-.27f,fabsf(q.z)-.24f),V(.035,.27,.035),.01f));h=U(h,t,WD);h=U(h,jar(q-V(-.3,.585,0),.10f),GLS);h=U(h,jar(q-V(.05,.585,.08),.07f),JAR);h=U(h,max(len(q-V(.36,.70,0))-.12f,q.y-.70f),BRZ);}
 return h;}
static Mat mat(V p,V n,int m){F g=fbm(p*2.1f),f=fbm(p*13.f,3);switch(m){
 case FL:{F st=ss(.4f,.7f,fbm(p*1.3f+V(9)));V c=mx(V(.12,.115,.11),V(.24,.22,.20),fbm(p*5.f))*(1-.6f*st);return Mat{c,.35f*st+.05f,40,V(0)};}
 case WAL:{V c=mx(V(.10,.11,.11),V(.27,.255,.23),fbm(p*3.f,5))*(.7f+.5f*f);return Mat{c,.12f,18,V(0)};}
 case BRZ:{F pt=ss(.38f,.68f,fbm(p*5.f+V(2),5));V c=mx(V(.40,.27,.12),V(.09,.20,.17),pt)*(.7f+.6f*f);V d=p-V(0,0,-2.5);F a=atan2f(d.z,d.x);if(d.y>.98f&&d.y<1.55f){F w=sinf(a*16)*.5f+sinf(d.y*30+sinf(a*16)*2)*.5f;c=c*(w>.35f?.5f:1.f);}return Mat{c,.6f,34,V(0)};}
 case WD:return Mat{mx(V(.05,.03,.022),V(.19,.11,.065),fbm(V(p.x*4,p.y*9,p.z*12),4)),.15f,24,V(0)};
 case JAR:{V c=mx(V(.14,.075,.05),V(.34,.20,.12),h3(p.x*2.3f+9,p.y*1.3f,p.z*1.1f+9))*(.7f+.5f*g);return Mat{c,.45f,50,V(0)};}
 case GLS:return Mat{V(.05,.12,.10),.8f,70,V(.01,.06,.04)*.3f};case ROPE:return Mat{V(.12,.09,.06),0,1,V(0)};
 case COAL:{F e=ss(.38f,.62f,fbm(p*10.f,3));return Mat{V(.05),0,1,mx(V(.25,.02,.0),V(7,2.1,.35),e)};}
 case LIQ:{F e=ss(.42f,.6f,fbm(p*7.f,3));return Mat{V(.1),.5f,40,mx(V(.5,.03,.01),V(3.2,.35,.08),e)};}}return Mat{V(.2),0,1,V(0)};}
static V skyc(V d){return V(0);}
int main(int c,char**v){int W=atoi(v[2]),sp=atoi(v[3]),view=atoi(v[4]);V fire(1.0,.40,.10);
 E.l.push_back({V(0,.30,-1.75),.22f,fire*2.6f});E.l.push_back({V(-.75,.28,-2.4),.16f,fire*1.1f});E.l.push_back({V(.75,.28,-2.4),.16f,fire*1.1f});E.l.push_back({V(0,2.25,-2.5),.3f,V(1.,.16,.07)*1.0f});E.l.push_back({V(1.6,1.25,-.9),.12f,V(.10,1.,.62)*.35f});E.l.push_back({V(-3.0,2.9,.9),.4f,V(.22,.5,.7)*2.6f});
 E.amb=V(.012,.022,.026);E.fog=V(.012,.03,.03);E.fogd=14;E.maxd=20;E.sunr=-1;E.vol=.012f;
 Cam C[]={{V(0,1.25,2.4),V(0,1.45,-4),58},{V(-1.6,1.3,.8),V(1.1,1.35,-3.4),46}};return render(v[1],C[view],W,W*9/16,sp);}

#include "rt.h"
#include "run.h"
enum{FL=1,WAL,WD,BLK,SCR=50,PLA=2+10,BK,CUP,BEDD};
static H map(V p){H h{box(p-V(0,-.1,0),V(3.4,.1,3.1)),FL};F w=rbox(p-V(-1.35,1.75,-3.0),V(1.15,.85,30),.01f);h=U(h,max(fabsf(p.z+3.1f)-.1f,-w),WAL);h=U(h,box(p-V(0,3.,0),V(3.4,.1,4)),WAL);h=U(h,fabsf(fabsf(p.x)-3.4f)-.1f,WAL);F g=min(fabsf(p.x+1.35f)-.03f,fabsf(p.y-2.1f)-.025f);h=U(h,max(max(g,w),fabsf(p.z+3.05f)-.03f),PLA);h=U(h,max(rbox(p-V(-1.35,1.75,-3.0),V(1.23,.93,.05),.01f),-w),PLA);
 V d=p-V(.9,0,-2.2);h=U(h,rbox(d-V(0,.74,0),V(1.25,.025,.42),.01f),WD);h=U(h,rbox(V(fabsf(d.x)-1.15f,d.y-.36f,d.z),V(.03,.36,.38),.01f),WD);
 h=U(h,rbox(d-V(.35,1.12,-.15),V(.42,.26,.02),.012f),BLK);h=U(h,rbox(d-V(.35,1.12,-.126),V(.40,.24,.004),.002f),SCR);h=U(h,rbox(d-V(.35,.82,-.17),V(.03,.08,.02),.01f),BLK);h=U(h,rbox(d-V(.35,.77,-.1),V(.16,.008,.1),.005f),BLK);h=U(h,rbox(d-V(.3,.775,.16),V(.24,.012,.08),.008f),BLK);h=U(h,max(cyl(d-V(-.45,.83,.05),.045f,.06f),-cyl(d-V(-.45,.86,.05),.038f,.06f)),CUP);
 for(int i=0;i<5;i++)h=U(h,rbox(ry(d-V(-.85,.78f+i*.04f,-.1),.2f*(h3(i,1,1)-.5f)*3),V(.15,.018,.11),.004f),BK);
 {V s=p-V(1.0,2.05,-2.88);h=U(h,rbox(s,V(1.0,.02,.13),.005f),WD);F id=roundf(s.x/.075f);if(fabsf(s.x)<.8f){F hh=.12f+.05f*h3(id,2,2);h=U(h,rbox(V(rep(s.x,.075f),s.y-hh-.02f,s.z),V(.030,hh,.09),.004f)*.9f,BK);}}
 h=U(h,rbox(p-V(-2.4,.28,-1.6),V(.85,.26,1.3),.08f),BEDD);h=U(h,rbox(p-V(-2.4,.58,-2.5),V(.42,.09,.25),.08f),BEDD);
 return h;}
static Mat mat(V p,V n,int m){F f=fbm(p*11.f,3),g=fbm(p*2.f);switch(m){
 case FL:return Mat{mx(V(.10,.065,.045),V(.20,.13,.09),fbm(V(p.x*2,1,p.z*16))),.25f,30,V(0)};case WAL:return Mat{V(.26,.255,.27)*(.75f+.3f*g),.02f,8,V(0)};case WD:return Mat{V(.24,.15,.09)*(.7f+.5f*f),.15f,24,V(0)};
 case BLK:return Mat{V(.03),.4f,40,V(0)};case SCR:{V d=p-V(1.25,1.12,-2.3);F l=fabsf(rep(d.y,.05f))<.010f&&d.x>-.3f&&d.x<-.3f+.45f*h3(roundf(d.y/.05f),1,1)?1:0;return Mat{V(0),.2f,40,V(.55,1.0,1.15)*(l>0?.45f:1.25f)};}
 case PLA:return Mat{V(.30),.05f,10,V(0)};case BK:{F id=h3(roundf(p.x/.075f),roundf(p.y/.04f)*(p.y<1.2f),7);V c=id<.25f?V(.30,.06,.05):id<.5f?V(.08,.16,.20):id<.75f?V(.34,.29,.20):V(.10,.10,.12);return Mat{c,.1f,14,V(0)};}
 case CUP:return Mat{V(.5,.12,.08),.4f,40,V(0)};case BEDD:return Mat{V(.13,.16,.21)*(.7f+.5f*g),.02f,8,V(0)};}return Mat{V(.2),0,1,V(0)};}
static V skyc(V d){V s=mx(V(.20,.13,.17),V(.03,.05,.10),cl(d.y*3));F x=d.x/-d.z*9,y=d.y/-d.z*9;F ix=floorf(x*1.1f);F H_=.6f+2.6f*h3(ix,1,4);if(y<H_){s=V(.022,.028,.05);F wx=x*1.1f-ix,a=floorf(wx*5),b=floorf(y*7);if(h3(ix*7+a,b,3)>.62f&&fabsf(wx*5-a-.5f)<.3f&&fabsf(y*7-b-.5f)<.28f)s=h3(ix,a,b)>.4f?V(1.3,.75,.32):V(.5,.8,1.1);}return s;}
int main(int c,char**v){int W=atoi(v[2]),sp=atoi(v[3]),view=atoi(v[4]);E.amb=V(.022,.028,.045);E.fog=V(.02,.03,.05);E.fogd=26;E.maxd=30;E.sunr=-1;E.vol=.010f;E.l.push_back({V(1.25,1.15,-1.95),.16f,V(.35,.85,1.05)*1.5f});E.l.push_back({V(-1.3,1.9,-2.7),.5f,V(.75,.35,.45)*.8f});
 Cam C[]={{V(-.2,1.25,1.7),V(.5,1.25,-3),56}};return render(v[1],C[view],W,W*9/16,sp);}

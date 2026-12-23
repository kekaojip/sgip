#include "rt.h"
#include "run.h"
enum{WD=1,WAL,QU,BED,PIL,GD,CUR,FL};
static H map(V p){H h{box(p-V(0,-.1,0),V(2.7,.1,4)),FL};h=U(h,p.z+2.0f,WAL);h=U(h,box(p-V(0,2.65,0),V(2.7,.15,4)),WD);h=U(h,2.9f-p.x,WAL);F lx=p.x+2.6f;F win=rbox(V(lx,p.y-1.45f,p.z+.6f),V(30,.55,.8),.01f);h=U(h,max(fabsf(lx+.1f)-.1f,-win),WAL);
 F wb=rbox(V(p.x+1.15f,p.y-1.55f,p.z+2.0f),V(.62,.42,30),.01f);h.d=1e9;h=H{box(p-V(0,-.1,0),V(2.7,.1,4)),FL};h=U(h,max(p.z+2.0f,-wb),WAL);h=U(h,box(p-V(0,2.65,0),V(2.7,.15,4)),WD);h=U(h,2.9f-p.x,WAL);h=U(h,max(fabsf(lx+.1f)-.1f,-win),WAL);
 F g=min(fabsf(rep(p.x+1.15f,.207f))-.014f,fabsf(rep(p.y-1.55f,.21f))-.014f);h=U(h,max(max(g,wb),fabsf(p.z+2.04f)-.025f),WD);F g2=min(fabsf(rep(p.z+.6f,.23f))-.016f,fabsf(rep(p.y-1.45f,.22f))-.016f);h=U(h,max(max(g2,win),fabsf(lx)-.03f),WD);
 h=U(h,max(rbox(V(p.x+1.15f,p.y-1.55f,p.z+2.0f),V(.70,.50,.06),.01f),-wb),GD);
 h=U(h,rbox(V(rep(p.x,1.45f),p.y-1.25f,p.z+1.98f),V(.05,1.3,.05),.015f),WD);h=U(h,rbox(p-V(0,2.36,-1.95),V(2.6,.07,.08),.01f),GD);{F r=rbox(V(rep(p.x,.9f),p.y-2.45f,p.z),V(.05,.07,2.5),.015f);h=U(h,max(r,fabsf(p.x)-2.6f),WD);}h=U(h,rbox(p-V(0,.92,-1.97),V(2.6,.03,.05),.01f),GD);
 // 榻
 V b=p-V(1.0,0,-.95);h=U(h,rbox(b-V(0,.24,0),V(1.75,.22,.72),.03f),BED);h=U(h,rbox(b-V(0,.47,0),V(1.72,.05,.70),.04f),PIL);h=U(h,rbox(b-V(0,.30,.72),V(1.77,.03,.03),.01f),GD);
 h=U(h,rbox(b-V(1.25,.60,0),V(.30,.10,.42),.09f),PIL);
 // 被子
 {F X=b.x+.55f,Z=b.z;F bump=.30f*expf(-Z*Z*7)*ss(-1.2f,-.6f,X)*ss(.95f,.55f,X)+.03f*sinf(X*9+3*Z)+.05f*fbm(V(X*3,1,Z*4),3);F top=b.y-(.52f+bump);F q=max(top*.7f,max(fabsf(X+.05f)-1.12f,fabsf(Z)-.76f));q=max(q,.2f-b.y);h=U(h,q*.8f,QU);}
 // 帷幔
 {F f=.05f*sinf(p.x*24+.7f*sinf(p.y*3));F c=max(fabsf(p.z+1.72f+f)-.03f,max(fabsf(p.x-2.35f)-.42f-.1f*(2.4f-p.y)*0,p.y-2.35f));h=U(h,c*.6f,CUR);F c2=max(fabsf(p.z+1.75f+f)-.03f,max(fabsf(p.x+.05f)-.24f,p.y-2.35f));h=U(h,c2*.6f,CUR);}
 // 小几
 {V t=p-V(-1.55,0,-1.35);h=U(h,rbox(t-V(0,.42,0),V(.36,.03,.26),.01f),WD);h=U(h,rbox(V(fabsf(t.x)-.28f,t.y-.2f,fabsf(t.z)-.2f),V(.025,.2,.025),.01f),WD);h=U(h,max(max(len(t-V(.05,.56,0))-.11f,-(len(t-V(.05,.56,0))-.095f)),t.y-.58f),GD);}
 return h;}
static Mat mat(V p,V n,int m){F f=fbm(p*11.f,3),g=fbm(p*2.f);switch(m){
 case FL:{F v=fbm(V(p.x*1.4f,p.y,p.z*14),4);F j=ss(0,.02f,.13f-fabsf(rep(p.z,.26f)));return Mat{mx(V(.06,.037,.026),V(.17,.105,.07),v)*mx(.3f,1.f,j),.3f,36,V(0)};}
 case WAL:{F v=fbm(V(p.x*12,p.y*1.2f,p.z*12),4);V c=mx(V(.085,.045,.032),V(.21,.11,.075),v);if(p.y<.92f)c=c*.7f;return Mat{c,.14f,20,V(0)};}
 case WD:return Mat{mx(V(.05,.03,.022),V(.15,.08,.05),fbm(p*7.f)),.2f,24,V(0)};case BED:return Mat{V(.075,.05,.045)*(.7f+.6f*f),.35f,36,V(0)};
 case QU:{V b=p-V(1.0,0,-.95);V c=V(.30,.045,.038)*(.55f+.8f*g);F e=min(1.12f-fabsf(b.x+.6f),1.f);if(b.x>.36f&&b.x<.52f)c=V(.46,.31,.12);F s=sinf(b.x*11+2*sinf(b.z*7))*sinf(b.z*11);if(s>.55f)c=c*1.6f;return Mat{c*(.8f+.3f*f),.05f,10,V(0)};}
 case PIL:return Mat{V(.42,.39,.33)*(.75f+.3f*g),.03f,8,V(0)};case GD:return Mat{mx(V(.50,.32,.11),V(.14,.11,.07),ss(.42f,.7f,fbm(p*9.f))),.5f,30,V(0)};
 case CUR:return Mat{V(.16,.025,.03)*(.6f+.7f*f),.05f,8,V(0)};}return Mat{V(.2),0,1,V(0)};}
static V skyc(V d){V s=mx(V(1.5,.70,.30),V(.45,.22,.20),cl(d.y*2.2f));return s;}
int main(int c,char**v){int W=atoi(v[2]),sp=atoi(v[3]),view=atoi(v[4]);bool nt=view>=10;view%=10;E.amb=V(.030,.026,.034);E.fog=V(.05,.03,.03);E.fogd=20;E.maxd=22;E.sund=nrm(V(-.86,.40,.10));E.sunc=V(1.,.50,.20)*6.5f;E.sunr=.03f;E.vol=.05f;E.l.push_back({V(-.6,2.2,1.4),.5f,V(.4,.35,.4)*1.1f});
 E.l.push_back({V(1.1,1.75,.9),.3f,V(1.,.55,.28)*1.5f});if(nt){E.sunc=V(.30,.48,.75)*2.2f;E.vol=.05f;E.amb=V(.012,.017,.026);E.l[0].c=V(.25,.35,.5)*1.0f;E.l[1].c=V(.35,.5,.7)*.7f;}
 Cam C[]={{V(-.1,1.25,3.2),V(.35,1.05,-2),52},{V(.7,1.25,1.5),V(1.6,.85,-1.2),46}};return render(v[1],C[view],W,W*9/16,sp);}

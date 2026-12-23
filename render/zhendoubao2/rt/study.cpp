#include "rt.h"
#include "run.h"
enum{FL=1,WAL,WD,SLIP,MAPM,CLO,BRZ,SKYM,FLAME=90};
static H scr(V p,F s){H h{1e9,0};for(int i=0;i<3;i++){V q=p-V((i-1)*.17f,.075f,0);q=ry(q,.05f*(i-1));h=U(h,cylz(q,.075f,.22f)-.0f,SLIP);}for(int i=0;i<2;i++)h=U(h,cylz(ry(p-V((i-.5f)*.17f,.205f,0),.06f),.072f,.21f),SLIP);h=U(h,cylz(p-V(0,.33,0),.07f,.22f),SLIP);return h;}
static H map(V p){H h{p.y,FL};h=U(h,p.z+4.2f,WAL);h=U(h,4.4f-p.x,WAL);h=U(h,box(p-V(0,3.9,0),V(4.5,.2,6)),WD);
 // 左墙开窗
 F wx=p.x+4.4f;F win=rbox(V(wx,p.y-1.85f,p.z+1.3f),V(30,1.0,1.25),.01f);h=U(h,max(fabsf(wx+.15f)-.15f,-win),WAL);F g=min(fabsf(rep(p.z+1.3f,.25f))-.016f,fabsf(rep(p.y-1.85f,.25f))-.016f);h=U(h,max(max(g,win),fabsf(wx)-.03f),WD);F fr=max(rbox(V(wx,p.y-1.85f,p.z+1.3f),V(.07,1.09,1.34),.01f),-win);h=U(h,fr,WD);
 // 柱、梁
 for(int s=-1;s<2;s+=2)h=U(h,cyl(V(p.x-s*3.05f,p.y-2,p.z+3.75f),.15f,2.2f),WD);h=U(h,rbox(V(p.x,p.y-3.35f,p.z+3.75f),V(4.4,.15,.14),.02f),WD);h=U(h,rbox(V(rep(p.x,1.5f),p.y-3.55f,p.z),V(.09,.13,4),.02f),WD);
 // 墙上地图
 h=U(h,rbox(p-V(0,2.02,-4.15),V(1.75,.98,.02),.01f),MAPM);for(int s=-1;s<2;s+=2)h=U(h,cylx(p-V(0,2.02f+s*1.02f,-4.12),.045f,1.88f),WD);
 // 书架
 {V q=p-V(3.72,1.3,-1.9);F b=box(q,V(.42,1.3,1.35));F in=box(V(q.x+.10f,rep(q.y+.02f,.65f),rep(q.z,.9f)),V(.42,.285,.41));h=U(h,max(b,-in),WD);V r=q;r.y=rep(q.y+.02f,.65f)+.285f;r.z=rep(q.z,.9f);if(b<.4f){F cy=1e9;for(int i=0;i<4;i++)for(int j=0;j<2;j++)cy=min(cy,cylx(r-V(0,.075f+j*.14f,-.28f+i*.17f+j*.05f),.068f,.30f));h=U(h,max(cy,b),SLIP);}}
 // 书案
 V d=p-V(0,0,-.9);F dk=rbox(d-V(0,.70,0),V(1.25,.045,.46),.02f);for(int s=-1;s<2;s+=2){dk=min(dk,rbox(V(d.x-s*1.02f,d.y-.34f,fabsf(d.z)-.30f),V(.05,.34,.05),.012f));dk=min(dk,rbox(V(d.x-s*1.25f,d.y-.76f,d.z),V(.05,.07,.46),.03f));}h=U(h,dk,WD);
 h=U(h,scr(ry(d-V(-.86,.745,-.05),.2f),0));
 // 展开的竹简
 {V q=ry(d-V(.02,.752,.08),-.06f);h=U(h,max(rbox(V(q.x,q.y-.004f*fabsf(sinf(q.x*78)),q.z),V(.42,.010,.20),.004f),-1.f),SLIP);h=U(h,cylz(q-V(.45,.03,0),.04f,.20f),SLIP);}
 // 灯
 {V q=d-V(.98,.745,-.12);h=U(h,cyl(q-V(0,.015,0),.10f,.015f),BRZ);h=U(h,cyl(q-V(0,.17,0),.013f,.17f),BRZ);h=U(h,max(len(q-V(0,.40,0))-.085f,q.y-.395f),BRZ);h=U(h,len(V(q.x*2.2f,(q.y-.44f)*(q.y>.44f?.60f:1.5f),q.z*2.2f))*.45f-.018f,FLAME);}
 // 地上竹简、坐垫
 h=U(h,scr(ry(p-V(-2.3,0,-2.6),.5f),0));h=U(h,scr(ry(p-V(-2.75,0,-2.0),-.4f),0));h=U(h,scr(ry(p-V(2.2,0,-2.9),-.2f),0));h=U(h,rbox(p-V(0,.05,-1.9),V(.42,.06,.36),.05f),CLO);
 return h;}
static Mat mat(V p,V n,int m){F g=fbm(p*2.1f),f=fbm(p*13.f,3);switch(m){
 case FL:{F b=rep(p.x,.34f);F id=h3(roundf(p.x/.34f),1,2);F v=fbm(V(p.x*16+id*40,p.y,p.z*1.1f),4);V c=mx(V(.10,.062,.042),V(.24,.155,.10),v)*(.7f+.5f*id);c=c*mx(.3f,1.f,ss(0,.012f,.17f-fabsf(b)));return Mat{c,.35f,40,V(0)};}
 case WAL:{F st=ss(.4f,.8f,fbm(V(p.x*.9f,p.y*.4f,p.z*.9f)+V(3),4));V c=mx(V(.20,.165,.135),V(.33,.28,.23),g)*(.75f+.4f*f)*(1-.55f*st);if(p.y<.9f)c=mx(V(.075,.048,.035),V(.15,.095,.065),fbm(V(p.x*14,p.y*1.5f,p.z*14)));return Mat{c,.04f,8,V(0)};}
 case WD:{F v=fbm(V(p.x*7,p.y*3,p.z*7),4);return Mat{mx(V(.045,.026,.02),V(.17,.085,.05),v),.30f,34,V(0)};}
 case SLIP:{F v=fbm(V(p.x*60,p.y*60,p.z*4),3);V c=mx(V(.22,.15,.075),V(.52,.39,.22),v);if(fabsf(fabsf(rep(p.z,.44f))-.11f)<.012f)c=V(.25,.03,.025);return Mat{c,.10f,14,V(0)};}
 case MAPM:{V c=mx(V(.34,.26,.16),V(.55,.44,.28),fbm(p*3.f))*(.75f+.4f*f);F r=fbm(V(p.x*1.6f+5,p.y*1.6f,1.5),3);F e=fabsf(r-.44f);if(e<.010f)c=c*.35f;F e2=fabsf(fbm(V(p.x*1.1f+15,p.y*1.4f,4.5),4)-.5f);if(e2<.008f)c=mx(c,V(.10,.14,.17),.8f);return Mat{c,.03f,8,V(0)};}
 case CLO:return Mat{V(.23,.03,.03)*(.6f+.7f*f),.03f,8,V(0)};
 case BRZ:return Mat{mx(V(.42,.28,.11),V(.10,.15,.12),ss(.45f,.7f,fbm(p*9.f))),.5f,40,V(0)};
 case FLAME:return Mat{V(0),0,1,V(9,3.6,.8)};}return Mat{V(.2),0,1,V(0)};}
static V skyc(V d){V s=mx(V(.05,.09,.16),V(.02,.035,.08),cl(d.y*2));F m=dot(d,E.sund);if(m>.9988f)return V(1.4,1.5,1.4);return s+V(.25,.38,.5)*powf(max(0.f,m),90)*.8f;}
int main(int c,char**v){int W=atoi(v[2]),sp=atoi(v[3]),view=atoi(v[4]);V warm(1.0,.48,.17);
 E.l.push_back({V(.98,1.24,-1.0),.07f,warm*2.1f});E.amb=V(.020,.032,.055);E.fog=V(.01,.02,.035);E.fogd=26;E.maxd=26;E.sund=nrm(V(-.86,.42,-.06));E.sunc=V(.42,.72,1.15)*4.2f;E.sunr=.03f;E.vol=.010f;
 Cam C[]={{V(.15,1.35,3.5),V(-.1,1.45,-4),58},{V(1.0,1.45,1.2),V(-.9,1.75,-4),44},{V(-2.7,1.5,1.3),V(2.4,1.15,-2.6),50},{V(.1,2.3,.25),V(.1,.6,-1.15),46}};return render(v[1],C[view],W,W*9/16,sp);}

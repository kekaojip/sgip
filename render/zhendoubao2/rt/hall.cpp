#include "rt.h"
#include "run.h"
enum{FL=1,CARPET,PIL,WALL,GOLD,STEP,THR,BEAM,CUR,WOOD,FLAME=90};
static F flame(V p){return len(V(p.x*2.2f,p.y*(p.y>0?.62f:1.5f),p.z*2.2f))*.45f-.030f;}
static H tree(V p){H h{cyl(p-V(0,.02,0),.26f,.03f),GOLD};h=U(h,cyl(p-V(0,1.1,0),.025f,1.1f),GOLD);for(int k=0;k<2;k++){F y=1.15f+k*.55f,R=.46f-k*.12f;V q=p-V(0,y,0);F a=atan2f(q.z,q.x);a=rep(a,1.5708f);F rr=sqrtf(q.x*q.x+q.z*q.z);V u(rr*cosf(a),q.y,rr*sinf(a));h=U(h,cap(u,V(0,-.12,0),V(R,0,0),.014f),GOLD);h=U(h,cyl(u-V(R,.02,0),.06f,.018f),GOLD);h=U(h,flame(u-V(R,.10,0)),FLAME);}h=U(h,cyl(p-V(0,2.22,0),.07f,.02f),GOLD);h=U(h,flame(p-V(0,2.31,0)),FLAME);return h;}
static F pill(V p){F r=.40f+.05f*ss(.7f,0,p.y)+.04f*ss(6.6f,7.6f,p.y);F d=cyl(p-V(0,4,0),r,4.2f);d=min(d,cyl(p-V(0,.14,0),.62f,.16f));d=min(d,torus(p-V(0,.42,0),.46f,.10f));return d*.9f;}
static H map(V p){
 H h{p.y-(fabsf(p.x)<1.45f&&p.z>-9.2f?.018f:0),fabsf(p.x)<1.45f?CARPET:FL};
 // 台阶
 for(int i=0;i<5;i++){F z=-9.f-i*.42f;h=U(h,rbox(p-V(0,.09f+i*.18f,z-3),V(4.6f-i*.35f,.09f+0*i,3),.015f),fabsf(p.x)<1.2f?CARPET:STEP);}
 V q=p;q.z=p.z+3.2f;q.z=q.z-3.4f*cl(roundf(q.z/3.4f),-1,3);h=U(h,pill(V(fabsf(p.x)-4.1f,p.y,q.z)),PIL);
 // 后墙 + 铜盘
 h=U(h,p.z+14.f,WALL);V w=p-V(0,4.1,-13.8);F disc=cylz(w,1.9f,.12f);disc=min(disc,torus(V(w.x,w.z-.1f,w.y),1.9f,.11f));disc=min(disc,torus(V(w.x,w.z-.12f,w.y),1.25f,.05f));h=U(h,disc,GOLD);
 h=U(h,rbox(V(fabsf(p.x)-3.1f,p.y-3.9f,p.z+13.7f),V(.16,3.6,.18),.02f),GOLD);
 // 侧墙，高处开窗
 F sx=7.4f-fabsf(p.x);F zz=rep(p.z+1.5f,3.4f);F win=rbox(V(fabsf(p.x)-7.6f,p.y-5.4f,zz),V(30.,1.3,.62),.02f);F wl=max(fabsf(sx+.2f)-.2f,-win);h=U(h,wl,WALL);F bar=min(fabsf(rep(zz,.31f))-.03f,fabsf(rep(p.y-5.4f,.5f))-.03f);h=U(h,max(max(bar,win),fabsf(fabsf(p.x)-7.5f)-.05f),WOOD);
 {F d=fabsf(p.z-9.2f)-.15f;d=max(d,-rbox(V(p.x,p.y-2.3f,p.z-9.2f),V(1.9,2.5,1),.01f));h=U(h,d,WALL);}
 // 梁
 h=U(h,box(p-V(0,8.6,0),V(7.7,.3,22)),BEAM);h=U(h,rbox(V(p.x,p.y-7.7f,rep(p.z+3.2f,3.4f)),V(7.5,.32,.24),.03f),BEAM);h=U(h,rbox(V(fabsf(p.x)-4.1f,p.y-7.2f,p.z),V(.26,.3,30),.03f),BEAM);
 // 御座
 V t=p-V(0,.9,-11.6);F th=rbox(t-V(0,.34,0),V(.95,.34,.55),.04f);th=min(th,rbox(t-V(0,1.25,-.5),V(.95,1.0,.09),.05f));th=min(th,rbox(V(fabsf(t.x)-.95f,t.y-.75f,t.z),V(.09,.42,.55),.04f));F cr=len(V(t.x,t.y-2.2f,(t.z+.5f)*3))-.55f;th=min(th,max(cr*.4f,-(t.y-2.0f)));for(int s=-1;s<2;s+=2)th=min(th,len(V(t.x-s*.95f,t.y-2.3f,t.z+.5f))-.15f);h=U(h,th,THR);
 h=U(h,rbox(t-V(0,.74,.03),V(.78,.08,.46),.06f),CUR);h=U(h,rbox(t-V(0,1.35,-.38),V(.7,.62,.03),.03f),CUR);
 // 灯树
 h=U(h,tree(V(fabsf(p.x)-2.55f,p.y,p.z+8.1f)));h=U(h,tree(V(fabsf(p.x)-2.35f,p.y,p.z+2.6f)));
 // 帷幔
 F cx=fabsf(p.x);if(p.z<-8&&p.z>-13){F f=.09f*sinf(p.z*0+cx*17+sinf(p.y*1.3f)*.8f);F pull=1.9f*ss(5.5f,2.2f,p.y)*(1-ss(2.2f,.6f,p.y)*.35f);F c=fabsf(p.z+12.6f+f)-.05f;c=max(c,-(cx-(2.5f+pull)));c=max(c,cx-5.4f);c=max(c,p.y-7.2f);h=U(h,c*.55f,CUR);}
 return h;}
static Mat mat(V p,V n,int m){
 F g=fbm(p*1.7f),f=fbm(p*11.f,3),st=ss(.35f,.75f,fbm(V(p.x*.8f,p.y*.35f,p.z*.8f)+V(7),4));
 switch(m){
 case FL:{F a=rep(p.x+.6f,1.2f),b=rep(p.z,1.2f);F j=min(.6f-fabsf(a),.6f-fabsf(b));F id=h3(floorf((p.x+1.2f)/1.2f),floorf((p.z+.6f)/1.2f),3);V c=mx(V(.17,.16,.155),V(.27,.245,.22),g*.7f+id*.4f)*(.75f+.4f*f);c=c*mx(.35f,1.f,ss(.0f,.02f,j));return Mat{c,.42f*(1-.6f*st),60,V(0)};}
 case CARPET:{F e=fabsf(p.x);V c=V(.40,.035,.03)*(.62f+.6f*f)*(.75f+.4f*g);if(e>1.18f&&e<1.30f)c=V(.55,.36,.12)*(.7f+.4f*f);c=c*(1-.45f*st*ss(.9f,.1f,e));return Mat{c,.03f,8,V(0)};}
 case PIL:{F v=fbm(V(p.x*9,p.y*.7f,p.z*9),4);V c=mx(V(.17,.025,.02),V(.36,.07,.045),v)*(.75f+.4f*g);if(p.y<.62f)c=V(.23,.22,.21)*(.6f+.6f*f);F b=p.y-1.25f;if(fabsf(b)<.17f||fabsf(p.y-6.2f)<.2f)c=V(.5,.33,.13)*(.55f+.6f*f);F ch=ss(.62f,.74f,fbm(p*5.f+V(3),4));c=mx(c,V(.10,.07,.06),ch*.8f);return Mat{c,.22f,28,V(0)};}
 case WALL:{V c=mx(V(.12,.085,.075),V(.26,.19,.16),g)*(.7f+.5f*f);c=c*(1-.5f*st);return Mat{c,.04f,8,V(0)};}
 case GOLD:{F pt=ss(.45f,.72f,fbm(p*7.f,4));V c=mx(V(.55,.36,.13),V(.12,.20,.16),pt*.75f)*(.7f+.5f*f);V w=p-V(0,4.1,-13.8);F r=sqrtf(w.x*w.x+w.y*w.y);if(p.z<-13.4f&&r<1.8f&&r>.3f){F a=atan2f(w.y,w.x);F sp=sinf(a*5+r*7);c=c*(sp>.35f?1.15f:.45f);}return Mat{c,.55f,40,V(0)};}
 case THR:{F pt=ss(.5f,.75f,fbm(p*6.f,4));V c=mx(V(.62,.40,.13),V(.17,.12,.07),pt)*(.7f+.5f*f);F gx=fabsf(p.x),gy=p.y;F sw=sinf(gx*30+3.2f*sinf(gy*9))*.5f+sinf(gy*34+2.6f*sinf(gx*11))*.5f;c=c*(1.f+0*sw);return Mat{c,.6f,36,V(0)};}
 case STEP:{V c=V(.27,.25,.235)*(.6f+.7f*f)*(.7f+.5f*g);c=c*(n.y>.5f?1.f-.35f*st:.75f);return Mat{c,.15f,30,V(0)};}
 case BEAM:{F v=fbm(V(p.x*1.2f,p.y*9,p.z*9),3);return Mat{mx(V(.055,.04,.035),V(.15,.10,.08),v),.05f,10,V(0)};}
 case WOOD:return Mat{V(.09,.06,.045),.05f,10,V(0)};
 case CUR:{return Mat{V(.33,.03,.03)*(.55f+.8f*fbm(V(p.x*14,p.y*2,p.z*14),3)),.08f,12,V(0)};}
 case FLAME:return Mat{V(0),0,1,V(9,3.6,.8)};}
 return Mat{V(.2),0,1,V(0)};}
static V skyc(V d){return mx(V(.42,.55,.62),V(.16,.27,.36),cl(d.y*3))*.9f;}
int main(int c,char**v){int W=atoi(v[2]),sp=atoi(v[3]);int view=atoi(v[4]);
 V warm(1.0,.50,.19);for(int s=-1;s<2;s+=2){E.l.push_back({V(s*2.55f,2.1,-8.1),.28f,warm*13.f});E.l.push_back({V(s*2.35f,2.1,-2.6),.28f,warm*9.f});}
 E.l.push_back({V(0,2.2,-9.7),.4f,warm*4.f});
 E.amb=V(.030,.045,.060);E.sky=V(1);E.fog=V(.035,.055,.065);E.fogd=16;E.maxd=40;E.sund=nrm(V(-.80,.50,.16));E.sunc=V(.45,.80,1.1)*3.5f;E.sunr=.05f;E.vol=.0035f;
 Cam C[]={{V(0,1.35,3.4),V(0,2.05,-10),50},{V(-2.6,1.2,1.6),V(1.8,1.75,-9),52},{V(.0,2.4,-9.3),V(0,1.2,6),62},{V(0,1.5,-3.6),V(0,1.75,-12),40},{V(.5,1.35,-.6),V(4.1,1.5,-3.3),62},{V(-1.5,1.0,-6.9),V(.25,2.35,-11.8),52}};
 return render(v[1],C[view],W,W*9/16,sp);}

#include "rt.h"
#include "run.h"
enum{GR=1,WD,IRN,CLO,SOL,HORSE};
static F ter(F x,F z){V q(x*.12f,3,z*.12f);F h=1.5f*(fbm(q,3)-.45f);h+=.22f*fbm(V(x*.9f,1,z*.9f),3);F far_=ss(-26,-60,z);h+=far_*(5.5f*fbm(V(x*.035f+4,2,z*.03f),3)-1.0f);h*=mx(.35f,1.f,ss(3,12,fabsf(z+3)));return h;}
static F banner(V p,F id,H&h){F b=1e9;V a(0,0,0),t(.35f*(id-.5f),3.0f+id,.2f);h=U(h,cap(p,a,t,.022f),WD);V q=p-t*.80f;q.z-=.10f*sinf(q.x*6+id*9)+.04f*sinf(q.y*8);F w=max(fabsf(q.z)-.012f,max(fabsf(q.x-.42f)-.40f,fabsf(q.y+.25f)-.42f));F tear=fbm(V(q.x*5+id*9,q.y*5,id),3);w=max(w,(tear-.58f)*.3f-(.8f-q.x)*.12f);h=U(h,w*.5f,CLO);return b;}
static H map(V p){H h{(p.y-ter(p.x,p.z))*.7f,GR};if(p.y>9)return h;
 // 插在地上的断矛、旗
 {F cx=2.6f;F ix=roundf(p.x/cx),iz=roundf(p.z/3.1f);if(iz<=0&&iz>-9){F a=h3(ix,iz,1),b=h3(ix,iz,2),c=h3(ix,iz,3);V q=p-V(ix*cx+(a-.5f)*1.4f,0,iz*3.1f+(b-.5f)*1.6f);bool mid=fabsf(ix*cx)<2.7f&&iz>-4;if(!mid){q.y-=ter(p.x-q.x,p.z-q.z);if(c<.30f)banner(q,a,h);else if(c<.75f){V t((a-.5f)*1.3f,1.5f+b,.5f*(b-.5f));h=U(h,cap(q,V(0),t,.02f),WD);V r=q-t;h=U(h,max(len(V(r.x*2.4f,r.y*.55f,r.z*2.4f))*.45f-.06f,-1.f),IRN);}else{V r=rx(q-V(0,.16,0),1.1f);h=U(h,max(cylz(r,.36f,.03f),-1.f),b<.5f?WD:IRN);}}}}
 // 远处山脊上的一排人
 {F z0=-34;if(fabsf(p.z-z0)<3){F s=.95f;F ix=roundf(p.x/s);F a=h3(ix,5,5);V q=p-V(ix*s,0,z0+(a-.5f));q.y-=ter(ix*s,z0)-.1f;F b=cap(q,V(0,.2,0),V(0,1.15f,0),.26f);b=min(b,len(q-V(0,1.65f+.08f*a,0))-.2f);h=U(h,b,SOL);h=U(h,cap(q,V(.32,.2,0),V(.38f,2.7f+a*.5f,0),.02f),SOL);}else h.d=min(h.d,fabsf(p.z-z0)-2.f+.1f);}
 return h;}
static Mat mat(V p,V n,int m){F g=fbm(p*.9f),f=fbm(p*9.f,3);switch(m){
 case GR:{F w=ss(.56f,.66f,fbm(V(p.x*.35f+3,1,p.z*.5f),4))*ss(.93f,.995f,n.y);V c=mx(V(.075,.062,.048),V(.19,.165,.115),fbm(p*2.6f,4))*(.6f+.7f*f);c=mx(c,V(.05,.05,.048),w);return Mat{c,.06f+.75f*w,w>.4f?90.f:12.f,V(0)};}
 case WD:return Mat{V(.09,.055,.035),.1f,14,V(0)};case IRN:return Mat{V(.13,.13,.135)*(.6f+.7f*f),.6f,30,V(0)};
 case CLO:return Mat{mx(V(.05,.045,.05),V(.27,.035,.03),ss(.4f,.6f,h3(roundf(p.x/2.6f),roundf(p.z/3.1f),8)))*(.6f+.7f*f),.03f,8,V(0)};
 case SOL:return Mat{V(.03,.03,.034),.05f,10,V(0)};}return Mat{V(.2),0,1,V(0)};}
static V skyc(V d){F y=cl(d.y);V s=mx(V(.62,.50,.36),V(.13,.17,.20),powf(y,.42f));F c=fbm(V(d.x*3/(d.y+.15f),d.z*3/(d.y+.15f),1)*.55f,5);s=s*(.62f+.75f*c);F m=max(0.f,dot(d,E.sund));return s+V(1.,.62,.28)*(powf(m,28)*.65f+powf(m,900)*3.f);}
int main(int c,char**v){int W=atoi(v[2]),sp=atoi(v[3]),view=atoi(v[4]);E.amb=V(.17,.19,.21);E.fog=V(.34,.29,.23);E.fogd=48;E.maxd=110;E.sund=nrm(V(.42,.16,-.9));E.sunc=V(1.,.62,.32)*2.6f;E.sunr=.05f;E.vol=.0f;
 Cam C[]={{V(0,1.55,5.2),V(.3,2.0,-10),56},{V(-1.0,.75,3.2),V(1.0,1.9,-9),62}};return render(v[1],C[view],W,W*9/16,sp);}

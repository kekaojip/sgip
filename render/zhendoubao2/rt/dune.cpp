#include "rt.h"
#include "run.h"
enum{SA=1,WD,CB,GD,LIT=50,RE};
static F ter(F x,F z){F d=.9f*(fbm(V(x*.13f,2,z*.17f),3)-.45f);F D=ss(-14,-55,z);F s=sinf(x*.085f+z*.10f+2*fbm(V(x*.05f,1,z*.05f),2));d+=D*(4.6f*(1-fabsf(s))-1.0f);d*=mx(.12f,1.f,ss(2,9,len(V(x-.8f,0,z+3))));return d+.012f*sinf(z*17+x*3+3*fbm(V(x*.8f,1,z*.8f),2));}
static H map(V p){H h{(p.y-ter(p.x,p.z))*.75f,SA};
 V c=rz(ry(p-V(.9,0,-3.4),.42f),-.055f);  // 陷了一只轮子的车
 F b=len(p-V(.9,1.2,-3.4))-3.6f;if(b>1.5f){h.d=min(h.d,b);return h;}
 F bd=rbox(c-V(0,1.42,0),V(1.25,.62,.78),.03f);F wn=rbox(c-V(-.35,1.55,.8),V(.42,.30,.3),.01f);bd=max(bd,-wn);h=U(h,bd,CB);F gr=min(fabsf(rep(c.x+.35f,.17f))-.014f,fabsf(rep(c.y-1.55f,.15f))-.014f);h=U(h,max(max(gr,wn),fabsf(c.z-.76f)-.02f),WD);h=U(h,max(wn,fabsf(c.z-.60f)-.02f),LIT);
 h=U(h,rbox(c-V(0,.78,0),V(1.45,.07,.86),.02f),WD);
 V r=c-V(0,2.1,0);F rf=max(len(V(r.x*.62f,(r.y+.55f)*1.35f,r.z))-1.12f,-r.y+.0f);h=U(h,rf*.6f,CB);h=U(h,rbox(r,V(1.62,.05,1.02),.03f),GD);h=U(h,rbox(V(fabsf(c.x)-1.24f,c.y-1.42f,fabsf(c.z)-.77f),V(.045,.66,.045),.02f),GD);
 for(int s=-1;s<2;s+=2)for(int k=-1;k<2;k+=2){V w=c-V(s*.78f,.62f,k*.98f);F R=.62f;F q=sqrtf(w.x*w.x+w.y*w.y);F t=max(fabsf(q-R)-.05f,fabsf(w.z)-.05f);F a=rep(atan2f(w.y,w.x),.52360f);V u(q*cosf(a),q*sinf(a),w.z);t=min(t,cap(u,V(0),V(R,0,0),.026f));t=min(t,cylz(w,.11f,.12f));h=U(h,t*.8f,WD);}
 h=U(h,cap(V(c.x,c.y,fabsf(c.z)-.35f),V(-1.4,.80,0),V(-3.3,.35,0),.045f),WD);
 return h;}
static Mat mat(V p,V n,int m){F f=fbm(p*9.f,3),g=fbm(p*.7f);switch(m){
 case SA:{V c=mx(V(.34,.23,.14),V(.56,.40,.25),g)*(.8f+.3f*f);return Mat{c,.03f,10,V(0)};}
 case WD:return Mat{V(.10,.06,.04)*(.6f+.8f*f),.1f,16,V(0)};case CB:{V c=mx(V(.045,.035,.04),V(.12,.05,.04),fbm(V(p.x*4,p.y*12,p.z*4)));return Mat{c,.35f,30,V(0)};}
 case GD:return Mat{mx(V(.50,.32,.11),V(.16,.12,.07),ss(.45f,.7f,fbm(p*8.f))),.5f,30,V(0)};case LIT:return Mat{V(.2,.1,.05),0,1,V(1.7,.72,.20)};}return Mat{V(.2),0,1,V(0)};}
static V skyc(V d){F y=cl(d.y);V s=mx(V(.95,.46,.22),V(.12,.12,.20),powf(y,.45f));F c=fbm(V(d.x*2/(d.y+.12f),1,d.z*3/(d.y+.12f)),5);s=mx(s,V(.42,.20,.20),ss(.42f,.7f,c)*.75f);F m=max(0.f,dot(d,E.sund));return s+V(1.,.5,.18)*(powf(m,14)*.5f+powf(m,1400)*8.f);}
int main(int c,char**v){int W=atoi(v[2]),sp=atoi(v[3]),view=atoi(v[4]);E.amb=V(.12,.12,.17);E.fog=V(.50,.27,.17);E.fogd=90;E.maxd=150;E.sund=nrm(V(-.55,.13,-.82));E.sunc=V(1.,.50,.22)*3.2f;E.sunr=.03f;E.vol=0;E.l.push_back({V(.3,1.4,-2.2),.2f,V(1.,.5,.18)*.6f});
 Cam C[]={{V(-.4,1.15,4.6),V(.2,1.75,-8),54}};return render(v[1],C[view],W,W*9/16,sp);}

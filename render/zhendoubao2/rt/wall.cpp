#include "rt.h"
#include "run.h"
enum{RK=1,BR,WD,SNOW};
static F ridge(V q,int o){F a=.5,s=0,w=1;for(int i=0;i<o;i++){F n=1-fabsf(2*ns(q)-1);n*=n;s+=a*n*w;w=cl(n*1.6f);q=q*2.07f+V(3.7,1.3,5.1);a*=.5;}return s;}
static F px(F z){return -7.f+6.5f*sinf(z*.045f+.4f)+3.f*sinf(z*.11f);}           // 墙顺着山脊走
static F base(F z){return 1.5f+5.5f*(.5f-.5f*cosf(z*.085f+.5f))+4.f*ss(-10,-70,z);}
static F ter(F x,F z){F d=fabsf(x-px(z));F crest=base(z);F fall=crest-.62f*powf(d,1.12f);F r=ridge(V(x*.06f,1,z*.06f),5);F hh=fall+3.2f*(r-.35f)*ss(1.5f,9.f,d);F mt=26*ss(-55,-120,z)*ridge(V(x*.013f+2,4,z*.013f),6)-6;hh=max(hh,mt);F nr=-.6f+.8f*fbm(V(x*.3f,1,z*.3f),3);hh=mx(hh,nr,ss(-5.5f,2.f,z)*ss(-5,0,x));return hh;}
static vector<F> TG;static const F X0=-80,Z0=-125,ST=.08f;static const int NX=2000,NZ=1725;
static void bake(){TG.resize((size_t)NX*NZ);
 #pragma omp parallel for
 for(int j=0;j<NZ;j++)for(int i=0;i<NX;i++)TG[(size_t)j*NX+i]=ter(X0+i*ST,Z0+j*ST);}
static F tq(F x,F z){F u=cl((x-X0)/ST,0,NX-1.01f),v=cl((z-Z0)/ST,0,NZ-1.01f);int i=u,j=v;u-=i;v-=j;u=u*u*(3-2*u)*.6f+u*.4f;v=v*v*(3-2*v)*.6f+v*.4f;F*g=&TG[(size_t)j*NX+i];return mx(mx(g[0],g[1],u),mx(g[NX],g[NX+1],u),v);}
static H map(V p){F t=tq(p.x,p.z);H h{(p.y-t)*.42f,RK};if(p.z<-105)return h;
 F X=p.x-px(p.z),b=base(p.z);F slope=.8f;F th=1.0f+.10f*(b+3.0f-p.y);F w=max(fabsf(X)-th,max(p.y-(b+3.1f),b-6-p.y));
 F mz=fabsf(rep(p.z,1.1f))-.33f;F mer=max(fabsf(fabsf(X)-.92f)-.13f,max(p.y-(b+3.95f),max(b+3.f-p.y,mz)));h=U(h,min(w,mer)*slope*.8f,BR);
 F tz=roundf((p.z+16)/22.f)*22.f-16;tz=cl(tz,-104,-16);F tb=base(tz);V q(p.x-px(tz),p.y-tb,p.z-tz);F bat=1.9f+.09f*(6.2f-q.y);F tw=max(max(fabsf(q.x),fabsf(q.z))-bat,max(q.y-6.2f,-6-q.y));F tm=max(max(fabsf(fabsf(q.x)-1.75f)-.14f,fabsf(q.z)-1.9f),0.f);F m1=max(fabsf(fabsf(q.x)-1.76f)-.14f,max(fabsf(q.z)-1.9f,fabsf(rep(q.z,.95f))-.3f)),m2=max(fabsf(fabsf(q.z)-1.76f)-.14f,max(fabsf(q.x)-1.9f,fabsf(rep(q.x,.95f))-.3f));tw=min(tw,max(min(m1,m2),max(q.y-7.0f,6.1f-q.y)));F ho=max(max(fabsf(rep(q.x,1.3f))-.24f,fabsf(q.y-4.9f)-.42f),-(fabsf(q.z)-1.6f));F ho2=max(max(fabsf(rep(q.z,1.3f))-.24f,fabsf(q.y-4.9f)-.42f),-(fabsf(q.x)-1.6f));tw=max(tw,-min(ho,ho2));h=U(h,tw*.8f,BR);
 // 近处堆的石料、木架
 for(int i=0;i<7;i++){F a=h3(i,1,9),b2=h3(i,2,9);V c(2.6f+i*.62f+a*.4f,0,-3.4f-1.8f*b2-(i&1)*1.4f);c.y=tq(c.x,c.z)+.2f;V r=ry(p-c,a*2);h=U(h,rbox(r,V(.34,.21,.24),.03f),BR);if(i%2)h=U(h,rbox(ry(p-c-V(.05,.42,0),b2),V(.32,.2,.23),.03f),BR);}
 return h;}
static Mat mat(V p,V n,int m){F f=fbm(p*6.f,3),g=fbm(p*.5f);switch(m){
 case RK:{V c=mx(V(.13,.11,.09),V(.33,.27,.20),g)*(.6f+.7f*f);F gr=ss(.72f,.9f,n.y)*ss(.4f,.6f,fbm(p*.25f+V(4)));c=mx(c,V(.15,.14,.075)*(.6f+.8f*f),gr);return Mat{c,.02f,8,V(0)};}
 case BR:{F r=roundf(p.y/.30f);F a=fabsf(n.x)>.6f?p.z:p.x;F jy=.15f-fabsf(rep(p.y,.30f)),jx=.35f-fabsf(rep(a+(((int)r)&1)*.35f,.70f));F id=h3(r,roundf((a+(((int)r)&1)*.35f)/.7f),3);V c=mx(V(.24,.20,.155),V(.42,.355,.265),id)*(.65f+.6f*f);if(n.y<.6f)c=c*mx(.45f,1.f,ss(0,.03f,min(jx,jy)));return Mat{c,.03f,8,V(0)};}}return Mat{V(.2),0,1,V(0)};}
static V skyc(V d){F y=cl(d.y);V s=mx(V(.78,.52,.30),V(.12,.20,.27),powf(y,.5f));F c=fbm(V(d.x*2/(d.y+.2f),1,d.z*2/(d.y+.2f)),5);s=mx(s,V(.58,.40,.31),ss(.45f,.72f,c)*.7f);F m=max(0.f,dot(d,E.sund));return s+V(1.,.55,.2)*(powf(m,18)*.5f+powf(m,1500)*4.f);}
int main(int c,char**v){int W=atoi(v[2]),sp=atoi(v[3]),view=atoi(v[4]);bake();E.amb=V(.13,.17,.22);E.fog=V(.40,.30,.24);E.fogd=120;E.maxd=210;E.sund=nrm(V(.80,.20,-.55));E.sunc=V(1.,.56,.25)*2.6f;E.sunr=.03f;E.vol=0;
 Cam C[]={{V(3.6,2.0,6.5),V(-3.2,5.0,-24),58}};return render(v[1],C[view],W,W*9/16,sp);}

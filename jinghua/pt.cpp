// 近景用的写实渲染器：路径追踪 + 贴图起伏 + 面光源 + 皮肤透光 + 薄雾 + 景深
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstring>
#include <cstdint>
#include <cstdio>
#include <immintrin.h>
#include <omp.h>
using namespace std;
struct V{float x,y,z;};
#define I inline __attribute__((always_inline))
static I V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};}
static I V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};}
static I V operator*(V a,float s){return{a.x*s,a.y*s,a.z*s};}
static I V operator*(V a,V b){return{a.x*b.x,a.y*b.y,a.z*b.z};}
static I V operator-(V a){return{-a.x,-a.y,-a.z};}
static I void operator+=(V&a,V b){a.x+=b.x;a.y+=b.y;a.z+=b.z;}
static I float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static I V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
static I float len(V a){return sqrtf(dot(a,a));}
static I V nrm(V a){return a*(1.f/sqrtf(dot(a,a)+1e-20f));}
static I V mix(V a,V b,float t){return a+(b-a)*t;}
static I float mx3(V a){return max(a.x,max(a.y,a.z));}
static I float cl(float x,float a=0,float b=1){return x<a?a:x>b?b:x;}
static const float PI=3.14159265f;
struct Rng{uint64_t s,i;Rng(uint64_t a,uint64_t b){s=0;i=(b<<1)|1;n();s+=a;n();}uint32_t n(){uint64_t o=s;s=o*6364136223846793005ULL+i;uint32_t x=((o>>18)^o)>>27,r=o>>59;return(x>>r)|(x<<((-r)&31));}float u(){return (n()>>8)*0x1p-24f;}};
// ---------------- 贴图
struct Lev{int w,h;vector<uint8_t> c;vector<uint16_t> g;};
struct Tex{vector<Lev> l;float hs=0,tpm=1,su=1,sv=1;bool wrap=true;};
static vector<Tex> TX(256);
static vector<float> LIN;
static void mkmip(Tex&t){while(t.l.back().w>4&&t.l.back().h>4){const Lev&a=t.l.back();Lev b;b.w=a.w/2;b.h=a.h/2;b.c.resize(4*b.w*b.h);b.g.resize(b.w*b.h);
 #pragma omp parallel for
 for(int y=0;y<b.h;y++)for(int x=0;x<b.w;x++){for(int k=0;k<4;k++){int s=0;for(int j=0;j<2;j++)for(int i=0;i<2;i++)s+=a.c[4*((2*y+j)*a.w+2*x+i)+k];b.c[4*(y*b.w+x)+k]=(s+2)/4;}int s=0;for(int j=0;j<2;j++)for(int i=0;i<2;i++)s+=a.g[(2*y+j)*a.w+2*x+i];b.g[y*b.w+x]=s/4;}
 t.l.push_back(move(b));}}
static I void wr(const Tex&t,const Lev&L,float u,float v,int&x0,int&y0,int&x1,int&y1,float&fx,float&fy){u=u*L.w-.5f;v=v*L.h-.5f;float a=floorf(u),b=floorf(v);fx=u-a;fy=v-b;x0=(int)a;y0=(int)b;x1=x0+1;y1=y0+1;
 if(t.wrap){auto m=[](int q,int n){q%=n;return q<0?q+n:q;};x0=m(x0,L.w);x1=m(x1,L.w);y0=m(y0,L.h);y1=m(y1,L.h);}else{auto c=[](int q,int n){return q<0?0:q>=n?n-1:q;};x0=c(x0,L.w);x1=c(x1,L.w);y0=c(y0,L.h);y1=c(y1,L.h);}}
static I void texc(const Tex&t,int lv,float u,float v,float*o){const Lev&L=t.l[lv];int x0,y0,x1,y1;float fx,fy;wr(t,L,u,v,x0,y0,x1,y1,fx,fy);const uint8_t*A=&L.c[4*(y0*L.w+x0)],*B=&L.c[4*(y0*L.w+x1)],*C=&L.c[4*(y1*L.w+x0)],*D=&L.c[4*(y1*L.w+x1)];float a=(1-fx)*(1-fy),b=fx*(1-fy),c=(1-fx)*fy,d=fx*fy;for(int k=0;k<3;k++)o[k]=LIN[A[k]]*a+LIN[B[k]]*b+LIN[C[k]]*c+LIN[D[k]]*d;o[3]=(A[3]*a+B[3]*b+C[3]*c+D[3]*d)/255.f;}
static I float texh(const Tex&t,int lv,float u,float v){const Lev&L=t.l[lv];int x0,y0,x1,y1;float fx,fy;wr(t,L,u,v,x0,y0,x1,y1,fx,fy);return ((L.g[y0*L.w+x0]*(1-fx)+L.g[y0*L.w+x1]*fx)*(1-fy)+(L.g[y1*L.w+x0]*(1-fx)+L.g[y1*L.w+x1]*fx)*fy)*(1.f/65535)*t.hs;}
// ---------------- 材质
struct Mat{int tex=-1;V c{1,1,1};float ro=1,me=0,f0=.04f,bump=1,sheen=0,sss=0,coat=0;V e{0,0,0};int fl=0;}; // fl 1 玻璃 2 头发 4 不挡光 8 贴图带透明（未用）
static vector<Mat> MT(256);
// ---------------- 网格
static vector<V> P,N;static vector<float> U;static vector<uint8_t> CO;static vector<int> T;static vector<uint8_t> TM;
struct BB{V lo{1e30f,1e30f,1e30f},hi{-1e30f,-1e30f,-1e30f};I void add(V p){lo={min(lo.x,p.x),min(lo.y,p.y),min(lo.z,p.z)};hi={max(hi.x,p.x),max(hi.y,p.y),max(hi.z,p.z)};}I void add(const BB&b){add(b.lo);add(b.hi);}I float area()const{V d=hi-lo;return d.x<0?0:d.x*d.y+d.y*d.z+d.z*d.x;}};
struct B2{BB b;int l=-1,r=-1,s=0,n=0;};
struct alignas(16) N4{__m128 lx,ly,lz,hx,hy,hz;int c[4];int n[4];};
struct Tr{V a,e1,e2;int id;};
static vector<B2> b2;static vector<int> ID;struct Set{vector<N4> n;vector<Tr> t;};static Set SS[2];static vector<N4> N4s;static vector<Tr> TR;static int NF=0,VF=0,LF=0;static vector<BB> TB;static vector<V> CE;static int b2n;
static int KB=24;
static void bld(int me,int s,int e){B2&nd=b2[me];BB bb,cb;for(int i=s;i<e;i++){bb.add(TB[ID[i]]);cb.add(CE[ID[i]]);}nd.b=bb;nd.s=s;nd.n=e-s;if(e-s<=2)return;
 V d=cb.hi-cb.lo;const int KM=24,K=KB;float best=1e38f;int bax=-1,bk=0;
 for(int ax=0;ax<3;ax++){float ex=(&d.x)[ax],lo=(&cb.lo.x)[ax];if(ex<1e-9f)continue;BB q[KM];int cn[KM]={0};float sc=K/ex*.99999f;for(int i=s;i<e;i++){int k=min(K-1,(int)(((&CE[ID[i]].x)[ax]-lo)*sc));q[k].add(TB[ID[i]]);cn[k]++;}
  float ra[KM];BB r;int rc=0;for(int k=K-1;k>0;k--){if(cn[k])r.add(q[k]);rc+=cn[k];ra[k]=r.area()*rc;}BB l;int lc=0;for(int k=0;k<K-1;k++){if(cn[k])l.add(q[k]);lc+=cn[k];if(!lc||lc==e-s)continue;float c=l.area()*lc+ra[k+1];if(c<best){best=c;bax=ax;bk=k;}}}
 int m;if(bax<0){if(e-s<=4)return;m=(s+e)/2;}else{if(e-s<=4&&best>=bb.area()*(e-s-.8f))return;float lo=(&cb.lo.x)[bax],sc=K/(&d.x)[bax]*.99999f;int ax=bax,kk=bk;m=partition(ID.begin()+s,ID.begin()+e,[&](int t){return min(K-1,(int)(((&CE[t].x)[ax]-lo)*sc))<=kk;})-ID.begin();if(m<=s||m>=e)m=(s+e)/2;}
 int l,r;
 #pragma omp atomic capture
 {l=b2n;b2n+=2;}
 r=l+1;nd.l=l;nd.r=r;
 if(e-s>20000){
  #pragma omp task
  bld(l,s,m);
  #pragma omp task
  bld(r,m,e);
 }else{bld(l,s,m);bld(r,m,e);}}
static int col4(int q){int me=N4s.size();N4s.push_back(N4());int k[4];int n=0;k[n++]=b2[q].l;k[n++]=b2[q].r;while(n<4){int bi=-1;float ba=-1;for(int i=0;i<n;i++)if(b2[k[i]].l>=0){float a=b2[k[i]].b.area();if(a>ba){ba=a;bi=i;}}if(bi<0)break;int o=k[bi];k[bi]=b2[o].l;k[n++]=b2[o].r;}
 float f[6][4];int c[4],nn[4];for(int i=0;i<4;i++){if(i<n){const B2&x=b2[k[i]];f[0][i]=x.b.lo.x;f[1][i]=x.b.lo.y;f[2][i]=x.b.lo.z;f[3][i]=x.b.hi.x;f[4][i]=x.b.hi.y;f[5][i]=x.b.hi.z;if(x.l<0){c[i]=x.s;nn[i]=x.n;}else{c[i]=col4(k[i]);nn[i]=0;}}else{for(int j=0;j<3;j++){f[j][i]=1e30f;f[j+3][i]=-1e30f;}c[i]=0;nn[i]=-1;}}
 N4&o=N4s[me];o.lx=_mm_loadu_ps(f[0]);o.ly=_mm_loadu_ps(f[1]);o.lz=_mm_loadu_ps(f[2]);o.hx=_mm_loadu_ps(f[3]);o.hy=_mm_loadu_ps(f[4]);o.hz=_mm_loadu_ps(f[5]);memcpy(o.c,c,16);memcpy(o.n,nn,16);return me;}
struct Hit{float t,u,v;int id;};
template<bool ANY> static bool isect1(const vector<N4>&N4s,const vector<Tr>&TR,V o,V d,float tmin,Hit&H,int only){
 auto iv=[](float q){return 1.f/(fabsf(q)<1e-12f?1e-12f:q);};float ix=iv(d.x),iy=iv(d.y),iz=iv(d.z);__m128 ox=_mm_set1_ps(o.x),oy=_mm_set1_ps(o.y),oz=_mm_set1_ps(o.z),dx=_mm_set1_ps(ix),dy=_mm_set1_ps(iy),dz=_mm_set1_ps(iz),tm=_mm_set1_ps(tmin);
 int st[128];float sd[128];int sp=0;st[0]=0;sd[0]=0;sp=1;bool hit=false;
 while(sp){--sp;if(sd[sp]>H.t)continue;const N4&n=N4s[st[sp]];
  __m128 a=_mm_mul_ps(_mm_sub_ps(ix<0?n.hx:n.lx,ox),dx),b=_mm_mul_ps(_mm_sub_ps(ix<0?n.lx:n.hx,ox),dx);__m128 c=_mm_mul_ps(_mm_sub_ps(iy<0?n.hy:n.ly,oy),dy),e=_mm_mul_ps(_mm_sub_ps(iy<0?n.ly:n.hy,oy),dy);__m128 f=_mm_mul_ps(_mm_sub_ps(iz<0?n.hz:n.lz,oz),dz),g=_mm_mul_ps(_mm_sub_ps(iz<0?n.lz:n.hz,oz),dz);
  __m128 nr=_mm_max_ps(_mm_max_ps(a,c),_mm_max_ps(f,tm)),fr=_mm_min_ps(_mm_min_ps(b,e),_mm_min_ps(g,_mm_set1_ps(H.t)));int mk=_mm_movemask_ps(_mm_cmple_ps(nr,_mm_mul_ps(fr,_mm_set1_ps(1.000002f))));if(!mk)continue;alignas(16) float tn[4];_mm_store_ps(tn,nr);
  int od[4],k=0;for(int i=0;i<4;i++)if(mk>>i&1&&n.n[i]>=0){int j=k++;while(j&&tn[od[j-1]]<tn[i]){od[j]=od[j-1];j--;}od[j]=i;}
  // 近的最后压栈，叶子直接测
  int in[4],kn=0;for(int q=k-1;q>=0;q--){int i=od[q];if(n.n[i]>0){if(tn[i]>H.t)continue;for(int z=n.c[i];z<n.c[i]+n.n[i];z++){const Tr&X=TR[z];V p=cross(d,X.e2);float det=dot(X.e1,p);if(fabsf(det)<1e-14f)continue;float v_=1/det;V s=o-X.a;float u=dot(s,p)*v_;if(u<-1e-6f||u>1.000001f)continue;V r=cross(s,X.e1);float v=dot(d,r)*v_;if(v<-1e-6f||u+v>1.000001f)continue;float t=dot(X.e2,r)*v_;if(t>tmin&&t<H.t){int m=TM[X.id];if(only>=0&&m!=only)continue;if(ANY){if(MT[m].fl&5)continue;return true;}H.t=t;H.u=u;H.v=v;H.id=X.id;hit=true;}}}else in[kn++]=i;}
  for(int q=kn-1;q>=0;q--){st[sp]=n.c[in[q]];sd[sp++]=tn[in[q]];}}
 return hit;}
template<bool ANY> static I bool isect(V o,V d,float tmin,Hit&H,int only=-1){bool h=isect1<ANY>(SS[0].n,SS[0].t,o,d,tmin,H,only);if(ANY&&h)return true;if(!SS[1].n.empty()&&isect1<ANY>(SS[1].n,SS[1].t,o,d,tmin,H,only))h=true;return h;}
// ---------------- 灯
struct Li{int ty;V p,a,b,n;float r;V L;float ar,pw;bool vis,two;};static vector<Li> LS;static float PWs;
static V ENV0{0,0,0},ENV1{0,0,0};static float FOG=0;static V FOGC{1,1,1};
static I V env(V d){float k=cl(d.y*.5f+.5f);return mix(ENV0,ENV1,k);}
static bool lhit(V o,V d,float&t,int&id){bool h=false;for(size_t i=0;i<LS.size();i++){const Li&l=LS[i];if(!l.vis)continue;if(l.ty==0){V q=o-l.p;float b=dot(q,d),c=dot(q,q)-l.r*l.r,D=b*b-c;if(D<0)continue;float s=-b-sqrtf(D);if(s<1e-4f)continue;if(s<t){t=s;id=i;h=true;}}else{float q=dot(l.n,d);if(fabsf(q)<1e-6f||(!l.two&&q>0))continue;float s=dot(l.p-o,l.n)/q;if(s<1e-4f||s>=t)continue;V w=o+d*s-l.p;float u=dot(w,l.a)/dot(l.a,l.a),v=dot(w,l.b)/dot(l.b,l.b);if(fabsf(u)>1||fabsf(v)>1)continue;t=s;id=i;h=true;}}return h;}
static I void onb(V n,V&a,V&b){float s=n.z>=0?1.f:-1.f,k=-1/(s+n.z),m=n.x*n.y*k;a={1+s*n.x*n.x*k,s*m,-s*n.x};b={m,s+n.y*n.y*k,-n.y};}
static bool lsamp(const Li&l,V p,Rng&r,V&d,float&dist,float&pdf){ // 立体角 pdf
 if(l.ty==0){V w=l.p-p;float d2=dot(w,w),dc=sqrtf(d2);if(dc<=l.r*1.001f)return false;float sm=l.r*l.r/d2,cm=sqrtf(max(0.f,1-sm)),om=sm<1e-3f?sm*.5f:1-cm;float c=1-r.u()*om,s=sqrtf(max(0.f,1-c*c)),f=2*PI*r.u();V n=w*(1/dc),a,b;onb(n,a,b);d=nrm(a*(s*cosf(f))+b*(s*sinf(f))+n*c);float bq=dc*c,D=l.r*l.r-d2*(s*s);dist=bq-sqrtf(max(0.f,D));pdf=1/(2*PI*om);return true;}
 V q=l.p+l.a*(2*r.u()-1)+l.b*(2*r.u()-1)-p;float d2=dot(q,q);dist=sqrtf(d2);d=q*(1/dist);float c=-dot(l.n,d);if(l.two)c=fabsf(c);if(c<=1e-5f)return false;pdf=d2/(c*l.ar);return true;}
static float lpdf(const Li&l,V p,V d,float dist){if(l.ty==0){V w=l.p-p;float d2=dot(w,w),sm=cl(l.r*l.r/d2),om=sm<1e-3f?sm*.5f:1-sqrtf(1-sm);return 1/(2*PI*om);}float c=fabsf(dot(l.n,d));return dist*dist/(c*l.ar+1e-9f);}
static I float lw(const Li&l,V p){V q=l.p-p;float d2=dot(q,q)+.02f;return l.pw/d2;}
static int lpick(V p,Rng&r,float&pr){float w[64],s=0;int n=min((int)LS.size(),64);for(int i=0;i<n;i++)s+=w[i]=lw(LS[i],p);if(s<=0)return -1;float u=r.u()*s;int i=0;for(;i<n-1;i++){if(u<w[i])break;u-=w[i];}pr=w[i]/s;return i;}
static float lprob(int id,V p){float s=0,q=0;for(size_t i=0;i<LS.size();i++){float w=lw(LS[i],p);s+=w;if((int)i==id)q=w;}return q/s;}
static float GRM=0;
static float hs2(int x,int y){unsigned h=x*374761393u+y*668265263u;h=(h^(h>>13))*1274126177u;h^=h>>16;return (h&0xffffff)/16777216.f;}
static float ns2(float x,float y){float a=floorf(x),b=floorf(y);int i=a,j=b;x-=a;y-=b;x=x*x*(3-2*x);y=y*y*(3-2*y);return (hs2(i,j)*(1-x)+hs2(i+1,j)*x)*(1-y)+(hs2(i,j+1)*(1-x)+hs2(i+1,j+1)*x)*y;}
// ---------------- 面
struct S{V p,n,ng,c;float ro,me,f0,sh,sss,coat;V e;int m,fl;};
static void surf(V o,V d,const Hit&h,float foot,S&s){const int*t=&T[3*h.id];int m=TM[h.id];const Mat&M=MT[m];float w=1-h.u-h.v;V a=P[t[0]],e1=P[t[1]]-a,e2=P[t[2]]-a;s.p=a+e1*h.u+e2*h.v;V ng=nrm(cross(e1,e2));V n=nrm(N[t[0]]*w+N[t[1]]*h.u+N[t[2]]*h.v);if(dot(ng,d)>0)ng=-ng;if(dot(n,ng)<0)n=-n;
 float u=U[2*t[0]]*w+U[2*t[1]]*h.u+U[2*t[2]]*h.v,v=U[2*t[0]+1]*w+U[2*t[1]+1]*h.u+U[2*t[2]+1]*h.v;V c=M.c;const uint8_t*A=&CO[4*t[0]],*B=&CO[4*t[1]],*C=&CO[4*t[2]];float vc[4];for(int k=0;k<4;k++)vc[k]=(A[k]*w+B[k]*h.u+C[k]*h.v)*(1.f/128);c=c*V{vc[0]*vc[0],vc[1]*vc[1],vc[2]*vc[2]};float ro=M.ro*vc[3];
 if(M.tex>=0){const Tex&X=TX[M.tex];float lod=log2f(max(1.f,foot*X.tpm));int lv=min((int)(lod-.55f),(int)X.l.size()-1);float q[4];float us=u*X.su,vs=v*X.sv;texc(X,lv,us,vs,q);c=c*V{q[0],q[1],q[2]};ro*=q[3];
  if(X.hs>0&&M.bump>0){float du1=U[2*t[1]]-U[2*t[0]],dv1=U[2*t[1]+1]-U[2*t[0]+1],du2=U[2*t[2]]-U[2*t[0]],dv2=U[2*t[2]+1]-U[2*t[0]+1],D=du1*dv2-du2*dv1;if(fabsf(D)>1e-14f){float iD=1/D;V Tu=(e1*dv2-e2*dv1)*iD,Tv=(e2*du1-e1*du2)*iD;float st=(1<<lv)/X.tpm;float h0=texh(X,lv,us,vs),hu=(texh(X,lv,us+st*X.su,vs)-h0)/st,hv=(texh(X,lv,us,vs+st*X.sv)-h0)/st;float lu=dot(Tu,Tu),lv2=dot(Tv,Tv);V g=Tu*(hu*M.bump/max(lu,1e-8f))+Tv*(hv*M.bump/max(lv2,1e-8f));g=g-n*dot(g,n);float gl=len(g);if(gl>1.6f)g=g*(1.6f/gl);V nn=nrm(n-g);if(dot(nn,d)>-.03f){float k=dot(nn,d)+.03f;nn=nrm(nn-d*k*1.0f);}n=nn;}}}
 if(dot(n,d)>-.02f){n=nrm(n-d*(dot(n,d)+.02f));}
 if(GRM>0&&!(M.fl&17)&&M.e.x<=0){/* 全场的脏旧和细颗粒 */bool dyn=NF>0&&h.id>=NF;V q=s.p;float a=fabsf(ng.y)>.6f?q.x:(fabsf(ng.x)>fabsf(ng.z)?q.z:q.x),b=fabsf(ng.y)>.6f?q.z:q.y;float g1=ns2(a*.9f+31,b*.9f+17),g2=ns2(a*3.7f+5,b*3.7f),g3=ns2(a*15.f,b*15.f+9),g4=ns2(a*58.f+3,b*58.f);float k=dyn?.90f+.20f*(g3*.5f+g4*.5f):.62f+.30f*g1+.20f*g2+.16f*g3+.20f*g4;c=c*(1+(k-1)*GRM);if(!dyn&&fabsf(ng.y)<.5f){float y=q.y+6.44f;float d=cl(1-(y-.0f)/(.35f+.9f*g2));c=c*(1-.55f*d*GRM);float st=ns2(a*7.f,b*.35f);c=c*(1-.35f*GRM*cl((st-.62f)*5));}ro=min(1.f,ro*(.85f+.35f*g3));}
 s.n=n;s.ng=ng;s.c={min(c.x,.97f),min(c.y,.97f),min(c.z,.97f)};s.ro=cl(ro,.03f,1);s.me=M.me;s.f0=M.f0;s.sh=M.sheen;s.sss=M.sss;s.coat=M.coat;s.e=M.e*s.c;if(M.tex<0)s.e=M.e;s.m=m;s.fl=M.fl;}
static I float D_(float nh,float a){float a2=a*a,q=nh*nh*(a2-1)+1;return a2/(PI*q*q);}
static I float G1(float c,float a){float a2=a*a;return 2*c/(c+sqrtf(a2+(1-a2)*c*c));}
static I float sch(float c){float q=1-cl(c);float q2=q*q;return q2*q2*q;}
static V bsdf(const S&s,V wo,V wi,float&pdf){float nl=dot(s.n,wi),nv=max(dot(s.n,wo),1e-4f);pdf=0;if(nl<=0||dot(s.ng,wi)<=-.0f)return{0,0,0};V h=nrm(wo+wi);float nh=cl(dot(s.n,h)),vh=cl(dot(wo,h));float a=max(s.ro*s.ro,.0016f);V F0=mix({s.f0,s.f0,s.f0},s.c,s.me);float sc=sch(vh);V F=F0+(V{1,1,1}-F0)*sc;float D=D_(nh,a),gv=G1(nv,a),gl=G1(nl,a);V sp=F*(D*gv*gl/(4*nv*nl));float ps=D*gv*vh/nv/(4*vh+1e-9f);
 float fd=s.ro*.5f+2*vh*vh*s.ro;float dl=(1+(fd-1)*sch(nl))*(1+(fd-1)*sch(nv));V df=s.c*((1-s.me)*dl/PI*(1-mx3(F0)*.5f));if(s.sh>0){float x=sch(vh);df+=mix(s.c,{1,1,1},.35f)*(s.sh*x*(1-s.me));}
 V r=df+sp;float pc=.25f+.6f*s.me;if(s.coat>0){float Fc=.04f+.96f*sc;float ac=.006f;float Dc=D_(nh,ac),gg=G1(nv,ac)*G1(nl,ac);r=r*(1-s.coat*Fc)+V{1,1,1}*(s.coat*Fc*Dc*gg/(4*nv*nl));float p2=Dc*G1(nv,ac)/(4*nv);ps=.6f*ps+.4f*p2;}
 pdf=pc*ps+(1-pc)*nl/PI;return r*nl;}
static bool samp(const S&s,V wo,Rng&r,V&wi){float pc=.25f+.6f*s.me;V a,b;onb(s.n,a,b);float u1=r.u(),u2=r.u();if(r.u()<pc){float al=max(s.ro*s.ro,.0016f);if(s.coat>0&&r.u()<.4f)al=.006f;V v{dot(wo,a),dot(wo,b),max(dot(wo,s.n),1e-4f)};V vh=nrm(V{al*v.x,al*v.y,v.z});V t1=vh.z<.9999f?nrm(cross({0,0,1},vh)):V{1,0,0},t2=cross(vh,t1);float R=sqrtf(u1),f=2*PI*u2,p1=R*cosf(f),p2=R*sinf(f),q=.5f*(1+vh.z);p2=(1-q)*sqrtf(max(0.f,1-p1*p1))+q*p2;V nh=t1*p1+t2*p2+vh*sqrtf(max(0.f,1-p1*p1-p2*p2));V h=nrm(V{al*nh.x,al*nh.y,max(0.f,nh.z)});V H=a*h.x+b*h.y+s.n*h.z;wi=nrm(H*(2*dot(wo,H))-wo);}
 else{float R=sqrtf(u1),f=2*PI*u2;wi=nrm(a*(R*cosf(f))+b*(R*sinf(f))+s.n*sqrtf(max(0.f,1-u1)));}return dot(wi,s.n)>0&&dot(wi,s.ng)>0;}
static float GOB=0;static V GD{0,1,0};
static float gobo(V p){/* 树叶漏下来的光斑 */float t=(p.y+6.44f)/GD.y,x=p.x-GD.x*t,z=p.z-GD.z*t;float l=1/sqrtf(GD.x*GD.x+GD.z*GD.z+1e-9f),u=(x*GD.x+z*GD.z)*l*.55f,v=(-x*GD.z+z*GD.x)*l;float n=.5f*ns2(u*.62f+3,v*.55f+7)+.28f*ns2(u*1.9f+11,v*1.9f)+.22f*ns2(u*4.6f,v*4.6f+5);float k=cl((n-.465f)/.06f);k=k*k*(3-2*k);return 1-GOB*(1-k);}
static int NALL=0;static float CLP=2.5f;
static V nee1(const S&s,V wo,Rng&r,bool ss,int i,float pr){const Li&l=LS[i];V d;float t,pl;if(!lsamp(l,s.p,r,d,t,pl))return{0,0,0};float pb;V f;if(ss){float nl=dot(s.n,d);if(nl<=0)return{0,0,0};f=s.c*(nl/PI);pb=nl/PI;}else f=bsdf(s,wo,d,pb);if(mx3(f)<=0)return{0,0,0};Hit h;h.t=t-1e-3f;if(isect<true>(s.p+s.ng*3e-4f,d,1e-4f,h))return{0,0,0};pl*=pr;float w=l.vis?pl*pl/(pl*pl+pb*pb):1;return f*l.L*(w/pl*(i==0&&GOB>0?gobo(s.p):1.f));}
static float LRR=1e9f;extern "C" void lrr(float x){LRR=x;}
static V nee(const S&s,V wo,Rng&r,bool ss,bool all=false){if(LS.empty())return{0,0,0};if(all&&NALL){V a{0,0,0};float w[64],su=0;int n=min((int)LS.size(),64);for(int i=0;i<n;i++)su+=w[i]=lw(LS[i],s.p);for(int i=0;i<n;i++){float q=min(1.f,LRR*w[i]/(su+1e-20f));if(q<1&&r.u()>=q)continue;a+=nee1(s,wo,r,ss,i,1.f)*(1/q);}return a;}float pr;int i=lpick(s.p,r,pr);if(i<0)return{0,0,0};return nee1(s,wo,r,ss,i,pr);}
// 皮肤：光钻进去再出来
static bool walk(S&s,Rng&r,V&thr){V mfp=V{.0035f,.0014f,.0008f}*s.sss;V al{.985f,.93f,.86f};float q=r.u();int ch=q<.3333f?0:q<.6667f?1:2;V sg{1/mfp.x,1/mfp.y,1/mfp.z};V a,b;onb(s.ng,a,b);float u=r.u(),f=2*PI*r.u(),R=sqrtf(u);V d=nrm(a*(R*cosf(f))+b*(R*sinf(f))-s.ng*sqrtf(1-u));V p=s.p-s.ng*2e-4f;V w{1,1,1};
 for(int k=0;k<48;k++){float t=-logf(1-r.u())/(&sg.x)[ch];Hit h;h.t=t;bool out=isect<false>(p,d,1e-5f,h,s.m);float tt=out?h.t:t;V tr{expf(-sg.x*tt),expf(-sg.y*tt),expf(-sg.z*tt)};V pd=out?tr:tr*sg;float pm=(pd.x+pd.y+pd.z)/3;if(pm<=1e-20f)return false;w=w*((out?tr:tr*sg*al)*(1/pm));if(out){const int*t3=&T[3*h.id];V e1=P[t3[1]]-P[t3[0]],e2=P[t3[2]]-P[t3[0]];V ng=nrm(cross(e1,e2));if(dot(ng,d)<0)ng=-ng;s.p=p+d*h.t;s.ng=ng;V n=nrm(N[t3[0]]*(1-h.u-h.v)+N[t3[1]]*h.u+N[t3[2]]*h.v);if(dot(n,ng)<0)n=-n;s.n=n;thr=thr*w;return true;}
  p=p+d*t;float z=1-2*r.u(),sz=sqrtf(max(0.f,1-z*z)),ph=2*PI*r.u();d={sz*cosf(ph),sz*sinf(ph),z};if(mx3(w)<.02f)return false;}
 return false;}
struct AOV{V a{0,0,0},n{0,0,0};float z=0;};
static V trace(V o,V d,float ang,Rng&r,AOV&A,int maxb){V L{0,0,0},th{1,1,1};bool sp=true;float pb=0;V pp=o;float dist=0,foot=0;int gl=0;bool first=true;float extra=0;bool pall=false;
 for(int b=0;b<maxb;){Hit h;h.t=1e30f;bool ok=isect<false>(o,d,1e-4f,h);float t=ok?h.t:1e30f;int li=-1;bool lh=lhit(o,d,t,li);
  // 雾
  if(FOG>0&&first){float tf=min(t,FOG<.01f?70.f:14.f);float ts=r.u()*tf;V p=o+d*ts;float pr;int i=lpick(p,r,pr);if(i>=0){V dd;float tt,pl;if(lsamp(LS[i],p,r,dd,tt,pl)){Hit q;q.t=tt-1e-3f;if(!isect<true>(p,dd,1e-4f,q)){float g=.45f,c=dot(d,dd),ph=(1-g*g)/(4*PI*powf(1+g*g-2*g*c,1.5f));V k=LS[i].L*FOGC*(FOG*expf(-FOG*ts)*tf*ph/(pl*pr));float m=mx3(k);if(m>4)k=k*(4/m);L+=th*k;}}}th=th*expf(-FOG*min(t,FOG<.01f?120.f:30.f));}
  if(lh){const Li&l=LS[li];float w=1;if(!sp){float pl=lpdf(l,pp,d,t+extra)*(pall?1.f:lprob(li,pp));w=pb*pb/(pb*pb+pl*pl);}V k=th*l.L*w;if(b>0){float m=mx3(k);if(m>CLP)k=k*(CLP/m);}L+=k;if(first){A.a={1,1,1};A.n=-d;A.z=t;}break;}
  if(!ok){L+=th*env(d);if(first){A.a={1,1,1};A.n=-d;A.z=50;}break;}
  dist+=t;S s;foot=(dist*ang)/max(.15f,fabsf(dot(d,nrm(cross(P[T[3*h.id+1]]-P[T[3*h.id]],P[T[3*h.id+2]]-P[T[3*h.id]])))));if(b>0)foot=max(foot,.006f);surf(o,d,h,foot,s);
  if(s.fl&1){float F=s.f0+(1-s.f0)*sch(fabsf(dot(s.ng,d)));if(gl++<8){if(r.u()<F){V R=d-s.ng*(2*dot(s.ng,d));o=s.p+s.ng*3e-4f;d=R;extra=0;}else{th=th*s.c;extra+=t;o=s.p-s.ng*3e-4f;}continue;}break;}
  if(first){A.a=s.c;A.n=s.n;A.z=dist;first=false;}
  L+=th*s.e;V wo=-d;extra=0;
  if(s.sss>0){float F=.028f+.97f*sch(dot(s.n,wo));float ps=.5f;if(r.u()<ps){S q=s;q.c={0,0,0};q.sh=0;V k=nee(q,wo,r,false)*th*(1/ps);L+=k;V wi;if(!samp(q,wo,r,wi))break;float pd;V f=bsdf(q,wo,wi,pd);if(pd<=0)break;th=th*f*(1/(pd*ps));pb=pd;pp=s.p;o=s.p+s.ng*3e-4f;d=wi;sp=false;}
   else{V c=s.c;th=th*c*((1-F)/(1-ps));if(!walk(s,r,th))break;s.c={1,1,1};V k=nee(s,wo,r,true)*th;float m=mx3(k);if(b>0&&m>CLP)k=k*(CLP/m);L+=k;V a,bb;onb(s.n,a,bb);float u=r.u(),f=2*PI*r.u(),R=sqrtf(u);V wi=nrm(a*(R*cosf(f))+bb*(R*sinf(f))+s.n*sqrtf(1-u));if(dot(wi,s.ng)<=0)break;pb=max(dot(wi,s.n),1e-4f)/PI;pp=s.p;o=s.p+s.ng*3e-4f;d=wi;sp=false;}
   b++;}
  else{V k=nee(s,wo,r,false,b==0)*th;pall=b==0&&NALL;if(b>0){float m=mx3(k);if(m>CLP)k=k*(CLP/m);}L+=k;V wi;if(!samp(s,wo,r,wi))break;float pd;V f=bsdf(s,wo,wi,pd);if(pd<=1e-9f)break;th=th*f*(1/pd);pb=pd;pp=s.p;o=s.p+s.ng*3e-4f;d=wi;sp=false;b++;}
  if(b>2){float q=min(.95f,mx3(th));if(r.u()>q)break;th=th*(1/q);}
  if(!(mx3(th)<1e6f))break;}
 return L;}
extern "C"{
void reset(){P.clear();N.clear();U.clear();CO.clear();T.clear();TM.clear();LS.clear();if(LIN.empty()){LIN.resize(256);for(int i=0;i<256;i++){float x=i/255.f;LIN[i]=x<=.04045f?x/12.92f:powf((x+.055f)/1.055f,2.4f);}}}
void tex(int id,int w,int h,const uint8_t*c,const uint16_t*g,float hs,float wm,float hm,int wrap){if(LIN.empty())reset();Tex&t=TX[id];t.l.clear();Lev l;l.w=w;l.h=h;l.c.assign(c,c+4*(size_t)w*h);l.g.assign(g,g+(size_t)w*h);t.l.push_back(move(l));t.hs=hs;t.tpm=w/wm;t.su=1/wm;t.sv=1/hm;t.wrap=wrap;mkmip(t);}
void mat(int id,int tx,const float*f,int fl){Mat&m=MT[id];m.tex=tx;m.c={f[0],f[1],f[2]};m.ro=f[3];m.me=f[4];m.f0=f[5];m.bump=f[6];m.sheen=f[7];m.sss=f[8];m.coat=f[9];m.e={f[10],f[11],f[12]};m.fl=fl;}
void mesh(int nv,const float*p,const float*n,const float*uv,const uint8_t*c,int nt,const int*t,int m){int b=P.size();P.insert(P.end(),(V*)p,(V*)p+nv);N.insert(N.end(),(V*)n,(V*)n+nv);U.insert(U.end(),uv,uv+2*nv);if(c)CO.insert(CO.end(),c,c+4*nv);else CO.insert(CO.end(),4*(size_t)nv,128);size_t k=T.size();T.resize(k+3*(size_t)nt);for(size_t i=0;i<3*(size_t)nt;i++)T[k+i]=t[i]+b;TM.insert(TM.end(),nt,m);}
void light(int ty,const float*p,const float*a,const float*b,float r,const float*L,int vis,int two){Li l;l.ty=ty;l.p=*(V*)p;l.a=*(V*)a;l.b=*(V*)b;l.r=r;l.L=*(V*)L;l.vis=vis;l.two=two;if(ty==0){l.ar=4*PI*r*r;l.n={0,1,0};l.pw=(l.L.x+l.L.y+l.L.z)*PI*r*r;}else{V c=cross(l.a,l.b);l.ar=4*len(c);l.n=nrm(c);l.pw=(l.L.x+l.L.y+l.L.z)*l.ar;}LS.push_back(l);}
void gob(float k,const float*d){GOB=k;GD=nrm(*(V*)d);}void grime(float k){GRM=k;}void neeall(int n){NALL=n;}void clampi(float x){CLP=x;}
void sky(const float*a,const float*b,float fog,const float*fc){ENV0=*(V*)a;ENV1=*(V*)b;FOG=fog;FOGC=*(V*)fc;}
static int buildr(int k,int s0,int e0){KB=k?10:24;int n=e0-s0;SS[k].n.clear();SS[k].t.clear();if(n<=0)return 0;TB.assign(e0,BB());CE.resize(e0);ID.resize(n);
 #pragma omp parallel for
 for(int i=s0;i<e0;i++){BB b;for(int q=0;q<3;q++)b.add(P[T[3*(size_t)i+q]]);TB[i]=b;CE[i]=(b.lo+b.hi)*.5f;ID[i-s0]=i;}
 b2.assign(2*(size_t)n+8,B2());b2n=1;
 #pragma omp parallel
 #pragma omp single
 bld(0,0,n);
 N4s.clear();N4s.reserve(n/2);if(b2[0].l<0)return -1;col4(0);TR.resize(n);
 #pragma omp parallel for
 for(int i=0;i<n;i++){int q=ID[i];V a=P[T[3*(size_t)q]];TR[i]={a,P[T[3*(size_t)q+1]]-a,P[T[3*(size_t)q+2]]-a,q};}
 SS[k].n.swap(N4s);SS[k].t.swap(TR);vector<B2>().swap(b2);vector<BB>().swap(TB);vector<V>().swap(CE);vector<int>().swap(ID);return n;}
int build(){SS[1].n.clear();SS[1].t.clear();return buildr(0,0,TM.size());}
void freeze(){NF=TM.size();VF=P.size();LF=LS.size();}
void thaw(){/* 扔掉上一帧的小人，只留场景 */TM.resize(NF);T.resize(3*(size_t)NF);P.resize(VF);N.resize(VF);U.resize(2*(size_t)VF);CO.resize(4*(size_t)VF);LS.resize(LF);SS[1].n.clear();SS[1].t.clear();}
int build_dyn(){return buildr(1,NF,TM.size());}
// cam: 眼(3) 看(3) 竖视角 光圈半径 对焦距离 滚转
void render(const float*c,int W,int H,int x0,int y0,int x1,int y1,int spp,int seed,int maxb,float*rgb,float*alb,float*nor,float*dep,float*var){V e=*(V*)c,f=nrm(*(V*)(c+3)-e);V rt=nrm(cross(f,{0,1,0})),up=cross(rt,f);float ro=c[9];V r2=rt*cosf(ro)+up*sinf(ro),u2=up*cosf(ro)-rt*sinf(ro);rt=r2;up=u2;float th=tanf(c[6]*.5f*PI/180),ap=c[7],fd=c[8],as=(float)W/H,ang=2*th/H;int bw=x1-x0;
 #pragma omp parallel for schedule(dynamic,2)
 for(int y=y0;y<y1;y++)for(int x=x0;x<x1;x++){Rng r((uint64_t)y*W+x+((uint64_t)seed<<40),seed*7919+17);V S_{0,0,0};AOV A;V aa{0,0,0},nn{0,0,0};float zz=0,m1=0,m2=0;
  for(int s=0;s<spp;s++){float jx=r.u(),jy=r.u();/* 高斯一点的滤波 */float fx=r.u()+r.u()-1,fy=r.u()+r.u()-1;(void)jx;(void)jy;float px=((x+.5f+fx*.55f)/W*2-1)*th*as,py=(1-(y+.5f+fy*.55f)/H*2)*th;V d=f+rt*px+up*py;V o=e;if(ap>0){V fp=e+d*fd;float q=sqrtf(r.u())*ap,a=2*PI*r.u();/* 七片光圈 */float k=PI/7,am=fmodf(a,2*k)-k;q*=cosf(k)/cosf(am)*.5f+.5f;o=e+rt*(q*cosf(a))+up*(q*sinf(a));d=fp-o;}AOV z;V l=trace(o,nrm(d),ang,r,z,maxb);if(!(l.x>=0&&l.y>=0&&l.z>=0&&l.x<1e9f&&l.y<1e9f&&l.z<1e9f))l={0,0,0};float m=mx3(l);if(m>60)l=l*(60/m);S_+=l;aa+=z.a;nn+=z.n;zz+=z.z;float q=(l.x+l.y+l.z)/3;m1+=q;m2+=q*q;}
  float k=1.f/spp;size_t i=(size_t)(y-y0)*bw+(x-x0);*(V*)(rgb+3*i)=S_*k;*(V*)(alb+3*i)=aa*k;*(V*)(nor+3*i)=nn*k;dep[i]=zz*k;m1*=k;m2*=k;var[i]=max(0.f,m2-m1*m1)*k;}}
void render_mask(const float*c,int W,int H,const uint8_t*MK,int spp,int seed,int maxb,float*rgb,float*alb,float*nor,float*dep,float*var){const int x0=0,y0=0,x1=W,y1=H;V e=*(V*)c,f=nrm(*(V*)(c+3)-e);V rt=nrm(cross(f,{0,1,0})),up=cross(rt,f);float ro=c[9];V r2=rt*cosf(ro)+up*sinf(ro),u2=up*cosf(ro)-rt*sinf(ro);rt=r2;up=u2;float th=tanf(c[6]*.5f*PI/180),ap=c[7],fd=c[8],as=(float)W/H,ang=2*th/H;int bw=x1-x0;
 #pragma omp parallel for schedule(dynamic,2)
 for(int y=y0;y<y1;y++)for(int x=x0;x<x1;x++){if(!MK[(size_t)y*W+x])continue;Rng r((uint64_t)y*W+x+((uint64_t)seed<<40),seed*7919+17);V S_{0,0,0};AOV A;V aa{0,0,0},nn{0,0,0};float zz=0,m1=0,m2=0;
  for(int s=0;s<spp;s++){float jx=r.u(),jy=r.u();/* 高斯一点的滤波 */float fx=r.u()+r.u()-1,fy=r.u()+r.u()-1;(void)jx;(void)jy;float px=((x+.5f+fx*.55f)/W*2-1)*th*as,py=(1-(y+.5f+fy*.55f)/H*2)*th;V d=f+rt*px+up*py;V o=e;if(ap>0){V fp=e+d*fd;float q=sqrtf(r.u())*ap,a=2*PI*r.u();/* 七片光圈 */float k=PI/7,am=fmodf(a,2*k)-k;q*=cosf(k)/cosf(am)*.5f+.5f;o=e+rt*(q*cosf(a))+up*(q*sinf(a));d=fp-o;}AOV z;V l=trace(o,nrm(d),ang,r,z,maxb);if(!(l.x>=0&&l.y>=0&&l.z>=0&&l.x<1e9f&&l.y<1e9f&&l.z<1e9f))l={0,0,0};float m=mx3(l);if(m>60)l=l*(60/m);S_+=l;aa+=z.a;nn+=z.n;zz+=z.z;float q=(l.x+l.y+l.z)/3;m1+=q;m2+=q*q;}
  float k=1.f/spp;size_t i=(size_t)(y-y0)*bw+(x-x0);*(V*)(rgb+3*i)=S_*k;*(V*)(alb+3*i)=aa*k;*(V*)(nor+3*i)=nn*k;dep[i]=zz*k;m1*=k;m2*=k;var[i]=max(0.f,m2-m1*m1)*k;}}
// 街景每个点的位置，一个机位只算一次
void firsthit(const float*c,int W,int H,float*pos,float*dep){V e=*(V*)c,f=nrm(*(V*)(c+3)-e);V rt=nrm(cross(f,{0,1,0})),up=cross(rt,f);float th=tanf(c[6]*.5f*PI/180),as=(float)W/H;
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){V d=nrm(f+rt*(((x+.5f)/W*2-1)*th*as)+up*((1-(y+.5f)/H*2)*th));Hit h;h.t=1e30f;size_t i=(size_t)y*W+x;bool ok=isect1<false>(SS[0].n,SS[0].t,e,d,1e-4f,h,-1);dep[i]=ok?h.t:1e9f;*(V*)(pos+3*i)=ok?e+d*(h.t-2e-3f):V{1e9f,1e9f,1e9f};}}
// 哪些点要重画：被会动的东西挡住，或者落进它们的影子（太阳是面光源，取五个点）
void dynmask(const float*c,int W,int H,const float*pos,const float*dep,int nl,uint8_t*M){memset(M,0,(size_t)W*H);if(SS[1].n.empty())return;V e=*(V*)c,f=nrm(*(V*)(c+3)-e);V rt=nrm(cross(f,{0,1,0})),up=cross(rt,f);float th=tanf(c[6]*.5f*PI/180),as=(float)W/H;
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){size_t i=(size_t)y*W+x;V d=nrm(f+rt*(((x+.5f)/W*2-1)*th*as)+up*((1-(y+.5f)/H*2)*th));Hit h;h.t=dep[i];if(isect1<true>(SS[1].n,SS[1].t,e,d,1e-4f,h,-1)){M[i]=255;continue;}if(dep[i]>1e8f)continue;V p=*(V*)(pos+3*i);
  for(int l=0;l<nl&&l<(int)LS.size()&&!M[i];l++){const Li&L=LS[l];static const float J[5][2]={{0,0},{.8f,.8f},{-.8f,.8f},{.8f,-.8f},{-.8f,-.8f}};for(int q=0;q<(L.ty?5:1);q++){V w=(L.ty?L.p+L.a*J[q][0]+L.b*J[q][1]:L.p)-p;float t=len(w);Hit k;k.t=t;if(isect1<true>(SS[1].n,SS[1].t,p,w*(1/t),2e-3f,k,-1)){M[i]=255;break;}}}}}

}
// ---------------- 去噪：带特征的非局部均值
extern "C" void denoise(int W,int H,const float*rgb,const float*alb,const float*nor,const float*dep,const float*var,float str,int R,float*out){size_t n=(size_t)W*H;vector<V> c(n),lg(n);vector<float> vv(n);const V*C=(const V*)rgb,*A=(const V*)alb,*NN=(const V*)nor;
 #pragma omp parallel for
 for(size_t i=0;i<n;i++){V a=A[i]+V{.03f,.03f,.03f};c[i]={C[i].x/a.x,C[i].y/a.y,C[i].z/a.z};}
 auto tm=[](float x){return logf(1+4*max(x,0.f));};
 #pragma omp parallel for
 for(size_t i=0;i<n;i++)lg[i]={tm(c[i].x),tm(c[i].y),tm(c[i].z)};
 // 对数域方差
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){float s=0,w=0;for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){int X=x+i,Y=y+j;if(X<0||Y<0||X>=W||Y>=H)continue;size_t q=(size_t)Y*W+X;V a=A[q];float al=(a.x+a.y+a.z)/3+.03f;float m=(C[q].x+C[q].y+C[q].z)/3/al;float k=4/(1+4*m)/al;s+=var[q]*k*k;w++;}vv[(size_t)y*W+x]=min(s/w,.6f)+1e-6f;}
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){size_t p=(size_t)y*W+x;V s{0,0,0};float ws=0;float vp=vv[p];
  for(int j=-R;j<=R;j++)for(int i=-R;i<=R;i++){int X=x+i,Y=y+j;if(X<1||Y<1||X>=W-1||Y>=H-1){if(i||j)continue;}size_t q=(size_t)Y*W+X;V da=A[p]-A[q],dn=NN[p]-NN[q];float dz=(dep[p]-dep[q])/(.02f*dep[p]+.004f);float fd=dot(da,da)/(.0016f)+dot(dn,dn)/(.030f)+dz*dz*.25f;if(fd>9)continue;
   float d=0;int k=0;for(int b=-1;b<=1;b++)for(int a=-1;a<=1;a++){int px=x+a,py=y+b,qx=X+a,qy=Y+b;if(px<0||py<0||px>=W||py>=H||qx<0||qy<0||qx>=W||qy>=H)continue;size_t u=(size_t)py*W+px,v=(size_t)qy*W+qx;V e=lg[u]-lg[v];float vu=vv[u],vq=vv[v];d+=(dot(e,e)/3-(vu+min(vq,vu)))/(1e-6f+str*str*(vu+vq));k++;}
   d=max(0.f,d/max(k,1));float w=expf(-d-fd);if(!i&&!j)w=max(w,.05f);s+=c[q]*w;ws+=w;}
  V a=A[p]+V{.03f,.03f,.03f};*(V*)(out+3*p)=(s*(1/ws))*a;(void)vp;}}
// ---------------- 雕形体：一串圆润的零件融在一起，切成网格
struct Pr{int ty,op;float k;float M[12];float a,b,c,d;float col[4];float f[4];};
static vector<vector<float>> PF(64);extern "C" void prof(int id,int n,const float*p){PF[id].assign(p,p+2*n);}
static inline float smin_(float a,float b,float k,float&h){if(k<=0){h=a<b?0:1;return min(a,b);}float q=cl(.5f+.5f*(a-b)/k);h=q;return a+(b-a)*q-k*q*(1-q);}
static float prim(const Pr&q,V p){V l{q.M[0]*p.x+q.M[1]*p.y+q.M[2]*p.z+q.M[3],q.M[4]*p.x+q.M[5]*p.y+q.M[6]*p.z+q.M[7],q.M[8]*p.x+q.M[9]*p.y+q.M[10]*p.z+q.M[11]};
 if(q.ty==0){V r{l.x/q.a,l.y/q.b,l.z/q.c},r2{r.x/q.a,r.y/q.b,r.z/q.c};float k0=len(r),k1=len(r2);return k0<1e-6f?-min(q.a,min(q.b,q.c)):k0*(k0-1)/k1;}
 if(q.ty==1){/* 圆锥胶囊 沿 y 0..c, 半径 a->b */float h=cl(l.y/q.c);float r=q.a+(q.b-q.a)*h;return len({l.x,l.y-q.c*h,l.z})-r;}
 if(q.ty==2){V d{fabsf(l.x)-q.a+q.d,fabsf(l.y)-q.b+q.d,fabsf(l.z)-q.c+q.d};return len({max(d.x,0.f),max(d.y,0.f),max(d.z,0.f)})+min(mx3(d),0.f)-q.d;}
 if(q.ty==3){float t=sqrtf(l.x*l.x+l.z*l.z)-q.a;return sqrtf(t*t+l.y*l.y)-q.b;}
 if(q.ty==4){/* 旋转体：a 轮廓号 b,c 横向缩放；f0 褶子深 f1 褶子从哪个高度起 f2 相位 f3 褶子数 */const vector<float>&P=PF[(int)q.a];float x=l.x/q.b,z=l.z/q.c,r=sqrtf(x*x+z*z),y=l.y;if(q.f[0]>0){float s=cl((q.f[1]-y)/.55f);s=s*s;float t=atan2f(x,z),n=q.f[3],ph=q.f[2];float w=sinf(n*t+ph+1.3f*sinf(2*t+y*2))+.55f*sinf((n*1.0f+3)*t+2.1f*ph-y*3)+.35f*sinf(2*n*t+ph*3+y*5);r/=1+q.f[0]*s*w;}
  int n=P.size()/2;float d=1e9f;bool in=false;for(int i=0,j=n-1;i<n;j=i++){float ax=P[2*j],ay=P[2*j+1],bx=P[2*i],by=P[2*i+1],ex=bx-ax,ey=by-ay,wx=r-ax,wy=y-ay,t=cl((wx*ex+wy*ey)/(ex*ex+ey*ey+1e-12f));float dx=wx-ex*t,dy=wy-ey*t;if(!(ax<1e-6f&&bx<1e-6f))d=min(d,dx*dx+dy*dy);if((ay>y)!=(by>y)&&r<(bx-ax)*(y-ay)/(by-ay)+ax)in=!in;}d=sqrtf(d);float s=min(q.b,q.c);return (in?-d:d)*s*(q.f[0]>0?.8f:1.f);}
 return 1e9f;}
static vector<V> gv,gn;static vector<float> gc;static vector<int> gt;
static int DBG=0,DBAD=0;extern "C" int dbg(int k){int b=DBAD;DBG=k;DBAD=0;return b;}
static double TT[6];extern "C" void tt(double*o){memcpy(o,TT,48);memset(TT,0,48);}
extern "C" int sculpt(int np,const Pr*pr,const float*lo,const float*hi,float h,int*nt){auto F=[&](V p,float*c,const int*A=nullptr,int nA=0){float d=1e9f;float col[4]={0,0,0,0};bool f=true;float sd=0,sc_[4];for(int i_=0,N_=A?nA:np;i_<N_;i_++){int i=A?A[i_]:i_;if(pr[i].op==10){sd=d;memcpy(sc_,col,16);d=1e9f;f=true;continue;}if(pr[i].op==11){const Pr&q=pr[i];V l{p.x-q.M[3],p.y-q.M[7],p.z-q.M[11]};float g=cl(1.6f-1.6f*len(l)/q.a),w;g=min(1.f,g);float r=smin_(sd,d,q.k*g,w);if(c)for(int k=0;k<4;k++)col[k]=sc_[k]+(col[k]-sc_[k])*w;d=r;f=false;continue;}float e=prim(pr[i],p),w;if(pr[i].op==0){if(f){d=e;if(c)memcpy(col,pr[i].col,16);f=false;}else{d=smin_(d,e,pr[i].k,w);if(c)for(int k=0;k<4;k++)col[k]+=(pr[i].col[k]-col[k])*w;}}else if(pr[i].op==1){d=-smin_(-d,e,pr[i].k,w);if(c&&pr[i].col[3]>=0)for(int k=0;k<4;k++)col[k]+=(pr[i].col[k]-col[k])*w;}else if(pr[i].op==3){/* 贴身缠一圈：腰带、围裙 */float v=max(d-pr[i].d,e);if(v<d){d=v;if(c)memcpy(col,pr[i].col,16);}}else if(pr[i].op==2){/* 只上色 */if(c){w=cl(.5f-e/max(pr[i].k,1e-5f)*.5f);w=w*w*(3-2*w);for(int k=0;k<4;k++)col[k]+=(pr[i].col[k]-col[k])*w*pr[i].d;}}}if(c)memcpy(c,col,16);return d;};
 double t0=omp_get_wtime();float KM_=0;for(int i=0;i<np;i++)KM_=max(KM_,pr[i].k*1.25f);/* 融合最远能管多远：看全身最大的那个 */
 int nx=(hi[0]-lo[0])/h+2,ny=(hi[1]-lo[1])/h+2,nz=(hi[2]-lo[2])/h+2;vector<float> g((size_t)nx*ny*nz);const int b4x=nx/4+1,b4y=ny/4+1;vector<uint8_t> nr_((size_t)b4x*b4y*(nz/4+1),0);auto nrb=[&](int x,int y,int z)->uint8_t&{return nr_[((size_t)(z>>2)*b4y+(y>>2))*b4x+(x>>2)];};auto ix=[&](int x,int y,int z){return((size_t)z*ny+y)*nx+x;};
 #pragma omp parallel for schedule(dynamic,1)
 for(int bz=0;bz<nz;bz+=8)for(int by=0;by<ny;by+=8)for(int bx=0;bx<nx;bx+=8){int ex=min(nx,bx+8),ey=min(ny,by+8),ez=min(nz,bz+8);float d=F({lo[0]+(bx+3.5f)*h,lo[1]+(by+3.5f)*h,lo[2]+(bz+3.5f)*h},nullptr);
  if(fabsf(d)>12*h){for(int z=bz;z<ez;z++)for(int y=by;y<ey;y++)for(int x=bx;x<ex;x++)g[ix(x,y,z)]=d;continue;}
  V m8{lo[0]+(bx+3.5f)*h,lo[1]+(by+3.5f)*h,lo[2]+(bz+3.5f)*h};float R8=6.2f*h*1.5f+.045f;int A[256],nA=0;for(int i=0;i<np&&nA<256;i++){if(pr[i].op==2)continue;if(pr[i].op>=10){A[nA++]=i;continue;}float e=prim(pr[i],m8);if(e<R8+KM_+pr[i].d*(pr[i].op==3)+(pr[i].ty==4?.05f+pr[i].f[0]:0))A[nA++]=i;}
  for(int cz=bz;cz<ez;cz+=4)for(int cy=by;cy<ey;cy+=4)for(int cx=bx;cx<ex;cx+=4){int fx=min(ex,cx+4),fy=min(ey,cy+4),fz=min(ez,cz+4);float e=F({lo[0]+(cx+1.5f)*h,lo[1]+(cy+1.5f)*h,lo[2]+(cz+1.5f)*h},nullptr,A,nA);bool far_=fabsf(e)>5.5f*h;nrb(cx,cy,cz)=!far_;
   for(int z=cz;z<fz;z++)for(int y=cy;y<fy;y++)for(int x=cx;x<fx;x++)g[ix(x,y,z)]=far_?e:F({lo[0]+x*h,lo[1]+y*h,lo[2]+z*h},nullptr,A,nA);}}
if(DBG){
 #pragma omp parallel for schedule(dynamic,1)
 for(int z=0;z<nz;z+=2)for(int y=0;y<ny;y+=2)for(int x=0;x<nx;x+=2){float b=F({lo[0]+x*h,lo[1]+y*h,lo[2]+z*h},nullptr);if((b<0)!=(g[ix(x,y,z)]<0)&&fabsf(b)>max(.0015f,h*.05f)){
 #pragma omp atomic
 DBAD++;}}}TT[0]+=omp_get_wtime()-t0;t0=omp_get_wtime();TT[4]+=(double)nx*ny*nz;
 // 表面网：每个跨面的格子出一个点
 vector<int> vi((size_t)nx*ny*nz,-1);gv.clear();gn.clear();gc.clear();gt.clear();
 for(int z=0;z<nz-1;z++)for(int y=0;y<ny-1;y++)for(int x=0;x<nx-1;x++){if(!nrb(x,y,z)){x|=3;continue;}float c[8];int m=0;for(int k=0;k<8;k++){c[k]=g[ix(x+(k&1),y+(k>>1&1),z+(k>>2))];if(c[k]<0)m|=1<<k;}if(m==0||m==255)continue;V s{0,0,0};int n=0;static const int E[12][2]={{0,1},{2,3},{4,5},{6,7},{0,2},{1,3},{4,6},{5,7},{0,4},{1,5},{2,6},{3,7}};for(auto&e:E){int a=e[0],b=e[1];if((c[a]<0)==(c[b]<0))continue;float t=c[a]/(c[a]-c[b]);V A{float(a&1),float(a>>1&1),float(a>>2)},B{float(b&1),float(b>>1&1),float(b>>2)};s+=mix(A,B,t);n++;}s=s*(1.f/n);vi[ix(x,y,z)]=gv.size();gv.push_back({lo[0]+(x+s.x)*h,lo[1]+(y+s.y)*h,lo[2]+(z+s.z)*h});}
 for(int z=1;z<nz-1;z++)for(int y=1;y<ny-1;y++)for(int x=1;x<nx-1;x++){if(!nrb(x,y,z)){x|=3;continue;}float a=g[ix(x,y,z)];auto quad=[&](int p,int q,int r,int s,bool f){if(p<0||q<0||r<0||s<0)return;if(f)swap(q,s);int t[6]={p,q,r,p,r,s};gt.insert(gt.end(),t,t+6);};
  if((a<0)!=(g[ix(x+1,y,z)]<0))quad(vi[ix(x,y-1,z-1)],vi[ix(x,y,z-1)],vi[ix(x,y,z)],vi[ix(x,y-1,z)],a>=0);
  if((a<0)!=(g[ix(x,y+1,z)]<0))quad(vi[ix(x-1,y,z-1)],vi[ix(x-1,y,z)],vi[ix(x,y,z)],vi[ix(x,y,z-1)],a>=0);
  if((a<0)!=(g[ix(x,y,z+1)]<0))quad(vi[ix(x-1,y-1,z)],vi[ix(x,y-1,z)],vi[ix(x,y,z)],vi[ix(x-1,y,z)],a>=0);}
 TT[1]+=omp_get_wtime()-t0;t0=omp_get_wtime();TT[5]+=gv.size();
 int n=gv.size();gn.resize(n);gc.resize(4*n);
 // 点按小方块分堆：离这块远的零件不用算，结果一样，快好几倍
 {int C_=5,cx=nx/C_+1,cy=ny/C_+1,cz=nz/C_+1;vector<vector<int>> bk((size_t)cx*cy*cz);for(int i=0;i<n;i++){V q=(gv[i]-V{lo[0],lo[1],lo[2]})*(1/(h*C_));bk[((size_t)min(cz-1,(int)q.z)*cy+min(cy-1,(int)q.y))*cx+min(cx-1,(int)q.x)].push_back(i);}
 #pragma omp parallel for schedule(dynamic,4)
 for(size_t b_=0;b_<bk.size();b_++){if(bk[b_].empty())continue;int X=b_%cx,Y=(b_/cx)%cy,Z=b_/((size_t)cx*cy);V m{lo[0]+(X+.5f)*C_*h,lo[1]+(Y+.5f)*C_*h,lo[2]+(Z+.5f)*C_*h};float R=C_*h*.87f*1.5f+.045f;int A[256],nA=0;for(int i=0;i<np&&nA<256;i++){if(pr[i].op>=10||fabsf(prim(pr[i],m))<R+KM_+pr[i].d*(pr[i].op==3)+(pr[i].ty==4?.05f+pr[i].f[0]:0)||prim(pr[i],m)<0)A[nA++]=i;}
  for(int i:bk[b_]){V p=gv[i];float e=h*.6f;V q;static const V S[4]={{1,-1,-1},{-1,-1,1},{-1,1,-1},{1,1,1}};for(int it=0;it<2;it++){q={0,0,0};for(const V&s:S)q+=s*F(p+s*e,nullptr,A,nA);if(it==0){float d=F(p,nullptr,A,nA),l=len(q);if(l>1e-9f&&fabsf(d)<h)p=p-q*(d*.9f/(l*l)*4*e);}}gv[i]=p;gn[i]=nrm(q);F(p,&gc[4*i],A,nA);if(DBG){float a=F(p,nullptr,A,nA),b=F(p,nullptr);if(fabsf(a-b)>max(.0015f,h*.1f)){
 #pragma omp atomic
 DBAD++;}}}}}
 TT[2]+=omp_get_wtime()-t0;
 *nt=gt.size()/3;return n;}
extern "C" void sculpt_get(float*v,float*n,float*c,int*t){memcpy(v,gv.data(),gv.size()*12);memcpy(n,gn.data(),gn.size()*12);memcpy(c,gc.data(),gc.size()*4);memcpy(t,gt.data(),gt.size()*4);}

// 衣服褶子：和 ren.crease 一样的式子
extern "C" void crease_c(int n,float*v,float*nr,float*c,int nt,const int*t,const float*I3,const float*f,float amp){const V*P0=(const V*)v;vector<float> dd(n);vector<V> nv(n);
 #pragma omp parallel for
 for(int i=0;i<n;i++){V p=P0[i];float x=I3[0]*p.x+I3[1]*p.y+I3[2]*p.z+I3[3],y=I3[4]*p.x+I3[5]*p.y+I3[6]*p.z+I3[7],z=I3[8]*p.x+I3[9]*p.y+I3[10]*p.z+I3[11];float w1=sinf(x*9+f[0]+2*sinf(y*7+f[1]))+sinf(z*11+f[2]+2*sinf(y*5+f[3]));float a=sinf(y*46+w1*2.2f+x*14+f[4]),b=sinf(y*71-w1*2.6f-z*19+f[5]),k=cl(sinf(x*13+y*8+f[6])*sinf(z*12-y*9+f[7])+.35f);float d=(-powf(fabsf(a),.7f)*.8f-powf(fabsf(b),.7f)*.4f*k+.55f)*amp;
  nv[i]=p+((V*)nr)[i]*d;float g=cl(1+d/amp*.20f+.10f*sinf(x*23+f[8])*sinf(y*19+f[9])*sinf(z*21+f[10]),.35f,1.4f);if(c)for(int q=0;q<3;q++)c[4*i+q]*=g;}
 memcpy(v,nv.data(),12*(size_t)n);V*N_=(V*)nr;memset(nr,0,12*(size_t)n);for(int i=0;i<nt;i++){const int*q=t+3*i;V g=cross(nv[q[1]]-nv[q[0]],nv[q[2]]-nv[q[0]]);for(int k=0;k<3;k++)N_[q[k]]+=g;}
 #pragma omp parallel for
 for(int i=0;i<n;i++)N_[i]=nrm(N_[i]);}
// 拆三角并直接放进场景：ren.flat + put 一步做完
extern "C" void flatput(int nt,const float*v,const float*n,const float*c,const int*t,const float*M34,const float*col,const float*cy,int m){size_t b=P.size();P.resize(b+3*(size_t)nt);N.resize(b+3*(size_t)nt);U.resize(2*(b+3*(size_t)nt));CO.resize(4*(b+3*(size_t)nt));size_t k0=T.size();T.resize(k0+3*(size_t)nt);TM.resize(TM.size()+nt,(uint8_t)m);
 #pragma omp parallel for
 for(int i=0;i<nt;i++){V p[3],q[3];for(int k=0;k<3;k++){p[k]=((const V*)v)[t[3*i+k]];q[k]=((const V*)n)[t[3*i+k]];}V g=cross(p[1]-p[0],p[2]-p[0]);float ax=fabsf(g.x),ay=fabsf(g.y),az=fabsf(g.z);int a=ax>=ay&&ax>=az?0:ay>=az?1:2;float a0=0;
  for(int k=0;k<3;k++){size_t j=b+3*(size_t)i+k;float u,w;if(cy){V l{cy[0]*p[k].x+cy[1]*p[k].y+cy[2]*p[k].z+cy[3],cy[4]*p[k].x+cy[5]*p[k].y+cy[6]*p[k].z+cy[7],cy[8]*p[k].x+cy[9]*p[k].y+cy[10]*p[k].z+cy[11]};float h=atan2f(l.x,l.z);if(!k)a0=h;else if(h-a0>PI)h-=2*PI;else if(h-a0<-PI)h+=2*PI;u=h*.125f;w=l.y;}else{u=a==0?p[k].z:p[k].x;w=a==1?p[k].z:p[k].y;}U[2*j]=u;U[2*j+1]=w;
   P[j]=p[k];N[j]=q[k];T[k0+3*(size_t)i+k]=(int)j;for(int z=0;z<4;z++){float x=c?c[4*t[3*i+k]+z]:1.f;if(z<3)x=sqrtf(cl(x,0,3.9f));CO[4*j+z]=(uint8_t)cl(x*128,0,255);}}}}
// 调色：和 jin.film 同一条曲线。x 线性画面，g 光晕（可空）
extern "C" void film_c(int W,int H,const float*x,const float*g,float ex,float bl,float vig,float sat,float*out){
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int i=0;i<W;i++){size_t q=3*((size_t)y*W+i);float v[3],a[3];float cx=W/2.f,cy=H/2.f,r=((i-cx)*(i-cx)+(y-cy)*(y-cy))/(cx*cx+cy*cy),k=1-vig*r;for(int c=0;c<3;c++){float e=max(x[q+c],0.f)*ex;a[c]=(g?e*(1-bl)+g[q+c]*ex*bl:e)*k;}
  v[0]=a[0]*.842479f+a[1]*.0784336f+a[2]*.0792237f;v[1]=a[0]*.0423283f+a[1]*.878469f+a[2]*.0791661f;v[2]=a[0]*.0423757f+a[1]*.0784336f+a[2]*.879142f;
  for(int c=0;c<3;c++){float t=cl((log2f(max(v[c],1e-10f))+12.47393f)/(4.026069f+12.47393f)),t2=t*t,t4=t2*t2;v[c]=powf(max(15.5f*t4*t2-40.14f*t4*t+31.96f*t4-6.868f*t2*t+.4298f*t2+.1191f*t-.00232f,0.f),1.12f);}
  float l=v[0]*.2126f+v[1]*.7152f+v[2]*.0722f;for(int c=0;c<3;c++)v[c]=l+(v[c]-l)*1.28f*sat;
  out[q]=floorf(cl(v[0]*1.19687900512017f-v[1]*.0980208811401368f-v[2]*.0990297440797205f)*255+.5f);out[q+1]=floorf(cl(-v[0]*.0528968517574562f+v[1]*1.15190312990417f-v[2]*.0989611768448433f)*255+.5f);out[q+2]=floorf(cl(-v[0]*.0529716355144438f-v[1]*.0980434501171241f+v[2]*1.15107367264116f)*255+.5f);}}

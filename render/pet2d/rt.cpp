// 小型光线渲染器：BVH + 实例 + 沙丘着色
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstring>
#include <immintrin.h>
#include <omp.h>
using namespace std;
struct V{float x,y,z;};
static inline V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};}
static inline V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};}
static inline V operator*(V a,float s){return{a.x*s,a.y*s,a.z*s};}
static inline V operator*(V a,V b){return{a.x*b.x,a.y*b.y,a.z*b.z};}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
static inline V nrm(V a){return a*(1.f/sqrtf(dot(a,a)+1e-20f));}
static inline V mix(V a,V b,float t){return a+(b-a)*t;}
static inline float cl(float x){return x<0?0:x>1?1:x;}
static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
static inline float hsh(int x,int y){unsigned h=x*374761393u+y*668265263u;h=(h^(h>>13))*1274126177u;h^=h>>16;return (h&0xffffff)/16777216.f;}
static float ns(float x,float y){float fx=floorf(x),fy=floorf(y);int i=fx,j=fy;x-=fx;y-=fy;x=x*x*x*(x*(x*6-15)+10);y=y*y*y*(y*(y*6-15)+10);
 float a=hsh(i,j),b=hsh(i+1,j),c=hsh(i,j+1),d=hsh(i+1,j+1);return a+(b-a)*x+(c-a)*y+(a-b-c+d)*x*y;}
static float fbm(float x,float y,int o){float s=0,a=.5f;for(int i=0;i<o;i++){s+=a*ns(x,y);float t=x*1.6f+y*1.2f;y=-x*1.2f+y*1.6f;x=t+3.7f;y+=9.1f;a*=.5f;}return s;}
// ---------- 沙丘
static float prof(float s,float a){s-=floorf(s);float f=powf(s/a,1.7f),g=powf((1-s)/(1-a),1.45f);const float k=16;float m=min(f,g);return m-log1pf(expf(-k*fabsf(f-g)))/k;}
static float ARX=0,ARZ=0,AR0=0,AR1=0,ARH=0;static float hraw(float x,float z);
// 对战场地：圈内压平，往外慢慢接回沙丘
static float hfun(float x,float z){float h=hraw(x,z);if(AR1<=0)return h;float r=sqrtf((x-ARX)*(x-ARX)+(z-ARZ)*(z-ARZ));float k=1-ss(AR0,AR1,r);return h+(ARH+(h-ARH)*.06f-h)*k;}
static float hraw(float x,float z){
 float w=(fbm(x*.011f+5,z*.011f+2,3)-.45f)*1.5f;
 float u=(x*.80f+z*.60f)/95.f+w;
 float A=2.2f+13.5f*ss(22,130,sqrtf((z-5)*(z-5)+x*x*.5f+60));
 float h=A*prof(u+.30f,.77f)*(.55f+.8f*ns(x*.013f+40,z*.013f));
 float w2=(fbm(x*.03f+15,z*.03f+7,2)-.4f)*1.2f;
 h+=1.5f*prof((x*.3f+z)/34.f+w2,.68f)*ss(0,60,sqrtf(x*x+(z-10)*(z-10)*.6f+9));
 // 主角脚下的沙脊
 float cz=13.f+1.9f*sinf(x*.085f+.5f)+x*.12f; float q=z-cz; float r=q<0?expf(-q*q/150.f):expf(-powf(q,1.5f)/13.f);
 h+=2.5f*r*expf(-x*x/1800.f);
 h+=.35f*(fbm(x*.09f,z*.09f,3)-.45f);
 return h;}
// ---------- BVH
struct Nd{__m128 lo[2],hi[2];int c[2];int n[2];}; // c: 子节点或首三角；n>0 叶
struct BB{V lo{1e30f,1e30f,1e30f},hi{-1e30f,-1e30f,-1e30f};void add(V p){lo.x=min(lo.x,p.x);lo.y=min(lo.y,p.y);lo.z=min(lo.z,p.z);hi.x=max(hi.x,p.x);hi.y=max(hi.y,p.y);hi.z=max(hi.z,p.z);}
 void add(const BB&b){add(b.lo);add(b.hi);}float area()const{V d=hi-lo;return d.x<0?0:d.x*d.y+d.y*d.z+d.z*d.x;}};
struct Bvh{vector<Nd> nd;vector<int> id;BB box;
 int build(vector<BB>&b,int s,int e,const BB&nb,int leaf){ // 返回节点号；调用者保证 e-s>leaf
  int me=nd.size();nd.push_back({});
  BB cb;for(int i=s;i<e;i++){V c=(b[id[i]].lo+b[id[i]].hi)*.5f;cb.add(c);}
  V d=cb.hi-cb.lo;int ax=d.x>d.y?(d.x>d.z?0:2):(d.y>d.z?1:2);
  float lo=(&cb.lo.x)[ax],ex=(&d.x)[ax];int m=(s+e)/2;
  const int B=16;
  if(ex>1e-9f){BB bb[B];int cn[B]={0};auto bin=[&](int t){float c=((&b[t].lo.x)[ax]+(&b[t].hi.x)[ax])*.5f;int k=(c-lo)/ex*B;return k<0?0:k>=B?B-1:k;};
   for(int i=s;i<e;i++){int k=bin(id[i]);bb[k].add(b[id[i]]);cn[k]++;}
   float ra[B];BB r;int rc=0;for(int k=B-1;k>0;k--){if(cn[k])r.add(bb[k]);rc+=cn[k];ra[k]=r.area()*rc;}
   BB l;int lc=0;float best=1e38f;int bk=-1;for(int k=0;k<B-1;k++){if(cn[k])l.add(bb[k]);lc+=cn[k];if(!lc||lc==e-s)continue;float c=l.area()*lc+ra[k+1];if(c<best){best=c;bk=k;}}
   if(bk>=0)m=partition(id.begin()+s,id.begin()+e,[&](int t){return bin(t)<=bk;})-id.begin();}
  if(m<=s||m>=e)m=(s+e)/2;
  int S[2]={s,m},E[2]={m,e};
  for(int k=0;k<2;k++){BB q;for(int i=S[k];i<E[k];i++)q.add(b[id[i]]);
   __m128 l=_mm_setr_ps(q.lo.x,q.lo.y,q.lo.z,0),h=_mm_setr_ps(q.hi.x,q.hi.y,q.hi.z,0);
   int c,n=0;if(E[k]-S[k]<=leaf){c=S[k];n=E[k]-S[k];}else c=build(b,S[k],E[k],q,leaf);
   nd[me].lo[k]=l;nd[me].hi[k]=h;nd[me].c[k]=c;nd[me].n[k]=n;}
  return me;}
 void make(vector<BB>&b,int leaf){nd.clear();id.resize(b.size());box=BB();for(size_t i=0;i<b.size();i++){id[i]=i;box.add(b[i]);}
  if((int)b.size()<=leaf){nd.push_back({});auto&N=nd[0];N.lo[0]=_mm_setr_ps(box.lo.x,box.lo.y,box.lo.z,0);N.hi[0]=_mm_setr_ps(box.hi.x,box.hi.y,box.hi.z,0);N.c[0]=0;N.n[0]=b.size();N.lo[1]=_mm_set1_ps(1e30f);N.hi[1]=_mm_set1_ps(-1e30f);N.c[1]=0;N.n[1]=0;single=true;return;}
  single=false;build(b,0,b.size(),box,leaf);}
 bool single=false;};
struct Tri{V a,e1,e2;};
struct Mesh{vector<V> v,n;vector<float> c;vector<int> t;vector<Tri> tr;Bvh b;int mat;};
struct Inst{int m;float M[12],I[12];V tint;};
static vector<Mesh> MS;static vector<Inst> IN;static Bvh TL;
struct Hit{float t,u,v;int tri,inst;};
static inline V mp(const float*M,V p){return{M[0]*p.x+M[1]*p.y+M[2]*p.z+M[3],M[4]*p.x+M[5]*p.y+M[6]*p.z+M[7],M[8]*p.x+M[9]*p.y+M[10]*p.z+M[11]};}
static inline V mv(const float*M,V p){return{M[0]*p.x+M[1]*p.y+M[2]*p.z,M[4]*p.x+M[5]*p.y+M[6]*p.z,M[8]*p.x+M[9]*p.y+M[10]*p.z};}
template<class F> static inline bool trav(const Bvh&B,V o,V d,float&tmax,F leaf){
 __m128 O=_mm_setr_ps(o.x,o.y,o.z,0);auto iv=[](float q){return 1.f/(fabsf(q)<1e-12f?1e-12f:q);};__m128 D=_mm_setr_ps(iv(d.x),iv(d.y),iv(d.z),0);
 int st[96];int sp=0;st[sp++]=0;float sd[96];sd[0]=0;
 while(sp){--sp;if(sd[sp]>tmax)continue;const Nd&N=B.nd[st[sp]];float tn[2];bool h[2];
  for(int k=0;k<2;k++){__m128 a=_mm_mul_ps(_mm_sub_ps(N.lo[k],O),D),b=_mm_mul_ps(_mm_sub_ps(N.hi[k],O),D);__m128 mn=_mm_min_ps(a,b),mx=_mm_max_ps(a,b);
   float q[4],w[4];_mm_storeu_ps(q,mn);_mm_storeu_ps(w,mx);float n=max(max(q[0],q[1]),max(q[2],0.f)),f=min(min(w[0],w[1]),min(w[2],tmax));h[k]=n<=f*1.00001f;tn[k]=n;}
  if(B.single)h[1]=false;
  int f=(h[0]&&h[1]&&tn[1]<tn[0])?1:0;
  for(int j=0;j<2;j++){int k=j?1-f:f;if(h[k]&&N.n[k]){if(tn[k]<=tmax&&leaf(N.c[k],N.n[k]))return true;h[k]=false;}}
  for(int j=0;j<2;j++){int k=j?f:1-f;if(h[k]){sd[sp]=tn[k];st[sp++]=N.c[k];}}
 }return false;}
static thread_local bool NOHAIR=false;
static bool isect(V o,V d,float tmin,Hit&H,bool any,int skip=-1){
 return trav(TL,o,d,H.t,[&](int s,int n){for(int i=s;i<s+n;i++){int q=TL.id[i];if(q==skip)continue;const Inst&I=IN[q];const Mesh&M=MS[I.m];if(any&&M.mat==9)continue;if(any&&NOHAIR&&(M.mat==10||M.mat==11))continue;V lo=mp(I.I,o),ld=mv(I.I,d);
   if(trav(M.b,lo,ld,H.t,[&](int a,int c){for(int k=a;k<a+c;k++){const Tri&T=M.tr[k];V p=cross(ld,T.e2);float det=dot(T.e1,p);if(fabsf(det)<1e-20f)continue;float iv=1/det;V s=lo-T.a;float u=dot(s,p)*iv;if(u<0||u>1)continue;V r=cross(s,T.e1);float v=dot(ld,r)*iv;if(v<0||u+v>1)continue;float t=dot(T.e2,r)*iv;if(M.mat==8&&(any||det>0))continue;if(t>tmin&&t<H.t){H.t=t;H.u=u;H.v=v;H.tri=M.b.id[k];H.inst=q;if(any)return true;}}return false;}))return true;}
  return false;});}
static void fill(Mesh&m,int nv,const float*v,const float*n,const float*c,int nt,const int*t,int mat){
 m.v.assign((V*)v,(V*)v+nv);m.n.assign((V*)n,(V*)n+nv);m.c.assign(c,c+4*nv);m.t.assign(t,t+3*nt);m.mat=mat;vector<BB> b(nt);
 for(int i=0;i<nt;i++)for(int k=0;k<3;k++)b[i].add(m.v[t[3*i+k]]);m.b.make(b,3);m.tr.resize(nt);
 for(int i=0;i<nt;i++){int q=m.b.id[i];V a=m.v[t[3*q]],e=m.v[t[3*q+1]],f=m.v[t[3*q+2]];m.tr[i]={a,e-a,f-a};}}
static V L=nrm({-.86f,.36f,.10f});
// 立牌（小人、宠物）：可以放好几块，各站各的地方，影子各落各的
struct Card{vector<float> T;int w,h;V o,x;float wm,hm,yo;bool f;};static vector<Card> CD;static V SX;static thread_local int CI=0;
static bool card(V o,V d,bool sh,float&t,float*c){bool hit=false;t=1e30f;for(size_t n=0;n<CD.size();n++){const Card&K=CD[n];V X=K.x,X1=SX;if(sh){if(dot(SX,K.x)<0)X1=SX*-1;X=X1;}float s=0;V p{0,0,0};bool ok=true;for(int it=0;it<(sh?5:1);it++){V N=cross(X,{0,1,0});float q=dot(d,N);if(fabsf(q)<1e-6f){ok=false;break;}s=dot(K.o-o,N)/q;p=o+d*s-K.o;if(sh){float w=cl((p.y+.02f)/.10f);w=.12f+.88f*w*w*(3-2*w);X=nrm(mix(K.x,X1,w));}}if(!ok||s<(sh?.002f:.02f)||s>t)continue;float u=dot(p,X)/K.wm+.5f,v=1-(p.y+K.yo)/K.hm;if(u<=0||u>=1||v<=0||v>=1)continue;if(K.f)u=1-u;
 float x=u*K.w-.5f,y=v*K.h-.5f;int i=max(0,min(K.w-2,(int)floorf(x))),j=max(0,min(K.h-2,(int)floorf(y)));x=cl(x-i);y=cl(y-j);const float*a=&K.T[4*(j*K.w+i)],*b=a+4*K.w;float e[4];for(int k=0;k<4;k++)e[k]=(a[k]*(1-x)+a[k+4]*x)*(1-y)+(b[k]*(1-x)+b[k+4]*x)*y;if(e[3]<=(sh?.6f:.004f))continue;if(!sh&&e[3]<.9f&&hit)continue;t=s;memcpy(c,e,16);CI=n;hit=true;}return hit;}
static thread_local int SK=-1,SN=1;static thread_local float SO=0;
static float TM=0;static int NF=0;static vector<float> FP;static V MANP;
static int BG=0;static V sky(V d,bool cl_=true){if(BG){float k=cl(.5f+d.y*1.1f);return mix(V{.80f,.78f,.75f},V{.90f,.895f,.885f},k);}float e=d.y;
 V a={.80f,.70f,.62f},b={.62f,.65f,.68f},c={.33f,.55f,.69f},z={.17f,.40f,.60f};
 V r=e<.07f?mix(a,b,ss(-.02f,.10f,e)):b;r=mix(mix(a,b,ss(-.03f,.12f,e)),mix(c,z,ss(.2f,.55f,e)),ss(.05f,.26f,e));
 if(e>.0f){float k=1/(e+.10f);float x=d.x*k+TM*.006f,y=d.z*k;float wx=fbm(x*.5f,y*.5f,3)*1.6f;
  float f=fbm((x*.35f+y*.10f)+wx*.5f,(y*1.9f-x*.45f)+wx,6);float g=fbm(x*.22f+7,y*.35f+3,3);
  float m=ss(.58f,.95f,f+.85f*(g-.47f))*ss(.02f,.13f,e);r=mix(r,V{.93f,.885f,.86f},m*.72f);}
 return r;}
static inline float h3(int x,int y,int z){return hsh(x+z*57,y*3+z*131);}
static float n3(V p){float fx=floorf(p.x),fy=floorf(p.y),fz=floorf(p.z);int i=fx,j=fy,k=fz;float x=p.x-fx,y=p.y-fy,z=p.z-fz;x=x*x*(3-2*x);y=y*y*(3-2*y);z=z*z*(3-2*z);auto l=[](float a,float b,float t){return a+(b-a)*t;};
 return l(l(l(h3(i,j,k),h3(i+1,j,k),x),l(h3(i,j+1,k),h3(i+1,j+1,k),x),y),l(l(h3(i,j,k+1),h3(i+1,j,k+1),x),l(h3(i,j+1,k+1),h3(i+1,j+1,k+1),x),y),z);}
static float felt(V p){return .55f*n3(p*110)+.30f*n3(p*260+V{3,7,1})+.45f*n3(p*38+V{9,2,5});}
static float weave(float u,float v){const float P=.0058f;u/=P;v/=P;int i=floorf(u),j=floorf(v);float x=u-i-.5f,y=v-j-.5f;bool o=(i+j)&1;float a=o?x:y,b=o?y:x;return cosf(a*2.4f)*(.62f+.38f*cosf(b*3.1f))*(.86f+.28f*hsh(o?i:j,o?7:13));}
// 布偶材质：12 毛毡 13 粗布 14 皮革漆木 15 玻璃珠 16 绒毛
static V doll(V o,V d,const Hit&H,const Inst&I,const Mesh&M,V P,V N,V G,V a,float ao,float u,float v,V op,V on,float r1,float r2){
 int m=M.mat;auto bump=[&](auto f,float e,float k){float c=f(op);V g={f(op+V{e,0,0})-c,f(op+V{0,e,0})-c,f(op+V{0,0,e})-c};g=g*(k/e);g=g-on*dot(g,on);N=nrm(N-mv(I.M,g));return c;};
 if(m==12){float c=bump(felt,.0022f,a.x>.9f?.0013f:.0026f);a=a*(.88f+.18f*c);}
 if(m==13){int ax=fabsf(on.x)>fabsf(on.y)?(fabsf(on.x)>fabsf(on.z)?0:2):(fabsf(on.y)>fabsf(on.z)?1:2);auto f=[&](V p){return ax==0?weave(p.z,p.y):ax==1?weave(p.x,p.z):weave(p.x,p.y);};float c=bump(f,.0008f,.0011f);a=a*(.70f+.36f*c)*(.90f+.20f*n3(op*21));}
 if(m==14){float c=bump([](V p){return n3(p*150)+.5f*n3(p*60);},.002f,.0011f);a=a*(.84f+.2f*c);}
 if(m>=17){bool fc=m>18;if(fc)m-=2;V LL=fc?nrm(L*.62f+V{-d.x,.25f,-d.z}*.62f):L;float q=dot(N,LL);if(fc)a=a*(m==17?V{.80f,.765f,.75f}:V{.93f,.91f,.97f});float br=fbm((op.x+op.z*.6f)*22+op.y*5,op.y*26-op.x*9,3)-.45f;
  float sh=1;if(!fc&&q>-.15f){float r=(m==18?.004f:.045f)*sqrtf(r1),f=6.28318f*r2;V X=nrm(cross(L,{0,1,0})),Y=cross(L,X);V l=nrm(L+X*(r*cosf(f))+Y*(r*sinf(f)));Hit S;S.t=1500;V so=P+N*.007f+L*.022f;if(isect(so,l,.001f,S,true))sh=0;}
  if(m==18){float t=ss(-.015f,.015f,q+(ao-.8f)*.25f)*sh;float lum=.3f*a.x+.6f*a.y+.1f*a.z;V dk=mix(a,V{lum,lum,lum},-.12f)*V{.60f,.52f,.68f};V lt=a*V{1.10f,1.04f,.96f};V c=mix(dk,lt,t);float e=1-fabsf(dot(N,d));if(t>.5f&&dot(N,nrm(L-d))>.965f&&lum<.35f)c=c+V{.13f,.11f,.11f};(void)e;return c;}
  float t=ss(.0f,.50f,q+br*.16f)*sh;float e=1-fabsf(dot(N,d));
  a=a*(1.f+.14f*br)*(.93f+.12f*ss(-.6f,.9f,N.y));
  V sk=V{.57f,.57f,.74f}*(.62f+.38f*cl(.5f+.5f*N.y))+V{.36f,.22f,.12f}*cl(.40f-.60f*N.y);
  V c=a*sk*(.36f+.64f*ao)*1.06f+a*V{1.02f,.88f,.70f}*(t*(.8f+.2f*ao));
  float tm=t*(1-t)*4;c=c+a*V{.20f,.03f,-.03f}*(tm*.5f*sh);
  c=c+(a*.6f+V{.10f,.085f,.07f})*(powf(e,3.5f)*(.12f+.55f*ss(-.3f,.4f,q)*sh)*ao);return c;}
 float q=dot(N,L),tt=m==16||m==12?ss(-.22f,.75f,q):m==13?ss(-.08f,.70f,q):ss(0.f,.6f,q);
 if(tt>0){float r=.03f*sqrtf(r1),f=6.28318f*r2;V X=nrm(cross(L,{0,1,0})),Y=cross(L,X);V l=nrm(L+X*(r*cosf(f))+Y*(r*sinf(f)));Hit S;S.t=1500;V so=P+G*(dot(G,L)>0?.006f:-.0f)+L*(m==16?.020f:.012f);if(isect(so,l,.001f,S,true))tt=0;}
 float ed=1-fabsf(dot(N,d));
 V sky_=V{.50f,.53f,.68f}*(.45f+.55f*cl(.5f+.5f*N.y)),bn=V{.46f,.31f,.19f}*cl(.45f-.55f*N.y);
 V c=a*(sky_+bn)*(.30f+.70f*ao)*1.12f+a*V{1.16f,1.02f,.83f}*(tt*(.75f+.25f*ao));
 if(m==12||m==16)c=c+(a*.5f+V{.10f,.09f,.08f})*(ed*ed*ed*(.25f+.6f*ss(-.4f,.5f,q))*ao);
 if(m==13)c=c+a*(ed*ed*ed*.35f*ao);
 if(m==14||m==15){V r=d-N*(2*dot(d,N));V h=nrm(L-d);float F=.04f+.96f*powf(cl(ed),5);V s=sky(nrm(r));if(r.y<0)s=V{.72f,.52f,.38f};if(m==15)c=c+s*(F+.03f)+V{1,.95f,.85f}*(powf(cl(dot(N,h)),220)*2.f*(tt>0));else c=c+s*(F*.35f)+V{.55f,.47f,.36f}*(powf(cl(dot(N,h)),26)*tt*.8f);}
 return c;}
static V shade(V o,V d,const Hit&H,float px,unsigned&rs){
 auto rnd=[&]{rs=rs*747796405u+2891336453u;unsigned w=((rs>>((rs>>28)+4))^rs)*277803737u;w=(w>>22)^w;return (w>>8)/16777216.f;};
 const Inst&I=IN[H.inst];const Mesh&M=MS[I.m];const int*t=&M.t[3*H.tri];float u=H.u,v=H.v,w=1-u-v;
 V P=o+d*H.t;V N=nrm(mv(I.M,M.n[t[0]]*w+M.n[t[1]]*u+M.n[t[2]]*v));
 float C[4];for(int k=0;k<4;k++)C[k]=M.c[4*t[0]+k]*w+M.c[4*t[1]+k]*u+M.c[4*t[2]+k]*v;V a=V{C[0],C[1],C[2]}*I.tint;float ao=C[3];
 V G=nrm(cross(mv(I.M,M.v[t[1]]-M.v[t[0]]),mv(I.M,M.v[t[2]]-M.v[t[0]])));if(dot(G,d)>0)G=G*-1;
 if(dot(N,G)<0)N=N*-1;
 float dist=H.t,spec=0,fl=0;
 if(M.mat>=12){const V&p0=M.v[t[0]],&p1=M.v[t[1]],&p2=M.v[t[2]];float r1=SK<0?.3f:(SK+.5f)/SN,r2=SK<0?rnd():SK*.618034f+SO;return doll(o,d,H,I,M,P,N,G,a,ao,u,v,p0*w+p1*u+p2*v,nrm(M.n[t[0]]*w+M.n[t[1]]*u+M.n[t[2]]*v),r1,r2);}
 if(M.mat==1){
  float gz=max(.03f,fabsf(dot(N,d)));float fp=dist*px/gz;
  float big=ns(P.x*.05f+3,P.z*.05f+8);
  float wv=(fbm(P.x*.13f,P.z*.13f,2)-.4f)*3.4f;V R=nrm(V{.45f,0,.89f});
  auto rip=[&](float lam,float amp,float wk){float ph=(P.x*R.x+P.z*R.z+wv*wk)/lam;ph-=floorf(ph);float f=ss(.55f,.16f,fp/lam);float s=ph<.64f?-.55f:1.0f;s=ph<.64f?-sinf(ph/.64f*3.14159f)*.8f:sinf((ph-.64f)/.36f*3.14159f)*1.35f;return s*amp*f;};
  float s=rip(.40f,.30f*(.5f+.8f*big),1.f)+rip(2.9f,.030f,1.3f);
  N=nrm(N+R*s);
  float dk=0;for(int i=0;i<NF;i++){const float*f=&FP[4*i];float dx=P.x-f[0],dz=P.z-f[1];if(dx*dx+dz*dz>.12f)continue;float q=dx*f[3]-dz*f[2],r=dx*f[2]+dz*f[3];float e2=(q*q)/(.048f*.048f)+(r*r)/(.085f*.085f);
    float in=expf(-powf(e2,1.6f));dk=max(dk,in);float ring=expf(-(sqrtf(e2)-1.f)*(sqrtf(e2)-1.f)*9);N=nrm(N+V{q*f[3]+r*f[2],0,-q*f[2]+r*f[3]}*(ring*-4.5f*(e2<1?1.f:-.7f)));}
  float g=fbm(P.x*.35f,P.z*.35f,4);a=mix(V{.825f,.675f,.555f},V{.905f,.765f,.640f},cl(g*1.5f-.2f));a=mix(a,V{.81f,.63f,.51f},.5f*ss(.5f,.8f,big));
  a=a*(1-.22f*dk);ao*=1-.35f*dk;
  // 贴地流沙
  float wx=P.x*.9f-TM*2.6f,wz=P.z*.9f+P.x*.12f;float dr=ss(.50f,.74f,fbm(wx*.28f,wz*1.5f,4))*ss(.4f,.62f,ns(P.x*.06f-TM*.25f,P.z*.06f));a=mix(a,V{1.f,.86f,.69f},dr*.30f*ss(2.2f,.2f,fp));
  float mb=(P.x-MANP.x)*(P.x-MANP.x)+(P.z-MANP.z)*(P.z-MANP.z);ao*=1-.45f*expf(-mb/.10f);
 }else if(M.mat==3){ // 岩
  float b=fbm(P.y*.16f+fbm(P.x*.01f,P.z*.01f,2)*2,(P.x+P.z)*.006f,4);float g=fbm((P.x+P.z*.7f)*.10f,P.y*.22f,4);
  a=a*(.80f+.42f*b)*(.90f+.22f*g);
 }else if(M.mat==4){fl=1;spec=.5f;float g=fbm((P.x-P.z)*.07f,P.y*.035f,5);a=mix(a,a*V{.80f,.66f,.55f},ss(.46f,.66f,g)*.45f);a=a*V{1.16f,1.24f,1.26f};a=mix(a,V{.50f,.68f,.62f},ss(.55f,.72f,fbm((P.x+P.z)*.12f+9,P.y*.05f,5))*.55f);}
 if(M.mat==11){float q=dot(N,L);float k=.50f+.42f*ss(-.55f,.95f,q)+.30f*ss(.1f,1.f,N.y)*ss(-.3f,.5f,q)+.10f*ss(.72f,1.f,dot(N,nrm(L-d)));k*=.50f+.50f*ao;V c=a*k;return c+V{.030f,.018f,.034f}*ss(0,1,N.y+.3f);}
 if(M.mat==8)return a;if(M.mat==9)return a;
 bool toy=M.mat==5||M.mat==6||M.mat==7||M.mat==10||M.mat==11;if(M.mat==6&&fabsf(dot(N,d))<.27f)return V{.22f,.165f,.17f};
 float nl=dot(N,L);float tt;bool fol=M.mat==2;
 if(M.mat==7||M.mat==10){tt=ss(-.02f,.06f,nl+(ao-.75f)*.5f);}else if(toy){tt=ss(-.35f,.70f,nl)*(.35f+.65f*ss(.25f,.8f,ao));}else if(fol){tt=.30f+.70f*(nl>0?nl:-nl*.75f);}else tt=nl>0?1-expf(-nl*4.2f):0;
 if(!fol&&!toy&&dot(G,L)<-.15f&&M.mat!=1)tt=0;
 if(tt>0){float r=.015f*sqrtf(SK<0?.3f:(SK+.5f)/SN),f=6.28318f*(SK<0?rnd():SK*.618034f+SO);V X=nrm(cross(L,{0,1,0})),Y=cross(L,X);V l=nrm(L+X*(r*cosf(f))+Y*(r*sinf(f)));
  NOHAIR=toy;Hit S;S.t=1500;float e=M.mat==1?.02f+dist*.0006f:.004f+dist*.0004f;V so=P+(toy?L*.035f:G*e);if(isect(so,l,fol?.006f:.001f,S,true,toy?H.inst:-1))tt=0;else{float ct,cc[4];if(card(so,l,true,ct,cc))tt*=1-cc[3];}}
 V sh=a*V{.64f,.565f,.60f}*((.50f+.50f*ao)*(.86f+.16f*N.y));sh=sh+a*V{.13f,.075f,.03f}*(cl(.55f-N.y*.6f)*ao);
 if(toy)sh=a*V{.77f,.69f,.75f}*((.62f+.38f*ao)*(.92f+.10f*N.y))+a*V{.10f,.055f,.02f}*cl(.4f-N.y);
 V li=a*V{1.09f,1.0f,.885f}*(.82f+.18f*ao);
 V c=mix(sh,li,tt);
 if(spec>0&&tt>0){V h=nrm(L-d);c=c+V{.34f,.31f,.25f}*(powf(cl(dot(N,h)),18)*spec*tt);}
 float f=BG?0:1-expf(-powf(dist/610.f,1.12f));f*=expf(-max(0.f,P.y-10)/420.f);
 V fc=mix(V{.70f,.61f,.655f},V{.80f,.70f,.65f},cl(-d.x*.9f+.1f));fc=mix(fc,V{.60f,.62f,.70f},ss(.06f,.30f,d.y)*.55f);
 (void)fl;return mix(c,fc,f*.94f);}
extern "C"{
void setL(float x,float y,float z,int bg){L=nrm({x,y,z});BG=bg;}
void getc(int id,float*o){memcpy(o,MS[id].c.data(),MS[id].c.size()*4);}
void arena(float x,float z,float r0,float r1){AR1=0;ARX=x;ARZ=z;ARH=hraw(x,z);AR0=r0;AR1=r1;}
void heights(int n,const float*x,const float*z,float*o){
#pragma omp parallel for
 for(int i=0;i<n;i++)o[i]=hfun(x[i],z[i]);}
int add_mesh(int id,int nv,const float*v,const float*n,const float*c,int nt,const int*t,int mat){if(id<0){id=MS.size();MS.push_back({});}fill(MS[id],nv,v,n,c,nt,t,mat);return id;}
void set_inst(int n,const int*m,const float*M,const float*tint){IN.resize(n);vector<BB> b(n);for(int i=0;i<n;i++){Inst&I=IN[i];I.m=m[i];memcpy(I.M,M+12*i,48);I.tint=((V*)tint)[i];
  float*a=I.M;V c0={a[0],a[4],a[8]},c1={a[1],a[5],a[9]},c2={a[2],a[6],a[10]};V r0=cross(c1,c2),r1=cross(c2,c0),r2=cross(c0,c1);float k=1/dot(c0,r0);r0=r0*k;r1=r1*k;r2=r2*k;V T={a[3],a[7],a[11]};
  float q[12]={r0.x,r0.y,r0.z,-dot(r0,T),r1.x,r1.y,r1.z,-dot(r1,T),r2.x,r2.y,r2.z,-dot(r2,T)};memcpy(I.I,q,48);
  BB&B=MS[I.m].b.box;for(int j=0;j<8;j++)b[i].add(mp(a,{j&1?B.hi.x:B.lo.x,j&2?B.hi.y:B.lo.y,j&4?B.hi.z:B.lo.z}));}
 TL.make(b,1);}
void bake(int q,int nr,float len,float cx,float cz,float rad){Inst&I=IN[q];Mesh&M=MS[I.m];int n=M.v.size();
#pragma omp parallel for schedule(dynamic,500)
 for(int i=0;i<n;i++){V P=mp(I.M,M.v[i]);if(rad>0&&(P.x-cx)*(P.x-cx)+(P.z-cz)*(P.z-cz)>rad*rad)continue;V N=nrm(mv(I.M,M.n[i]));V X=nrm(cross(N,fabsf(N.y)<.9f?V{0,1,0}:V{1,0,0})),Y=cross(N,X);int c=0;float off=len<.5f?0.f:hsh(i,7);
  for(int k=0;k<nr;k++){float r=sqrtf((k+.5f)/nr),f=6.28318f*(k*.618034f+off);V d=X*(r*cosf(f))+Y*(r*sinf(f))+N*sqrtf(1-r*r);Hit H;H.t=len;if(isect(P+N*max(len*.004f,len<.5f?.0028f:0.f),d,0,H,true))c++;}
  M.c[4*i+3]*=1-c/(float)nr;}}
void clear_cards(){CD.clear();}
void add_card(int w,int h,const float*px,const float*o,float wm,float hm,float yo,int flip,float yaw){Card K;K.w=w;K.h=h;K.T.assign(px,px+4*w*h);K.o={o[0],o[1],o[2]};K.wm=wm;K.hm=hm;K.yo=yo;K.f=flip;K.x={cosf(yaw),0,-sinf(yaw)};CD.push_back(K);SX=nrm(V{L.z,0,-L.x});}
void gbuf(int W,int H,const float*cam,float f,float*out){V o={cam[0],cam[1],cam[2]};float ya=cam[3],pi=cam[4];V F={sinf(ya)*cosf(pi),sinf(pi),cosf(ya)*cosf(pi)},R={cosf(ya),0,-sinf(ya)},U=cross(F,R);
#pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){float*q=out+6*(y*W+x);V d=nrm(F*f+R*(x+.5f-W*.5f)+U*(H*.5f-y-.5f));Hit h;h.t=1e9f;h.inst=-1;isect(o,d,.05f,h,false);float ct,cc[4];q[5]=card(o,d,false,ct,cc)&&ct<h.t?cc[3]:0;if(h.inst<0){q[0]=1e6f;q[1]=q[2]=q[3]=0;q[4]=-1;continue;}
  const Inst&I=IN[h.inst];const Mesh&M=MS[I.m];const int*t=&M.t[3*h.tri];V N=nrm(mv(I.M,M.n[t[0]]*(1-h.u-h.v)+M.n[t[1]]*h.u+M.n[t[2]]*h.v));if(dot(N,d)>0)N=N*-1;q[0]=h.t*dot(d,F);q[1]=N.x;q[2]=N.y;q[3]=N.z;q[4]=M.mat+100*h.inst;}}
void render(int W,int H,const float*cam,float f,float time,int nf,const float*fp,const float*man,int extra,float thr,float*out){
 TM=time;NF=nf;FP.assign(fp,fp+4*nf);MANP={man[0],man[1],man[2]};V o={cam[0],cam[1],cam[2]};float ya=cam[3],pi=cam[4];
 V F={sinf(ya)*cosf(pi),sinf(pi),cosf(ya)*cosf(pi)},R={cosf(ya),0,-sinf(ya)},U=cross(F,R);
 auto smp=[&](float x,float y,unsigned&rs,int&id){V d=nrm(F*f+R*(x-W*.5f)+U*(H*.5f-y));Hit h;h.t=1e9f;h.inst=-1;isect(o,d,.05f,h,false);id=h.inst;float ct,cc[4];bool hit=card(o,d,false,ct,cc)&&ct<h.t;if(hit&&cc[3]>.5f)id=-7;
  V bg=(hit&&cc[3]>.995f)?V{0,0,0}:h.inst<0?sky(d):shade(o,d,h,1.f/f,rs);if(!hit)return bg;
  const V&MO=CD[CI].o;const V&MX=CD[CI].x;Hit S;S.t=300;V p=o+d*ct;p.y=max(p.y,MO.y+.12f);rs=rs*1664525u+1013904223u;float j1=((rs>>8)/16777216.f-.5f)*.05f;float li=isect(p+L*.03f,nrm(L+V{j1,j1*.6f,-j1}),.001f,S,true)?0.f:1.f;
  float side=cl(.5f-dot(p-MO,MX)*1.1f);V k=mix(V{.93f,.90f,.91f},V{1.05f,1.03f,.99f},li);
  return bg*(1-cc[3])+V{cc[0],cc[1],cc[2]}*k;};
 vector<int> ids(W*H);
#pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){unsigned rs=(unsigned)(hsh(x,y)*16777216.f)*2654435761u+x;SK=-1;V c=smp(x+.5f,y+.5f,rs,ids[y*W+x]);((V*)out)[y*W+x]=c;}
 vector<V> b((V*)out,(V*)out+W*H);vector<unsigned char> mk(W*H,0),m2;
#pragma omp parallel for
 for(int y=1;y<H-1;y++)for(int x=1;x<W-1;x++){int i=y*W+x;V c=b[i];float m=0;int dif=0;for(int dy=-1;dy<2;dy++)for(int dx=-1;dx<2;dx++){int j=i+dy*W+dx;V q=b[j]-c;m=max(m,fabsf(q.x)+fabsf(q.y)+fabsf(q.z));dif|=ids[j]!=ids[i];}
  mk[i]=m>thr*5?2:(dif||m>(ids[i]==0?thr*2.2f:ids[i]<0?thr*1.5f:thr))?1:0;}
 for(int y=0;y<H;y++)for(int x=0;x<W;x++)if(y<4||y>=H-4||x<4||x>=W-4)mk[y*W+x]=2;
 m2=mk;
#pragma omp parallel for
 for(int y=3;y<H-3;y++)for(int x=3;x<W-3;x++)if(mk[y*W+x]<2){bool h=false;for(int dy=-3;dy<4&&!h;dy++)for(int dx=-3;dx<4;dx++)if(mk[(y+dy)*W+x+dx]==2&&ids[(y+dy)*W+x+dx]==ids[y*W+x]){h=true;break;}if(h)m2[y*W+x]=2;}
#pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){int i=y*W+x;if(!m2[i])continue;int n=m2[i]==2?extra:5;unsigned rs=(unsigned)(hsh(x+5000,y)*16777216.f)*2654435761u+x;V s{0,0,0};int id;float off=hsh(x,y);SN=n;SO=off*7.3f;
  for(int k=0;k<n;k++){SK=(k*5)%n;float u=(k+.5f)/n,v=k*.618034f+off;v-=floorf(v);s=s+smp(x+u,y+v,rs,id);}SK=-1;((V*)out)[i]=s*(1.f/n);}
}}

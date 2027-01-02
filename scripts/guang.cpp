// 每个像素都有高度 → 反推立体位置，算太阳、点灯、遮挡、光柱
#include <cmath>
#include <algorithm>
#include <cstdint>
using namespace std;typedef float F;
struct V{F a,b,z;};static V operator-(V p,V q){return{p.a-q.a,p.b-q.b,p.z-q.z};}static V operator*(V p,F k){return{p.a*k,p.b*k,p.z*k};}static V operator+(V p,V q){return{p.a+q.a,p.b+q.b,p.z+q.z};}
static F dot(V p,V q){return p.a*q.a+p.b*q.b+p.z*q.z;}static V nrm(V p){F l=sqrtf(dot(p,p))+1e-9f;return p*(1/l);}
static F RM[5]={0,0,0,0,1e9f};
extern "C" void shi(const float*r){for(int i=0;i<5;i++)RM[i]=r[i];} // 屋子范围 a0 a1 b0 b1 墙高：屋里只进窗光，屋外照常晒太阳
static int W,H;static F L,T;static const F*Z;
static F h1(int x,int y){uint32_t n=x*374761393u+y*668265263u;n=(n^(n>>13))*1274126177u;return((n^(n>>16))&0xffff)/65535.f;}
static F vn(F x,F y){int i=floorf(x),j=floorf(y);F u=x-i,v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);return (h1(i,j)*(1-u)+h1(i+1,j)*u)*(1-v)+(h1(i,j+1)*(1-u)+h1(i+1,j+1)*u)*v;}
static V wp(int x,int y,F z){F s=(y+T+z)*2,d=x+L;return{(s+d)/2,(s-d)/2,z};}
static F march(V p,V d,F len,F j,F th){ // 沿光走，看有没有东西挡
  F t=1.5f+j*2.5f;while(t<len){V q=p+d*t;int x=lroundf(q.a-q.b-L),y=lroundf((q.a+q.b)/2-q.z-T);if(x<0||y<0||x>=W||y>=H)return 1;F e=Z[y*W+x]-q.z;if(e>1.2f+t*.02f&&e<th)return 0;t+=1.6f+t*.035f;}return 1;}
// win: n 个窗 [b0,b1,z0,z1]，平面 a=wa；lit 点灯 k 个 [a,b,z,r,g,b,半径,软]
extern "C" void guang(int w,int h,F l,F t_,const F*z,const F*sun,F soft,F leaf,F wa,int nw,const F*win,int nl,const F*li,int spp,F*oS,F*oL,F*oA,F*oV,F*oN){
 W=w;H=h;L=l;T=t_;Z=z;V D=nrm({sun[0],sun[1],sun[2]});
 auto inwin=[&](V p){if(!nw)return 1.f;if(p.a<RM[0]||p.a>RM[1]||p.b<RM[2]||p.b>RM[3]||p.z>RM[4])return .30f;F k=(wa-p.a)/D.a;if(k<0)return 0.f;V q=p+D*k;for(int i=0;i<nw;i++){const F*g=win+i*4;if(q.b>g[0]&&q.b<g[1]&&q.z>g[2]&&q.z<g[3]){F u=fmodf(q.b-g[0],21.f);return u<2?0.25f:1.f;}}return 0.f;};
 #pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){int i=y*w+x;F c=z[i];V p=wp(x,y,c);
  // 朝向：取两边里更平滑的那边
  auto df=[&](int dx,int dy){int x1=min(w-1,x+dx),y1=min(h-1,y+dy),x0=max(0,x-dx),y0=max(0,y-dy);F f=z[y1*w+x1]-c,b=c-z[y0*w+x0];return fabsf(f)<fabsf(b)?f:b;};
  F zx=max(-1.f,min(1.f,df(2,0)/2)),zy=max(-1.f,min(0.f,df(0,1)));
  V n; if(zy>-.5f)n={0,0,1};else if(zx>.3f)n={0,1,0};else if(zx<-.3f)n={1,0,0};else n={.64f,.64f,.42f};
  oN[i]=n.z>.9f?0:n.b>.9f?1:n.a>.9f?2:3;
  V o=p+n*1.2f;F s=0;F nd=max(0.f,dot(n,D));if(oN[i]==3)nd=.35f+.65f*max(0.f,nd);
  if(nd>0)for(int k=0;k<spp;k++){F j=h1(x*7+k*131,y*13+k*17),a=6.2832f*h1(x+k*31,y*3+k),r=soft*sqrtf(h1(x*3+k,y+k*77));V d=nrm({D.a+r*cosf(a),D.b+r*sinf(a),D.z});F v=march(o,d,nw?140:260,j,46);if(v>0)v*=inwin(o+d*(0));s+=v;}
  s=s/spp*nd;
  if(leaf>0){F k=p.z/D.z;F u=(p.a-D.a*k)*.021f,v=(p.b-D.b*k)*.021f;F m=vn(u,v)*.6f+vn(u*2.3f+9,v*2.3f)*.4f;F g=min(1.f,max(0.f,(m-.36f)/.10f));s*=1-leaf*(1-g);}
  oS[i]=s;
  // 遮挡
  F oc=0;const int A=14;for(int k=0;k<A;k++){F a=6.2832f*(k+h1(x+5,y))/A,zz=.15f+.8f*h1(x*5+k,y*9);F q=sqrtf(1-zz*zz);V d={q*cosf(a),q*sinf(a),zz};if(dot(d,n)<0)d=d-n*(2*dot(d,n));oc+=march(o,nrm(d),34,h1(x+k,y*3),40);}oA[i]=oc/A;
  F R=0,G=0,B=0;for(int k=0;k<nl;k++){const F*g=li+k*8;V e=V{g[0],g[1],g[2]}-o;F r=sqrtf(dot(e,e));if(r>g[6])continue;V d=e*(1/r);F c_=dot(n,d);c_=oN[i]==3?.45f+.55f*max(0.f,c_):max(0.f,c_);F f=1-r/g[6];f=f*f*c_;F v=0;for(int m=0;m<3;m++){V j={(h1(x+m,y)-.5f)*g[7],(h1(x,y+m*9)-.5f)*g[7],(h1(x+m*3,y+1)-.5f)*g[7]};V e2=e+j;F r2=sqrtf(dot(e2,e2));v+=march(o,e2*(1/r2),r2-g[7]-6,h1(x+m*5,y),30);}f*=v/3;R+=f*g[3];G+=f*g[4];B+=f*g[5];}
  oL[i*3]=R;oL[i*3+1]=G;oL[i*3+2]=B;
  // 光柱：从这点往镜头这边走
  F v=0;if(nw){F j=h1(x*11,y*7);for(int k=0;k<20;k++){V q=wp(x,y,c+(k+j)*9);if(q.z<190&&q.a>RM[0]&&q.a<RM[1]&&q.b>RM[2]&&q.b<RM[3])v+=inwin(q);}}oV[i]=v/20;
 }}

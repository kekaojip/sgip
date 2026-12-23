// SDF 场景 + 真打光：直接光(面光源软影) + 一次反弹 + 体积光。输出 G-buffer 和半分辨率光照
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <algorithm>
using namespace std; typedef float F;
struct V{F x,y,z;V(F a=0):x(a),y(a),z(a){}V(F a,F b,F c):x(a),y(b),z(c){}};
static inline V operator+(V a,V b){return V(a.x+b.x,a.y+b.y,a.z+b.z);}static inline V operator-(V a,V b){return V(a.x-b.x,a.y-b.y,a.z-b.z);}static inline V operator*(V a,V b){return V(a.x*b.x,a.y*b.y,a.z*b.z);}static inline V operator*(V a,F b){return V(a.x*b,a.y*b,a.z*b);}static inline V operator*(F b,V a){return a*b;}static inline V operator/(V a,F b){return a*(1/b);}
static inline F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static inline F len(V a){return sqrtf(dot(a,a));}static inline V nrm(V a){return a/max(len(a),1e-9f);}static inline V cross(V a,V b){return V(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline F cl(F x,F a=0,F b=1){return x<a?a:x>b?b:x;}static inline F mx(F a,F b,F t){return a+(b-a)*t;}static inline V mx(V a,V b,F t){return a+(b-a)*t;}static inline F ss(F a,F b,F x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
static inline unsigned hs(unsigned x){x^=x>>16;x*=0x7feb352dU;x^=x>>15;x*=0x846ca68bU;x^=x>>16;return x;}
static inline F h3(int x,int y,int z){return (hs((unsigned)x*73856093u^(unsigned)y*19349663u^(unsigned)z*83492791u)&0xffffff)/16777216.f;}
static F ns(V p){int X=floorf(p.x),Y=floorf(p.y),Z=floorf(p.z);F u=p.x-X,v=p.y-Y,w=p.z-Z;u=u*u*(3-2*u);v=v*v*(3-2*v);w=w*w*(3-2*w);F r=0;for(int i=0;i<8;i++)r+=((i&1)?u:1-u)*((i&2)?v:1-v)*((i&4)?w:1-w)*h3(X+(i&1),Y+((i>>1)&1),Z+(i>>2));return r;}
static F fbm(V p,int o=4){F a=.5,s=0;for(int i=0;i<o;i++){s+=a*ns(p);p=V(p.y*2.03f+3.1f,p.z*2.01f+1.7f,p.x*2.02f+9.2f);a*=.5;}return s;}
struct Rng{unsigned s;F operator()(){s=s*1664525u+1013904223u;unsigned x=hs(s);return (x&0xffffff)/16777216.f;}};
static inline F box(V p,V b){V q(fabsf(p.x)-b.x,fabsf(p.y)-b.y,fabsf(p.z)-b.z);return len(V(max(q.x,0.f),max(q.y,0.f),max(q.z,0.f)))+min(max(q.x,max(q.y,q.z)),0.f);}
static inline F rbox(V p,V b,F r){return box(p,b-V(r))-r;}
static inline F cyl(V p,F r,F h){F a=sqrtf(p.x*p.x+p.z*p.z)-r,b=fabsf(p.y)-h;return min(max(a,b),0.f)+sqrtf(max(a,0.f)*max(a,0.f)+max(b,0.f)*max(b,0.f));}
static inline F cylz(V p,F r,F h){return cyl(V(p.x,p.z,p.y),r,h);}static inline F cylx(V p,F r,F h){return cyl(V(p.y,p.x,p.z),r,h);}
static inline F cap(V p,V a,V b,F r){V q=p-a,d=b-a;F h=cl(dot(q,d)/dot(d,d));return len(q-d*h)-r;}
static inline F torus(V p,F R,F r){F q=sqrtf(p.x*p.x+p.z*p.z)-R;return sqrtf(q*q+p.y*p.y)-r;}
static inline F smin(F a,F b,F k){F h=cl(.5f+.5f*(b-a)/k);return mx(b,a,h)-k*h*(1-h);}
static inline V ry(V p,F a){F c=cosf(a),s=sinf(a);return V(c*p.x+s*p.z,p.y,-s*p.x+c*p.z);}static inline V rx(V p,F a){F c=cosf(a),s=sinf(a);return V(p.x,c*p.y-s*p.z,s*p.y+c*p.z);}static inline V rz(V p,F a){F c=cosf(a),s=sinf(a);return V(c*p.x-s*p.y,s*p.x+c*p.y,p.z);}
static inline F rep(F x,F c){return x-c*roundf(x/c);}static inline F repl(F x,F c,int n){return x-c*cl(roundf(x/c),-n,n);}
struct H{F d;int m;};static inline H U(H a,H b){return a.d<b.d?a:b;}static inline H U(H a,F d,int m){return a.d<d?a:H{d,m};}
struct L{V p;F r;V c;};                       // 球形面光：位置 半径 亮度
struct Mat{V a;F spec,rough;V e;};            // 颜色 高光 粗糙 自发光

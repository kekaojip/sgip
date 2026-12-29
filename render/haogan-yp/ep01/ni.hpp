#pragma once
// 软陶工具箱：用距离场捏形体，再转成光滑网格。没有描边，颜色和花纹直接画在表面。
#include "historia.hpp"
typedef function<double(V3)> Fd;
inline double cone_(V3 p,V3 a,V3 b,double ra,double rb){V3 u=b-a,w=p-a;double h=limita(ponto(w,u)/max(1e-9,ponto(u,u)),0.,1.);return tam(w-u*h)-(ra+(rb-ra)*h);}
inline double ell(V3 p,V3 c,V3 r){V3 q=p-c;V3 a{q.x/r.x,q.y/r.y,q.z/r.z},b{a.x/r.x,a.y/r.y,a.z/r.z};double k0=tam(a),k1=tam(b);return k1<1e-9?-min(r.x,min(r.y,r.z)):k0*(k0-1)/k1;}
inline double uniao(double a,double b,double k){double h=max(k-fabs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
inline double corte(double a,double b,double k){return -uniao(-a,-b,k);}
inline double sst(double a,double b,double x){double t=limita((x-a)/(b-a),0.,1.);return t*t*(3-2*t);}
inline F3 mixf(F3 a,F3 b,double t){return a+(b-a)*float(limita(t,0.,1.));}
typedef function<void(Aqui&)> Pin;
inline Tinta mat_(const string&c,double rug,Pin f){auto t=mat(c,{.rug=rug,.emi=.02,.esp=.08,.classe=LISA});t->pinta=f;return t;}
inline float ru_(F3 p,F3*g=nullptr){return Bloco::o().em(p,g);}
inline F3 natural(F3 c,double k=.24,double d=.80){float l=claro(c);return mixf(c,F3(l*1.05f,l,l*.92f),k)*float(d);}
/// rug>=.85 当布料：加纤维起伏和深浅，不再像塑料
inline Tinta clay(const string&c,Pin f=nullptr,double rug=.78,double esp=.16,double emi=.05){auto t=mat(c,{.rug=rug,.emi=emi,.esp=esp,.classe=LISA});if(rug>=.85&&rug<.985){t->pinta=[f](Aqui&h){if(f)f(h);F3 g1,g2;float a=ru_(h.p*7.f,&g1),b=ru_(h.p*38.f,&g2);float k=(.80f+.40f*a)*(.90f+.20f*b);h.cor=h.cor*k;h.emi=h.emi*k;h.rampa+=g1*(7*.0050f)+g2*(38*.0009f);};}else if(f)t->pinta=f;return t;}
/// 距离场 -> 网格（surface nets），st 是格子大小
inline No* molda(Mundo&m,Fd f,V3 a,V3 b,Tinta t,No*pai=nullptr,double st=.011,double px=0){
 int X=int((b.x-a.x)/st)+2,Y=int((b.y-a.y)/st)+2,Z=int((b.z-a.z)/st)+2;vector<float>g(size_t(X)*Y*Z);auto id=[&](int x,int y,int z){return (size_t(z)*Y+y)*X+x;};
 paralelo(Z,[&](int z){for(int y=0;y<Y;y++)for(int x=0;x<X;x++)g[id(x,y,z)]=float(f(a+V3(x*st,y*st,z*st)));},4);
 vector<int>ix(g.size(),-1);vector<V3>V;vector<Face>F;
 for(int z=0;z<Z-1;z++)for(int y=0;y<Y-1;y++)for(int x=0;x<X-1;x++){float c[8];int s=0;for(int i=0;i<8;i++){c[i]=g[id(x+(i&1),y+(i>>1&1),z+(i>>2))];s+=c[i]<0;}if(!s||s==8)continue;V3 q;int n=0;for(int i=0;i<8;i++)for(int e:{1,2,4})if(!(i&e)){int j=i|e;if((c[i]<0)!=(c[j]<0)){double t=c[i]/(c[i]-c[j]);V3 A(i&1,i>>1&1,i>>2),B(j&1,j>>1&1,j>>2);q+=A+(B-A)*t;n++;}}
  V3 p=a+(V3(x,y,z)+q*(1./n))*st;for(int k=0;k<2;k++){double h=.002,d=f(p);V3 gr{f(p+V3(h,0,0))-f(p-V3(h,0,0)),f(p+V3(0,h,0))-f(p-V3(0,h,0)),f(p+V3(0,0,h))-f(p-V3(0,0,h))};double l=tam(gr)/(2*h);if(l<.2)break;p=p-uni(gr)*limita(d/l,-st*.5,st*.5);}
  ix[id(x,y,z)]=int(V.size());V.push_back(p);}
 for(int z=1;z<Z-1;z++)for(int y=1;y<Y-1;y++)for(int x=1;x<X-1;x++){bool s=g[id(x,y,z)]<0;auto q=[&](bool o,int A,int B,int C,int D){if(A<0||B<0||C<0||D<0)return;if(o)F.push_back({A,B,C,D});else F.push_back({D,C,B,A});};
  if(s!=(g[id(x+1,y,z)]<0))q(s,ix[id(x,y-1,z-1)],ix[id(x,y,z-1)],ix[id(x,y,z)],ix[id(x,y-1,z)]);
  if(s!=(g[id(x,y+1,z)]<0))q(s,ix[id(x-1,y,z-1)],ix[id(x-1,y,z)],ix[id(x,y,z)],ix[id(x,y,z-1)]);
  if(s!=(g[id(x,y,z+1)]<0))q(s,ix[id(x-1,y-1,z)],ix[id(x,y-1,z)],ix[id(x,y,z)],ix[id(x-1,y,z)]);}
 return m.malha(V,F,t,{.pai=pai,.liso=1,.contorno=px});}
/// 圆角方块，边缘圆润，略带手工的歪
inline No* bloco(Mundo&m,V3 c,V3 d,double r,Tinta t,No*pai=nullptr,V3 giro={},double torto=.0){
 r*=.42;if(torto==0)torto=.0035;V3 h=d*.5;r=min(r,min(h.x,min(h.y,h.z))*.98);auto ax=[&](double H){vector<double>v;double in=H-r;for(double k:{0.,.12,.35,.65})v.push_back(-H+r*k);for(int i=0;i<=8;i++)v.push_back(-in+2*in*i/8.);for(double k:{.65,.35,.12,0.})v.push_back(H-r*k);return v;};
 vector<double>S[3]={ax(h.x),ax(h.y),ax(h.z)};vector<V3>V;vector<Face>F;double sd=c.x*3.1+c.y*1.7+c.z*2.3;
 for(int k=0;k<3;k++)for(int s:{-1,1}){int u=(k+1)%3,v=(k+2)%3,b0=int(V.size()),n=int(S[u].size()),w=int(S[v].size());for(int j=0;j<w;j++)for(int i=0;i<n;i++){V3 q;q[k]=s*h[k];q[u]=S[u][i];q[v]=S[v][j];V3 in{limita(q.x,-h.x+r,h.x-r),limita(q.y,-h.y+r,h.y-r),limita(q.z,-h.z+r,h.z-r)};V3 p=in+uni(q-in)*r;if(torto>0){p.x+=torto*sin(p.z*2.1+p.y*1.3+sd);p.y+=torto*sin(p.x*1.9+p.z*1.5+sd*2);p.z+=torto*sin(p.x*1.6+p.y*2.2+sd*3);}V.push_back(p);
  if(i&&j){int e=b0+j*n+i;if(s>0)F.push_back({e-n-1,e-n,e,e-1});else F.push_back({e-1,e,e-n,e-n-1});}}}
 No*o=m.malha(V,F,t,{.pai=pai,.liso=1});o->l=lugar(c,giro);return o;}
/// 写实旧木头：纤维、裂纹、深浅、起伏。ax 是木纹方向
inline void lenho(Aqui&h,F3 p,F3 b,int ax,float s,float forca=1){int u=ax==0?1:0,v=ax==2?1:2;auto P=[&](float a,float c,float o){F3 q;q[0]=p[ax]*a+s*37+o;q[1]=p[u]*c+s*11;q[2]=p[v]*c+o;return q;};F3 g1,g2,g3;float n1=ru_(P(.55f,7.5f,0),&g1),n2=ru_(P(1.7f,42.f,5),&g2),n3=ru_(p*.8f+F3(s*9,0,0),&g3);
 float an=n1*9;an-=std::floor(an);float ring=float(sst(0,.35,an)*sst(0,.12,1-an));float fis=float(sst(.34,.24,n2));float t=(.62f+.62f*n1)*(.78f+.40f*n2)*(.70f+.60f*n3)*(.80f+.20f*ring)*(1-.55f*fis);
 F3 c=b*t;float l=claro(c);c=mixf(c,F3(l*1.02f,l*1.0f,l*.97f),.30*sst(.52,.75,n2));h.cor=mixf(h.cor,c,forca);h.emi=h.cor*.02f;h.rug=limita(.50f+.5f*(.6f-n1)+.25f*fis,.28f,.95f);h.esp=.32f;
 F3 r;r[ax]=(g1.x*.55f*.003f+g2.x*1.7f*.0011f);r[u]=(g1.y*7.5f*.0030f+g2.y*42.f*.0010f);r[v]=(g1.z*7.5f*.0030f+g2.z*42.f*.0010f);h.rampa+=r*forca;}
inline Tinta wood(const string&c,int ax=0,double k=1){(void)k;F3 b=natural(lin(c),.20,.86);return clay(c,[=](Aqui&h){lenho(h,h.p,b,ax,h.sorte);},.6,.3,.02);}
/// 漆过的木头：有光泽，漆面旧、边角磨花
inline Tinta laca(const string&c,int ax=1){F3 b=lin(c),w=natural(lin("#7A4C34"),.2,.8);return clay(c,[=](Aqui&h){F3 g;float n=ru_(h.p*2.2f+F3(h.sorte*9,0,0),&g),q=ru_(h.p*13.f);F3 c0=h.cor;lenho(h,h.p,w,ax,h.sorte);F3 ve=h.cor;float gas=float(sst(.66,.74,n*.72f+q*.34f));F3 la=b*(.72f+.50f*n)*(.92f+.16f*q);h.cor=mixf(la,ve,gas*.85);h.rampa=h.rampa*(.25f+.75f*gas);h.rug=.24f+.40f*gas+.16f*q;h.esp=.55f;h.emi=h.cor*.02f;(void)c0;},.3,.55,.02);}
/// 石头、夯土、灰墙：颗粒、水渍、坑洼
inline Tinta soft(const string&c,const string&d,double esc=1,double rug=.92){F3 a=natural(lin(c)),b=natural(lin(d));float e=float(esc);return mat_(c,rug,[=](Aqui&h){F3 g1,g2,g3;F3 m=F3(h.mundo);float n=ru_(m*e+F3(h.sorte*9,0,0),&g1),q=ru_(m*(e*6),&g2),z=ru_(m*(e*31),&g3);F3 k=mixf(a,b,sst(.25,.75,n));k=k*(.62f+.76f*q)*(.82f+.36f*z);h.cor=k;h.emi=k*.02f;h.rug=.95f;h.rampa+=g1*(e*.012f)+g2*(e*6*.005f)+g3*(e*31*.0011f);});}

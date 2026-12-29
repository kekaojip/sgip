#pragma once
#include "ren.hpp"
#include "ator.hpp"
// ================= 身体层 =================
// 角色函数只写“什么时候想变成什么样”，这里接上动作引擎的弹簧（ator.hpp 的 mola 同一条公式）：
// 先往回收再出去、冲过头弹回来、各关节快慢不一；手带着肩膀转、腰会弯、头发腰带衣摆自己甩；没戏时换重心、看两眼。
// 做法：把角色函数往前倒 1.6 秒连着问一遍姿势（问到 gente 就抛出来，不画），拿这串姿势过弹簧，再用结果画当前这一刻。
struct Cap_{Ato a;Quem q;bool hua;};
struct Ctx_{function<void(Mundo&,double,V3)> f;double t=0,t0=0;V3 P;int sem=0;bool on=false,rec=false,hua=false;};
inline Ctx_& CT_(){static thread_local Ctx_ c;return c;}
inline Serie tan_(const Serie&X,double f,double z,double r){double w=2*PI*f,k1=z/(PI*f),k2=1/(w*w),k3=r*z/w,T=1/200.,y=X[0],v=0;Serie Y{y};for(size_t i=1;i<X.size();i++){double a=X[i-1],b=X[i],d=(b-a)*50;for(int s=0;s<4;s++){double x=a+(b-a)*(s+1)/4;y+=T*v;v+=T*(x+k3*d-y-k1*v)/k2;}Y.push_back(y);}return Y;}
inline double sj_(int a,int b){unsigned h=unsigned(a)*73856093u^unsigned(b)*19349663u;h^=h>>13;h*=1274126177u;h^=h>>16;return (h%20001)/10000.-1;} // -1 到 1，固定的随机
inline Ren& gente(Mundo&m,Quem q,Ato a,Xiang x={}){
 auto k=Ren::tipo(q);if(a.pel<0)a.pel=k.pel;
 if(a.hL.x>90)a.hL=q==NI?V3(-.215,-.02,.640):q==ZHOU?V3(-.19,-.12,.62):V3(-.22,-.03,.72);if(a.hR.x>90)a.hR=q==NI?V3(.215,-.02,.640):q==ZHOU?V3(.19,-.12,.62):V3(.22,-.03,.72);
 auto&C=CT_();if(C.rec)throw Cap_{a,q,C.hua};if(!C.on)return gente0_(m,q,a,x);
 const double H=50;double t=C.t;int n1=int(std::lround(t*H)),n0=max(int(std::ceil(C.t0*H-1e-6)),n1-80);vector<Cap_> K;C.rec=true;for(int i=n0;i<=n1;i++){C.hua=false;try{C.f(m,i/H,C.P);}catch(Cap_&c){K.push_back(c);}}C.rec=false;if(K.empty())K.push_back({a,q,false});
 int n=int(K.size());enum{PEL,LEAN,SIDE,TW,YAW,CX,CY,CZ,LX,LY,LZ,RX,RY,RZ,PX,OX,OY,NC};vector<Serie> S(NC);Serie hx,hy,bx;int sm=C.sem;bool gui=q==LU&&x.pi=="#EDE3DC";double Tb=1.05+.28*(sj_(sm,3)+1),fb=2*(sj_(sm,5)+1);
 for(int i=0;i<n;i++){const Ato&b=K[i].a;double s=(n0+i)/H;double yan=gui?.55:(b.suor||b.olho==PASMO)?.75:1; // gui：伥鬼，越静越瘆人
  double di=tam(b.hL-b.hR);bool heli=di<.46&&b.hL.y<-.2;double g=yan*(heli?1.15:1.9);bool xiao=b.boca==RIRA&&b.olho==RISO;bool zou=fabs(b.fL.x)<90&&fabs(b.fL.y-b.fR.y)>.02&&b.pel>k.pel*.8;if(zou)g*=.5;
  int j=int(std::floor((s+fb)/Tb));auto B=[&](int c){return sj_(sm*31+c,j);};int j2=int(std::floor((s+fb*1.7)/(Tb*1.6)));auto B2=[&](int c){return sj_(sm*31+c,j2);};
  double si=2.6*g*B2(1)+1.5*yan*sin(s*1.9+fb),li=1.7*g*B2(2)+1.4*yan*sin(s*2.4+fb),px=.013*g*B2(1);
  double lean=b.lean+li,side=b.side+si,cx=b.cab.x+3.2*g*B(3)-.45*li,cy=b.cab.y+8.*g*B(4),cz=b.cab.z+4.6*g*B(5)-.35*si;V3 L=b.hL,R=b.hR;
  if(K[i].hua){cx+=5.*sin(s*9.3+fb)+2.*sin(s*14.5+1);lean+=3.2*sin(s*5.1);side+=3.4*sin(s*3.9+fb);cy+=7*sin(s*3.3);cz+=4*sin(s*4.4+fb);if(!heli){R.z+=.050*sin(s*8.1);R.x+=.030*sin(s*5.7);R.y-=.025*sin(s*6.6);L.z+=.030*sin(s*6.3+2);}}
  double pl=b.pel;if(xiao&&!zou){double w=std::pow(.5+.5*sin(s*1.7+fb),1.5);lean+=2.6*w*sin(s*13.);cx-=3.*w*sin(s*13.+.6);pl+=.009*w*sin(s*13.+.3);L.z+=.012*w*sin(s*13.-.5);R.z+=.012*w*sin(s*13.-.5);} // 笑得身子一颠一颠
  if(!heli&&yan>.9&&!zou){double u=(s+fb)/Tb-j,e=u<.42?sin(PI*u/.42):0;e*=(b.hL.z>.80||b.hR.z>.80)?.35:1;if(B(8)>.05){double w=(.5+.5*fabs(B(9)))*e;if(B(10)>0)R=R+V3(.045,-.055,.095)*w;else L=L+V3(-.045,-.055,.095)*w;side+=(B(10)>0?-1:1)*2.4*w;}} // 没戏的时候手也有点小动作
  double hc=-(b.hL.y+b.hR.y)/2-.16;lean+=limita(hc*26,-6.,9.);side+=limita((b.hL.x+b.hR.x)*15,-6.,6.)-limita((b.hR.z-b.hL.z)*11,-6.,6.);double tw=limita((b.hR.y-b.hL.y)*72,-24.,24.);
  if(zou){side+=(b.fR.y-b.fL.y)*11;px+=.016*limita((b.fL.z-b.fR.z)/.10,-1.,1.);cx-=1.2*fabs(b.fL.y-b.fR.y)/.2;}
  for(V3*h:{&L,&R}){double u=h->z-b.pel;h->x+=px*.8+rad(si)*u*.8;h->y-=rad(li)*u*.8;}
  double v[NC]={pl,lean,side,tw,b.yaw,cx,cy,cz,L.x,L.y,L.z,R.x,R.y,R.z,px,b.olhar.x+(b.olho==NORM?.9*yan*B(6):0),b.olhar.y+(b.olho==NORM?.5*yan*B(7):0)};for(int c=0;c<NC;c++)S[c].push_back(v[c]);}
 Ato&T0=K[n-1].a;V3 hl0=T0.hL,hr0=T0.hR;static const double P[NC][3]={{3.1,.44,-.6},{2.5,.48,-.8},{2.3,.46,-.7},{2.7,.50,-.6},{2.3,.60,-.5},{2.9,.47,-.6},{2.6,.52,-.5},{2.4,.45,-.5},{3.9,.52,-.7},{3.9,.52,-.7},{3.9,.50,-.7},{3.7,.50,-.7},{3.7,.50,-.7},{3.7,.48,-.7},{2.0,.55,-.3},{6.,.8,0},{6.,.8,0}};
 vector<Serie> Y(NC);for(int c=0;c<NC;c++)Y[c]=tan_(S[c],P[c][0],P[c][1],P[c][2]);auto E=[&](int c){return Y[c].back();};
 // 胸口比胯慢半拍，差出来的就是腰的弯
 double ls=tan_(Y[LEAN],1.9,.5,0).back(),ss=tan_(Y[SIDE],1.8,.45,0).back(),L_=E(LEAN),S_i=E(SIDE);
 a.pel=E(PEL);a.lean=L_*.72;a.side=S_i*.62;a.dby=limita(L_*.28+(ls-L_)*.9,-9.,9.);a.dbx=limita(S_i*.38+(ss-S_i)*.9,-9.,9.);a.tw=E(TW);a.yaw=E(YAW);a.cab={E(CX),E(CY),E(CZ)};a.hL={E(LX),min(E(LY),hl0.y+.09),E(LZ)};a.hR={E(RX),min(E(RY),hr0.y+.09),E(RZ)};a.px=E(PX);a.olhar={E(OX),E(OY)};
 V3 dL=a.hL-hl0,dR=a.hR-hr0;if(tam(hl0-hr0)<.46&&hl0.y<-.2){V3 d=(dL+dR)*.5;a.hL=hl0+d;a.hR=hr0+d;dL=dR=d;} // 两手捧一样东西，一起走
 double ve=n>3?(Y[PEL][n-1]-Y[PEL][n-3])*H/2:0;a.sq=limita(ve*.075,-.055,.07);
 for(int i=0;i<n;i++){hx.push_back(Y[PX][i]+k.tl*rad(Y[SIDE][i])+.26*rad(Y[YAW][i]+Y[CY][i])+.20*rad(Y[CZ][i]));hy.push_back(-k.tl*rad(Y[LEAN][i])-.25*rad(Y[CX][i])+.5*Y[PEL][i]);bx.push_back(Y[PX][i]+.16*rad(Y[YAW][i]+Y[TW][i])+.05*rad(Y[SIDE][i]));}
 auto lag=[&](const Serie&X,double f,double z,double g,double M){return limita((tan_(X,f,z,0).back()-X.back())*g,-M,M);};
 a.fx=lag(hx,1.7,.26,1.5,.075);a.fy=lag(hy,1.8,.28,1.4,.070);a.qx=lag(bx,1.6,.25,2.2,.075);a.qy=lag(hy,1.6,.30,.8,.05);
 Ren&r=gente0_(m,q,a,x);No*g=r.r;r.rb=g;r.rL=m.vazio(dL,g);r.r=m.vazio(dR,g);return r;}

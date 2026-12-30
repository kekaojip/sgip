#pragma once
#include "ren.hpp"
#include "ator.hpp"
#include "zhenren.hpp"
struct Lu_{vector<array<double,6>> p;vector<array<double,2>> di;}; // 第 6 个数是人站的高度；di 是地形：从多远开始、地面多高
inline map<string,Lu_>& LUJING_(){static map<string,Lu_> m;return m;} // 路线：每帧 横 远 大小 视线坡度 视线横斜
#include "lujing.hpp"
// ================= 身体层 =================
// 角色函数写“什么时候想变成什么样”，这里负责变得像真人：
// 1 关节过弹簧，先后有别。2 站着、说话、坐着、笑、害怕时，身子和手叠上真人动捕的起伏（zhenren.hpp），不用随机数。
// 3 头稳住：不跟着身子晃，也没有随机转头，只在角色函数让他看哪时转，眼睛先到头后到。4 表情照 BIAO_ 那张表，情绪变了才换，换的时候眨一下眼。
struct Cap_{Ato a;Quem q;bool hua;};
struct Ctx_{function<void(Mundo&,double,V3)> f;double t=0,t0=0,el=.05;V3 P;int sem=0;string ming,seco;bool on=false,rec=false,hua=false;};
inline Ctx_& CT_(){static thread_local Ctx_ c;return c;}
inline Serie tan_(const Serie&X,double f,double z,double r){double w=2*PI*f,k1=z/(PI*f),k2=1/(w*w),k3=r*z/w,T=1/200.,y=X[0],v=0;Serie Y{y};for(size_t i=1;i<X.size();i++){double a=X[i-1],b=X[i],d=(b-a)*50;for(int s=0;s<4;s++){double x=a+(b-a)*(s+1)/4;y+=T*v;v+=T*(x+k3*d-y-k1*v)/k2;}Y.push_back(y);}return Y;}
inline double sj_(int a,int b){unsigned h=unsigned(a)*73856093u^unsigned(b)*19349663u;h^=h>>13;h*=1274126177u;h^=h>>16;return (h%20001)/10000.-1;} // -1 到 1，固定的随机
// 表情库：眼 嘴 眉头 眉梢 左右眉高低差。对应引擎的 20 个表情，用我们小人自己的眼嘴眉拼
struct Lian_{int olho,boca;double b1,b2,bs;};
inline const Lian_& lian_(const string&n){static const map<string,Lian_> M{{"平静",{NORM,PING,.004,0,0}},{"微笑",{NORM,SORR,.009,.001,0}},{"开心",{RISO,RIRA,.012,.008,0}},{"笑眼",{RISO,SORR,.006,.004,0}},{"得意",{NORM,SORR,.004,.004,.010}},{"惊喜",{PASMO,RIRA,.022,.016,0}},{"吓到",{PASMO,O_,.024,.014,0}},{"害怕",{PASMO,TORTA,.022,-.010,0}},{"假笑",{PASMO,SORR,.022,-.008,0}},{"疑惑",{NORM,PING,.002,.002,.013}},{"担心",{NORM,RETA,.014,-.008,0}},{"难受",{MEIO,TORTA,.024,-.012,0}},{"失望",{MEIO,RETA,.022,-.014,0}},{"专注",{NORM,PING,-.006,.002,0}},{"生气",{NORM,RETA,-.018,.008,0}},{"睡着",{BI,PING,0,-.004,0}},{"喝汤",{BI,O_,.006,0,0}}};auto i=M.find(n);if(i==M.end())erro("没有这个表情 "+n);return i->second;}
typedef vector<pair<double,string>> Bq_;inline map<string,Bq_>& BIAO_(){static map<string,Bq_> m;return m;} // 角色 → {镜内秒, 表情}，renwu.hpp 里填
template<int N>inline double qu_(const short(&X)[N][11],double s,int c){double x=fmod(s*25,N-0.);if(x<0)x+=N;int i=int(x);double f=x-i;return (X[i%N][c]*(1-f)+X[(i+1)%N][c]*f)/10.;}
inline Ren& gente(Mundo&m,Quem q,Ato a,Xiang x={}){
 auto k=Ren::tipo(q);if(a.pel<0)a.pel=k.pel;
 if(a.hL.x>90)a.hL=q==NI?V3(-.215,-.02,.640):q==ZHOU?V3(-.19,-.12,.62):V3(-.22,-.03,.72);if(a.hR.x>90)a.hR=q==NI?V3(.215,-.02,.640):q==ZHOU?V3(.19,-.12,.62):V3(.22,-.03,.72);
 auto&C=CT_();if(C.rec)throw Cap_{a,q,C.hua};if(!C.on)return gente0_(m,q,a,x);bool hua=C.hua;
 const double H=50;double t=C.t;int n1=int(std::lround(t*H)),n0=max(int(std::ceil(C.t0*H-1e-6)),n1-90);vector<Cap_> K;C.rec=true;for(int i=n0;i<=n1;i++){C.hua=false;try{C.f(m,i/H,C.P);}catch(Cap_&c){K.push_back(c);}}C.rec=false;if(K.empty())K.push_back({a,q,false});
 int n=int(K.size());enum{PEL,LEAN,SIDE,TW,YAW,CX,CY,CZ,LX,LY,LZ,RX,RY,RZ,PX,OX,OY,NC};vector<Serie> S(NC);Serie hx,hy,bx;int sm=C.sem;bool gui=q==LU&&x.pi=="#EDE3DC";double fb=7.3*(sj_(sm,5)+1.2),ar=k.l1+k.l2;
 for(int i=0;i<n;i++){const Ato&b=K[i].a;double s=(n0+i)/H,ts=s+fb;bool xiao=b.boca==RIRA&&b.olho==RISO,pa=b.olho==PASMO||b.suor,zuo=b.pel<k.pel*.62,zou=b.zb>.05;
  double di=tam(b.hL-b.hR);bool heli=di<.46&&b.hL.y<-.2;
  double gs=gui?.35:1,g1=zou?.30:1; // 走路已经有真人步态，只叠一点
  double D[11];for(int c=0;c<11;c++){double v=zuo?qu_(REN_ZUO,ts,c)*(c==2?.45:.8):qu_(REN_DENG,ts,c)*(c==0?.50:c<3?.8:.45);if(K[i].hua)v=v*.35+(sm&1?qu_(REN_SHUO,ts,c)*(c<3?1.5:.62):qu_(REN_SHUO2,ts,c)*(c<3?.75:.50));else if(xiao)v=v*.4+qu_(REN_XIAO,ts,c)*(c==0?.32:c<3?.5:.22);else if(pa)v=v*.4+qu_(REN_PA,ts,c)*.6;D[c]=v*gs*g1;}
  double hand=heli?.0:1;V3 dL=V3(D[5],D[6],D[7])*(ar/100),dR=V3(D[8],D[9],D[10])*(ar/100);
  auto jie=[&](V3 h,V3 d){double lift=limita((h.z-b.pel-.12)/.25,0.,1.);d=d*(zuo?.55:1)*(1-.35*lift);double M=.085;double L=tam(d);return L>1e-6?d*(M*std::tanh(L/M)/L):d;}; // 手举着东西时少动
  V3 L=b.hL+jie(b.hL,dL)*hand,R=b.hR+jie(b.hR,dR)*hand;if(heli){V3 d=(jie(b.hL,dL)+jie(b.hR,dR))*.22;L=L+d;R=R+d;}
  double li=D[0]*.45,px=b.px+D[3]*.0032*(zuo?0:1),pl=b.pel+D[4]*.004;double si=-(px*57.3/k.tl)*.92+D[1]*.12; // 头稳在中间：胯往哪边挪，腰就往回弯，头不跟着走
  double lean=b.lean+li,side=b.side+si;
  double hc=-(b.hL.y+b.hR.y)/2-.16;if(!zou){lean+=limita(hc*22,-5.,8.);side+=limita((b.hL.x+b.hR.x)*12,-5.,5.);}double tw=b.tw+D[2]+limita((b.hR.y-b.hL.y)*(zou?12:60),-20.,20.);
  for(V3*h:{&L,&R}){double u=h->z-b.pel;h->x+=(px-b.px)*.8+rad(si)*u*.8;h->y-=rad(li)*u*.8;}
  double v[NC]={pl,lean,side,tw,b.yaw,b.cab.x,b.cab.y*.85,b.cab.z,L.x,L.y,L.z,R.x,R.y,R.z,px,b.olhar.x,b.olhar.y};for(int c=0;c<NC;c++)S[c].push_back(v[c]);}
 Ato&T0=K[n-1].a;V3 hl0=T0.hL,hr0=T0.hR;static const double P[NC][3]={{3.2,.62,-.35},{2.3,.62,-.40},{2.2,.64,-.30},{2.5,.62,-.35},{2.0,.80,0},{2.1,1.0,0},{2.0,1.0,0},{1.8,1.0,0},{3.6,.60,-.40},{3.6,.60,-.40},{3.6,.58,-.40},{3.4,.60,-.40},{3.4,.60,-.40},{3.4,.58,-.40},{3.0,.75,0},{7.,1.,0},{7.,1.,0}};
 vector<Serie> Y(NC);bool zou=T0.zb>.05;for(int c=0;c<NC;c++){double f=P[c][0];if(zou&&(c<=TW||c==PX||(c>=LX&&c<=RZ)))f=max(f,6.);Y[c]=tan_(S[c],f,zou&&c<=TW?.8:P[c][1],zou?0:P[c][2]);}auto E=[&](int c){return Y[c].back();};
 // 胸口比胯慢半拍，差出来的就是腰的弯
 double ls=tan_(Y[LEAN],2.0,.65,0).back(),ss=tan_(Y[SIDE],1.9,.62,0).back(),L_=E(LEAN),S_i=E(SIDE);if(zou){ls=L_+(ls-L_)*.3;ss=S_i;} // 走路时腰的往回弯不能慢半拍，不然头又被带走
 a.pel=E(PEL);a.lean=L_*.72;a.side=S_i*.62;a.dby=limita(L_*.28+(ls-L_)*.8,-9.,9.);a.dbx=limita(S_i*.38+(ss-S_i)*.8,-9.,9.);a.tw=E(TW);a.yaw=E(YAW);a.cab={E(CX),E(CY),E(CZ)};a.hL={E(LX),min(E(LY),hl0.y+.09),E(LZ)};a.hR={E(RX),min(E(RY),hr0.y+.09),E(RZ)};a.px=E(PX);
 double xian=limita((S[CY].back()+S[YAW].back()-E(CY)-E(YAW))/26.,-1.,1.);a.olhar={limita(E(OX)+xian,-1.,1.),E(OY)}; // 眼睛先到，头后到
 V3 dL=a.hL-hl0,dR=a.hR-hr0;if(tam(hl0-hr0)<.46&&hl0.y<-.2){V3 d=(dL+dR)*.5;a.hL=hl0+d;a.hR=hr0+d;dL=dR=d;} // 两手捧一样东西，一起走
 double ve=n>3?(Y[PEL][n-1]-Y[PEL][n-3])*H/2:0;a.sq=zou?0:limita(ve*.045,-.035,.04);
 for(int i=0;i<n;i++){hx.push_back(Y[PX][i]+k.tl*rad(Y[SIDE][i])*.7+.26*rad(Y[YAW][i]+Y[CY][i])+.20*rad(Y[CZ][i]));hy.push_back(-k.tl*rad(Y[LEAN][i])-.25*rad(Y[CX][i])+.5*Y[PEL][i]);bx.push_back(Y[PX][i]+.16*rad(Y[YAW][i]+Y[TW][i])+.05*rad(Y[SIDE][i]));}
 auto lag=[&](const Serie&X,double f,double z,double g,double M){return limita((tan_(X,f,z,0).back()-X.back())*g,-M,M);};
 a.fx=lag(hx,1.7,.50,1.2,.06);a.fy=lag(hy,1.8,.50,1.1,.05);a.qx=lag(bx,1.6,.45,1.9,.065);a.qy=lag(hy,1.6,.45,.7,.045);
 // 脚：世界方向换回身子方向，再补上镜头透视，让画面里的脚正好压在地面那个点上
 if(a.lu){const Lu_&R=LUJING_().at(C.ming);double f=limita((t-C.t0)*25,0.,R.p.size()-1.);int i=min(int(f),int(R.p.size())-2);auto at=[&](int c){return R.p[i][c]+(R.p[i+1][c]-R.p[i][c])*(f-i);};double ta=at(3),tb=at(4),y=rad(a.yaw),gh=x.gao*x.pang;
  for(V3*F:{&a.fL,&a.fR}){double X=F->x-F->y*tb,Y=F->y,up=F->z+Y*(ta-sin(C.el))/std::cos(C.el);F->x=(X*std::cos(y)+Y*sin(y))/gh;F->y=(-X*sin(y)+Y*std::cos(y))/gh;F->z=up/x.gao;}
  double M=2*(k.pel-.085)*.503*.985;for(V3 F:{a.fL,a.fR}){double d=hypot(F.x-a.px,F.y+.015);a.pel=min(a.pel,F.z+.105+sqrt(max(.02,M*M-d*d)));}} // 腿够不着就把胯放低，不拖脚
 // ---- 脸
 auto bi=BIAO_().find(C.ming);double qs=t-C.t0,dq=9;Lian_ l{a.olho,a.boca,a.b1,a.b2,0},l0=l;
 if(bi!=BIAO_().end()){auto&B=bi->second;for(size_t i=0;i<B.size();i++)if(qs>=B[i].first-1e-6){l0=i?lian_(B[i-1].second):lian_(B[i].second);l=lian_(B[i].second);dq=i?qs-B[i].first:9;}}
 else for(int i=n-1;i>0;i--){const Ato&u=K[i-1].a,&v=K[i].a;if(u.olho!=v.olho||u.boca!=v.boca){if(!K[i].hua||u.olho!=v.olho){dq=(n-1-i)/H;l0={u.olho,u.boca,u.b1,u.b2,0};}break;}}
 double w=limita(dq/.20,0.,1.);w=w*w*(3-2*w);a.olho=l.olho;a.boca=l.boca;a.b1=l0.b1+(l.b1-l0.b1)*w;a.b2=l0.b2+(l.b2-l0.b2)*w;a.bs=l0.bs+(l.bs-l0.bs)*w;
 if(dq<.10&&l0.olho!=l.olho&&l.olho!=PASMO)a.olho=BI; // 换表情时眨一下；吓到是直接睁大
 {double T=3.1+.9*(sj_(sm,9)+1),z=fmod(t+fb,T);if(z<.12&&(a.olho==NORM||a.olho==PASMO||a.olho==MEIO)&&dq>.6&&!gui)a.olho=BI;}
 if(hua){double y=t*4.3+fb,e=sin(PI*(y-floor(y)));double r=.55+.45*sj_(sm+77,int(floor(y)));bool ting=sj_(sm+5,int(floor(y/7)))>.2&&fmod(y,7.)>5.;a.abre=ting?0:e*r;} // 一个字一开一合，一句里偶尔停一下
 if(!C.seco.empty()){FILE*f=fopen(C.seco.c_str(),"a");fprintf(f,"%s %.3f %.4f %.3f %.3f %.3f %.3f %.3f %.3f %.3f %.4f %.4f %.4f %.4f %.4f %.4f %.4f %d %d %.2f %.4f %.4f %.4f\n",C.ming.c_str(),t,a.pel,a.lean,a.side,a.tw,a.yaw,a.cab.x,a.cab.y,a.cab.z,a.px,a.hL.x,a.hL.y,a.hL.z,a.hR.x,a.hR.y,a.hR.z,a.olho,a.boca,a.abre,a.fL.y,a.fL.z,a.fR.y);fclose(f);throw Cap_{a,q,hua};}
 Ren&r=gente0_(m,q,a,x);No*g=r.r;r.rb=g;r.rL=m.vazio(dL,g);r.r=m.vazio(dR,g);return r;}

#pragma once
#include "huodong.hpp"
#include <set>
#include <sstream>
// 让人物动起来的工具。每个角色是时间的函数：给一个秒数，画出那一刻的姿势。
typedef vector<pair<double,double>> Q1;typedef vector<pair<double,V3>> Q3;
inline double suv_(double u){u=limita(u,0.,1.);return u*u*(3-2*u);}
/// 关键点之间平滑过渡：kk(t,Q1{{0,0},{.5,30}})，V3 用 Q3
inline double kk(double t,const Q1&k){if(t<=k[0].first)return k[0].second;for(size_t i=1;i<k.size();i++)if(t<k[i].first)return k[i-1].second+(k[i].second-k[i-1].second)*suv_((t-k[i-1].first)/(k[i].first-k[i-1].first));return k.back().second;}
inline V3 kk(double t,const Q3&k){if(t<=k[0].first)return k[0].second;for(size_t i=1;i<k.size();i++)if(t<k[i].first)return k[i-1].second+(k[i].second-k[i-1].second)*suv_((t-k[i-1].first)/(k[i].first-k[i-1].first));return k.back().second;}
/// 从 t0 起弹一下再停；w 越大越快。w 超过 20 看着就是抖
inline double mola(double t,double t0,double w=14,double d=7){double s=t-t0;return s<0?0:exp(-d*s)*sin(w*s);}
/// 从 t0 起跳一下，T 秒落地，返回 0 到 1
inline double pula(double t,double t0,double T=.3){double u=(t-t0)/T;return u<0||u>1?0:sin(PI*u);}
/// 眨眼：每 2.3 秒一次，f 错开不同的人
inline bool pisca(double t,double f){double s=fmod(t+f,2.3);return s<.09;}
/// 站着喘气，加到 pel 上
inline double huxi(double t,double f=0){return .004*sin(t*2.6+f);}
/// 走路：u 是走了几步。改 fL fR hL hR
inline double zou_(int c,double u){u-=floor(u);double x=u*32;int i=int(x)&31;double f=x-floor(x);auto P=[&](int k){return double(ZOU_[(i+k+32)&31][c]);};double a=P(-1),b=P(0),d=P(1),e=P(2);return b+.5*f*(d-a+f*(2*a-5*b+4*d-e+f*(3*(b-d)+e-a)));}
/// 走路：真人步态。u 走了几步，bu 半个步幅（.22 是平常走），k 两脚分开。脚着地时跟地面不打滑：每步前进 1.58*bu
inline void zoulu(Ato&a,double u,double bu=.20,double k=.13){double z=bu/.28,le=.635,p=u/2;double hip=a.pel<0?.72:a.pel;for(int s=0;s<2;s++){double ph=p+s*.5;double y=zou_(0,ph)*le*z,h=zou_(1,ph)*le*min(1.,z*1.1),fi=zou_(2,ph)*min(1.,z);h=fi>0?max(0.,h-.125*sin(rad(fi))):max(0.,h-.035*sin(rad(-fi)));V3 F{(s?1:-1)*k*.62,y,h};(s?a.fR:a.fL)=F;(s?a.pR:a.pL)=fi;}
 double w=min(1.,z);a.zb=w;a.pel=hip-.018*w+zou_(5,p)*le*w;a.px+=(zou_(6,p)*le*.55)*w;a.lean+=(3+zou_(7,p))*w;a.side+=zou_(8,p)*w;a.tw+=zou_(9,p)*w;
 for(int s=0;s<2;s++){double ph=p+s*.5;V3 H{(s?1:-1)*.215,zou_(3,ph)*.62*w-.05,.655+max(0.,zou_(4,ph))*.35*w};(s?a.hR:a.hL)=H;}}
/// 跑：走路的步态加大，膝盖往前提，后脚跟往屁股甩，两脚都离地一下。u、bu 同上
inline void pao(Ato&a,double u,double bu=.30,double w=1){double p=u/2;a.pel=(a.pel<0?.72:a.pel)-.03*w;zoulu(a,u,bu,.12);for(int s=0;s<2;s++){double ph=p+s*.5;ph-=floor(ph);double x=limita((ph-.70)/.42,0.,1.);if(ph<.12)x=limita((ph+.30)/.42,0.,1.);double t=sin(PI*x);V3&F=s?a.fR:a.fL;F.z+=.17*t*w;F.y-=.05*t*w;double&f=s?a.pR:a.pL;f=f*(1-.4*t*w)+35*t*w;}a.zb=1;}
// ---- 常用小道具。g 是手的位置，放在 Ren& r=gente(…) 之后调用
inline Tinta shaobing_(){return clay("#D9A052",[](Aqui&q){q.cor=mixf(lin("#E2B064"),lin("#B97830"),sst(.4,.7,Bloco::o().em(F3(q.p)*12.f)));},.7,.2);}
inline Tinta kaorou_(){return clay("#D98C42",[](Aqui&h){h.cor=mixf(lin("#E8AC62"),lin("#B86A2C"),sst(.35,.7,Bloco::o().em(F3(h.p)*9.f)));h.emi=h.cor*.06f;},.4,.4);}
inline void jitui(Ren&r,V3 g,V3 d=V3(-.62,-.30,.55)){d=uni(d);auto os=clay("#F6EAD2",nullptr,.6,.2,.1);r.fita({g-d*.05,g+d*.04,g+d*.09},.014,.013,os,r.r,3);r.part([=](V3 p){return cone_(p,g+d*.075,g+d*.160,.030,.058);},g+d*.12-V3(.15,.15,.15),g+d*.12+V3(.15,.15,.15),kaorou_(),r.r,.007,4);}
inline void mabu(Ren&r,V3 g,const string&c="#D9E4EC"){r.part([=](V3 p){V3 q=p-g;return ell(q,{0,0,0},{.085,.035,.075})+.008*sin(q.x*70)*sin(q.z*50);},g-V3(.12,.08,.11),g+V3(.12,.07,.11),clay(c,nullptr,.9,.05,.1),r.r,.007,4);}
inline void wan(Mundo&m,V3 p,double s,No*pai){F3 a=lin("#F4F1E8"),b=lin("#3F6F9C");auto t=clay("#F4F1E8",[=](Aqui&h){double z=h.p.z/s;h.cor=mixf(a,b,(z>.064&&z<.082)?1.:0.);h.emi=h.cor*.08f;},.3,.5,.1);auto*o=m.torno({{.001,0},{.045*s,0},{.05*s,.015*s},{.09*s,.05*s},{.116*s,.10*s},{.120*s,.104*s},{.113*s,.106*s},{.10*s,.085*s},{.001,.06*s}},p,t,{.pai=pai,.n=44,.liso=1});o->contorno=5;m.torno({{.108*s,.092*s},{.095*s,.125*s},{.06*s,.148*s},{.001,.156*s}},p,clay("#FFFDF2",nullptr,.8,.05,.18),{.pai=pai,.n=36,.liso=1});}
/// 剑：d 是剑尖方向。fora=false 收在鞘里
inline void jian(Ren&l,V3 g,V3 d,bool fora){d=uni(d);auto ba=clay("#24485A",nullptr,.35,.5),ou=clay("#E0A83E",nullptr,.25,.7,.06),wh=clay("#F4F0E4"),la=clay("#EAF6FF",nullptr,.12,.9,.4);if(!fora){l.fita({g+d*.06,g+d*.35,g+d*.76},.026,.020,ba,l.r,5);l.bola(g+d*.03,{.044,.034,.040},ou,l.r);l.fita({g,g-d*.09,g-d*.18},.017,.018,wh,l.r,4);l.bola(g-d*.20,{.022,.022,.022},ou,l.r);return;}
 l.fita({g-d*.18,g-d*.09,g},.018,.017,wh,l.r,4);l.bola(g+d*.02,{.050,.034,.042},ou,l.r);l.fita({g+d*.04,g+d*.40,g+d*.82},.018,.008,la,l.r,4);}
inline void baofu(Ren&r,const string&c="#C9975A"){auto bo=clay(c,nullptr,.95,.03);r.part([](V3 p){double d=ell(p,{0,.19,.98},{.17,.12,.13});return uniao(d,cone_(p,{0,.20,1.08},{.07,.22,1.17},.045,.02),.03);},{-.22,.02,.80},{.22,.36,1.22},bo,r.r,.010,6);}
// ---- 角色表
struct Jue{string ming;double a,b;string guang;function<void(Mundo&,double,V3)> yan;double dx=0;}; // 名字、起秒、止秒、灯光、动作、往右挪多少米（人前倾出画时用）
struct Tar{int j,f,l;};struct Ye{vector<Tar> v;string g;};
const double FPS_=25,X4_[4]={-.6,.6,-1.8,1.8};
struct Deng{string amb;double f;string chao;V3 d;double s;string sc;double el;bool ye;};
/// 灯光要和场景配：bai 白天外头 wu 屋里白天或油灯 ye 月夜 huang 黄昏火光 chen 清晨山里 fu 屋里俯拍（棺材那种机位）
inline Deng deng0_(const string&g){if(g=="wu")return{"#E6C4AC",.54,"#A87E62",{.35,.70,-.62},1.9,"#FFDFB4",.05,0};if(g=="ye")return{"#94A8DC",.56,"#66749C",{.62,.40,-.62},1.9,"#DCE8FF",.05,0};if(g=="huang")return{"#C8B4C8",.56,"#94807C",{.62,.40,-.55},1.9,"#FFD8B0",.05,0};if(g=="chen")return{"#DCD0D4",.62,"#B8A088",{.62,.42,-.42},2.7,"#FFD9A6",.05,0};if(g=="fu")return{"#DDBCAA",.52,"#96705C",{.55,.70,-.62},1.9,"#FFDDB4",.26,1};return{"#FFF1E0",.70,"#D8C0A4",{.62,.52,-.60},2.6,"#FFE6C4",.05,0};}
/// 灯光后面写 @度数，人就按镜头往下看的角度画，比如 "huang@15"。镜头俯着拍坐地上的人一定要写，不然像纸片
inline Deng deng_(const string&g){auto k=g.find('@');Deng d=deng0_(g.substr(0,k));if(k!=string::npos)d.el=atof(g.c_str()+k+1)*PI/180;return d;}
/// 每个角色固定一个位置（页、格），整片不变。同一个人的连续帧换位置画，视角会差几度，连起来就来回晃
inline vector<Ye> lista_(const vector<Jue>&R){int n=int(R.size()),a=0,b=0,st=getenv("PASSO")?atoi(getenv("PASSO")):1;for(auto&r:R)b=max(b,int(ceil(r.b*FPS_-1e-6)));if(const char*e=getenv("FAIXA"))sscanf(e,"%d %d",&a,&b);
 vector<int> yg(n),ge(n);for(int i=0;i<n;i++){std::set<pair<int,int>> z;for(int j=0;j<i;j++)if(R[j].guang==R[i].guang&&R[j].a<R[i].b+.1&&R[i].a<R[j].b+.1)z.insert({yg[j],ge[j]});int y=0,g=0;while(z.count({y,g}))if(++g>3)g=0,y++;yg[i]=y;ge[i]=g;}
 vector<int> K;if(const char*e=getenv("SHIKE")){std::stringstream q(e);string w;while(std::getline(q,w,','))K.push_back(atoi(w.c_str()));}else for(int f=a;f<b;f+=st)K.push_back(f);
 vector<Ye> o;for(int f:K){map<pair<string,int>,Ye> M;for(int i=0;i<n;i++)if(f>=int(ceil(R[i].a*FPS_-1e-6))&&f<int(ceil(R[i].b*FPS_-1e-6))){auto&q=M[{R[i].guang,yg[i]}];q.g=R[i].guang;q.v.push_back({i,f,ge[i]});}for(auto&q:M)o.push_back(q.second);}return o;}
inline void quadro_(Mundo&m,const vector<Jue>&R,const Ye&y,bool br){auto t=mat(br?"#FFFFFF":"#000000");t->crua=true;t->cor=br?F3(1,1,1):F3(0,0,0);t->tinta=F3(1,1,1);No*n=m.caixa({60,.1,60},{0,14,0},t,{.bis=0});n->rebate=false;n->sombra=false;Deng d=deng_(y.g);
 m.ceu("ceu_dia",{.amb=d.amb,.forca=d.f,.chao=d.chao});m.sol(d.d,d.s,d.sc,4);if(d.ye)m.luz({3,3,3},60,"#7FA8FF",.5);for(auto&q:y.v){auto&C=CT_();C=Ctx_();C.ming=R[q.j].ming;C.f=R[q.j].yan;C.t=q.f/FPS_;C.t0=R[q.j].a;C.P={X4_[q.l]+R[q.j].dx,0,0};C.sem=int(Fonte::letras(R[q.j].ming).size())*7+R[q.j].ming.back()+R[q.j].ming[1]*13+R[q.j].ming[2]*5;C.on=!getenv("YING");C.f(m,C.t,C.P);C.on=false;}}
inline Historia pian_(vector<Jue> R){Historia h;auto L=lista_(R);string O=string(getenv("PROJ")?getenv("PROJ"):".")+"/_obra/";
 if(FILE*f=fopen((O+"lista.txt").c_str(),"w")){for(size_t k=0;k<L.size();k++)for(auto&q:L[k].v)fprintf(f,"%zu %d %s %d\n",k,q.l,R[q.j].ming.c_str(),q.f);fclose(f);}
 if(FILE*f=fopen((O+"jiaodu.txt").c_str(),"w")){for(auto&r:R)fprintf(f,"%s %.4f\n",r.ming.c_str(),deng_(r.guang).el);fclose(f);}
 if(FILE*f=fopen((O+"juese.txt").c_str(),"w")){for(auto&r:R)fprintf(f,"%s %d %d %.4f\n",r.ming.c_str(),int(ceil(r.a*FPS_-1e-6)),int(ceil(r.b*FPS_-1e-6))-1,r.dx);fclose(f);}
 int B=getenv("HEI")?1:2;h.nq=max(1,int(L.size()))*B;for(size_t k=0;k<L.size();k++)for(int b=0;b<B;b++){Clipe c;char nm[16];snprintf(nm,16,"%c%04zu",b?'W':'K',k);c.nome=nm;c.q0=int(k)*B+b;c.q1=c.q0+1;double e=deng_(L[k].g).el;V3 P{0,-30*std::cos(e),.98+30*std::sin(e)};c.cam={{double(c.q0),P,{0,0,.98},11700},{c.q0+1.,P,{0,0,.98},11700}};c.sol={.6,.5,-.6};c.tons={.csombra="#000000",.florada=0,.vinheta=0};c.ab=[](double){return 0.;};c.viva=0;c.realce=0;auto y=L[k];c.mundo=[R,y,b](Mundo&m){quadro_(m,R,y,b);};c.cena=[](Quadro&,int){};h.clipes.push_back(c);}return h;}

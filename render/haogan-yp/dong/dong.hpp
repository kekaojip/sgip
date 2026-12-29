#pragma once
#include "../ep01/juese.hpp"
// 开头样片的动作。每个人是时间的函数：秒数从样片第 0 秒算起
typedef vector<pair<double,double>> Q1;typedef vector<pair<double,V3>> Q3;
inline double suv_(double u){u=max(0.,min(1.,u));return u*u*(3-2*u);}
inline double kk(double t,const Q1&k){if(t<=k[0].first)return k[0].second;for(size_t i=1;i<k.size();i++)if(t<k[i].first){double u=suv_((t-k[i-1].first)/(k[i].first-k[i-1].first));return k[i-1].second+(k[i].second-k[i-1].second)*u;}return k.back().second;}
inline V3 kk(double t,const Q3&k){if(t<=k[0].first)return k[0].second;for(size_t i=1;i<k.size();i++)if(t<k[i].first){double u=suv_((t-k[i-1].first)/(k[i].first-k[i-1].first));return k[i-1].second+(k[i].second-k[i-1].second)*u;}return k.back().second;}
inline double mola(double t,double t0,double w=17,double d=6){double s=t-t0;return s<0?0:exp(-d*s)*sin(w*s);} // 弹一下
inline double pula(double t,double t0,double T=.26){double u=(t-t0)/T;return u<0||u>1?0:sin(PI*u);}     // 跳一下
inline bool pisca(double t,double f){double s=fmod(t+f,2.3);return s<.09;}
const double TICK[5]={3.50,3.90,4.30,4.70,5.10};
inline Tinta bing(){return clay("#D9A052",[](Aqui&q){q.cor=mixf(lin("#E2B064"),lin("#B97830"),sst(.4,.7,Bloco::o().em(F3(q.p)*12.f)));},.7,.2);}
inline void zou(Mundo&m,char w,double t,V3 P){double b=0;for(double q:TICK)b+=pula(t,q,.24);double re=.004*sin(t*2.6);
 if(w=='a'){ // 主角：从天上掉下来，落地，左右看，乐了
  Ato a;a.pos=P;bool ar=t<.50;double s=t-.50;
  a.pel=ar?.70:kk(s,Q1{{0,.62},{.08,.40},{.20,.44},{.42,.735},{.55,.715}})+re;
  a.lean=ar?-6:kk(s,Q1{{0,8},{.08,32},{.20,28},{.42,-4},{.56,2}});a.yaw=ar?10+20*sin(t*9):kk(s,Q1{{0,8},{.5,-10},{.8,-14},{1.1,12},{1.5,0}});
  a.hL=ar?V3(-.40,-.10,1.22+.07*sin(t*34)):kk(s,Q3{{0,{-.40,-.12,1.05}},{.09,{-.32,-.34,.46}},{.22,{-.32,-.34,.48}},{.46,{-.24,-.20,.70}},{1.10,{-.22,-.22,.74}},{1.34,{-.27,-.30,1.02}}});
  a.hR=ar?V3(.40,-.10,1.22-.07*sin(t*34)):kk(s,Q3{{0,{.40,-.12,1.05}},{.09,{.32,-.34,.46}},{.22,{.32,-.34,.48}},{.46,{.24,-.20,.70}},{1.10,{.22,-.22,.74}},{1.34,{.27,-.30,1.02}}});
  if(ar){a.fL={-.20,-.10+.08*sin(t*30),.16};a.fR={.20,.10-.08*sin(t*30),.12};}else{a.fL={-.15,-.05,0};a.fR={.15,.03,0};a.kn=kk(s,Q1{{0,.5},{.08,.9},{.42,.2}});}
  a.cab={ar?-6:kk(s,Q1{{0,0},{.08,14},{.24,-22},{.46,-2},{1.2,0},{1.36,-6}}),ar?0:kk(s,Q1{{.36,0},{.52,30},{.76,30},{.98,-30},{1.16,-30},{1.34,0}}),ar?6*sin(t*20):3*mola(s,.42)};
  a.olho=s>1.24?RISO:PASMO;a.boca=ar?O_:s<.30?TORTA:s<1.20?O_:RIRA;a.b1=.022;a.b2=.004;a.olhar={s>.4&&s<1.2?kk(s,Q1{{.4,0},{.5,.18},{.74,.18},{.92,-.18}}):0,0};gente(m,NI,a);}
 if(w=='b'){ // 主角：看看左边，看看右边，抬头数，得意
  double q=t-2.2;Ato a;a.pos=P;a.pel=.72+re+.03*pula(t,3.42,.3);a.yaw=kk(q,Q1{{0,-16},{.5,-20},{.95,16},{1.6,14},{2.0,0}});
  bool ok=q>2.0;a.hL=kk(q,Q3{{0,{-.22,-.20,.72}},{1.9,{-.22,-.20,.72}},{2.25,{-.235,-.10,.80}}});a.hR=kk(q,Q3{{0,{.20,-.22,.74}},{.9,{.20,-.22,.74}},{1.15,{.16,-.40,1.02}},{1.8,{.16,-.40,1.02}},{2.25,{.235,-.10,.80}}});if(ok){a.cL={-1,.25,-.1};a.cR={1,.25,-.1};}
  a.lean=kk(q,Q1{{0,3},{1.9,3},{2.3,-5}});a.cab={kk(q,Q1{{0,-2},{1.1,-8},{1.9,-2},{2.3,-8}}),kk(q,Q1{{0,-26},{.55,-28},{.95,28},{1.7,26},{2.05,0}}),kk(q,Q1{{2.0,0},{2.3,5},{2.7,-4},{3.1,5}})};
  a.olho=ok?RISO:pisca(t,.4)?MEIO:PASMO;a.boca=ok?SORR:O_;a.b1=.020;a.b2=.004;a.olhar={kk(q,Q1{{0,-.2},{.6,-.2},{.95,.2},{1.9,.1}}),.06};gente(m,NI,a);}
 if(w=='c'||w=='e'){ // 烧饼大娘；e 是她单独那一镜，把饼往你手里塞
  Ato a;a.pos=P;a.dama=true;a.yaw=w=='c'?18:8;double q=t-5.6;a.pel=.68+re+.028*b;
  if(w=='c'){a.lean=-4;a.hL={-.17,-.36,.86};double v=t>3.4?1:0;a.hR=kk(t,Q3{{2.2,{.16,-.38,.90}},{3.2,{.16,-.38,.90}},{3.5,{.30,-.22,1.16}}});a.hR.x+=v*.05*sin(t*15);a.cR={.7,.3,-.5};a.cab={2,kk(t,Q1{{2.2,-26},{2.7,6}}),kk(t,Q1{{3.3,0},{3.5,5}})*(v?sin(t*7.5):0)};a.olho=t>3.4?RISO:pisca(t,1.1)?MEIO:NORM;a.boca=t>3.4?RIRA:SORR;}
  else{a.pel=.68+.020*fabs(sin(t*9));a.lean=kk(q,Q1{{0,-4},{.25,-6},{.5,10}});a.hL=kk(q,Q3{{0,{-.16,-.34,.92}},{.25,{-.14,-.32,.96}},{.5,{-.13,-.58,.94}}});a.hR=kk(q,Q3{{0,{.16,-.36,.90}},{.25,{.14,-.32,.96}},{.5,{.13,-.58,.94}}});a.cab={kk(q,Q1{{0,0},{.5,-8}}),0,4*sin(t*8)};a.olho=RISO;a.boca=RIRA;a.b1=.012;}
  Ren&d=gente(m,ZHOU,a);if(w=='e')d.bola((a.hL+a.hR)*.5+V3(0,-.075,.045),{.112,.112,.034},bing(),d.r);else d.bola(a.hL+V3(.02,-.08,.03),{.080,.080,.028},bing(),d.r);}
 if(w=='d'){ // 路过的年轻人：正吃着烧饼，扭头看过来
  Ato a;a.pos=P;a.pel=.78+re+.022*b;double q=t-2.2;a.yaw=kk(q,Q1{{0,-52},{.5,-52},{.85,14}});a.lean=2;a.hL={-.18,-.18,.84};a.hR=kk(q,Q3{{0,{.06,-.38,1.12}},{.6,{.06,-.38,1.10}},{.95,{.14,-.38,.96}}});a.cR={.9,.1,-.5};a.cab={kk(q,Q1{{0,4},{.8,-2}}),kk(q,Q1{{0,-6},{.45,0},{.8,8}}),3*sin(t*3)};
  bool c=q<.6;a.olho=t>3.6?RISO:pisca(t,1.9)?MEIO:NORM;a.boca=t>3.6?SORR:c&&fmod(t,.3)<.15?O_:RETA;a.b1=c?0:.012;a.b2=.006;Ren&d=gente(m,LU,a);d.bola(a.hR+V3(-.02,-.05,.05),{.062,.036,.062},bing(),d.r);}
 if(w=='f'){ // 周老头：捋胡子，点头，越看越顺眼
  Ato a;a.pos=P;a.pel=.68+re+.022*b;a.yaw=14;a.lean=5;double c=.5+.5*sin(t*4.4);a.hL={-.10,-.26,.80};a.hR={.045,-.50,.93-.09*c};a.cR={.9,.1,-.5};a.cab={kk(t,Q1{{2.2,2},{3.4,0}})+(t>3.4?6*fabs(sin(t*5.2)):0),kk(t,Q1{{2.2,24},{2.9,4}}),0};a.olho=t>3.3?RISO:MEIO;a.boca=t>3.3?RIRA:RETA;a.b1=t>3.3?.010:-.004;gente(m,ZHOU,a);}
 if(w=='g'){ // 主角啃鸡腿
  Ato a;a.pos=P;a.yaw=20;double q=t-6.85,c=q<.55?0:q<.95?suv_((q-.55)/.25):q<1.35?1:q<1.6?1-suv_((q-1.35)/.25):0;a.pel=.60+.006*fabs(sin(t*11));a.lean=6-3*c;a.hL={-.17,-.36,.90};V3 r0{.15,-.40,.92},r1{.120,-.50,.965};a.hR=r0+(r1-r0)*c;a.cL={-1,.1,-.5};a.cR={1,.1,-.5};a.fL={-.13,-.20,0};a.fR={.13,-.20,0};
  bool ma=q>1.15;a.cab={kk(q,Q1{{0,10},{.5,8},{.9,-2},{1.5,-6},{2.9,-4}})+(ma?3*sin(t*17):0),kk(q,Q1{{0,-4},{1.7,-4},{2.1,16}}),ma?3.5*sin(t*8.5):0};a.olho=q<.5?PASMO:RISO;a.boca=q<.5?RIRA:q<1.05?O_:q<1.35?RIRA:CHEIA;a.b1=.016;a.b2=-.002;a.olhar={.05,-.30};Ren&h=gente(m,NI,a);
  auto fr=clay("#D98C42",[](Aqui&h){h.cor=mixf(lin("#E8AC62"),lin("#B86A2C"),sst(.35,.7,Bloco::o().em(F3(h.p)*9.f)));h.emi=h.cor*.06f;},.4,.4),os=clay("#F6EAD2",nullptr,.6,.2,.1);V3 g=a.hR;V3 d=uni(V3(-.62,-.30,.55));h.fita({g-d*.05,g+d*.04,g+d*.09},.014,.013,os,h.r,3);double mo=q>1.15?.72:1.;h.part([=](V3 p){return cone_(p,g+d*.075,g+d*(.075+.085*mo),.030,.058*mo);},g+d*.12-V3(.15,.15,.15),g+d*.12+V3(.15,.15,.15),fr,h.r,.007,4);}
 if(w=='h'){ // 周老头嘬鸡脖子，看着你乐
  Ato a;a.pos=P;a.yaw=-24;double c=.5+.5*sin(t*7.);a.pel=.58+.005*sin(t*7);a.hL={-.17,-.36,.88};a.hR={.23,-.40-.02*c,.93};a.cR={.9,.1,-.5};a.fL={-.12,-.20,0};a.fR={.12,-.20,0};a.cab={3+4*c,-4,2*sin(t*3.5)};a.olho=RISO;a.boca=SORR;a.b1=.006+.004*c;Ren&z=gente(m,ZHOU,a);
  auto fr=clay("#D98C42",[](Aqui&h){h.cor=mixf(lin("#E8AC62"),lin("#B86A2C"),sst(.35,.7,Bloco::o().em(F3(h.p)*9.f)));h.emi=h.cor*.05f;},.4,.4);double y=-.02*c;z.fita({{.17,-.50+y,1.00},{.10,-.53+y,1.045},{.03,-.535+y,1.055},{-.03,-.52+y,1.045}},.026,.020,fr,z.r,4);for(double x:{.0,.022})z.fita({{.13+x,-.515+y,1.02},{.25+x,-.40+y,.90}},.0075,.007,clay("#8A4A2C"),z.r,2);}
 if(w=='i'){ // 周老头擦棺材，来来回回；最后抬头冲你笑
  double q=t-9.85;Ato a;a.pos=P;double fim=suv_((q-3.05)/.35),c=sin(t*7.2)*(1-fim);a.yaw=-46+fim*14;a.pel=.66+.008*c;a.lean=20-9*fim;double x=.085*c;a.hL={-.17+x*.5,-.52,.78};a.hR={.10+x,-.52,.84};a.cL={-.8,.2,-.4};a.cR={.8,.2,-.4};a.cab={-8+4*c*(1-fim)-6*fim,-2+18*fim,-7+3*c};a.olho=RISO;a.boca=RIRA;a.b1=.008*fim;Ren&z=gente(m,ZHOU,a);
  V3 g=a.hR+V3(0,-.08,-.04);z.part([=](V3 p){V3 q=p-g;double d=ell(q,{0,0,0},{.085,.035,.075});return d+.008*sin(q.x*70)*sin(q.z*50);},g-V3(.12,.08,.11),g+V3(.12,.07,.11),clay("#D9E4EC",nullptr,.9,.05,.1),z.r,.007,4);}
 if(w=='j'){ // 主角端着饭蹲门口，一口饭噎住
  double q=t-9.85,sus=q-2.75;Ato a;a.pos=P;a.yaw=18;bool su=sus>0;double k=su?0:.5+.5*sin(t*6);a.pel=.27+(su?.05*pula(t,9.85+2.75,.22):0);a.lean=su?10-12*suv_(sus/.18):10;a.hL={-.105,-.36,.50+.03*k};a.hR={.105,-.36,.50+.05*k};a.cL={-1,.1,-.6};a.cR={1,.1,-.6};a.fL={-.17,-.20,0};a.fR={.17,-.20,0};a.kn=.55;
  a.cab={su?-6+10*mola(t,12.6,20,7):3*k,6,su?3*mola(t,12.6,40,4):0};a.olho=su?PASMO:pisca(t,.7)?MEIO:NORM;a.boca=CHEIA;a.b1=su?.024:.010;a.b2=su?-.010:0;a.suor=sus>.35;a.olhar={.10,-.04};Ren&h=gente(m,NI,a);double u=a.hL.z-.50;tig2(m,{0,-.385,.455+u},1.25,h.r);for(double x:{.0,.03})h.fita({{.03+x,-.41,.60+u},{.20+x,-.33,.80+u}},.0085,.0075,clay("#8A4A2C"),h.r,2);}
}
struct Tar{char w;double t;};
const double FPS=25,X4[4]={-1.8,-.6,.6,1.8};
inline vector<vector<Tar>> lista(){int st=getenv("PASSO")?atoi(getenv("PASSO")):1;vector<vector<Tar>>o;auto por=[&](vector<vector<double>>G,string ws){vector<Tar>v;for(size_t i=0;i<ws.size();i++)for(int f=int(ceil(G[i][0]*FPS-1e-6));f<int(ceil(G[i][1]*FPS-1e-6));f+=st)v.push_back({ws[i],f/FPS});if(const char*e=getenv("FAIXA")){int a=0,b=0;sscanf(e,"%d %d",&a,&b);vector<Tar>u;for(auto&q:v){int f=int(lround(q.t*FPS));if(f>=a&&f<b)u.push_back(q);}v=u;}for(size_t i=0;i<v.size();i+=4)o.push_back(vector<Tar>(v.begin()+i,v.begin()+min(v.size(),i+4)));};
 por({{0,2.2},{2.2,5.6},{2.2,5.6},{5.6,6.85},{2.2,5.6},{2.2,5.6}},"abcedf");por({{6.85,9.85},{6.85,9.85}},"gh");por({{9.85,14.6},{9.85,14.6}},"ij");return o;}
inline void quadro(Mundo&m,const vector<Tar>&v,bool br){
 auto t=mat(br?"#FFFFFF":"#000000");t->crua=true;t->cor=br?F3(1,1,1):F3(0,0,0);t->tinta=F3(1,1,1);No*n=m.caixa({60,.1,60},{0,14,0},t,{.bis=0});n->rebate=false;n->sombra=false;char w=v[0].w;int g=w>='i'?2:w>='g'?1:0;
 m.ceu("ceu_dia",{.amb=g==2?"#DDBCAA":g==1?"#E6C4AC":"#FFF1E0",.forca=g==2?.52:g==1?.54:.70,.chao=g==2?"#96705C":g==1?"#A87E62":"#D8C0A4"});if(g==2){m.sol({.55,.70,-.62},1.9,"#FFDDB4",4);m.luz({3,3,3},60,"#7FA8FF",.5);}else if(g==1)m.sol({.35,.70,-.62},1.9,"#FFDFB4",4);else m.sol({.62,.52,-.60},2.6,"#FFE6C4",4);
 for(size_t i=0;i<v.size();i++)zou(m,v[i].w,v[i].t,{X4[i]+(v[i].w=='i'?.12:0),0,0});}

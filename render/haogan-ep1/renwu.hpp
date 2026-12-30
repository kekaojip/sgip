#pragma once
#include "dongku.hpp"
#include "shijian.hpp"
// ================= 第一集的人 =================
inline Xiang ni_(){return {.yi="#6F8796",.yi2="#55697A",.bian="#3A4854",.li="#D9CDB4",.dai="#9C4A3A",.ku="#4A4A54",.xie="#C9A566"};} // 你：旧蓝布衣裳，草鞋
inline Xiang zhao_(){return {.pi="#D99E74",.yi="#8A5A38",.yi2="#6E452A",.bian="#3E2A1E",.li="#E8DCC2",.dai="#2F4A5A",.ku="#4A3A30",.xie="#3A2C26",.shi="#2F4A5A",.tou=FAJI,.pang=1.12,.gao=1.08};} // 赵广德
inline Xiang liuzi_(){return {.pi="#EDB98E",.yi="#7F9A5A",.bian="#46582F",.li="#F0E6CE",.dai="#C9843A",.ku="#5A4C3C",.xie="#4A3A2E",.fa="#3A2620",.tou=DUANFA,.gao=.95};} // 陈六
inline Xiang jia_(){return {.pi="#D59A70",.yi="#5B6B72",.bian="#2C363C",.li="#DCD2BC",.dai="#8A6A3A",.ku="#3E3A3A",.xie="#3A302A",.tou=GUANGTOU,.pang=1.16};} // 胖的，光头
inline Xiang yi_(){return {.pi="#DDA67C",.yi="#B08A4E",.bian="#5A4426",.li="#E8DCC2",.dai="#5A3A2A",.ku="#4C4640",.xie="#3A302A",.fa="#2A2220",.shi="#7A5A8A",.tou=TOUJIN,.gao=1.04};} // 瘦高，包头巾
inline Xiang liu_(){return {.pi="#EDE3DC",.yi="#A9C2C4",.yi2="#8FACB2",.bian="#5F7F8A",.li="#F6F6F2",.dai="#56707A",.ku="#D8DCDA",.xie="#3E4850",.shi="#5F7F8A",.tou=FAJI,.yu=0};} // 柳文清：洗白的青衫，脸没血色
inline Xiang lao_(){return {.yi="#EFEFEA",.yi2="#9FB7D0",.bian="#34507A",.dai="#C89A3A",.tou=LAOREN,.hu=1,.yu=1};} // 玄霜宗长老
inline Xiang jie_(){return {.yi="#DCE6F2",.yi2="#8FA9CC",.bian="#34507A",.dai="#5B7FB0",.shi="#34507A",.tou=PIFA,.nv=true};} // 玄霜宗师姐
// ================= 行头 =================
inline No* shen_(Ren&r){No*t=r.m.vazio({},r.rb?r.rb:r.r);t->l=r.T;return t;} // 跟着上身歪的节点，0 是胯
inline void xumian(Ren&r){auto w=clay("#F6F1E4",nullptr,.98,.02,.16);No*t=shen_(r);for(auto q:{V3(-.085,-.108,.155),V3(.080,-.150,-.105),V3(-.135,-.075,-.120)}){r.part([=](V3 p){V3 v=p-q;return ell(v,{0,0,0},{.036,.026,.030})+.006*sin(v.x*110)*sin(v.z*95);},q-V3(.06,.05,.05),q+V3(.06,.05,.05),w,t,.006,3);} // 露出来的棉絮
 r.fita({{.050,-.118,.215},{.075,-.130,.185},{.060,-.132,.160}},.007,.004,w,t,2);}
inline void duanhu(Ren&r,const string&c="#241C1C",bool chang=true){auto h=clay(c,nullptr,.85,.08,.04);for(int s:{-1,1})r.risco({{s*.012,-.118},{s*.055,-.122},{s*.098,-.146}},.012,.015,.004,h,.006); // 两撇胡子，chang 再加络腮
 if(!chang)return;vector<Ren::Me> L;for(int i=-5;i<=5;i++){double x=i*.047,z=-.205-.020*std::cos(i*.5)+.0036*i*i,y=-.90*sqrt(max(0.,.296*.296-x*x-z*z*.9));L.push_back({{x,y,z+.012},{x*1.02,y*1.03-.006,z-.030},{x*.98,y*.98,z-.066-.012*(i%2)},.030,.006});}auto f=r.mechas(L,.016);r.part(f,{-.30,-.34,-.36},{.30,.06,-.10},h,r.c,.0085,4);}
inline void douli(Ren&r,double tilt=-10){auto g=clay("#C79F5C",[](Aqui&h){V3 p(h.p);double a=atan2(p.y,p.x),R=hypot(p.x,p.y);double k=.80+.13*sin(a*46)+.10*(fmod(R*22,1.)<.16?-1.:0.);h.cor=lin("#D2AA66")*float(k);h.emi=h.cor*.06f;},.9,.05);No*n=r.m.vazio({0,.02,.10},r.c);n->l=lugar({0,.02,.10},{rad(tilt),0,0});r.part([](V3 p){double R=hypot(p.x,p.y);double d=(p.z-(.335-.62*R+.30*R*R))*.82;d=max(fabs(d)-.012,R-.52);return d*.9;},{-.56,-.56,-.06},{.56,.56,.38},g,n,.011,6);} // 斗笠
inline void suoyi(Ren&r,double L=.58){No*t=shen_(r);auto g=clay("#9A7A46",[](Aqui&h){V3 p(h.p);double a=atan2(p.x,-p.y);double k=.74+.20*sin(a*52+sin(p.z*30)*.8)+.12*sin(a*23+p.z*9);for(double z:{.225,.02,-.16})if(p.z<z&&p.z>z-.035)k*=.55;h.cor=lin("#B08C52")*float(max(.3,k));h.emi=h.cor*.05f;},.95,.02);
 double bx=r.Bx,by=r.By,qx=r.o.qx,qy=r.o.qy;r.part([=](V3 p){if(p.z>0){p.x-=bx*p.z*p.z;p.y-=by*p.z*p.z;}else{p.x+=qx*p.z*3.;p.y+=qy*p.z*2.;}double a=atan2(p.x,-p.y),u=limita((.345-p.z)/L,0.,1.);double R=.105+.235*pow(u,.72)+.018*fabs(sin(u*9.4))+.006*sin(a*26);double d=(hypot(p.x,p.y*1.06)-R)*.80;d=fabs(d+.014)-.016;d=max(d,p.z-.345);d=max(d,(.345-L+.018*sin(a*17))-p.z);if(p.y<0)d=corte(d,-(fabs(p.x)-.030-.060*u),.012);return d;},{-.44,-.44,.33-L},{.44,.44,.38},g,t,.0115,6);
 r.fita({{-.06,-.13,.27},{0,-.155,.255},{.06,-.13,.27}},.009,.009,clay("#6A4E2A"),t,2.5);} // 蓑衣
inline void luokuang(Ren&r,V3 g,double s=1){F3 A=lin("#C79A56"),D=lin("#8E6530");r.part([=](V3 p){V3 q=(p-g)*(1/s);double R=.150+.045*limita((q.z+.14)/.28,0.,1.);double d=max(hypot(q.x,q.y)-R,fabs(q.z)-.14);d=max(d,-max(hypot(q.x,q.y)-R+.022,-.10-q.z));return d*s*.9;},g-V3(.24,.24,.18)*s,g+V3(.24,.24,.18)*s,clay("#C79A56",[=](Aqui&h){V3 q(h.p);q=q-g;int i=int(floor(atan2(q.y,q.x)*8)),j=int(floor(q.z/s*24));h.cor=((i+j)&1)?A:D;h.emi=h.cor*.05f;},.9,.05),r.r,.011,6);
 const char*C[4]={"#8B4A3A","#D8CDB4","#4F6F7F","#C2A873"};for(int i=0;i<4;i++)r.bola(g+V3(.075*std::cos(i*1.57+.5),.075*sin(i*1.57+.5),.135)*s,V3(.078,.070,.062)*s,clay(C[i],nullptr,.95,.03),r.r);}
inline void biandan(Ren&r,V3 a,V3 b){r.fita({a,(a+b)*.5+V3(0,0,.035),b},.017,.017,clay("#B48A52",nullptr,.6,.2),r.r,4);}
inline void sheng(Ren&r,V3 a,V3 b){r.fita({a,(a+b)*.5,b},.007,.007,clay("#7A5C36"),r.r,2);}
inline void wan_(Ren&r,V3 g,double s=1,int li=1){auto o=clay("#D9D4C4",[=](Aqui&h){double z=h.p.z-g.z;h.cor=lin(z>.030*s&&z<.040*s?"#5C7A8A":"#E2DCCB");h.emi=h.cor*.07f;},.3,.5,.1);r.part([=](V3 p){V3 q=(p-g)*(1/s);double d=corte(ell(q,{0,0,.045},{.088,.088,.088}),q.z-.045,.004);d=corte(d,-ell(q,{0,0,.050},{.076,.076,.074}),.004);return min(d,max(hypot(q.x,q.y)-.040,fabs(q.z+.040)-.012))*s;},g-V3(.11,.11,.07)*s,g+V3(.11,.11,.08)*s,o,r.r,.0065,4);
 if(!li)return;r.bola(g+V3(0,0,.022)*s,V3(.074,.074,.010)*s,clay("#E3BE78",nullptr,.2,.7,.12),r.r);if(li>1){r.bola(g+V3(.0,-.030,.050)*s,V3(.056,.046,.014)*s,clay("#FFFDF4",nullptr,.4,.4,.2),r.r);r.bola(g+V3(.0,-.034,.062)*s,V3(.026,.024,.017)*s,clay("#F2A52C",nullptr,.2,.7,.2),r.r);}} // 面汤，li=2 卧个鸡蛋
inline void san(Ren&r,V3 g,double open=1,V3 d=V3(.05,0,1)){d=uni(d);auto z=clay("#7A5638",nullptr,.5,.3);V3 top=g+d*.82;r.fita({g-d*.10,g+d*.3,top},.011,.010,z,r.r,3);if(open>0){V3 u=uni(cruz(d,V3(0,1,0))),v=cruz(d,u);auto p_=clay("#C9A66A",[=](Aqui&h){V3 q=V3(h.p)-top;double a=atan2(ponto(q,v),ponto(q,u)),R=hypot(ponto(q,u),ponto(q,v));double k=1-.22*(fabs(sin(a*8))<.10);h.cor=lin(R>.455?"#7A3A2C":"#D3AF70")*float(k);h.emi=h.cor*.08f;},.5,.25);r.part([=](V3 p){V3 q=p-top;double z=ponto(q,d),R=sqrt(max(0.,tam(q)*tam(q)-z*z));double e=fabs(z+.66*R*R+.10*R-.02)*.80-.009;return max(e,R-.50);},top-V3(.56,.56,.30),top+V3(.56,.56,.10),p_,r.r,.012,6);r.bola(top+d*.03,{.022,.022,.030},z,r.r);}
 else r.part([=](V3 p){return cone_(p,g+d*.10,g+d*.74,.018,.050);},g+d*.4-V3(.5,.5,.5),g+d*.4+V3(.5,.5,.5),clay("#C9A66A"),r.r,.009,5);} // 油纸伞
inline void shu(Ren&r,V3 g,double a=8){const char*C[3]={"#3F5F7A","#7A4A3A","#56704A"};for(int i=0;i<3;i++){V3 q=g+V3(.034*(i-1),0,.006*i);auto t=clay(C[i],[=](Aqui&h){V3 p=V3(h.p)-q;h.cor=lin(fabs(p.z)>.100||p.y>.066?"#EFE6D0":C[i]);h.emi=h.cor*.05f;},.8,.1);r.part([=](V3 p){V3 e=p-q;return max(max(fabs(e.x)-.013,fabs(e.y)-.075),fabs(e.z)-.108)-.003;},q-V3(.03,.10,.13),q+V3(.03,.10,.13),t,r.rL?r.rL:r.r,.006,3.5);}} // 夹着的几本书
inline void caoxie(Ren&r,V3 g){auto c=clay("#D0AC68",[](Aqui&h){V3 p(h.p);h.cor=lin("#D0AC68")*float(.80+.25*(sin((p.z+p.x)*150)>0));h.emi=h.cor*.06f;},.95,.03,.05);for(int s:{-1,1}){V3 q=g+V3(s*.085,0,-.075);r.part([=](V3 p){double d=ell(p,q,{.062,.040,.125});return corte(d,-ell(p,q+V3(0,-.040,.035),{.042,.040,.075}),.010);},q-V3(.09,.08,.15),q+V3(.09,.08,.15),c,r.r,.007,5);}} // 一双草鞋
inline void caoxi(Ren&r){F3 A=lin("#C6A25C"),D=lin("#97763E");auto t=clay("#C6A25C",[=](Aqui&h){V3 q(h.p);int i=int(floor(q.x*30)),j=int(floor((q.z-q.y)*24));h.cor=((i+j)&1)?A:D;h.emi=h.cor*.05f;},.95,.03);r.part([=](V3 p){double y=p.y,x=p.x;double hh=.365-1.05*(sqrt(pow(max(0.,-.20-y),2)+.0036)-.06)-.80*x*x+.008*sin(x*17+y*9);hh=.5*(hh+.02+sqrt((hh-.02)*(hh-.02)+.0012));double d=(fabs(p.z-hh)-.020)*.62;d=max(d,fabs(x+.02*sin(y*30))-.40);d=max(d,-y-.56+.03*sin(x*31));return max(d,y+.045);},{-.46,-.62,-.01},{.46,.02,.46},t,r.rb?r.rb:r.r,.0125,6);} // 半张破草席搭在腿上
// ================= 老虎 =================
#include "fox.hpp"
struct Hupo{double yaw=38,s=.60,kou=0;V3 tou{8,6,0};double zou=0,ph=0,wp=0,wA=.8,dun=0,tui=0,qi=0;}; // hb 后腿迈步 wei 尾巴甩 qi 身子起伏
 // 转身、大小、张嘴、头的角度、迈步
inline F3 humao_(V3 p,double k){float n=ru_(F3(p.x*k,p.y*k*.35,p.z*k));return F3(1,1,1)*(.80f+.36f*n);} // 毛的深浅
inline void hu_(Mundo&m,V3 P,Hupo q){
 // 四条腿：狐狸走路的真实关节曲线（fox.hpp），站着时换成站姿；身子左右扭、肩胛一高一低，都跟着腿走
 const double EE=.0125;auto fox=[&](const float X[24][4][2],int j,int c){double x=(q.ph-floor(q.ph))*24;int i=int(x)%24;double f=x-floor(x);return double(X[i][j][c]*(1-f)+X[(i+1)%24][j][c]*f);};
 static const double ZQ[4][2]={{0,0},{-4,-22},{2,-40},{2,-40}},ZH2[4][2]={{0,0},{4,-18},{-9,-31},{-4,-46}};
 auto jt=[&](const float X[24][4][2],bool hou,int s,int j){const auto&Z=hou?ZH2:ZQ;double y=mistura(Z[j][0],fox(X,j,0),q.zou),z=mistura(Z[j][1],fox(X,j,1),q.zou);double d=hou?.25:1;return V3(s*(j==0?.14:j==1?.165:.155),(hou?1.04:.10)-y*EE-(j<2?q.tui*(j?.6:1):0),(hou?.625:.64)+z*EE-q.dun*d*(j==0?.11:j==1?.05:0));};
 double nW=.030*q.zou*sin(2*PI*q.ph),tb=0.;(void)tb;auto shen=[=](V3 p){p.x-=nW*cos(p.y*2.4);p.z+=.11*q.dun*(1-.75*sst(.1,1.1,p.y));p.y+=q.tui*(1-sst(.7,1.3,p.y)*.6);return p;};
 const F3 O=lin("#C8702C"),O2=lin("#E3A05A"),W=lin("#F1E6D2"),K=lin("#16100E");P.z+=q.qi*.02;No*r=m.vazio(P);r->l=lugar(P,{rad(1.2*q.qi),0,rad(q.yaw)},{q.s,q.s,q.s*(1+.02*q.qi)});
 auto PT=[&](Fd f,V3 a,V3 b,Tinta c,No*pai,double st=.014,double px=6){return molda(m,f,a,b,c,pai,st,px);};
 // 身上的花纹：从脊背往下收尖，粗细不匀，有的分叉
 auto wen=[=](V3 p,double u,double dn){double n=ru_(F3(p.x*3.1+4,p.y*2.6,p.z*3.1)),n2=ru_(F3(p.x*7+1,p.y*5,p.z*7));double w=sin(u*2*PI+(n-.5)*4.6+(n2-.5)*1.4);double th=.12+.75*dn+(n2-.5)*.55;return double(sst(th,th+.16,w));};
 auto pi=clay("#C8702C",[=](Aqui&h){V3 p=V3(h.p);p=p+(shen(p)-p)*sst(.36,.56,p.z);double dn=limita((.80-p.z)/.42,0.,1.);bool leg=p.z<.42;F3 c=mixf(O,O2,sst(.80,.46,p.z));double bel=sst(.53,.47,p.z)*sst(.36,.40,p.z)*sst(.14,.09,fabs(p.x));c=mixf(c,W,bel*.8);c=mixf(c,W,sst(.03,-.08,p.y)*sst(.12,.03,fabs(p.x))*sst(.76,.60,p.z)*.9);c=mixf(c,W,sst(.09,.03,p.z)*.75);
   (void)leg;double lg=sst(.50,.40,p.z),s=mistura(wen(p,p.y*5.2+fabs(p.x)*.8,dn*.85)*sst(-.02,.06,p.y),wen(p,p.z*8.5+p.y*1.2,.50),lg);h.cor=mixf(c*humao_(p,30),K,s);h.emi=h.cor*.05f;},.88,.08,.07);
 double jL=(jt(FOX_QL,0,-1,0).z-jt(FOX_QR,0,1,0).z)*1.6;PT([=](V3 p){p=shen(p);double d=ell(p,{0,.17,.66},{.215,.34,.265});d=uniao(d,ell(p,{0,.62,.655},{.185,.44,.205}),.10);d=uniao(d,ell(p,{0,1.02,.665},{.205,.30,.245}),.10);for(int s:{-1,1})d=uniao(d,ell(p,{s*.115,.10,.865-s*jL},{.075,.18,.085}),.07);return uniao(d,cone_(p,{0,.02,.76},{0,-.26,.735},.185,.165),.10);},{-.36,-.70,.18},{.36,1.42,1.08},pi,r,.016,6);
 auto leg=[&](V3 a,V3 e,V3 w,V3 f,double r0,double r1){V3 lo{min(a.x,f.x)-.22,min(min(a.y,e.y),min(w.y,f.y))-.26,-.01},hi{max(a.x,f.x)+.22,max(max(a.y,e.y),max(w.y,f.y))+.26,a.z+.22};PT([=](V3 p){double d=uniao(cone_(p,a,e,r0,r1),cone_(p,e,w,r1,.058),.05);d=uniao(d,cone_(p,w,f+V3(0,.05,.03),.058,.056),.04);d=uniao(d,ell(p,f+V3(0,-.03,0),{.088,.115,.058}),.05);for(int i=-1;i<=1;i++)d=uniao(d,ell(p,f+V3(i*.045,-.115+.02*abs(i),-.008),{.030,.040,.038}),.012);return corte(d,.002-p.z,.008);},lo,hi,pi,r,.0125,6);
  for(int i=-1;i<=1;i++){V3 c=f+V3(i*.045,-.150+.02*abs(i),-.012);PT([=](V3 p){return cone_(p,c,c+V3(0,-.034,-.022),.0105,.002);},c-V3(.03,.07,.05),c+V3(.03,.03,.03),clay("#EDE3CC",nullptr,.3,.6),r,.006,2);}};
 {auto qian=[&](const float X[24][4][2],int s){V3 a=jt(X,0,s,0),e=jt(X,0,s,1),w=jt(X,0,s,2);V3 f{w.x,w.y-.055,max(.055,w.z-.088)};w.z=max(w.z,.15);e.y+=.05*q.dun;leg(a,e,w+V3(0,.012,0),f,.125,.078);};qian(FOX_QL,-1);qian(FOX_QR,1);
  auto hou=[&](const float X[24][4][2],int s){V3 a=jt(X,1,s,0),e=jt(X,1,s,1),w=jt(X,1,s,2),f=jt(X,1,s,3);f.z=max(.055,f.z);leg(a,e,w,f,.165,.095);};hou(FOX_HL,-1);hou(FOX_HR,1);}
 {vector<V3> T=Ren::suave({{0,1.24,.74},{-.03+.04*q.wA*sin(q.wp),1.46,.62},{-.07+.10*q.wA*sin(q.wp-.55),1.66,.44},{-.12+.17*q.wA*sin(q.wp-1.1),1.88,.42},{-.17+.23*q.wA*sin(q.wp-1.7),2.04,.58},{-.20+.26*q.wA*sin(q.wp-2.4),2.06,.78}},8);auto tc=clay("#C8702C",[=](Aqui&h){V3 p(h.p);double u=0,B=9;for(size_t i=0;i<T.size();i++){double d=tam(p-T[i]);if(d<B)B=d,u=i/(T.size()-1.);}h.cor=mixf(mixf(O,O2,.4)*humao_(p,30),K,max(sst(.1,.4,sin(u*46)),sst(.86,.88,u)));h.emi=h.cor*.05f;},.9,.06);PT([=](V3 p){double d=9;for(size_t i=0;i+1<T.size();i++)d=min(d,cone_(p,T[i],T[i+1],.050,.048));return d;},{-.56,1.12,.30},{.52,2.20,.94},tc,r,.012,5);}
 // 头
 No*c=m.vazio({},r);V3 H{nW*.4,-.42-q.tui,.80-.10*q.dun};c->l=lugar(H,{rad(q.tou.x),rad(q.tou.z),rad(q.tou.y)},{1.16,1.16,1.16});double o=.105*q.kou;
 Fd hf=[=](V3 p){double d=ell(p,{0,.03,.020},{.196,.20,.142});d=uniao(d,cone_(p,{0,-.10,.062},{0,-.275,.012},.092,.066),.08);for(int s:{-1,1}){d=uniao(d,ell(p,{s*.128,-.03,-.055},{.098,.120,.100}),.07);d=uniao(d,ell(p,{s*.052,-.280,-.050},{.070,.066,.052}),.030);d=uniao(d,ell(p,{s*.090,-.158,.094},{.062,.044,.022}),.028);}
   return uniao(d,ell(p,{0,-.12,-.085},{.095,.13,.050}),.04);};
 auto tp=clay("#C8702C",[=](Aqui&h){V3 p(h.p);double ax=fabs(p.x);F3 a=mixf(O,O2,sst(.02,.16,ax)*.55);double wh=0;
   wh=max(wh,double(sst(.030,-.010,p.z)*sst(-.16,-.21,p.y)));                                    // 嘴两边
   wh=max(wh,double(sst(1.15,.75,hypot((ax-.088)/.052,(p.z-.105)/.026))*sst(-.05,-.12,p.y)));      // 眼睛上面
   wh=max(wh,double(sst(-.02,-.075,p.z)*sst(.08,.13,ax)));wh=max(wh,double(sst(-.085,-.11,p.z)));  // 两腮和下巴
   a=mixf(a,W,min(1.,wh)*.94);
   double n=ru_(F3(p.x*9+3,p.y*9,p.z*9)),s=0;
   if(p.y<.04||p.z>.10){ // 额头：几道往中间收的弧，中间一道竖
     double f=p.z-.125+.55*ax-.9*ax*ax+(n-.5)*.018;double y=p.y+.13;for(int i=0;i<4;i++){double z0=.012+.032*i-.02*(y>0?y:0);double t=.0085*(1-.18*i)*sst(.128,.090-.012*i,ax)*sst(.006,.022,ax+.010*(i%2));s=max(s,double(sst(t+.0025,t-.0025,fabs(f-z0)))*(t>.002?1.:0.)*sst(.108,.120,p.z));}
     s=max(s,double(sst(.0075,.0035,ax)*sst(.128,.140,p.z)*sst(.235,.21,p.z)));}
   {double x=ax-.02,z=p.z+.005,R=hypot(x,z*1.05),A=atan2(z,x)*180/PI;for(int i=0;i<3;i++){double R0=.150+.040*i+(n-.5)*.014,t=.0105*sst(-82.+9*i,-40.,A)*sst(34.-10*i,-6.,A);if(p.y<.10)s=max(s,double(sst(t+.003,t-.003,fabs(R-R0)))*(t>.002?1.:0.));}} // 两腮的弯纹
   if(p.y>.04)s=max(s,wen(p,p.y*6+ax*3,.35));
   {double x=(ax-.084),z=p.z-.052;double X=x*.95+z*-.30,Z=z*.95+x*-.30;double e=hypot(X/.044,Z/.0245);if(p.y<-.10)s=max(s,double(sst(1.12,.98,e)));double tl=fabs(x+.034+.55*(z+.02)*-1)-.0075;if(p.y<-.12&&z<-.004&&z>-.055)s=max(s,double(sst(.003,-.002,tl)));} // 眼圈和泪线
   if(p.y<-.27){double e=max(fabs(p.x)-.0032,max(p.z+.018,-.088-p.z));s=max(s,double(sst(.0015,-.0015,e)));for(int i=0;i<3;i++)for(int j=0;j<3;j++)s=max(s,double(sst(.0050,.0030,hypot(ax-.040-.017*j,p.z+.036+.014*i+.004*j)))*.8);}
   h.cor=mixf(a*humao_(p,46),K,s);h.emi=h.cor*.06f;},.88,.08,.07);
 PT(hf,{-.30,-.38,-.22},{.30,.28,.26},tp,c,.0072,6);
 {vector<array<V3,2>> L;for(int s:{-1,1})for(int i=0;i<9;i++){double u=i/8.,A=rad(8-92*u);V3 d{std::cos(A),.0,sin(A)};V3 a=V3(.120,.0,-.045)+d*.055,b=V3(.128,.055-.03*u,-.050)+V3(d.x*.150,0,d.z*(.150+.020*(i%2)))+V3(0,0,-.022);L.push_back({V3(a.x*s,a.y,a.z),V3(b.x*s,b.y,b.z)});}
  PT([=](V3 p){double d=9;for(auto&e:L)d=uniao(d,cone_(p,e[0],e[1],.044,.005),.030);return d;},{-.33,-.12,-.29},{.33,.14,.10},tp,c,.0072,4);} // 腮毛
 auto eb=clay("#C8702C",[=](Aqui&h){V3 p(h.p);double x=fabs(p.x)-.140,z=p.z-.150;double e=hypot(x/.030,z/.034);F3 a=p.y<.034?mixf(lin("#7A5040"),W,sst(.35,1.0,e)):K;if(p.y<.034)a=mixf(a,K,sst(1.18,1.36,e));h.cor=a*humao_(p,40);h.emi=h.cor*.04f;},.9,.05);
 for(int s:{-1,1})PT([=](V3 p){double d=uniao(ell(p,{s*.140,.040,.150},{.046,.024,.050}),ell(p,{s*.128,.045,.105},{.050,.035,.040}),.03);return corte(d,-ell(p,{s*.141,.006,.152},{.032,.024,.036}),.010);},{s*.138-.08,-.02,.05},{s*.138+.08,.10,.23},eb,c,.0055,5);
 auto ye=clay("#E8B02A",[=](Aqui&h){V3 p(h.p);double x=fabs(p.x)-.083,z=p.z-.050;double d=hypot(x,z);F3 a=mixf(lin("#FFD84A"),lin("#C27A14"),sst(.010,.026,d));a=mixf(K,a,sst(.0060,.0078,d));a=mixf(a,K,sst(.024,.028,d));double g=hypot(x+.008,z-.010);a=mixf(F3(1,1,1),a,sst(.0035,.0055,g));h.cor=a;h.emi=a*.85f;},.12,.85);
 for(int s:{-1,1})PT([=](V3 p){double d=ell(p,{s*.083,-.180,.050},{.036,.036,.030});double x=s*p.x-.083,z=p.z-.050;d=corte(d,z-.009-.34*x,.003);return corte(d,-z-.017+.16*x,.004);},{s*.083-.05,-.23,.01},{s*.083+.05,-.13,.09},ye,c,.0045,2.5);
 PT([](V3 p){double d=ell(p,{0,-.334,-.002},{.040,.024,.020});return uniao(d,ell(p,{0,-.338,-.020},{.015,.018,.014}),.012);},{-.06,-.38,-.05},{.06,-.29,.03},clay("#9A5048",nullptr,.28,.6,.05),c,.005,3);
 auto da=clay("#3A0D12",nullptr,.45,.35,.03),dy=clay("#F4EBD2",nullptr,.25,.65,.12);
 PT([=](V3 p){double d=ell(p,{0,-.155,-.112-o},{.078,.120,.034});d=uniao(d,ell(p,{0,-.235,-.108-o},{.058,.055,.032}),.03);return uniao(d,cone_(p,{0,-.02,-.075},{0,-.14,-.112-o},.075,.060),.05);},{-.15,-.32,-.30},{.15,.08,.01},clay("#F1E6D2",[=](Aqui&h){h.cor=W*humao_(V3(h.p),46);h.emi=h.cor*.05f;},.9,.05),c,.0075,5);
 if(q.kou>0){PT([=](V3 p){return ell(p,{0,-.190,-.082-o*.5},{.078,.105,.016+o*.55});},{-.10,-.32,-.24},{.10,-.07,.0},da,c,.0065,2.5);PT([=](V3 p){return ell(p,{0,-.205,-.088-o*.86},{.034,.070,.013});},{-.05,-.29,-.24},{.05,-.12,-.05},clay("#C4525A",nullptr,.35,.5,.08),c,.0055,2);
  for(int s:{-1,1}){PT([=](V3 p){return cone_(p,{s*.046,-.305,-.078},{s*.042,-.300,-.152},.0145,.002);},{s*.046-.03,-.34,-.17},{s*.046+.03,-.27,-.05},dy,c,.0045,2.5);PT([=](V3 p){return cone_(p,{s*.036,-.255,-.086-o},{s*.035,-.262,-.036-o},.0115,.002);},{s*.036-.03,-.29,-.12-o},{s*.036+.03,-.23,-.02-o},dy,c,.0045,2.5);}
  for(int i=-2;i<=2;i++)PT([=](V3 p){return ell(p,{i*.011,-.322,-.084},{.0052,.006,.010});},{i*.011-.012,-.335,-.10},{i*.011+.012,-.305,-.06},dy,c,.004,1.5);}
 for(int s:{-1,1})for(int i=0;i<4;i++){vector<V3>T=Ren::suave({{s*.080,-.325,-.036-.010*i},{s*.165,-.315,-.030-.026*i},{s*.255,-.255,-.050-.045*i}},6);vector<V3>V;vector<Face>F;vector<double>R;for(size_t k=0;k<T.size();k++)R.push_back(.0019*(1-k/double(T.size())*.8));Mundo::tubo_em(T,R,8,V,F);m.malha(V,F,clay("#FFFDF4",nullptr,.5,.2,.4),{.pai=c,.liso=1});}
}
// ================= 动作 =================
// 每个角色一镜一个函数：k 是第几镜，t 全片秒，q 本镜第几秒，D 本镜多长。旁白时间用 La_[句] Lb_[句] Lp_[句][小句]
#define R3_(n,k) inline void n##_(Mundo&m,double t,V3 P,double q,double D);inline void n(Mundo&m,double t,V3 P){n##_(m,t,P,t-S_[k],S_[k+1]-S_[k]);}inline void n##_(Mundo&m,double t,V3 P,double q,double D)
inline double j_(double t,double a,double b){return suv_((t-a)/max(.01,b-a));} // a 到 b 从 0 变 1
inline V3 mv(V3 a,V3 b,double k){return a+(b-a)*k;}
inline void huo_(Ato&a,double t,double f,double g=1){a.pel+=huxi(t,f);(void)g;} // 只喘气。头和身子的小动作在 huodong.hpp，用真人数据
inline int shuo(double t,double f=0){CT_().hua=true;(void)t;(void)f;return RETA;} // 说话：开合在 huodong.hpp 里，嘴形跟着表情
inline Ato zuo_(V3 P,double yaw){Ato a;a.pos=P;a.yaw=yaw;a.pel=.215;a.kn=.55;a.fL={-.17,-.36,0};a.fR={.17,-.36,0};a.lean=5;a.hL={-.17,-.33,.43};a.hR={.17,-.33,.43};return a;}
inline Ato dun_(V3 P,double yaw){Ato a;a.pos=P;a.yaw=yaw;a.pel=.30;a.kn=.6;a.fL={-.17,-.14,0};a.fR={.17,-.16,0};a.lean=10;a.hL={-.18,-.30,.48};a.hR={.18,-.30,.48};return a;}
inline Ren& NI_(Mundo&m,Ato a){Ren&r=gente(m,NI,a,ni_());xumian(r);return r;}
inline Ren& ZH_(Mundo&m,Ato a,bool sy=false){Ren&r=gente(m,NI,a,zhao_());duanhu(r);if(sy)suoyi(r);return r;}
inline Ren& YI_(Mundo&m,Ato a,bool sy=false){Ren&r=gente(m,NI,a,yi_());duanhu(r,"#2A2220",false);if(sy)suoyi(r);return r;}
inline Ren& JI_(Mundo&m,Ato a,bool sy=false){Ren&r=gente(m,NI,a,jia_());if(sy)suoyi(r);return r;}
// ---- 0 到 2 面摊
inline void mian_ni(Mundo&m,double t,V3 P,double q){Ato a;a.pos=P;a.yaw=16;double c=t*3.;a.hL={-.20,-.26,.94};a.hR={.33+.05*std::cos(c),-.18+.04*sin(c),1.08};a.lean=4;a.cab={4,8,0};a.olho=q>1.2?RISO:NORM;a.boca=q>1.2?RIRA:SORR;huo_(a,t,0);Ren&r=NI_(m,a);r.fita({a.hR+V3(0,-.02,-.02),a.hR+V3(-.05,-.05,-.16),a.hR+V3(-.08,-.06,-.28)},.012,.011,clay("#8A6238"),r.r,3);}
R3_(s0_ni,0){mian_ni(m,t,P,q);}
R3_(s2_ni,2){mian_ni(m,t,P,2+q);}
R3_(s0_jie,0){Ato a;a.pos=P;double z=1-j_(q,1.5,2.0);if(z>.02)zoulu(a,5.66*j_(q,0,1.9),.17*z,.09);a.pel+=.05;a.yaw=kk(q,Q1{{1.5,-62},{2.1,-30}});a.lean=1;a.cab={kk(q,Q1{{1.7,0},{2.1,-3}}),kk(q,Q1{{1.2,-4},{1.7,-20},{3.6,-16},{4.2,10}}),kk(q,Q1{{4.,0},{4.5,5}})};a.olho=q>4.3?RISO:NORM;a.boca=q>4.0?SORR:RETA;huo_(a,t,1,.6);gente(m,LU,a,jie_());}
R3_(s0_lao,0){Ato a;a.pos=P;double z=1-j_(q,1.9,2.5);if(z>.02)zoulu(a,4.85*j_(q,0,2.4),.15*z,.09);a.pel+=.05;a.yaw=kk(q,Q1{{1.9,-52},{2.6,-34}});a.hL={-.20,.10,.82};a.hR={.10,-.27,.94+.05*sin(t*2.2)};a.boca=SORR;a.cab={0,-10,0};huo_(a,t,2,.6);gente(m,LU,a,lao_());}
R3_(s1_jie,1){Ato a;a.pos=P;double e=Lp_[1][2]-S_[1];a.yaw=kk(q,Q1{{0,42},{e-.6,36},{e+.1,-6}});a.hL=kk(q,Q3{{e-.2,{-.20,-.08,.76}},{e+.35,{-.13,-.26,1.04}}});a.hR=kk(q,Q3{{e-.2,{.20,-.08,.76}},{e+.35,{.13,-.26,1.04}}});a.cab={kk(q,Q1{{0,-2},{e,2},{e+.4,-4}}),kk(q,Q1{{0,18},{1.6,14},{2.4,-24},{3.2,-26},{e,0}}),kk(q,Q1{{e,0},{e+.5,7}})};a.olho=q>e+.12?RISO:NORM;a.boca=q>e+.12?RIRA:q>2.6?SORR:RETA;a.b1=q>2.4&&q<e?.012:0;huo_(a,t,1,.7);gente(m,LU,a,jie_());}
R3_(s2_jie,2){Ato a;a.pos=P;a.yaw=-34;double c=.5+.5*sin(t*3.6);a.hL={-.10,-.31,.98+.06*c};a.hR={.12,-.31,.98+.06*c};a.olho=RISO;a.boca=c>.6?O_:RIRA;a.cab={-1,0,4};huo_(a,t,1,.6);wan_(gente(m,LU,a,jie_()),{.01,-.37,1.0+.06*c},1.1);}
R3_(s2_lao,2){Ato a;a.pos=P;a.yaw=30;double c=pula(q,.5,.7)+pula(q,2.0,.7);a.hL={-.34,-.18,1.18+.12*c};a.hR={.12,-.32,1.0+.04*sin(t*2.6)};a.olho=RISO;a.boca=RIRA;a.cab={-6,0,2};huo_(a,t,2,.6);wan_(gente(m,LU,a,lao_()),{-.36,-.22,1.23+.12*c},1.1);}
R3_(s2_jia,2){Ato a;a.pos=P;a.yaw=-20;double c=sin(t*4.);a.hL={-.30,-.10,1.22+.05*c};a.hR={.32,-.12,1.27-.05*c};a.pel=.78+.02*fabs(c);a.olho=RISO;a.boca=RIRA;a.cab={-4,0,3};gente(m,LU,a,{.yi="#C8D6E8",.yi2="#7F9CC4",.bian="#34507A",.dai="#C89A3A",.shi="#34507A",.tou=FAJI});}
// ---- 3 老虎
R3_(s3_ni,3){Ato a;a.pos=P;double z=1-j_(q,2.0,2.5),u=q*4.2;zoulu(a,u,.26*z+.05,.13);a.yaw=kk(q,Q1{{0,-10},{2.1,-10},{2.6,14}});a.lean+=9*z-5*(1-z);a.hL={-.32,-.18+.12*sin(u*PI)*z,1.02+.10*(1-z)};a.hR={.33,-.18-.12*sin(u*PI)*z,1.00+.12*(1-z)};a.cab={-4,kk(q,Q1{{.7,0},{1.0,26},{1.5,26},{1.8,0},{2.2,0},{2.7,30}}),0};a.olho=PASMO;a.boca=O_;a.b1=.024;a.b2=-.008;a.suor=true;NI_(m,a);}
R3_(s3_hu,3){double zz=1-j_(q,1.62,2.0),ph=2.9*j_(q,0,2.05);double xu=j_(q,1.45,1.78)*(1-j_(q,1.84,1.98)),h=j_(q,1.84,2.0),sh=j_(q,3.25,3.75),k=mola(q,1.96,8,4.5); // 压低蓄一下，再扑出去吼
 double tr=h*(1-sh)*exp(-1.1*max(0.,q-2.));hu_(m,P,{.yaw=-16,.s=.98,.kou=max(.10,.10+.16*xu+1.08*h+.10*k-.62*sh+.05*tr*sin(q*19)),.tou={7*(1-h)*zz+9*xu-11*h-3*k+8*sh,-3+5*sh,2+4*h-3*sh},.zou=zz,.ph=ph,.wp=t*2.6+2.*h,.wA=.75+.5*h*(1-sh),.dun=.25*zz+.75*xu-.10*h+.35*h*(1-sh)-.10*k,.tui=-.07*xu+.13*h+.04*k-.07*sh,.qi=.45*sin(t*2.6)*(1-zz)+1.1*h*(1-sh)});}
// ---- 5 到 7 神像后头
inline void xizi(Ren&r,double t,double dy){caoxi(r);(void)t;(void)dy;}
R3_(s5_ni,5){Ato a=zuo_(P,-22);double w=j_(q,1.45,1.62);a.lean=kk(q,Q1{{0,16},{1.45,16},{1.75,-4}});a.hL={-.12,-.32,.46};a.hR={.13,-.32,.47};a.cab={kk(q,Q1{{0,16},{1.45,17},{1.62,-10},{2.3,-14}})+3*mola(t,S_[5]+.62,12,6),kk(q,Q1{{1.7,0},{2.2,14}}),kk(q,Q1{{0,14},{1.45,14},{1.7,0}})};a.olho=w>.5?PASMO:MEIO;a.boca=w>.5?O_:RETA;a.b1=.020*w;a.pel+=huxi(t);if(q<1.45){double z=.5+.5*sin(q*4.4);a.lean+=6*z;a.cab.x+=9*z;a.pel+=.008*z;}xizi(NI_(m,a),t,0);}
R3_(s6_ni,6){Ato a=zuo_(P,-24);double d=j_(t,La_[7]-.1,La_[7]+.3),sh=d*sin(t*11)*.004;a.lean=8+5*d;a.hL=mv({-.12,-.30,.46},{-.075,-.27,.50},d)+V3(sh,0,0);a.hR=mv({.14,-.30,.47},{.080,-.28,.51},d)+V3(sh,0,0);a.cab={kk(q,Q1{{0,-8},{1.2,-6},{1.8,8},{4.,10},{5.,0}}),kk(q,Q1{{0,0},{.5,-28},{1.4,-28},{1.9,16},{3.2,18},{3.8,4}}),0};a.olho=q<1.2?PASMO:NORM;a.boca=d>.4?TORTA:RETA;a.b1=.016;{double w=d,s1=sin(t*8.2);a.hL=a.hL+V3(.0,-.01,.045*s1)*w;a.hR=a.hR+V3(.0,-.01,-.045*s1)*w;a.cab.x+=5*w;double u=pula(q,2.6,.8);a.hR=a.hR+V3(.05,.02,.26)*u;a.cab.z-=9*u;}huo_(a,t,0,.5);xizi(NI_(m,a),t,0);}
R3_(s7_ni,7){double u=j_(q,.05,.75),k=j_(q,1.1,1.5)*(1-j_(t,Lb_[8]-.1,Lb_[8]+.35));double z=La_[9]-S_[7];Ato a;a.pos=P;a.yaw=-14;a.pel=mistura(.24,.72,u);a.lean=mistura(26,3,u)+4*k;a.kn=mistura(.6,.2,u);double tug=.022*sin((q-1.5)*5.5)*k;a.hL=mv(mv({-.22,-.30,.40},{-.22,-.05,.66},u),{-.075,-.23+tug,.93},k);a.hR=mv(mv({.22,-.30,.40},{.22,-.05,.66},u),{.085,-.23+tug,.90},k);a.cab={6*k,kk(q,Q1{{0,0},{z-.05,0},{z+.35,-34},{z+.75,-34},{z+1.2,30},{z+1.8,30}}),0};a.olho=NORM;a.boca=k>.5?TORTA:RETA;a.b1=.012;huo_(a,t,0,.6);NI_(m,a);}
R3_(s8_ni,8){Ato a;a.pos=P;a.yaw=162;zoulu(a,2.8*j_(q,0,1.4),.17*(1-j_(q,1.1,1.5)),.10);a.cab={kk(q,Q1{{0,2},{1.2,2},{2.,-18}}),kk(q,Q1{{0,-12},{1.2,8}}),0};NI_(m,a);}
// ---- 12 14 供桌
R3_(s12_ni,12){double z=Lp_[12][1]-S_[12],u=j_(q,z-.1,z+.35);Ato a;a.pos=P;a.yaw=40;a.pel=mistura(.72,.80,u);a.lean=mistura(4,18,u);a.fL={-.10,.05,.065*u};a.fR={.10,.02,.065*u};a.hL=mv({-.20,-.10,.70},{-.14,-.36,.95},u);a.hR=mv({.22,-.12,.72},{.22,-.36,.95},u);a.cab={mistura(0,13,u),kk(q,Q1{{0,20},{z,18},{z+.6,-6},{z+1.2,14},{z+1.9,20}}),0};a.boca=u>.5?O_:TORTA;a.b1=.012;a.olho=NORM;huo_(a,t,0,.4);NI_(m,a);}
R3_(s14_ni,14){double z=Lp_[14][1]-S_[14];Ato a;a.pos=P;a.yaw=kk(q,Q1{{0,30},{z+1.2,30},{z+1.55,-4}});a.lean=kk(q,Q1{{0,7},{z+1.2,7},{z+1.6,-3}});a.hL=kk(q,Q3{{0,{-.09,-.22,.80}},{z+1.2,{-.09,-.22,.80}},{z+1.6,{-.24,-.22,.88}}});a.hR=kk(q,Q3{{0,{.09,-.23,.77}},{z+1.2,{.09,-.23,.77}},{z+1.6,{.24,-.24,.92}}})+V3(0,0,.012*sin(t*4)*(q<z+1?1:0));bool w=q>z+1.35;a.cab={kk(q,Q1{{0,12},{z+1.2,10},{z+1.5,-4}}),kk(q,Q1{{0,-6},{z+1.2,-6},{z+1.5,6}}),w?0:3};a.olho=w?PASMO:MEIO;a.boca=w?O_:TORTA;a.b1=w?.022:.012;if(!w){double c=t*5.2;V3 o(.035*std::cos(c),0,.030*sin(c));a.hL=a.hL+o;a.hR=a.hR+o;double u=pula(q,.25,.75)+pula(q,1.45,.8);a.lean+=13*u;a.pel-=.035*u;a.cab.x+=8*u;}huo_(a,t,0,.5);NI_(m,a);}
// ---- 15 到 21 行脚商
inline void tiao(Ren&r,double s,double b,double k=.92){double x=s*.20;biandan(r,{x,-.62,1.13},{x,.60,1.12});sheng(r,{x,-.58,1.12},{x-.13,-.60,.62+b});sheng(r,{x,-.58,1.12},{x+.13,-.60,.62+b});luokuang(r,{x,-.60,.46+b},k);} // 挑着担子
R3_(s15_zhao,15){double w=1-j_(q,4.55,4.95);Ato a;a.pos=P;a.yaw=6;zoulu(a,q*3.41,.22*w,.13);a.lean+=3+3*w;a.hL={-.20,-.30,1.10};a.hR={.36,-.04+.10*sin(q*3.41*PI)*w,.86};a.boca=shuo(t);a.b1=-.016;a.b2=.008;a.cab={2,kk(q,Q1{{4.4,0},{4.9,-18},{5.7,16}}),0};Ren&r=ZH_(m,a,true);douli(r);tiao(r,-1,.025*sin(q*3.41*2*PI)*w);}
R3_(s15_jia,15){double w=1-j_(q,4.85,5.25);Ato a;a.pos=P;a.yaw=14;zoulu(a,q*3.5+.5,.22*w,.13);a.lean+=4;a.hL={-.27,-.12,1.40};a.hR={.27,-.12,1.40};a.boca=shuo(t,1.1);a.b1=-.014;a.b2=.008;Ren&r=JI_(m,a,true);r.bola({.02,-.09,1.62},{.31,.23,.15},clay("#A9824E",nullptr,.95,.03),r.r);r.fita({{.02,-.33,1.62},{.02,-.18,1.755},{.02,.05,1.78}},.012,.012,clay("#6A4A2A"),r.r,2.5);}
R3_(s15_yi,15){double w=1-j_(q,5.45,5.85);Ato a;a.pos=P;a.yaw=-14;zoulu(a,q*3.53+.9,.22*w,.12);a.lean+=6;a.hR={.20,-.28,1.10};a.boca=shuo(t,2.);Ren&r=YI_(m,a,true);douli(r);tiao(r,1,.025*sin(q*3.53*2*PI+1)*w,.85);}
R3_(s15_liuzi,15){double w=1-j_(q,5.85,6.25);Ato a;a.pos=P;a.yaw=10;zoulu(a,q*3.48+.3,.22*w,.12);a.lean+=5;a.hL={-.26,-.12,1.36};a.hR={.26,-.12,1.36};a.olho=RISO;a.boca=RIRA;Ren&r=gente(m,NI,a,liuzi_());suoyi(r);douli(r,-4);}
R3_(s16_zhao,16){double e=Lp_[17][1]-S_[16],d=j_(q,e-1.2,e-.65),f=j_(q,e-.45,e+.05),w=j_(q,e+.15,e+.55);Ato a;a.pos=P;a.yaw=kk(q,Q1{{e-.3,4},{e+.4,-14}});a.pel=.72-.30*d+.30*f;a.lean=5+22*d-24*f;a.kn=.2+.5*d-.5*f;double y=-.62*(d);a.hL=mv({-.20,-.30,1.10},{-.24,-.36,.52},d-f*0.);a.hL=mv(a.hL,{-.27,-.08,.74},f);a.hR=mv(mv({.30,-.12,.86},{.24,-.30,.58},d),mv({.24,-.10,.78},{.17+.05*sin(t*5),-.27,1.30},w),f);a.boca=w>.5?RETA:shuo(t);if(q<2)a.boca=shuo(t);a.cab={8*d-8*f,kk(q,Q1{{0,-12},{1.2,10},{e+1.2,0},{e+2.,-14}}),0};huo_(a,t,3,.5);Ren&r=ZH_(m,a,true);(void)y;if(w>.3)mabu(r,a.hR+V3(0,-.03,.02),"#C9BFA8");
 if(f<.05){double z=-.46*d*.72;biandan(r,{-.20,-.62,1.13+z},{-.20,.60,1.12+z});double b=max(0.,.46+z)-0.;b=max(.145,.46+z);sheng(r,{-.20,-.58,1.12+z},{-.33,-.60,b+.16});sheng(r,{-.20,-.58,1.12+z},{-.07,-.60,b+.16});luokuang(r,{-.20,-.60,b},.92);}else{r.r=r.rb;luokuang(r,{-.20,-.60,.135},.92);r.fita({{-.42,-.42,.02},{0,-.50,.03},{.40,-.46,.02}},.017,.017,clay("#B48A52",nullptr,.6,.2),r.r,4);}}
R3_(s16_ni,16){Ato a;a.pos=P;double e=La_[18]-S_[16];a.yaw=148;a.hL={-.12,-.22,.92};a.hR={.12,-.22,.94};a.cab={kk(q,Q1{{0,2},{e,2},{e+.3,-12}}),kk(q,Q1{{0,-8},{2.,6}}),kk(q,Q1{{e+.4,0},{e+.8,8}})};huo_(a,t,0,.6);NI_(m,a);}
R3_(s17_jia,17){Ato a;a.pos=P;a.yaw=18;a.lean=8;a.hL={-.16,-.27,.79};a.hR={.18,-.27,.79};a.boca=RETA;a.cab={6,-6,0};{double b=pula(fmod(q+.5,1.5),.2,.6);a.pel+=.035*b;a.hL.z+=.05*b;a.hR.z+=.05*b;a.lean-=5*b;}huo_(a,t,1);Ren&r=JI_(m,a,true);for(int i=0;i<5;i++)r.fita({{-.32,-.32+.03*(i%2),.82+.035*i},{0,-.34,.83+.035*i},{.32,-.32+.02*(i%3),.82+.035*i}},.024,.022,clay(i%2?"#7A5638":"#5E4230"),r.r,3);}
inline void hu2(Ren&r,V3 g){auto c=clay("#B8743A",nullptr,.25,.7,.05);r.bola(g,{.105,.105,.095},c,r.r);r.fita({g+V3(-.10,0,.06),g+V3(0,0,.18),g+V3(.10,0,.06)},.010,.010,clay("#8A5228",nullptr,.3,.6),r.r,3);r.fita({g+V3(.09,-.01,0),g+V3(.16,-.02,.04),g+V3(.18,-.02,.10)},.022,.012,c,r.r,3);}
R3_(s17_yi,17){Ato a;a.pos=P;a.yaw=-20;a.hR={.26,-.22,.92};a.boca=TORTA;{double b=pula(fmod(q+.2,1.8),.5,.8);a.hR=a.hR+V3(0,-.04,.10)*b;a.cab.y+=kk(q,Q1{{0,-10},{.6,22},{1.4,22},{1.8,-14}});a.lean+=6*b;}huo_(a,t,2);Ren&r=YI_(m,a,true);hu2(r,a.hR+V3(.01,-.04,-.12));}
R3_(s17_liuzi,17){Ato a;a.pos=P;a.yaw=6;a.hL={-.13,-.24,.78};a.hR={.13,-.24,.78};a.olho=RISO;a.boca=SORR;{double b=pula(fmod(q,.9),.1,.45);a.pel+=.035*b;}huo_(a,t,3);Ren&r=gente(m,NI,a,liuzi_());for(int i=0;i<4;i++)wan_(r,{0,-.27,.84+.045*i},1,0);}
R3_(s18_ni,18){double z=La_[22]-S_[18];bool y=q>z-.1;Ato a;a.pos=P;a.yaw=kk(q,Q1{{0,12},{z-.1,14},{z+.2,-2}});a.hL={-.17,-.20,.74};a.hR=kk(q,Q3{{.2,{.18,-.20,.78}},{.7,{.12,-.30,1.03}},{z-.15,{.12,-.30,1.03}},{z+.15,{.20,-.30,1.14}}});a.cab={kk(q,Q1{{0,-4},{1.,-10},{z-.1,-8},{z+.15,2}})+4*mola(t,La_[22],10,6),kk(q,Q1{{0,0},{1.,16},{z-.1,14},{z+.1,0}}),y?0:7};a.olho=y?RISO:NORM;a.olhar={.1,.2};a.boca=y?RIRA:TORTA;a.b1=y?.02:.010;a.b2=y?0:-.004;a.pel=.72+.05*pula(t,La_[22]-.05,.32);huo_(a,t,0,.4);NI_(m,a);}
R3_(s19_zhao,19){Ato a;a.pos=P;a.yaw=kk(q,Q1{{0,-24},{1.8,-24},{2.3,26}});a.hL={-.27,-.16,.84};a.hR=kk(q,Q3{{0,{.20,-.26,.90}},{.5,{.38,-.22,1.10}},{1.6,{.36,-.22,1.06}},{2.3,{.22,-.28,.92}},{2.9,{.40,-.20,1.16}},{4.,{.38,-.22,1.10}}});a.boca=shuo(t);huo_(a,t,3);ZH_(m,a,true);}
R3_(s19_jia,19){Ato a;a.pos=P;a.yaw=30;a.lean=12+5*sin(t*2.4);a.hL={-.16,-.34,.66+.08*sin(t*2.4)};a.hR={.18,-.34,.66-.08*sin(t*2.4)};a.cab={12,0,0};a.boca=RETA;a.pel=.62;a.kn=.5;huo_(a,t,1,.4);JI_(m,a);}
R3_(s19_yi,19){Ato a;a.pos=P;a.yaw=-34;double c=.5+.5*sin(t*4.);a.hL={-.17,-.30,.90-.1*c};a.hR={.17,-.30,.80+.1*c};a.boca=SORR;huo_(a,t,2);Ren&r=YI_(m,a);mabu(r,{0,-.33,.86},"#B9A77E");}
R3_(s19_liuzi,19){Ato a;a.pos=P;zoulu(a,7.7*j_(q,0,4.9),.18*(1-j_(q,4.3,4.9)),.11);a.yaw=58;a.hL={-.13,-.24,.78};a.hR={.13,-.24,.78};a.olho=RISO;a.boca=SORR;Ren&r=gente(m,NI,a,liuzi_());for(int i=0;i<4;i++)wan_(r,{0,-.27,.84+.045*i},1,0);}
R3_(s20_jia,20){double u=j_(q,.55,1.05);Ato a=dun_(P,24);a.pel=mistura(.30,.70,j_(q,1.,1.5));a.kn=mistura(.6,.2,j_(q,1.,1.5));a.lean=mistura(24,2,u);a.hL=mv({-.13,-.46,.36},{-.18,-.30,mistura(.62,.92,j_(q,1.,1.5))},u);a.hR=mv({.15,-.46,.36},{.20,-.30,mistura(.62,.92,j_(q,1.,1.5))},u);a.cab={mistura(14,-2,u),0,0};a.boca=u>.6?RIRA:TORTA;huo_(a,t,1,.4);Ren&r=JI_(m,a);V3 g=(a.hL+a.hR)*.5;for(int i=0;i<5;i++)r.fita({g+V3(-.32,-.02+.03*(i%2),.02+.035*i),g+V3(0,-.04,.03+.035*i),g+V3(.32,-.02+.02*(i%3),.02+.035*i)},.024,.022,clay(i%2?"#7A5638":"#5E4230"),r.r,3);}
R3_(s21_yi,21){double u=j_(q,.1,.6);Ato a;a.pos=P;a.yaw=-128;a.lean=8*u;a.hL={-.14,-.26,.90};a.hR=mv({.20,-.24,.90},{.16,-.46,1.10},u);a.cab={-6*u,30,0};a.boca=SORR;{double c=sin(t*3.);a.hR=a.hR+V3(.025*c,0,.03*sin(t*4.2))*u;}huo_(a,t,2,.5);Ren&r=YI_(m,a);hu2(r,a.hR+V3(0,-.05,-.12));}
// ---- 22 23 小六子
inline void wans(Ren&r,V3 g,double t,double w){for(int i=0;i<6;i++)wan_(r,g+V3(.012*sin(i*2.)+w*.014*i*sin(t*13),0,.045*i),1,0);}
R3_(s22_liuzi,22){double z=Lp_[25][3]-S_[22],w=1-j_(q,z-.35,z);Ato a;a.pos=P;zoulu(a,4.02*min(1.,q/z),.17*w,.11);a.yaw=-50;a.hL={-.14,-.26,.82};a.hR={.14,-.26,.82};a.olho=q>z+.45?PASMO:RISO;a.boca=q>z+.45?O_:SORR;double f=j_(q,z,z+.4);if(w<.5){a.fL=mv({-.10,0,0},{-.12,-.30,.27},f);a.fR={.11,.06,0};a.lean=-7*f;}a.cab={q>z+.4?14.:0.,-6,0};Ren&r=gente(m,NI,a,liuzi_());wans(r,{0,-.29,.88},t,q>z+.45?.6:0);}
R3_(s22_ni,22){double z=Lp_[25][3]-S_[22],u=j_(q,z+.1,z+.4);Ato a=zuo_(P,38);a.lean=mistura(10,-6,u);a.hL=mv({-.12,-.30,.46},{-.30,-.24,.74},u);a.hR=mv({.13,-.30,.46},{.28,-.26,.78},u);a.cab={mistura(6,-14,u),10,0};a.olho=u>.5?PASMO:NORM;a.boca=u>.5?O_:TORTA;a.b1=.022*u;if(q<z){a.cab.y+=kk(q,Q1{{.4,0},{.7,-34},{1.3,-34},{1.6,18},{2.3,18},{2.6,-10}});double u2=j_(q,1.4,1.8);a.lean+=9*u2;a.pel-=.01*u2;a.hL=a.hL+V3(0,0,.05)*u2;a.hR=a.hR+V3(0,0,.05)*u2;}huo_(a,t,0,.4);xizi(NI_(m,a),t,0);}
R3_(s23_liuzi,23){double u=j_(q,.6,1.1);Ato a;a.pos=P;a.yaw=-50;a.lean=-9*(1-u);a.fL=mv({-.12,-.30,.27},{-.13,-.04,0},u);a.fR={.11,.06,0};a.hL={-.14,-.26,.82};a.hR={.14,-.26,.82};a.cab={14,-6,0};a.olho=PASMO;a.boca=O_;a.b1=.022;Ren&r=gente(m,NI,a,liuzi_());wans(r,{0,-.29,.88},t,.7*exp(-1.8*q));}
R3_(s23_ni,23){double u=j_(q,1.,1.4);Ato a=zuo_(P,38);a.lean=-6;a.hL=mv({-.30,-.24,.74},{-.16,-.30,.50},u);a.hR=kk(q,Q3{{0,{.28,-.26,.78}},{1.,{.28,-.26,.78}},{1.4,{.30,-.24,.86}}})+V3(.03*sin(t*8)*u,0,0);a.cab={-14,10,5*u};a.olho=u>.5?NORM:PASMO;a.boca=u>.5?RIRA:O_;a.b1=.022;xizi(NI_(m,a),t,0);}
// ---- 24 到 29 面汤
R3_(s24_ni,24){Ato a=zuo_(P,-30);double sh=.0035*sin(t*13)*(1-j_(q,4.4,5.2));a.lean=12;a.hL={-.075+sh,-.27,.50};a.hR={.080+sh,-.28,.51};a.cab={kk(q,Q1{{0,8},{1.2,8},{1.7,-8}}),kk(q,Q1{{0,0},{1.2,0},{1.7,-10}}),0};a.olho=q>4.5?RISO:q>1.4?NORM:MEIO;a.boca=q>4.6?SORR:TORTA;a.b1=.016;{double w=1-j_(q,4.4,5.);a.hL=a.hL+V3(0,0,.028*sin(t*8.6))*w;a.hR=a.hR+V3(0,0,-.028*sin(t*8.6))*w;}huo_(a,t,0,.4);a.pos.x+=sh;NI_(m,a);}
R3_(s24_zhao,24){double z=Lp_[27][2]-S_[24];double w=1-j_(q,.9,1.3);Ato a;a.pos=P;zoulu(a,2.8*j_(q,-.3,1.25),.15*w,.12);a.yaw=kk(q,Q1{{0,52},{z,42},{z+.35,-34},{z+1.5,-34},{z+2.,36}});a.lean=kk(q,Q1{{1.,3},{1.6,15},{z,15},{z+.4,2}});if(w<.5)a.pel=.72;double v=j_(q,z+.1,z+.4)*(1-j_(q,z+1.7,z+2.1));a.hR=mv(a.hR,{.40+.07*sin(t*7),-.18,1.18},v);a.cab={kk(q,Q1{{1.,0},{1.6,10},{z,10},{z+.3,-2}}),0,0};a.boca=v>.3?shuo(t):RETA;a.b1=.010;huo_(a,t,3,.4);ZH_(m,a);}
inline void di_zhao(Mundo&m,double t,V3 P,double u){Ato a=dun_(P,44);V3 g=mv({.01,-.36,.50},{.01,-.52,.53},u);a.hL=g+V3(-.13,.07,-.02);a.hR=g+V3(.12,.07,-.02);a.lean=8+5*u;a.cab={4,0,2};a.boca=SORR;{double w=u*pula(fmod(t,1.5),0.,.5);g=g+V3(0,-.02,.022)*w;a.hL=a.hL+V3(0,-.02,.022)*w;a.hR=a.hR+V3(0,-.02,.022)*w;a.cab.x+=7*w;}huo_(a,t,3,.5);wan_(ZH_(m,a),g,1.45,2);}
inline void di_ni(Mundo&m,double t,V3 P,double u,bool x){Ato a=zuo_(P,-38);a.lean=8+4*u;a.hL=mv({-.12,-.32,.46},{-.15,-.42,.45},u);a.hR=mv({.12,-.32,.46},{.13,-.42,.45},u);a.cab={mistura(0,8,u),0,0};a.olho=u>.4?PASMO:NORM;a.olhar={-.1,-.25};a.boca=x?RIRA:O_;a.b1=.020;{double c=sin(t*2.6);a.cab.y+=x?5*c:-14*pula(fmod(t,2.),.2,.9);a.lean+=3*c;if(x){a.hL.z+=.06+.02*sin(t*5);a.hR.z+=.06-.02*sin(t*5);}}huo_(a,t,0,.5);NI_(m,a);}
R3_(s25_zhao,25){di_zhao(m,t,P,j_(q,.5,1.3));}
R3_(s25_ni,25){di_ni(m,t,P,j_(q,.8,1.5),false);}
R3_(s26_zhao,26){di_zhao(m,t,P,1);}
R3_(s26_ni,26){di_ni(m,t,P,1,true);}
R3_(s27_ni,27){double e=Lp_[30][1]-S_[27],w=La_[31]-S_[27],u=j_(q,e-.1,e+.35)*(1-j_(q,w-.25,w+.2))+j_(q,w+1.5,w+1.9)*(1-j_(q,w+2.9,w+3.3));Ato a=zuo_(P,-10);a.lean=mistura(7,-2,u);V3 g=mv({0,-.36,.52},{0,-.335,.635},u);a.hL=g+V3(-.135,.035,-.025);a.hR=g+V3(.135,.035,-.025);bool n=q>w;a.cab={mistura(9,-7,u)+(n?-3.:0.),0,n?4.:0.};a.olho=(u>.4||n)?RISO:NORM;a.boca=u>.5?O_:n?SORR:RETA;{double b=(q<e-.15)?.5+.5*sin(q*4.6):0;a.lean+=6*b;a.cab.x+=6*b;if(b>.55)a.boca=O_;if(n&&u<.5){double x1=q-w;a.pel+=.014*pula(x1,.15,.5);}if(u>.8){}}huo_(a,t,0,.4);wan_(NI_(m,a),g,1.35,u>.9?1:2);}
R3_(s28_ni,28){Ato a=zuo_(P,-34);double z=Lp_[32][1]-S_[28];V3 g{-.02,-.44,.50+.02*pula(q,z+1.45,.3)};a.hL=g+V3(-.13,.05,-.02);a.hR=g+V3(.13,.05,-.02);a.lean=10;a.cab={-4,-4,4};a.olho=q>z+1.3?PASMO:RISO;a.boca=RIRA;{double p1=.5+.5*sin(t*4.4);g=g+V3(0,0,.022*p1);a.hL.z+=.022*p1;a.hR.z+=.022*p1;a.cab.x+=4*p1;}huo_(a,t,0,.6);wan_(NI_(m,a),g,1.35,q>z+1.5?1:0);}
R3_(s28_zhao,28){double z=Lp_[32][1]-S_[28],s=j_(q,z+.1,z+.6),u=j_(q,z+.9,z+1.3);Ato a;a.pos=P;a.yaw=kk(q,Q1{{0,-30},{z+.6,-34},{z+1.1,46}});a.pel=.60;a.kn=.4;a.lean=12;a.hL={-.18,-.28,.70};a.hR=mv(mv({.22,-.34,1.02},{.20,-.42,.90},s),{.12,-.38,.92},u);a.cab={6,0,0};a.boca=SORR;huo_(a,t,3,.4);Ren&r=ZH_(m,a);V3 g=a.hR;double dn=u>.5?-.24:-.30;r.fita({g+V3(0,-.03,.03),g+V3(-.02,-.09,dn*.4),g+V3(-.04,-.14,dn)},.013,.012,clay("#8A6238"),r.r,3);r.bola(g+V3(-.045,-.15,dn-.02),{.060,.060,.036},clay("#6E4A2A"),r.r);if(s>.9&&q<z+1.6)for(int i=0;i<4;i++)r.fita({g+V3(-.045+.02*i-.03,-.17,dn),g+V3(-.05+.022*i-.03,-.19,dn-.09),g+V3(-.045+.02*i-.03,-.18,dn-.17-.02*(i%2))},.007,.006,clay("#F1DDA8",nullptr,.5,.3,.1),r.r,2);}
R3_(s29_ni,29){double z=Lp_[33][1]-S_[29],u=j_(q,.2,.7)*(1-j_(q,D-1.0,D-.6)),v=j_(q,z,z+.4)*(1-j_(q,D-1.,D-.6));Ato a=zuo_(P,-10);a.lean=mistura(6,-5,u);V3 g=mv({0,-.36,.52},{0,-.335,.655+.03*v},u);a.hL=g+V3(-.135,.035,-.025);a.hR=g+V3(.135,.035,-.025);a.cab={mistura(4,-10,u),0,3*v};a.olho=RISO;a.boca=u>.5?O_:RIRA;huo_(a,t,0,.3);wan_(NI_(m,a),g,1.35,0);}
R3_(s29_zhao,29){Ato a=dun_(P,28);a.hL={-.22,-.26,.55};a.hR={.32,-.22,.80};a.olho=q>.9?PASMO:pisca(t,1)?MEIO:NORM;a.boca=q>.9?O_:SORR;a.b1=q>.9?.018:0;a.cab={2,kk(q,Q1{{.8,-4},{1.1,8}}),kk(q,Q1{{1.8,0},{2.4,6}})};{double u=j_(q,.9,1.05);a.lean-=9*u*(1-.6*j_(q,1.4,1.9));a.pel+=.03*pula(q,.88,.35);double c=j_(q,2.,2.4);a.lean+=9*c;}huo_(a,t,3,.4);Ren&r=ZH_(m,a);r.fita({{.32,-.25,.82},{.31,-.32,1.02},{.27,-.36,1.18}},.013,.012,clay("#8A6238"),r.r,3);r.bola({.265,-.365,1.21},{.055,.035,.045},clay("#6E4A2A"),r.r);}
// ---- 30 到 35 打听
R3_(s30_ni,30){Ato a=zuo_(P,-30);double z=Lp_[34][1]-S_[30],y=La_[35]-S_[30];double k=j_(q,z,z+.3)*(1-j_(q,y-.2,y+.2));a.hL={-.17,-.40,.42};a.hR=mv({.17,-.40,.42},{.24,-.36,.66+.03*sin(t*6)},k);a.lean=12;a.boca=k>.4?shuo(t):q>y+.8?O_:RETA;a.b1=.014;a.cab={0,q>y?-5.:0.,0};if(k<.4){double n1=pula(fmod(q,1.7),.1,.42);a.lean+=4*n1;if(q>y+2.2&&q<y+3.4){double u=pula(q,y+2.2,1.2);a.hR=a.hR+V3(.06,.05,.42)*u+V3(.03*sin(t*14),0,0)*u;}}huo_(a,t,0);NI_(m,a);}
R3_(s30_zhao,30){double y=La_[35]-S_[30],w=La_[36]-S_[30];Ato a=zuo_(P,34);double k=j_(q,y,y+.4);a.hL={-.17,-.32,.44};a.hR=mv({.17,-.32,.44},kk(q,Q3{{y,{.30,-.26,.60}},{y+.5,{.40,-.18,.80}},{y+1.6,{.36,-.22,.62}},{y+2.0,{.42,-.16,.92}},{y+3.4,{.40,-.2,.78}},{w+.2,{.30,-.3,.66}},{w+.7,{.44,-.10,.90}}}),k);a.boca=k>.3?shuo(t,.4):SORR;a.olho=pisca(t,1)?MEIO:NORM;a.cab={-2,kk(q,Q1{{y,0},{y+.6,16},{y+1.8,-4},{w+.6,18}}),0};huo_(a,t,3,.6);ZH_(m,a);}
R3_(s30_jia,30){Ato a=zuo_(P,24);double c=pula(q,2.,1.2)+pula(q,6.5,1.2);V3 g{.01,-.38,.46+.13*c};a.hL=g+V3(-.11,.05,-.01);a.hR=g+V3(.11,.05,-.01);a.olho=RISO;a.boca=c>.6?O_:SORR;a.cab={-5*c,0,0};huo_(a,t,1);wan_(JI_(m,a),g,1.1);}
R3_(s30_yi,30){Ato a=zuo_(P,-22);a.hR={.16,-.36,.42};a.boca=SORR;a.cab={0,kk(q,Q1{{3.,0},{3.4,-20},{6.,-20},{6.5,0}}),0};{double u=pula(fmod(q,3.1),.6,1.1);a.hL=a.hL+V3(.10,-.02,.20)*u;a.lean+=7*pula(fmod(q,3.1),2.,.9);}huo_(a,t,2);YI_(m,a);}
R3_(s30_liuzi,30){Ato a=zuo_(P,-8);a.hL={-.13,-.33,.42};a.hR={.13,-.33,.42};a.olho=q>7.?RISO:NORM;a.boca=SORR;{double u=pula(fmod(q,2.6),.5,.9);a.lean+=9*u;double p1=pula(fmod(q,2.6),1.6,.28)+pula(fmod(q,2.6),1.95,.28);a.hR.z+=.10*p1;a.hL.z+=.06*p1;}huo_(a,t,4,1.5);gente(m,NI,a,liuzi_());}
R3_(s31_ni,31){Ato a=zuo_(P,-26);a.lean=kk(q,Q1{{0,6},{.5,16}});a.hL={-.17,-.38,.42};a.hR=kk(q,Q3{{0,{.17,-.38,.44}},{.4,{.24,-.38,.62}},{1.5,{.26,-.36,.60}}});a.boca=q<1.65?shuo(t,.2):O_;a.b1=.018;a.cab={-4,0,3};huo_(a,t,0,.5);NI_(m,a);}
R3_(s32_zhao,32){Ato a=zuo_(P,26);double c=sin(t*9.)*exp(-1.2*q);a.lean=-3+2*c;a.hL={-.16,-.33,.44};a.hR=kk(q,Q3{{0,{.17,-.33,.44}},{.8,{.17,-.33,.46}},{1.2,{.30,-.36,.76}}});a.olho=q<1.?RISO:NORM;a.boca=q<.85?RIRA:shuo(t);a.cab={-8+3*c,0,4};huo_(a,t,3,.4);ZH_(m,a);}
R3_(s33_cun,33){Ato a;a.pos=P;a.yaw=-18;double c=sin(t*3.4);a.lean=9;a.hL={-.02+.13*c,-.32,.98};a.hR={.12+.13*c,-.34,.76};a.cab={6,kk(q,Q1{{0,0},{1.6,0},{2.,14}}),0};a.boca=q>1.8?RIRA:SORR;a.olho=q>1.8?RISO:NORM;huo_(a,t,1,.5);Ren&r=gente(m,LU,a,{.yi="#DCE6F2",.yi2="#A9BFD8",.bian="#34507A",.dai="#5B7FB0",.fa="#2A2020",.shi="#C24A3A",.tou=FAJI});V3 g=a.hL,h=a.hR,d=uni(h-g);r.fita({g-d*.12,h,h+d*.42},.014,.013,clay("#8A6238"),r.r,3);V3 e=h+d*.44;r.part([=](V3 p){return cone_(p,e,e+d*.26+V3(.05*c,0,0),.035,.105)+.006*sin(p.x*120);},e-V3(.4,.4,.45),e+V3(.4,.4,.2),clay("#C9A45C",nullptr,.95,.03),r.r,.010,5);}
R3_(s34_zhao,34){double z=Lp_[39][1]-S_[34];Ato a=zuo_(P,20);double k=j_(q,z,z+.5);a.hL=mv({-.18,-.33,.44},{-.32,-.24,.92+.03*sin(t*3)},k);a.hR=mv({.24,-.34,.62+.04*sin(t*5)},{.32,-.24,.94-.03*sin(t*3)},k);a.lean=mistura(8,-3,k);a.cab={mistura(6,-14,k),0,q<z?-4.:0.};a.boca=shuo(t);a.olho=k>.5?RISO:pisca(t,1)?MEIO:NORM;a.b1=k<.5?.014:.0;if(k<.5){double p1=pula(fmod(q,.95),.1,.4);a.hR.z-=.09*p1;a.lean+=6*p1;}huo_(a,t,3,.4);ZH_(m,a);}
R3_(s35_ni,35){double z=Lp_[40][1]-S_[35],w=La_[42]-S_[35];Ato a=zuo_(P,-34);double k=j_(q,.1,.4);a.lean=mistura(6,18,k)-8*j_(q,w-.2,w+.2);a.hL=mv({-.17,-.36,.42},{-.075,-.38,.62},k);a.hR=mv({.17,-.36,.42},{.080,-.39,.63},k);V3 l{-.17,-.34,.43};a.hL=mv(a.hL,l,j_(q,w-.1,w+.3));a.hR=mv(a.hR,{.17,-.34,.43},j_(q,w-.1,w+.3));bool u=q>w-.1;a.olho=u?RISO:NORM;a.boca=u?RIRA:q>z&&q<z+1.9?shuo(t):O_;a.b1=.018;a.cab={-3+(u?5*mola(t,La_[42]+.1,9,3):0),0,u?5.:0.};{double n1=pula(fmod(q,1.5),.2,.4);a.lean+=5*n1;if(!u&&k>.9){a.hL.x+=.014*sin(t*7);a.hR.x-=.014*sin(t*7);}if(u){a.pel+=.03*pula(q,w,.35)+.025*pula(q,w+.45,.3);}}huo_(a,t,0,.6);NI_(m,a);}
R3_(s35_zhao,35){double z=La_[41]-S_[35],p=j_(q,z,z+.35);Ato a=zuo_(P,38);a.hL={-.17,-.33,.44};double pa=pula(q,z+.45,.26)+pula(q,z+.78,.26);a.hR=mv({.17,-.33,.44},{.05,-.24-.07*pa,.60},p*(1-j_(q,z+1.4,z+1.8)));a.boca=q<z?SORR:q<z+2.8?shuo(t):RIRA;a.olho=q>z+2.6?RISO:NORM;a.cab={q>z?6*mola(t,La_[41]+.1,8,3):0.,0,0};if(q<z){double n1=pula(fmod(q,1.9),.6,.5);double u=pula(q,1.6,1.2);a.hR=a.hR+V3(-.05,0,.30)*u;}else a.lean-=6*p*(1-j_(q,z+1.4,z+1.8));huo_(a,t,3,.7);ZH_(m,a);}
// ---- 36 到 39 烤鞋、掷骰子
inline void gun(Ren&r,V3 g,double w){r.fita({g+V3(-.16,.14,-.07),g+V3(-.09,-.22,.10),g+V3(-.03,-.52,.25)},.013,.009,clay("#6A4E34"),r.r,3);caoxie(r,g+V3(-.03+.012*sin(w),-.50,.23));}
R3_(s36_ni,36){double z=Lp_[43][1]-S_[36],e=Lp_[43][2]-S_[36];Ato a=zuo_(P,50);a.lean=mistura(20,8,j_(q,e-.5,e));a.descalco=q>z+1.3;double u=j_(q,e-.45,e+.1);V3 g=mv({.10,-.44,.20},{.13,-.40,.46+.012*sin(t*1.8)},u);a.hR=g;a.hL=mv({-.10,-.44,.18},g+V3(-.18,.02,-.04),u);a.cab={mistura(14,0,u),mistura(0,6,u),0};a.olho=u>.6?RISO:NORM;a.boca=u>.6?RIRA:TORTA;huo_(a,t,0,.4);Ren&r=NI_(m,a);if(u>.05)gun(r,g,t*2.);}
inline void sz_(Ren&r,V3 p){r.part([=](V3 q){V3 e=q-p;return max(max(fabs(e.x),fabs(e.y)),fabs(e.z))-.026;},p-V3(.05,.05,.05),p+V3(.05,.05,.05),clay("#F6F0E0",nullptr,.4,.4,.2),r.r,.006,3);}
inline void du_yi(Mundo&m,double t,V3 P,double q){double c=fmod(q,1.9);bool th=c>.9;Ato a=dun_(P,40);a.lean=14;a.hL={-.18,-.30,.42};a.hR=th?kk(c,Q3{{.9,{.18,-.34,.70}},{1.05,{.20,-.50,.46}},{1.7,{.18,-.38,.50}}}):V3(.16+.03*sin(t*22),-.36,.70);a.cab={10,0,0};a.boca=th?RIRA:TORTA;a.b1=-.012;huo_(a,t,2,.4);Ren&r=YI_(m,a);r.r=r.rb;if(th)for(int i=0;i<3;i++){double u=min(1.,(c-.98-.03*i)/.45),h=u<0?0:.20*fabs(sin(u*PI*2.))*(1-u);if(u>0)sz_(r,{.16+.09*i+.02*u,-.48-.12*u-.05*(i%2),.03+h});}}
inline void du_jia(Mundo&m,double t,V3 P,double q){double c=fmod(q,1.9);bool w=c>1.4||q<.0;Ato a=dun_(P,-44);a.lean=12-8*w;double k=w?1:0;a.hL=mv({-.18,-.30,.48},{-.34,-.20,.92},k);a.hR=mv({.18,-.30,.48},{.30,-.22,.94},k);a.olho=w?RISO:NORM;a.boca=w?RIRA:O_;a.cab={w?0.:8.,0,0};huo_(a,t,1,.5);JI_(m,a);}
inline void du_liu(Mundo&m,double t,V3 P,double q){double c=fmod(q,1.9);bool w=c>1.4;Ato a=dun_(P,2);a.lean=14;a.cab={12,0,0};a.olho=w?RISO:PASMO;a.olhar={0,-.3};a.boca=w?RIRA:O_;{double u=j_(c,1.4,1.55)*(1-j_(c,1.75,1.9));a.hL=a.hL+V3(-.08,.06,.42)*u;a.hR=a.hR+V3(.08,.06,.42)*u;a.pel+=.05*u;a.lean+=(c<1.4?10*j_(c,.9,1.3):0)-10*u;}huo_(a,t,4,.5);gente(m,NI,a,liuzi_());}
R3_(s38_yi,38){du_yi(m,t,P,q);}
R3_(s38_jia,38){du_jia(m,t,P,q);}
R3_(s38_liuzi,38){du_liu(m,t,P,q);}
R3_(s36_yi,36){du_yi(m,t,P,q);}
R3_(s36_jia,36){du_jia(m,t,P,q+.1);}
R3_(s39_ni,39){double z=Lp_[46][1]-S_[39];Ato a=zuo_(P,50);bool w=q>z+.25;a.yaw=50;a.descalco=true;V3 g{.13,-.40,.46};a.hR=g;a.hL=g+V3(-.18,.02,-.04);a.cab={0,kk(q,Q1{{0,10},{z+.15,10},{z+.5,40}}),0};a.olho=w?NORM:RISO;a.boca=w?O_:RIRA;a.b1=w?.018:0;if(!w){}huo_(a,t,0,.5);gun(NI_(m,a),g,t*2.);}
// ---- 40 往后 书生
inline Ren& LIU(Mundo&m,Ato a){Ren&r=gente(m,LU,a,liu_());return r;}
R3_(s40_liu,40){Ato a;a.pos=P;a.yaw=4;a.hL={-.20,-.10,.88};a.hR={.21,-.24,1.0};a.lean=kk(q,Q1{{.5,0},{.9,9},{1.5,9},{1.9,0}});a.boca=q<1.9?shuo(t*.8):SORR;huo_(a,t,5,.4);Ren&r=LIU(m,a);shu(r,{-.21,-.02,.98});san(r,a.hR,1,{-.13,.16,1});}
R3_(s40_ni,40){Ato a=zuo_(P,146);a.descalco=true;a.hL={-.12,-.36,.44};a.hR={.12,-.36,.44};a.cab={0,-8,0};{double u=j_(q,.2,.6);a.lean-=5*u;}huo_(a,t,0,.6);NI_(m,a);}
R3_(s41_liu,41){Ato a;a.pos=P;a.yaw=kk(q,Q1{{0,-10},{7,4}});a.hL={-.20,-.10,.88};a.hR={.23,-.24,1.0};a.boca=SORR;a.cab={2,kk(q,Q1{{4.6,-6},{5.4,10}}),0};{double u=pula(q,1.1,1.5);a.lean+=13*u;a.cab.x+=8*u;}huo_(a,t,5,.5);Ren&r=LIU(m,a);shu(r,{-.21,-.02,.98});san(r,a.hR,1,{-.13,.16,1});}
R3_(s42_zhao,42){Ato a=zuo_(P,-60);a.yaw=26;double k=j_(q,.1,.45);a.hL={-.17,-.33,.44};a.hR=mv({.17,-.33,.44},{.40+.07*sin(t*6),-.16,.80},k);a.cab={-3,30,0};a.boca=shuo(t);a.olho=RISO;huo_(a,t,3,.5);ZH_(m,a);}
R3_(s42_ni,42){double z=La_[51]-S_[42];Ato a=zuo_(P,-20);a.descalco=true;double k=pula(q,z+.2,.5);a.lean=5+10*k;a.side=-8*k;a.pel+=.03*k;a.hL={-.20,-.24,.42};a.hR={.22,-.24,.42};a.boca=SORR;a.cab={0,kk(q,Q1{{0,-24},{z,-24},{z+.6,16}}),0};{double n1=pula(q,.7,.5);a.cab.x+=9*n1;a.pel+=.045*k;}huo_(a,t,0,.6);NI_(m,a);}
R3_(s43_liu,43){double z=Lp_[52][1]-S_[43];double c=j_(q,z-.75,z-.35);Ato a;a.pos=P;a.yaw=-8;a.hL={-.20,-.10,.88};a.hR=mv({.22,-.26,1.02},{.24,-.24,.94},c);a.lean=6*pula(q,z-.8,.7);a.boca=SORR;a.cab={kk(q,Q1{{0,6},{z-.4,12},{z+.5,-2}}),0,0};a.lean+=11*pula(q,z+.15,1.6);a.cab.x+=8*pula(q,z+.3,1.5);huo_(a,t,5,.4);Ren&r=LIU(m,a);shu(r,{-.21,-.02,.98});if(q<z-.55)san(r,a.hR,1,mv({-.13,.12,1},{.25,-.9,.55},j_(q,.6,z-.55)));else san(r,a.hR+V3(0,0,.08),0,{.20,-.12,-1});}
R3_(s44_ni,44){double z=Lp_[53][1]-S_[44],u=j_(q,z-.2,z+1.1);Ato a=zuo_(P,-22);a.descalco=true;a.lean=mistura(12,-4,u);a.hL=mv({-.15,-.46,.50},{-.10,-.21,.44},u);a.hR=mv({.13,-.47,.50},{.10,-.21,.45},u);a.cab={mistura(4,-2,u),kk(q,Q1{{0,-10},{z,4}}),0};a.olho=PASMO;a.olhar={-.10*u,.05};a.boca=u>.3?RETA:O_;a.b1=.022;a.b2=-.006;a.suor=u>.6;a.pel+=huxi(t);{double u2=u<.05?1:0;a.hL=a.hL+V3(0,.012*sin(t*7),.02*sin(t*7))*u2;a.hR=a.hR+V3(0,-.012*sin(t*7),-.02*sin(t*7))*u2;}NI_(m,a);}
R3_(s45_liu,45){Ato a;a.pos=P;a.yaw=-8;a.hL={-.20,-.10,.88};a.hR={.24,-.24,.94};a.boca=SORR;a.cab={3,0,kk(q,Q1{{2.6,2},{4.6,9}})};a.pel=.78;Ren&r=LIU(m,a);shu(r,{-.21,-.02,.98});san(r,a.hR+V3(0,0,.08),0,{.20,-.12,-1});}
R3_(s46_ni,46){Ato a=zuo_(P,-22);a.descalco=true;a.lean=-5;a.hL={-.10,-.21,.44};a.hR={.10,-.21,.45};a.cab={kk(q,Q1{{0,-2},{1.6,-2},{1.95,9}}),4,0};a.olho=PASMO;a.olhar={-.16,kk(q,Q1{{1.5,.05},{1.8,-.3}})};a.boca=RETA;a.b1=.024;a.b2=-.006;a.suor=true;a.pel+=huxi(t);{a.lean-=5*j_(q,.2,.5);a.cab.z+=8*j_(q,.7,1.1);a.pel+=.012*pula(q,.15,.3);}NI_(m,a);}
R3_(s47_liu,47){Ato a;a.pos=P;a.yaw=-14;double z=La_[59]-S_[47];a.fL={-.09,-.05,.0};a.fR={.09,-.05-.03*pula(q,z,.3),.03*pula(q,z,.3)+.03*pula(q,z+.34,.3)};a.hL={-.20,-.10,.88};a.hR={.20,-.08,.80};a.cab={2,0,10*j_(q,.5,1.6)};a.lean+=4*j_(q,.5,1.8);LIU(m,a);}
R3_(s48_liu,48){Ato a;a.pos=P;a.yaw=-14;a.fL={-.09,-.05,.0};a.fR={.09,-.05,0};a.hL={-.20,-.10,.88};a.hR={.20,-.08,.80};a.pel=.78+huxi(t);a.cab={0,0,10-16*j_(q,.4,1.5)};a.lean+=4;LIU(m,a);}
R3_(s49_liu,49){double u=j_(q,.3,1.3);Ato a;a.pos=P;a.yaw=mistura(-4,-18,j_(q,1.5,2.1));a.pel=mistura(.76,.27,u);a.kn=.5;a.fL=mv({-.09,-.05,0},{-.13,-.34,0},u);a.fR=mv({.09,-.05,0},{.13,-.34,0},u);a.lean=14*sin(PI*u)+3;a.hL=mv({-.22,-.05,.72},{-.14,-.34,.46},u);a.hR=mv({.22,-.05,.72},{.14,-.34,.46},u);double s=Lp_[62][2]-S_[49];a.cab={0,kk(q,Q1{{1.4,0},{2.,-14}}),kk(q,Q1{{s,0},{s+.4,7}})};a.olho=q>s?RISO:NORM;a.boca=SORR;a.pel+=huxi(t,5);LIU(m,a);}
R3_(s49_ni,49){double s=La_[63]-S_[49];bool g=q>s;Ato a=zuo_(P,6);a.descalco=true;a.lean=2;a.hL={-.17,-.34,.46};a.hR={.17,-.34,.46};a.cab={0,kk(q,Q1{{0,14},{s-.2,24},{s+.3,20}}),g?-5.:0.};a.olho=g?RISO:PASMO;a.olhar={.2,.05};a.boca=g?RIRA:RETA;a.b1=.022;a.b2=-.010;a.suor=true;a.pel+=huxi(t);{double b=j_(q,.4,1.1)*(1-.5*j_(q,s,s+.4));a.side-=9*b;a.cab.z+=5*b;a.pel+=.03*pula(q,s-.05,.35);if(g)a.cab.x+=7*pula(q,s+.35,.4);}NI_(m,a);}
R3_(s50_ni,50){double z=Lp_[64][1]-S_[50],u=j_(q,.4,1.2),b=j_(q,z+.2,z+1.);Ato a=zuo_(P,-52);a.descalco=true;V3 g=mv(mv({.12,-.34,.44},{.10,-.50,.56},u),{.08,-.28,.36},b);a.hR=g;a.hL=mv(mv({-.12,-.32,.44},{-.08,-.50,.56},u),{-.08,-.28,.36},b);a.lean=6+10*u-6*b;a.cab={4+6*b,kk(q,Q1{{0,10},{.6,34},{1.2,30},{z+.6,6}}),0};a.olho=PASMO;a.olhar={.2,0};a.boca=RETA;a.b1=.022;a.suor=true;a.pel+=huxi(t);Ren&r=NI_(m,a);if(u>.95)caoxie(r,g+V3(-.08,-.06,.02));}
R3_(s51_ni,51){double u=j_(q,.05,.4);Ato a=zuo_(P,6);a.lean=mistura(16,2,u);a.hL=mv({-.15,-.42,.18},{-.17,-.34,.46},u);a.hR=mv({.15,-.42,.18},{.17,-.34,.46},u);a.cab={mistura(12,0,u),kk(q,Q1{{.5,0},{.9,12},{1.4,12},{1.7,-3}}),0};a.olho=q>1.?PASMO:NORM;a.boca=q>.5?RIRA:RETA;a.olhar={q<1.5?.25:0.,0};a.b1=.022;a.b2=-.010;a.suor=true;a.pel+=huxi(t);{a.side-=6*j_(q,.8,1.2);if(q>1.5)a.cab.x+=6*pula(q,1.75,.4);}NI_(m,a);}
R3_(s51_liu,51){Ato a;a.pos=P;a.yaw=-18;a.pel=.27;a.kn=.5;a.fL={-.13,-.34,0};a.fR={.13,-.34,0};a.lean=3;a.hL={-.14,-.34,.46};a.hR={.14,-.34,.46};a.cab={0,-14,7};a.olho=RISO;a.boca=SORR;a.pel+=huxi(t,5);LIU(m,a);}
// ================= 表情表 =================
// 角色 → {本镜第几秒, 表情}。跟着旁白走：情绪变了才换，没写到的保持上一个。说话时只有嘴开合
static const int biao_ok_=[]{auto&B=BIAO_();auto L=[](int j,int k,int s){return Lp_[j][k]-S_[s];};auto A=[](int j,int s){return La_[j]-S_[s];};
 B["s0_ni"]={{0,"微笑"},{4.0,"开心"}};B["s0_jie"]={{0,"平静"},{3.9,"疑惑"},{4.8,"微笑"}};B["s0_lao"]={{0,"平静"},{4.4,"微笑"}};
 B["s1_jie"]={{0,"平静"},{2.4,"疑惑"},{L(1,2,1)+.12,"开心"}};B["s2_ni"]={{0,"开心"}};B["s2_jie"]={{0,"开心"}};B["s2_lao"]={{0,"笑眼"}};B["s2_jia"]={{0,"开心"}};
 B["s3_ni"]={{0,"吓到"},{2.6,"害怕"}};B["s5_ni"]={{0,"睡着"},{1.45,"吓到"}};B["s6_ni"]={{0,"吓到"},{1.3,"疑惑"},{A(7,6)-.1,"难受"}};
 {double z=A(9,7);B["s7_ni"]={{0,"难受"},{z,"疑惑"}};}B["s8_ni"]={{0,"疑惑"}};
 {double z=L(12,1,12);B["s12_ni"]={{0,"专注"},{z+.1,"疑惑"},{z+1.5,"失望"}};}{double z=L(14,1,14);B["s14_ni"]={{0,"难受"},{z+1.35,"吓到"}};}
 B["s15_zhao"]={{0,"生气"}};B["s15_jia"]={{0,"生气"}};B["s15_yi"]={{0,"难受"}};B["s15_liuzi"]={{0,"笑眼"}};
 {double e=L(17,1,16);B["s16_zhao"]={{0,"生气"},{e+.1,"平静"}};}B["s16_ni"]={{0,"疑惑"}};B["s17_jia"]={{0,"专注"}};B["s17_yi"]={{0,"疑惑"}};B["s17_liuzi"]={{0,"微笑"}};
 B["s18_ni"]={{0,"疑惑"},{A(22,18),"惊喜"}};B["s19_zhao"]={{0,"专注"}};B["s19_jia"]={{0,"专注"}};B["s19_yi"]={{0,"平静"}};B["s19_liuzi"]={{0,"微笑"}};B["s20_jia"]={{0,"专注"},{1.05,"得意"}};B["s21_yi"]={{0,"平静"}};
 {double z=L(25,3,22);B["s22_liuzi"]={{0,"微笑"},{z+.45,"吓到"}};B["s22_ni"]={{0,"疑惑"},{z+.15,"吓到"}};}B["s23_liuzi"]={{0,"吓到"},{1.3,"担心"}};B["s23_ni"]={{0,"吓到"},{1.2,"假笑"}};
 B["s24_ni"]={{0,"难受"},{4.5,"微笑"}};{double z=L(27,2,24);B["s24_zhao"]={{0,"平静"},{1.4,"担心"},{z+.2,"专注"}};}
 B["s25_zhao"]={{0,"微笑"}};B["s25_ni"]={{0,"难受"},{.9,"惊喜"}};B["s26_zhao"]={{0,"微笑"}};B["s26_ni"]={{0,"惊喜"}};
 {double e=L(30,1,27),w=A(31,27);B["s27_ni"]={{0,"微笑"},{e+.05,"喝汤"},{w-.15,"笑眼"},{w+1.6,"喝汤"},{w+3.0,"笑眼"}};}
 {double z=L(32,1,28);B["s28_ni"]={{0,"笑眼"},{z+1.3,"惊喜"}};}B["s28_zhao"]={{0,"微笑"}};B["s29_ni"]={{0,"微笑"},{.4,"喝汤"},{max(1.2,S_[30]-S_[29]-.8),"笑眼"}};B["s29_zhao"]={{0,"平静"},{.9,"吓到"},{2.1,"笑眼"}};
 {double z=L(34,1,30),y=A(35,30);B["s30_ni"]={{0,"微笑"},{z,"疑惑"},{y,"平静"},{y+1.6,"惊喜"},{y+3.4,"专注"}};}B["s30_zhao"]={{0,"微笑"}};B["s30_jia"]={{0,"笑眼"}};B["s30_yi"]={{0,"平静"}};B["s30_liuzi"]={{0,"平静"},{7.,"微笑"}};
 B["s31_ni"]={{0,"疑惑"}};B["s32_zhao"]={{0,"开心"},{.95,"得意"}};B["s33_cun"]={{0,"微笑"},{1.8,"笑眼"}};{double z=L(39,1,34);B["s34_zhao"]={{0,"担心"},{z+.1,"得意"}};}
 {double w=A(42,35),z=A(41,35);B["s35_ni"]={{0,"惊喜"},{w,"开心"}};B["s35_zhao"]={{0,"平静"},{z,"得意"},{z+2.7,"开心"}};}
 {double e=L(43,2,36);B["s36_ni"]={{0,"难受"},{e,"微笑"}};}{double z=L(46,1,39);B["s39_ni"]={{0,"开心"},{z+.25,"疑惑"}};}
 B["s40_liu"]={{0,"微笑"}};B["s40_ni"]={{0,"疑惑"}};B["s41_liu"]={{0,"微笑"}};B["s42_zhao"]={{0,"微笑"}};{double z=A(51,42);B["s42_ni"]={{0,"平静"},{z+.2,"微笑"}};}B["s43_liu"]={{0,"微笑"}};
 {double z=L(53,1,44);B["s44_ni"]={{0,"吓到"},{z,"害怕"}};}B["s45_liu"]={{0,"微笑"}};B["s46_ni"]={{0,"害怕"}};{double s=L(62,2,49);B["s49_liu"]={{0,"微笑"},{s,"笑眼"}};}{double s=A(63,49);B["s49_ni"]={{0,"害怕"},{s,"假笑"}};}
 B["s50_ni"]={{0,"害怕"}};B["s51_ni"]={{0,"专注"},{.6,"假笑"}};B["s51_liu"]={{0,"笑眼"}};return 1;}();
inline vector<Jue> juese(){return {{"s0_ni",S_[0],S_[1],"bai@5",s0_ni},
{"s2_ni",S_[2],S_[3],"bai@4",s2_ni},
{"s0_jie",S_[0],S_[1],"bai@5",s0_jie},
{"s0_lao",S_[0],S_[1],"bai@5",s0_lao},
{"s1_jie",S_[1],S_[2],"bai@5",s1_jie},
{"s2_jie",S_[2],S_[3],"bai@4",s2_jie},
{"s2_lao",S_[2],S_[3],"bai@4",s2_lao},
{"s2_jia",S_[2],S_[3],"bai@4",s2_jia},
{"s3_ni",S_[3],S_[4],"wu",s3_ni},
{"s3_hu",S_[3],S_[4],"wu",s3_hu,-0.07},
{"s5_ni",S_[5],S_[6],"wu@8",s5_ni,0.13},
{"s6_ni",S_[6],S_[7],"wu@11",s6_ni,0.13},
{"s7_ni",S_[7],S_[8],"wu@7",s7_ni,0.05},
{"s8_ni",S_[8],S_[9],"wu",s8_ni},
{"s12_ni",S_[12],S_[13],"wu@6",s12_ni},
{"s14_ni",S_[14],S_[15],"wu@3",s14_ni},
{"s15_zhao",S_[15],S_[16],"wu",s15_zhao,-.03},
{"s15_jia",S_[15],S_[16],"wu",s15_jia},
{"s15_yi",S_[15],S_[16],"wu",s15_yi},
{"s15_liuzi",S_[15],S_[16],"wu",s15_liuzi},
{"s16_zhao",S_[16],S_[17],"wu@5",s16_zhao,0.055},
{"s16_ni",S_[16],S_[17],"wu@5",s16_ni},
{"s17_jia",S_[17],S_[18],"wu@4",s17_jia},
{"s17_yi",S_[17],S_[18],"wu@4",s17_yi},
{"s17_liuzi",S_[17],S_[18],"wu@4",s17_liuzi},
{"s18_ni",S_[18],S_[19],"wu@3",s18_ni},
{"s19_zhao",S_[19],S_[20],"wu@6",s19_zhao,-0.10},
{"s19_jia",S_[19],S_[20],"wu@6",s19_jia},
{"s19_yi",S_[19],S_[20],"wu@6",s19_yi},
{"s19_liuzi",S_[19],S_[20],"wu@6",s19_liuzi},
{"s20_jia",S_[20],S_[21],"wu@12",s20_jia},
{"s21_yi",S_[21],S_[22],"wu",s21_yi,0.24},
{"s22_liuzi",S_[22],S_[23],"huang@12",s22_liuzi,0.14},
{"s22_ni",S_[22],S_[23],"huang@12",s22_ni,-0.15},
{"s23_liuzi",S_[23],S_[24],"huang@12",s23_liuzi,0.14},
{"s23_ni",S_[23],S_[24],"huang@12",s23_ni,-0.15},
{"s24_ni",S_[24],S_[25],"huang@12",s24_ni},
{"s24_zhao",S_[24],S_[25],"huang@12",s24_zhao},
{"s25_zhao",S_[25],S_[26],"huang@14",s25_zhao,-0.20},
{"s25_ni",S_[25],S_[26],"huang@14",s25_ni},
{"s26_zhao",S_[26],S_[27],"huang@20",s26_zhao,-0.20},
{"s26_ni",S_[26],S_[27],"huang@20",s26_ni},
{"s27_ni",S_[27],S_[28],"huang@12",s27_ni},
{"s28_ni",S_[28],S_[29],"huang@12",s28_ni},
{"s28_zhao",S_[28],S_[29],"huang@12",s28_zhao,-0.03},
{"s29_ni",S_[29],S_[30],"huang@13",s29_ni},
{"s29_zhao",S_[29],S_[30],"huang@13",s29_zhao,-.05},
{"s30_ni",S_[30],S_[31],"huang@13",s30_ni},
{"s30_zhao",S_[30],S_[31],"huang@13",s30_zhao,-0.08},
{"s30_jia",S_[30],S_[31],"huang@13",s30_jia},
{"s30_yi",S_[30],S_[31],"huang@13",s30_yi},
{"s30_liuzi",S_[30],S_[31],"huang@13",s30_liuzi},
{"s31_ni",S_[31],S_[32],"huang@11",s31_ni},
{"s32_zhao",S_[32],S_[33],"huang@11",s32_zhao,-0.12},
{"s33_cun",S_[33],S_[34],"bai",s33_cun,-0.06},
{"s34_zhao",S_[34],S_[35],"huang@11",s34_zhao,-0.08},
{"s35_ni",S_[35],S_[36],"huang@13",s35_ni},
{"s35_zhao",S_[35],S_[36],"huang@13",s35_zhao},
{"s36_ni",S_[36],S_[37],"huang@13",s36_ni,-0.30},
{"s38_yi",S_[38],S_[39],"huang@15",s38_yi,-0.20},
{"s38_jia",S_[38],S_[39],"huang@15",s38_jia},
{"s38_liuzi",S_[38],S_[39],"huang@15",s38_liuzi},
{"s36_yi",S_[36],S_[37],"huang@13",s36_yi,-0.20},
{"s36_jia",S_[36],S_[37],"huang@13",s36_jia},
{"s39_ni",S_[39],S_[40],"huang@12",s39_ni,-0.30},
{"s40_liu",S_[40],S_[41],"huang@9",s40_liu,-0.10},
{"s40_ni",S_[40],S_[41],"huang@9",s40_ni},
{"s41_liu",S_[41],S_[42],"huang",s41_liu,-0.10},
{"s42_zhao",S_[42],S_[43],"huang@13",s42_zhao,-.14},
{"s42_ni",S_[42],S_[43],"huang@13",s42_ni},
{"s43_liu",S_[43],S_[44],"huang@4",s43_liu,-0.10},
{"s44_ni",S_[44],S_[45],"huang@12",s44_ni},
{"s45_liu",S_[45],S_[46],"huang",s45_liu},
{"s46_ni",S_[46],S_[47],"huang@12",s46_ni},
{"s47_liu",S_[47],S_[48],"huang@12",s47_liu},
{"s48_liu",S_[48],S_[49],"huang@12",s48_liu},
{"s49_liu",S_[49],S_[50],"huang@13",s49_liu},
{"s49_ni",S_[49],S_[50],"huang@13",s49_ni},
{"s50_ni",S_[50],S_[51],"huang@13",s50_ni},
{"s51_ni",S_[51],S_[52],"huang@13",s51_ni},
{"s51_liu",S_[51],S_[52],"huang@13",s51_liu}};}

#pragma once
#include "dongku.hpp"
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
inline No* shen_(Ren&r){No*t=r.m.vazio({},r.r);t->l=r.T;return t;} // 跟着上身歪的节点，0 是胯
inline void xumian(Ren&r){auto w=clay("#F6F1E4",nullptr,.98,.02,.16);No*t=shen_(r);for(auto q:{V3(-.085,-.108,.155),V3(.080,-.150,-.105),V3(-.135,-.075,-.120)}){r.part([=](V3 p){V3 v=p-q;return ell(v,{0,0,0},{.036,.026,.030})+.006*sin(v.x*110)*sin(v.z*95);},q-V3(.06,.05,.05),q+V3(.06,.05,.05),w,t,.006,3);} // 露出来的棉絮
 r.fita({{.050,-.118,.215},{.075,-.130,.185},{.060,-.132,.160}},.007,.004,w,t,2);}
inline void duanhu(Ren&r,const string&c="#241C1C",bool chang=true){auto h=clay(c,nullptr,.85,.08,.04);for(int s:{-1,1})r.risco({{s*.012,-.118},{s*.055,-.122},{s*.098,-.146}},.012,.015,.004,h,.006); // 两撇胡子，chang 再加络腮
 if(!chang)return;vector<Ren::Me> L;for(int i=-5;i<=5;i++){double x=i*.047,z=-.205-.020*std::cos(i*.5)+.0036*i*i,y=-.90*sqrt(max(0.,.296*.296-x*x-z*z*.9));L.push_back({{x,y,z+.012},{x*1.02,y*1.03-.006,z-.030},{x*.98,y*.98,z-.066-.012*(i%2)},.030,.006});}auto f=r.mechas(L,.016);r.part(f,{-.30,-.34,-.36},{.30,.06,-.10},h,r.c,.0085,4);}
inline void douli(Ren&r,double tilt=-10){auto g=clay("#C79F5C",[](Aqui&h){V3 p(h.p);double a=atan2(p.y,p.x),R=hypot(p.x,p.y);double k=.80+.13*sin(a*46)+.10*(fmod(R*22,1.)<.16?-1.:0.);h.cor=lin("#D2AA66")*float(k);h.emi=h.cor*.06f;},.9,.05);No*n=r.m.vazio({0,.02,.10},r.c);n->l=lugar({0,.02,.10},{rad(tilt),0,0});r.part([](V3 p){double R=hypot(p.x,p.y);double d=(p.z-(.335-.62*R+.30*R*R))*.82;d=max(fabs(d)-.012,R-.52);return d*.9;},{-.56,-.56,-.06},{.56,.56,.38},g,n,.011,6);} // 斗笠
inline void suoyi(Ren&r,double L=.58){No*t=shen_(r);auto g=clay("#9A7A46",[](Aqui&h){V3 p(h.p);double a=atan2(p.x,-p.y);double k=.74+.20*sin(a*52+sin(p.z*30)*.8)+.12*sin(a*23+p.z*9);for(double z:{.225,.02,-.16})if(p.z<z&&p.z>z-.035)k*=.55;h.cor=lin("#B08C52")*float(max(.3,k));h.emi=h.cor*.05f;},.95,.02);
 r.part([=](V3 p){double a=atan2(p.x,-p.y),u=limita((.345-p.z)/L,0.,1.);double R=.105+.235*pow(u,.72)+.018*fabs(sin(u*9.4))+.006*sin(a*26);double d=(hypot(p.x,p.y*1.06)-R)*.80;d=fabs(d+.014)-.016;d=max(d,p.z-.345);d=max(d,(.345-L+.018*sin(a*17))-p.z);if(p.y<0)d=corte(d,-(fabs(p.x)-.030-.060*u),.012);return d;},{-.44,-.44,.33-L},{.44,.44,.38},g,t,.0115,6);
 r.fita({{-.06,-.13,.27},{0,-.155,.255},{.06,-.13,.27}},.009,.009,clay("#6A4E2A"),t,2.5);} // 蓑衣
inline void luokuang(Ren&r,V3 g,double s=1){F3 A=lin("#C79A56"),D=lin("#8E6530");r.part([=](V3 p){V3 q=(p-g)*(1/s);double R=.150+.045*limita((q.z+.14)/.28,0.,1.);double d=max(hypot(q.x,q.y)-R,fabs(q.z)-.14);d=max(d,-max(hypot(q.x,q.y)-R+.022,-.10-q.z));return d*s*.9;},g-V3(.24,.24,.18)*s,g+V3(.24,.24,.18)*s,clay("#C79A56",[=](Aqui&h){V3 q(h.p);q=q-g;int i=int(floor(atan2(q.y,q.x)*8)),j=int(floor(q.z/s*24));h.cor=((i+j)&1)?A:D;h.emi=h.cor*.05f;},.9,.05),r.r,.011,6);
 const char*C[4]={"#8B4A3A","#D8CDB4","#4F6F7F","#C2A873"};for(int i=0;i<4;i++)r.bola(g+V3(.075*std::cos(i*1.57+.5),.075*sin(i*1.57+.5),.135)*s,V3(.078,.070,.062)*s,clay(C[i],nullptr,.95,.03),r.r);}
inline void biandan(Ren&r,V3 a,V3 b){r.fita({a,(a+b)*.5+V3(0,0,.035),b},.017,.017,clay("#B48A52",nullptr,.6,.2),r.r,4);}
inline void sheng(Ren&r,V3 a,V3 b){r.fita({a,(a+b)*.5,b},.007,.007,clay("#7A5C36"),r.r,2);}
inline void wan_(Ren&r,V3 g,double s=1,int li=1){auto o=clay("#D9D4C4",[=](Aqui&h){double z=h.p.z-g.z;h.cor=lin(z>.030*s&&z<.040*s?"#5C7A8A":"#E2DCCB");h.emi=h.cor*.07f;},.3,.5,.1);r.part([=](V3 p){V3 q=(p-g)*(1/s);double d=corte(ell(q,{0,0,.045},{.088,.088,.088}),q.z-.045,.004);d=corte(d,-ell(q,{0,0,.050},{.076,.076,.074}),.004);return min(d,max(hypot(q.x,q.y)-.040,fabs(q.z+.040)-.012))*s;},g-V3(.11,.11,.07)*s,g+V3(.11,.11,.08)*s,o,r.r,.0065,4);
 if(!li)return;r.bola(g+V3(0,0,.022)*s,V3(.074,.074,.010)*s,clay("#E3BE78",nullptr,.2,.7,.12),r.r);if(li>1){r.bola(g+V3(.0,-.030,.050)*s,V3(.056,.046,.014)*s,clay("#FFFDF4",nullptr,.4,.4,.2),r.r);r.bola(g+V3(.0,-.034,.062)*s,V3(.026,.024,.017)*s,clay("#F2A52C",nullptr,.2,.7,.2),r.r);}} // 面汤，li=2 卧个鸡蛋
inline void san(Ren&r,V3 g,double open=1,V3 d=V3(.05,0,1)){d=uni(d);auto z=clay("#7A5638",nullptr,.5,.3);V3 top=g+d*.82;r.fita({g-d*.10,g+d*.3,top},.011,.010,z,r.r,3);if(open>0){V3 u=uni(cruz(d,V3(0,1,0))),v=cruz(d,u);auto p_=clay("#C9A66A",[=](Aqui&h){V3 q=V3(h.p)-top;double a=atan2(ponto(q,v),ponto(q,u)),R=hypot(ponto(q,u),ponto(q,v));double k=1-.22*(fabs(sin(a*8))<.10);h.cor=lin(R>.455?"#7A3A2C":"#D3AF70")*float(k);h.emi=h.cor*.08f;},.5,.25);r.part([=](V3 p){V3 q=p-top;double z=ponto(q,d),R=sqrt(max(0.,tam(q)*tam(q)-z*z));double e=fabs(z+.66*R*R+.10*R-.02)*.80-.009;return max(e,R-.50);},top-V3(.56,.56,.30),top+V3(.56,.56,.10),p_,r.r,.012,6);r.bola(top+d*.03,{.022,.022,.030},z,r.r);}
 else r.part([=](V3 p){return cone_(p,g+d*.10,g+d*.74,.018,.050);},g+d*.4-V3(.5,.5,.5),g+d*.4+V3(.5,.5,.5),clay("#C9A66A"),r.r,.009,5);} // 油纸伞
inline void shu(Ren&r,V3 g,double a=8){const char*C[3]={"#3F5F7A","#7A4A3A","#56704A"};for(int i=0;i<3;i++){V3 q=g+V3(.034*(i-1),0,.006*i);auto t=clay(C[i],[=](Aqui&h){V3 p=V3(h.p)-q;h.cor=lin(fabs(p.z)>.100||p.y>.066?"#EFE6D0":C[i]);h.emi=h.cor*.05f;},.8,.1);r.part([=](V3 p){V3 e=p-q;return max(max(fabs(e.x)-.013,fabs(e.y)-.075),fabs(e.z)-.108)-.003;},q-V3(.03,.10,.13),q+V3(.03,.10,.13),t,r.r,.006,3.5);}} // 夹着的几本书
inline void caoxie(Ren&r,V3 g){auto c=clay("#D0AC68",[](Aqui&h){V3 p(h.p);h.cor=lin("#D0AC68")*float(.80+.25*(sin((p.z+p.x)*150)>0));h.emi=h.cor*.06f;},.95,.03,.05);for(int s:{-1,1}){V3 q=g+V3(s*.085,0,-.075);r.part([=](V3 p){double d=ell(p,q,{.062,.040,.125});return corte(d,-ell(p,q+V3(0,-.040,.035),{.042,.040,.075}),.010);},q-V3(.09,.08,.15),q+V3(.09,.08,.15),c,r.r,.007,5);}} // 一双草鞋
inline void caoxi(Ren&r){F3 A=lin("#C6A25C"),D=lin("#97763E");auto t=clay("#C6A25C",[=](Aqui&h){V3 q(h.p);int i=int(floor(q.x*30)),j=int(floor((q.z-q.y)*24));h.cor=((i+j)&1)?A:D;h.emi=h.cor*.05f;},.95,.03);r.part([=](V3 p){double y=p.y,x=p.x;double hh=.365-1.05*(sqrt(pow(max(0.,-.20-y),2)+.0036)-.06)-.80*x*x+.008*sin(x*17+y*9);hh=.5*(hh+.02+sqrt((hh-.02)*(hh-.02)+.0012));double d=(fabs(p.z-hh)-.020)*.62;d=max(d,fabs(x+.02*sin(y*30))-.40);d=max(d,-y-.56+.03*sin(x*31));return max(d,y+.045);},{-.46,-.62,-.01},{.46,.02,.46},t,r.r,.0125,6);} // 半张破草席搭在腿上
// ================= 老虎 =================
struct Hupo{double yaw=38,s=.60,kou=0;V3 tou{8,6,0};double bu=0;}; // 转身、大小、张嘴、头的角度、迈步
inline F3 humao_(V3 p,double k){float n=ru_(F3(p.x*k,p.y*k*.35,p.z*k));return F3(1,1,1)*(.80f+.36f*n);} // 毛的深浅
inline void hu_(Mundo&m,V3 P,Hupo q){
 const F3 O=lin("#C8702C"),O2=lin("#E3A05A"),W=lin("#F1E6D2"),K=lin("#16100E");No*r=m.vazio(P);r->l=lugar(P,{0,0,rad(q.yaw)},{q.s,q.s,q.s});
 auto PT=[&](Fd f,V3 a,V3 b,Tinta c,No*pai,double st=.014,double px=6){return molda(m,f,a,b,c,pai,st,px);};
 // 身上的花纹：从脊背往下收尖，粗细不匀，有的分叉
 auto wen=[=](V3 p,double u,double dn){double n=ru_(F3(p.x*3.1+4,p.y*2.6,p.z*3.1)),n2=ru_(F3(p.x*7+1,p.y*5,p.z*7));double w=sin(u*2*PI+(n-.5)*4.6+(n2-.5)*1.4);double th=.12+.75*dn+(n2-.5)*.55;return double(sst(th,th+.16,w));};
 auto pi=clay("#C8702C",[=](Aqui&h){V3 p(h.p);double dn=limita((.80-p.z)/.42,0.,1.);bool leg=p.z<.42;F3 c=mixf(O,O2,sst(.80,.46,p.z));double bel=sst(.53,.47,p.z)*sst(.36,.40,p.z)*sst(.14,.09,fabs(p.x));c=mixf(c,W,bel*.8);c=mixf(c,W,sst(.03,-.08,p.y)*sst(.12,.03,fabs(p.x))*sst(.76,.60,p.z)*.9);c=mixf(c,W,sst(.09,.03,p.z)*.75);
   (void)leg;double lg=sst(.50,.40,p.z),s=mistura(wen(p,p.y*5.2+fabs(p.x)*.8,dn*.85)*sst(-.02,.06,p.y),wen(p,p.z*8.5+p.y*1.2,.50),lg);h.cor=mixf(c*humao_(p,30),K,s);h.emi=h.cor*.05f;},.88,.08,.07);
 double b=q.bu;V3 fa{-.15,-.16+.14*b,.055},fb{.15,.18-.14*b,.055};
 PT([=](V3 p){double d=ell(p,{0,.17,.66},{.215,.34,.265});d=uniao(d,ell(p,{0,.62,.655},{.185,.44,.205}),.10);d=uniao(d,ell(p,{0,1.02,.665},{.205,.30,.245}),.10);for(int s:{-1,1})d=uniao(d,ell(p,{s*.115,.10,.865},{.075,.18,.085}),.07);return uniao(d,cone_(p,{0,.02,.76},{0,-.26,.735},.185,.165),.10);},{-.32,-.52,.30},{.32,1.42,1.06},pi,r,.016,6);
 auto leg=[&](V3 a,V3 e,V3 w,V3 f,double r0,double r1){V3 lo{min(a.x,f.x)-.22,min(min(a.y,e.y),min(w.y,f.y))-.26,-.01},hi{max(a.x,f.x)+.22,max(max(a.y,e.y),max(w.y,f.y))+.26,a.z+.22};PT([=](V3 p){double d=uniao(cone_(p,a,e,r0,r1),cone_(p,e,w,r1,.058),.05);d=uniao(d,cone_(p,w,f+V3(0,.05,.03),.058,.056),.04);d=uniao(d,ell(p,f+V3(0,-.03,0),{.088,.115,.058}),.05);for(int i=-1;i<=1;i++)d=uniao(d,ell(p,f+V3(i*.045,-.115+.02*abs(i),-.008),{.030,.040,.038}),.012);return corte(d,.002-p.z,.008);},lo,hi,pi,r,.0125,6);
  for(int i=-1;i<=1;i++){V3 c=f+V3(i*.045,-.150+.02*abs(i),-.012);PT([=](V3 p){return cone_(p,c,c+V3(0,-.034,-.022),.0105,.002);},c-V3(.03,.07,.05),c+V3(.03,.03,.03),clay("#EDE3CC",nullptr,.3,.6),r,.006,2);}};
 leg({-.15,.10,.64},{-.165,.10+.4*fa.y,.37},{-.155,fa.y+.06,.17},fa,.125,.078);leg({.15,.10,.64},{.165,.16+.3*fb.y,.37},{.155,fb.y+.07,.17},fb,.125,.078);
 leg({-.13,1.04,.62},{-.165,.86,.38},{-.155,1.14,.23},{-.155,1.05,.055},.165,.095);leg({.13,1.04,.62},{.165,.98,.36},{.155,1.32,.24},{.155,1.26,.055},.165,.095);
 {vector<V3> T=Ren::suave({{0,1.24,.74},{.02,1.46,.62},{.02,1.66,.44},{.0,1.88,.42},{-.03,2.04,.58},{-.05,2.06,.78}},8);auto tc=clay("#C8702C",[=](Aqui&h){V3 p(h.p);double u=0,B=9;for(size_t i=0;i<T.size();i++){double d=tam(p-T[i]);if(d<B)B=d,u=i/(T.size()-1.);}h.cor=mixf(mixf(O,O2,.4)*humao_(p,30),K,max(sst(.1,.4,sin(u*46)),sst(.86,.88,u)));h.emi=h.cor*.05f;},.9,.06);PT([=](V3 p){double d=9;for(size_t i=0;i+1<T.size();i++)d=min(d,cone_(p,T[i],T[i+1],.050,.048));return d;},{-.16,1.12,.30},{.16,2.20,.94},tc,r,.012,5);}
 // 头
 No*c=m.vazio({},r);V3 H{0,-.42,.80};c->l=lugar(H,{rad(q.tou.x),rad(q.tou.z),rad(q.tou.y)},{1.16,1.16,1.16});double o=.105*q.kou;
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
// ================= 分镜 =================
#define JS(n) inline void n(Mundo&m,double t,V3 P)
inline Ato zuo_(V3 P,double yaw){Ato a;a.pos=P;a.yaw=yaw;a.pel=.215;a.kn=.55;a.fL={-.17,-.36,0};a.fR={.17,-.36,0};a.lean=5;a.hL={-.17,-.33,.50};a.hR={.17,-.33,.50};return a;} // 坐地上，膝盖支着
// 1 2 面摊
JS(s1_ni){Ato a;a.pos=P;a.yaw=16;a.hL={-.20,-.26,.94};a.hR={.34,-.16,1.10};a.boca=RIRA;a.olho=RISO;Ren&r=gente(m,NI,a,ni_());mabu(r,{-.20,-.30,.97});}
JS(s1_jie){Ato a;a.pos=P;a.yaw=-52;zoulu(a,.4,.12,.09);a.pel=.77;a.lean=1;a.cab={0,-8,0};a.boca=RETA;gente(m,LU,a,jie_());}
JS(s1_lao){Ato a;a.pos=P;a.yaw=-38;a.hL={-.20,.12,.82};a.hR={.17,-.24,.92};a.boca=SORR;gente(m,LU,a,lao_());}
JS(s2_jie){Ato a;a.pos=P;a.yaw=-34;a.hL={-.10,-.30,.98};a.hR={.12,-.30,.98};a.olho=RISO;a.boca=RIRA;wan_(gente(m,LU,a,jie_()),{.01,-.36,1.0},1.1);}
JS(s2_lao){Ato a;a.pos=P;a.yaw=30;a.hL={-.34,-.18,1.26};a.hR={.13,-.30,1.0};a.olho=RISO;a.boca=RIRA;a.cab={-6,0,0};wan_(gente(m,LU,a,lao_()),{-.36,-.22,1.31},1.1);}
JS(s2_jia){Ato a;a.pos=P;a.yaw=-20;a.hL={-.30,-.10,1.24};a.hR={.32,-.12,1.30};a.olho=RISO;a.boca=RIRA;gente(m,LU,a,{.yi="#C8D6E8",.yi2="#7F9CC4",.bian="#34507A",.dai="#C89A3A",.shi="#34507A",.tou=FAJI});}
// 3 老虎
JS(s3_ni){Ato a;a.pos=P;a.yaw=-10;zoulu(a,.55,.26,.14);a.lean=14;a.hL={-.34,-.16,1.10};a.hR={.36,-.10,.92};a.olho=PASMO;a.boca=O_;a.b1=.024;a.b2=-.008;a.suor=true;xumian(gente(m,NI,a,ni_()));}
JS(s3_hu){hu_(m,P,{.yaw=-16,.s=.98,.kou=1.15,.tou={4,-2,5},.bu=1});}
JS(h1){hu_(m,P,{.yaw=38,.s=.56,.kou=0,.tou={10,-24,0},.bu=1});}
JS(h2){hu_(m,P+V3(0,0,-.75),{.yaw=6,.s=1.45,.kou=0,.tou={6,0,4},.bu=1});}
// 4 神像后头冻醒
JS(s4_ni){Ato a=zuo_(P,-24);a.lean=10;a.hL={-.10,-.30,.44};a.hR={.13,-.31,.46};a.cab={-6,8,12};a.olho=MEIO;a.boca=TORTA;a.b1=.016;a.descalco=true;Ren&r=gente(m,NI,a,ni_());xumian(r);caoxi(r);}
// 5 6 找吃的
JS(s5_ni){Ato a;a.pos=P;a.yaw=158;a.hL={-.10,-.20,.92};a.hR={.12,-.20,.96};a.cab={-14,0,0};xumian(gente(m,NI,a,ni_()));}
JS(s6_ni){Ato a;a.pos=P;a.yaw=40;a.pel=.80;a.lean=17;a.fL={-.10,.05,.065};a.fR={.10,.02,.065};a.hL={-.14,-.36,.95};a.hR={.22,-.36,.95};a.cab={13,8,0};a.boca=O_;a.b1=.012;xumian(gente(m,NI,a,ni_()));}
// 8 9 行脚商进来
JS(s8_zhao){Ato a;a.pos=P;a.yaw=6;zoulu(a,.45,.24,.13);a.lean=8;a.hL={-.20,-.30,1.10};a.hR={.36,-.04,.86};a.boca=RIRA;a.b1=-.016;a.b2=.008;Ren&r=gente(m,NI,a,zhao_());duanhu(r);suoyi(r);douli(r);biandan(r,{-.20,-.62,1.13},{-.19,.60,1.12});sheng(r,{-.20,-.58,1.12},{-.34,-.60,.62});sheng(r,{-.20,-.58,1.12},{-.08,-.60,.62});luokuang(r,{-.21,-.60,.46},.92);}
JS(s8_jia){Ato a;a.pos=P;a.yaw=14;zoulu(a,1.4,.24,.13);a.lean=6;a.hL={-.27,-.12,1.40};a.hR={.27,-.12,1.40};a.boca=TORTA;a.b1=-.014;a.b2=.008;Ren&r=gente(m,NI,a,jia_());suoyi(r);r.bola({.02,-.09,1.62},{.31,.23,.15},clay("#A9824E",nullptr,.95,.03),r.r);r.fita({{.02,-.33,1.62},{.02,-.18,1.755},{.02,.05,1.78}},.012,.012,clay("#6A4A2A"),r.r,2.5);}
JS(s8_yi){Ato a;a.pos=P;a.yaw=-14;zoulu(a,.6,.22,.12);a.lean=9;a.hR={.20,-.28,1.10};a.boca=O_;Ren&r=gente(m,NI,a,yi_());duanhu(r,"#2A2220",false);suoyi(r);douli(r);biandan(r,{.20,-.60,1.10},{.19,.6,1.10});sheng(r,{.20,-.56,1.10},{.32,-.58,.60});sheng(r,{.20,-.56,1.10},{.09,-.58,.60});luokuang(r,{.21,-.58,.44},.85);}
JS(s8_liuzi){Ato a;a.pos=P;a.yaw=10;zoulu(a,1.5,.22,.12);a.lean=8;a.hL={-.26,-.12,1.36};a.hR={.26,-.12,1.36};a.olho=RISO;a.boca=RIRA;Ren&r=gente(m,NI,a,liuzi_());suoyi(r);douli(r,-4);}
JS(s9_ni){Ato a;a.pos=P;a.yaw=148;a.hL={-.12,-.22,.92};a.hR={.12,-.22,.94};xumian(gente(m,NI,a,ni_()));}
JS(s9_zhao){Ato a;a.pos=P;a.yaw=-14;a.hL={-.30,-.14,.88};a.hR={.17,-.27,1.30};a.boca=RETA;a.olho=NORM;a.cab={0,0,-4};Ren&r=gente(m,NI,a,zhao_());duanhu(r);suoyi(r);mabu(r,{.17,-.30,1.32},"#C9BFA8");}
JS(s9_jia){Ato a;a.pos=P;a.yaw=24;a.lean=10;a.hL={-.16,-.30,.80};a.hR={.18,-.30,.80};a.boca=RETA;a.cab={8,0,0};Ren&r=gente(m,NI,a,jia_());suoyi(r);for(int i=0;i<5;i++)r.fita({{-.32,-.32+.03*(i%2),.82+.035*i},{0,-.34,.83+.035*i},{.32,-.32+.02*(i%3),.82+.035*i}},.024,.022,clay(i%2?"#7A5638":"#5E4230"),r.r,3);}
JS(s9_yi){Ato a;a.pos=P;a.yaw=-30;a.hR={.26,-.22,.92};a.boca=TORTA;Ren&r=gente(m,NI,a,yi_());duanhu(r,"#2A2220",false);suoyi(r);r.bola({.27,-.26,.80},{.105,.105,.095},clay("#B8743A",nullptr,.25,.7,.05),r.r);r.fita({{.17,-.26,.86},{.27,-.26,.98},{.37,-.26,.86}},.010,.010,clay("#8A5228",nullptr,.3,.6),r.r,3);r.fita({{.36,-.27,.80},{.43,-.28,.84},{.45,-.28,.90}},.022,.012,clay("#B8743A",nullptr,.25,.7),r.r,3);}
// 10 小六子差点踩着你
JS(s10_ni){Ato a=zuo_(P,38);a.lean=-6;a.hL={-.30,-.24,.74};a.hR={.28,-.26,.78};a.cab={-14,10,0};a.olho=PASMO;a.boca=O_;a.b1=.022;a.descalco=true;Ren&r=gente(m,NI,a,ni_());xumian(r);caoxi(r);}
JS(s10_liuzi){Ato a;a.pos=P;a.yaw=-50;a.lean=-9;a.fL={-.12,-.30,.26};a.fR={.11,.06,0};a.hL={-.14,-.26,.82};a.hR={.14,-.26,.82};a.cab={14,-6,0};a.olho=PASMO;a.boca=O_;a.b1=.022;Ren&r=gente(m,NI,a,liuzi_());for(int i=0;i<6;i++)wan_(r,{.012*sin(i*2.),-.29,.88+.045*i},1,0);}
// 11 12 一碗面汤
JS(s11_ni){Ato a=zuo_(P,-38);a.lean=10;a.hL={-.14,-.42,.42};a.hR={.12,-.42,.43};a.cab={6,0,0};a.olho=PASMO;a.olhar={-.1,-.25};a.boca=O_;a.b1=.020;xumian(gente(m,NI,a,ni_()));}
JS(s11_zhao){Ato a;a.pos=P;a.yaw=44;a.pel=.30;a.kn=.6;a.fL={-.17,-.14,0};a.fR={.17,-.16,0};a.lean=10;a.hL={-.12,-.43,.50};a.hR={.13,-.43,.50};a.boca=SORR;a.cab={4,0,0};Ren&r=gente(m,NI,a,zhao_());duanhu(r);wan_(r,{.01,-.50,.52},1.45,2);}
JS(s12_ni){Ato a=zuo_(P,-10);a.lean=-3;a.hL={-.135,-.31,.60};a.hR={.135,-.31,.60};a.cab={-9,0,0};a.olho=RISO;a.boca=O_;Ren&r=gente(m,NI,a,ni_());xumian(r);wan_(r,{0,-.345,.625},1.35,0);}
JS(s12_zhao){Ato a;a.pos=P;a.yaw=26;a.pel=.30;a.kn=.6;a.fL={-.17,-.14,0};a.fR={.17,-.16,0};a.hL={-.22,-.26,.62};a.hR={.30,-.24,.86};a.olho=PASMO;a.boca=O_;a.b1=.018;Ren&r=gente(m,NI,a,zhao_());duanhu(r);r.fita({{.30,-.27,.88},{.28,-.34,1.08},{.24,-.38,1.24}},.013,.012,clay("#8A6238"),r.r,3);r.bola({.235,-.385,1.27},{.055,.035,.045},clay("#6E4A2A"),r.r);}
// 13 围着火堆打听
JS(s13_ni){Ato a=zuo_(P,-30);a.hL={-.17,-.40,.38};a.hR={.17,-.40,.40};a.lean=12;a.olho=NORM;a.boca=O_;a.b1=.014;a.b2=.006;xumian(gente(m,NI,a,ni_()));}
JS(s13_zhao){Ato a=zuo_(P,34);a.hL={-.17,-.32,.40};a.hR={.40,-.18,.66};a.olho=RISO;a.boca=RIRA;a.cab={-4,0,4};duanhu(gente(m,NI,a,zhao_()));}
JS(s13_jia){Ato a=zuo_(P,24);a.hL={-.10,-.34,.44};a.hR={.12,-.34,.44};a.olho=RISO;a.boca=SORR;wan_(gente(m,NI,a,jia_()),{.01,-.40,.46},1.1);}
JS(s13_yi){Ato a=zuo_(P,-22);a.hR={.16,-.36,.42};a.boca=SORR;Ren&r=gente(m,NI,a,yi_());duanhu(r,"#2A2220",false);}
JS(s13_liuzi){Ato a=zuo_(P,-8);a.hL={-.13,-.33,.42};a.hR={.13,-.33,.42};a.boca=RIRA;gente(m,NI,a,liuzi_());}
// 14 烤草鞋，掷骰子
JS(s14_ni){Ato a=zuo_(P,50);a.lean=8;a.descalco=true;a.hL={-.06,-.38,.42};a.hR={.14,-.40,.46};a.cab={0,6,0};a.olho=RISO;a.boca=RIRA;Ren&r=gente(m,NI,a,ni_());xumian(r);r.fita({{-.02,-.24,.38},{.04,-.60,.56},{.10,-.92,.72}},.013,.009,clay("#6A4E34"),r.r,3);caoxie(r,{.10,-.90,.70});}
JS(s14_yi){Ato a;a.pos=P;a.yaw=40;a.pel=.27;a.kn=.6;a.lean=14;a.hL={-.18,-.30,.40};a.hR={.20,-.44,.46};a.cab={10,0,0};a.boca=RIRA;a.b1=-.012;Ren&r=gente(m,NI,a,yi_());duanhu(r,"#2A2220",false);for(int i=0;i<3;i++)r.bola({.16+.09*i,-.54,.36-.11*(i%2)},{.034,.034,.034},clay("#F6F0E0",nullptr,.4,.4,.2),r.r);}
JS(s14_jia){Ato a;a.pos=P;a.yaw=-44;a.pel=.27;a.kn=.6;a.lean=12;a.hL={-.34,-.20,1.08};a.hR={.30,-.22,1.10};a.olho=RISO;a.boca=RIRA;gente(m,NI,a,jia_());}
JS(s14_liuzi){Ato a;a.pos=P;a.yaw=2;a.pel=.27;a.kn=.6;a.lean=14;a.hL={-.18,-.30,.52};a.hR={.17,-.32,.54};a.cab={12,0,0};a.olho=PASMO;a.olhar={0,-.3};a.boca=O_;gente(m,NI,a,liuzi_());}
JS(s14_zhao){Ato a;a.pos=P;a.yaw=-40;a.pel=.27;a.kn=.6;a.lean=10;a.boca=RIRA;a.hL={-.18,-.34,.60};a.hR={.2,-.3,.6};duanhu(gente(m,NI,a,zhao_()));}
// 15 到 19 书生
JS(s15_liu){Ato a;a.pos=P;a.yaw=4;a.hL={-.20,-.10,.88};a.hR={.21,-.24,1.0};a.boca=SORR;Ren&r=gente(m,LU,a,liu_());shu(r,{-.21,-.02,.98});san(r,a.hR,1,{-.13,.16,1});}
JS(s15_ni){Ato a=zuo_(P,146);a.descalco=true;a.hL={-.12,-.36,.42};a.hR={.12,-.36,.42};xumian(gente(m,NI,a,ni_()));}
JS(s15_zhao){Ato a=zuo_(P,-158);gente(m,NI,a,zhao_());}
JS(s16_liu){Ato a;a.pos=P;a.yaw=-8;a.hL={-.20,-.10,.88};a.hR={.24,-.24,.94};a.boca=SORR;a.cab={3,0,3};Ren&r=gente(m,LU,a,liu_());shu(r,{-.21,-.02,.98});san(r,a.hR+V3(0,0,.08),0,{.20,-.12,-1});}
JS(s17_ni){Ato a=zuo_(P,-22);a.descalco=true;a.lean=-6;a.hL={-.10,-.21,.42};a.hR={.10,-.21,.43};a.cab={-2,4,0};a.olho=PASMO;a.olhar={-.18,.05};a.boca=RETA;a.b1=.024;a.b2=-.006;a.suor=true;xumian(gente(m,NI,a,ni_()));}
JS(s18_liu){Ato a;a.pos=P;a.yaw=-14;a.fL={-.09,-.05,.0};a.fR={.09,-.05,0};a.hL={-.20,-.10,.88};a.hR={.20,-.08,.80};gente(m,LU,a,liu_());}
JS(s19_ni){Ato a=zuo_(P,6);a.hL={-.17,-.34,.44};a.hR={.17,-.34,.44};a.lean=2;a.cab={0,10,-4};a.olho=NORM;a.boca=RIRA;a.b1=.022;a.b2=-.010;a.suor=true;xumian(gente(m,NI,a,ni_()));}
JS(s19_liu){Ato a;a.pos=P;a.yaw=-16;a.pel=.24;a.kn=.5;a.fL={-.13,-.34,0};a.fR={.13,-.34,0};a.hL={-.14,-.34,.42};a.hR={.14,-.34,.42};a.cab={2,-12,5};a.olho=RISO;a.boca=SORR;gente(m,LU,a,liu_());}
inline vector<Jue> juese(){return {{"s1_ni",0,2,"bai@8",s1_ni},
{"s1_jie",0,1,"bai@8",s1_jie},
{"s1_lao",0,1,"bai@8",s1_lao},
{"s2_jie",1,2,"bai@5",s2_jie},
{"s2_lao",1,2,"bai@5",s2_lao},
{"s2_jia",1,2,"bai@5",s2_jia},
{"s3_ni",2,3,"wu",s3_ni},
{"s3_hu",2,3,"wu",s3_hu},
{"h1",40,41,"bai",h1},
{"h2",40,41,"bai",h2},
{"s4_ni",3,4,"wu@12",s4_ni,0.13},
{"s5_ni",4,5,"wu",s5_ni},
{"s6_ni",5,6,"wu@6",s6_ni},
{"s8_zhao",7,8,"wu",s8_zhao},
{"s8_jia",7,8,"wu",s8_jia},
{"s8_yi",7,8,"wu",s8_yi},
{"s8_liuzi",7,8,"wu",s8_liuzi},
{"s9_ni",8,9,"wu@5",s9_ni},
{"s9_zhao",8,9,"wu@5",s9_zhao},
{"s9_jia",8,9,"wu@5",s9_jia},
{"s9_yi",8,9,"wu@5",s9_yi},
{"s10_ni",9,10,"huang@13",s10_ni,-0.15},
{"s10_liuzi",9,10,"huang@13",s10_liuzi,0.14},
{"s11_ni",10,11,"huang@15",s11_ni},
{"s11_zhao",10,11,"huang@15",s11_zhao,-0.20},
{"s12_ni",11,12,"huang@14",s12_ni},
{"s12_zhao",11,12,"huang@14",s12_zhao},
{"s13_ni",12,13,"huang@14",s13_ni},
{"s13_zhao",12,13,"huang@14",s13_zhao},
{"s13_jia",12,13,"huang@14",s13_jia},
{"s13_yi",12,13,"huang@14",s13_yi},
{"s13_liuzi",12,13,"huang@14",s13_liuzi},
{"s14_ni",13,14,"huang@13",s14_ni,-.32},
{"s14_yi",13,14,"huang@13",s14_yi,-0.22},
{"s14_jia",13,14,"huang@13",s14_jia},
{"s14_liuzi",13,14,"huang@13",s14_liuzi},
{"s14_zhao",13,14,"huang@13",s14_zhao},
{"s15_liu",14,15,"huang@11",s15_liu,-0.12},
{"s15_ni",14,15,"huang@11",s15_ni},
{"s15_zhao",14,15,"huang@11",s15_zhao},
{"s16_liu",15,16,"huang@3",s16_liu},
{"s17_ni",16,17,"huang@16",s17_ni},
{"s18_liu",17,18,"huang@12",s18_liu},
{"s19_ni",18,19,"huang@15",s19_ni},
{"s19_liu",18,19,"huang@15",s19_liu}};}

#pragma once
#pragma GCC diagnostic ignored "-Wdeprecated"
#include "ni.hpp"
// 圆脑袋、粗黑边、细长身子的立体小人。
// 三种身板：NI 短褂长裤（少年、伙计、村民） ZHOU 长袍围裙（老人、匠人、大娘） LU 宽袖长袍（修士、师姐）
// 换脸、换发型、换衣服用 Xiang，空着的项就用身板原来的样子。例：
//   Xiang shijie{.yi="#E9D5E4",.bian="#7A4E86",.dai="#B24C7A",.tou=PIFA,.nv=true};
//   gente(m,LU,{.pos=P,.olho=RISO},shijie);
enum Quem{NI,ZHOU,LU};
// 发型：原样 光头 发髻 短发 高马尾 披发 双丸子 头巾 老人稀发
enum Toufa{YUANYANG,GUANGTOU,FAJI,DUANFA,MAWEI,PIFA,SHUANGWAN,TOUJIN,LAOREN};
struct Xiang{
 string pi,yi,yi2,bian,li,dai,ku,xie; // 皮肤 衣服 衣服下半截 领口袖口的边 里衣 腰带 裤子 鞋，都写 "#RRGGBB"
 string fa,shi;                       // 头发颜色，头绳或头巾颜色
 Toufa tou=YUANYANG; int hu=-1;       // 发型；胡子和皱纹 1 要 0 不要
 bool nv=false;                       // 女：睫毛、细眉、腮红
 int weiqun=-1,chi=-1,yu=-1;          // 围裙、软尺、玉佩：1 要 0 不要
 double tuo=-99,touda=1,pang=1,gao=1; // 驼背角度，头大小，胖瘦，高矮
};
inline string se_(const string&v,const string&d){return v.empty()?d:v;}
inline string an_(const string&h,double k){int r,g,b;sscanf(h.c_str(),"#%02x%02x%02x",&r,&g,&b);char o[8];auto q=[&](int v){return int(limita(v*k,0.,255.));};snprintf(o,8,"#%02X%02X%02X",q(r),q(g),q(b));return o;} // 同色深一点
enum Olho{NORM,PASMO,RISO,MEIO,BI};enum Boca{SORR,RETA,O_,RIRA,TORTA,CHEIA,PING};
struct Ato{V3 pos{};double yaw=0,s=1;double pel=-1;double lean=0,side=0;V3 hL{99,0,0},hR{99,0,0},cL{-.5,.8,-.5},cR{.5,.8,-.5},fL{99,0,0},fR{99,0,0};double kn=.2;V3 cab{};int olho=NORM,boca=SORR;double b1=0,b2=0;bool suor=false,noite=false,descalco=false,dama=false;V2 olhar{};double tw=0,px=0,dbx=0,dby=0,sq=0,fx=0,fy=0,qx=0,qy=0;double abre=-1,bs=0,pL=0,pR=0,zb=0;int lu=0;}; // 后一排是 huodong.hpp 算的：转肩 挪胯 弯腰 压扁拉长 头发和衣摆甩
struct Tipo{double pel,tl,hz,hy,sw,l1,l2,ar0,ar1,mao;};
struct Ren{
Mundo&m;Quem w;Ato o;Xiang x;Toufa tf;bool lao;Tipo k;No*r;No*rb=nullptr,*rL=nullptr;double Bx=0,By=0;No*c=nullptr;Lugar T;Fd hf;
static Tipo tipo(Quem w){return w==NI?Tipo{.72,.40,.275,-.005,.098,.235,.225,.049,.053,.046}:w==ZHOU?Tipo{.68,.40,.255,-.07,.098,.235,.225,.049,.064,.044}:Tipo{.78,.42,.270,-.003,.106,.240,.230,.052,.112,.045};}
V3 wan2_(V3 p)const{if(p.z>0){p.x-=Bx*p.z*p.z;p.y-=By*p.z*p.z;}return p;} // 弯腰：越往上挪得越多
V3 em(V3 v){if(v.z>0){v.x+=Bx*v.z*v.z;v.y+=By*v.z*v.z;}return T.m*v+T.t;}
No* part(Fd f,V3 a,V3 b,Tinta t,No*p,double st=.011,double px=6){return molda(m,f,a,b,t,p,st,px);}
void cano(vector<V3>P,vector<double>R,Tinta t,No*p,int n=16,double px=0){V3 a=uni(P[0]-P[1]),b=uni(P.back()-P[P.size()-2]);vector<V3>Q;vector<double>S;for(double u:{1.,.8,.45}){Q.push_back(P[0]+a*(R[0]*u*.9));S.push_back(max(.0005,R[0]*sqrt(max(0.,1-u*u))));}for(size_t i=0;i<P.size();i++){Q.push_back(P[i]);S.push_back(R[i]);}for(double u:{.45,.8,1.}){Q.push_back(P.back()+b*(R.back()*u*.9));S.push_back(max(.0005,R.back()*sqrt(max(0.,1-u*u))));}vector<V3>V;vector<Face>F;Mundo::tubo_em(Q,S,n,V,F);m.malha(V,F,t,{.pai=p,.liso=1,.contorno=px});}
static vector<V3> suave(vector<V3>P,int n=8){vector<V3>o;for(size_t i=0;i+1<P.size();i++){V3 a=P[i?i-1:0],b=P[i],d=P[i+1],e=P[min(i+2,P.size()-1)];for(int j=0;j<n;j++){double t=j/double(n);o.push_back((b*2.+(d-a)*t+(a*2.-b*5.+d*4.-e)*(t*t)+(b*3.-a-d*3.+e)*(t*t*t))*.5);}}o.push_back(P.back());return o;}
void fita(vector<V3>P,double r0,double r1,Tinta t,No*p,double px=3){auto Q=suave(P);vector<double>R;for(size_t i=0;i<Q.size();i++)R.push_back(r0+(r1-r0)*i/(Q.size()-1.));cano(Q,R,t,p,16,px);}
void bola(V3 q,V3 e,Tinta t,No*p){part([=](V3 v){return ell(v,q,e);},q-e*1.15,q+e*1.15,t,p,max(.004,max(e.x,max(e.y,e.z))/11));}
// ---- 脸：在头的表面上找点，贴上眼睛、嘴、眉毛
V3 pele(double x,double z,double up=0){V3 p{x,-.75,z};for(int i=0;i<60;i++){double d=hf(p);if(d<2e-4)break;p.y+=d*.8;}double h=.004;V3 g{hf(p+V3(h,0,0))-hf(p-V3(h,0,0)),hf(p+V3(0,h,0))-hf(p-V3(0,h,0)),hf(p+V3(0,0,h))-hf(p-V3(0,0,h))};return p+uni(g)*up;}
void adesivo(double cx,double cz,function<V2(double)> R,double alto,Tinta t){vector<V3>V;vector<Face>F;int N=48,K=9;for(int j=0;j<=K;j++)for(int i=0;i<N;i++){double u=j/double(K),a=2*PI*i/N;V2 q=R(a);V.push_back(pele(cx+q.x*u,cz+q.y*u,.0012+alto*sqrt(max(0.,1-pow(u,2.6)))));if(j){int e=j*N+i,f=j*N+(i+1)%N;F.push_back({e-N,e,f,f-N});}}m.malha(V,F,t,{.pai=c,.liso=1});}
void risco(vector<V2>P,double r0,double r1,double r2,Tinta t,double up=.003){vector<V3>Q;for(auto&q:P)Q.push_back({q.x,0,q.y});Q=suave(Q,8);vector<V3>S;vector<double>R;for(size_t i=0;i<Q.size();i++){double u=i/(Q.size()-1.);S.push_back(pele(Q[i].x,Q[i].z,up));R.push_back(u<.5?mistura(r0,r1,u*2):mistura(r1,r2,u*2-1));}cano(S,R,t,c,12);}
void olho(double s,double cx,double cz){
 double rx=.040,rz=.050;V2 lk=o.olhar;int md=o.olho;auto pr=clay("#120E14",nullptr,.5,.2,.0);
 if(md==RISO){risco({{cx-.052,cz-.016},{cx-.026,cz+.012},{cx,cz+.020},{cx+.026,cz+.012},{cx+.052,cz-.016}},.0075,.0115,.0075,pr);return;}
 if(md==BI){risco({{cx-.040,cz-.008},{cx,cz-.018},{cx+.040,cz-.008}},.0065,.0095,.0065,pr);return;}
 if(md==PASMO){F3 br=lin("#FFFFFF"),ne=lin("#120E14");double R=.060;adesivo(cx,cz,[=](double a){return V2{R*.92*cos(a),R*1.05*sin(a)};},.004,clay("#FFFFFF",[=](Aqui&h){double x=(h.p.x-cx)/R,z=(h.p.z-cz)/R;double d=hypot(x/.92,z/1.05);F3 q=mixf(br,ne,sst(.80,.85,d));q=mixf(q,ne,1-sst(.25,.29,hypot(x-lk.x,z-lk.y)));h.cor=q;h.emi=q*.30f;},.5,.15));return;}
 if(md==MEIO){ // 半耷拉的眼皮。眉头比眉梢高（难受、失望）时眼角往下垂，别的时候平着压
  double xi=o.b1>o.b2?-1:1,g=.013;auto lid=[=](double x){return .010+(xi<0?-g*s*x/.060:.006*s*x/.060);};
  adesivo(cx+.002*s,cz,[=](double a){double x=rx*.92*cos(a),z=rz*.90*sin(a),L=lid(x)-.006;if(z>L)z=L+(z-L)*.05;return V2{x,z};},.004,pr);
  risco({{cx-.056,cz+lid(-.056)},{cx,cz+lid(0)+.003},{cx+.056,cz+lid(.056)}},.0055,.0080,.0055,pr);return;}
 F3 ne=lin("#120E14"),br=lin("#FFFFFF");cx+=.013*limita(lk.x,-1.,1.);cz+=.008*limita(lk.y,-1.,1.);adesivo(cx,cz,[=](double a){return V2{.029*cos(a),.043*sin(a)};},.005,clay("#120E14",[=](Aqui&h){double x=(h.p.x-cx),z=(h.p.z-cz);F3 q=mixf(ne,br,1-sst(.0085,.0105,hypot(x+.009,(z-.016)*.9)));h.cor=q;h.emi=q*.3f;},.5,.2));
}
string pele0(){return se_(x.pi,w==NI?"#F3C39C":w==ZHOU?"#E3AC86":"#F8D2B4");}
void cabeca(){
 double ks=(w==NI?.80:w==ZHOU?.88:.83)*x.touda;V3 N=em({0,k.hy*ks,k.tl-.012+k.hz*ks});if(w==LU)N.y+=.030+.50*k.tl*rad(max(0.,o.lean+.8*o.dby)),N.z+=.034; // 长袍身子薄，头要往后收，身子前倾时头也不跟着往前挂
 c=m.vazio(N,r);c->l=lugar(N,{rad(o.cab.x),rad(o.cab.z),rad(o.cab.y)},{ks/x.pang,ks/x.pang,ks});
 if(w==ZHOU)hf=[=](V3 p){double d=ell(p,{0,0,.035},{.272,.272,.262});d=uniao(d,ell(p,{0,-.02,-.135},{.185,.195,.160}),.10);for(int s:{-1,1}){d=uniao(d,ell(p,{s*.150,-.16,-.055},{.070,.07,.045}),.06);d=uniao(d,ell(p,{s*.272,.03,-.040},{.038,.030,.075}),.025);}return uniao(d,ell(p,{0,-.268,-.058},{.036,.040,.034}),.03);};
 else{double R=w==NI?.302:.290;hf=[=](V3 p){double d=ell(p,{},{R,R*.965,R*.975});for(int s:{-1,1})d=uniao(d,ell(p,{s*(R-.002),.02,-.035},{.034,.026,.052}),.022);return d;};}
 if(w==LU){V3 g0=em({0,.004,k.tl-.13}),g1=N+V3(0,.020,-.150);part([=](V3 p){return cone_(p,g0,g1,.062,.056);},V3(min(g0.x,g1.x)-.09,min(g0.y,g1.y)-.09,min(g0.z,g1.z)-.09),V3(max(g0.x,g1.x)+.09,max(g0.y,g1.y)+.09,max(g0.z,g1.z)+.09),clay(pele0(),nullptr,.7,.12,.06),r,.008,4);}
 string sk=pele0();F3 a=lin(sk),b=lin(x.pi.empty()?(w==ZHOU?"#C07E5C":"#DE9A74"):an_(sk,.84));
 double hong=x.nv?(w==NI?.146:.140):o.dama?.150:-1;F3 sai=lin("#EE8E86"); // 腮红画进皮肤，贴片会在侧脸露黑边
 part(hf,{-.36,-.36,-.34},{.36,.34,.34},clay(sk,[=](Aqui&h){double t=sst(-.05,-.34,h.p.z)*.34;if(fabs(h.p.x)>(w==ZHOU?.272:w==NI?.304:.292))t=.45;if(w==ZHOU&&h.p.y<-.262&&fabs(h.p.x)<.045)t=.38;F3 q=mixf(a,b,t);if(hong>0&&h.p.y<0)q=mixf(q,sai,sst(1.15,.75,hypot((fabs(h.p.x)-hong)/.036,(h.p.z+.112)/.022))*.75);float kk=.90f+.20f*ru_(h.p*5.f);q=q*kk;h.cor=q;h.emi=q*.11f;},.62,.22,.1),c,.0105,7);
 auto dk=clay("#120E14",nullptr,.6,.1,.0);
 double ex=w==NI?.108:w==ZHOU?.100:.102,ez=w==NI?-.045:w==ZHOU?-.012:-.040;for(int s:{-1,1})olho(s,s*ex,ez);
 if(!lao&&!o.dama)for(int s:{-1,1})risco({{s*(ex-.060),ez+.082+o.b1+s*o.bs},{s*ex,ez+.092+(o.b1+o.b2)/2+s*o.bs},{s*(ex+.064),ez+.088+o.b2+s*o.bs}},(w==LU?.0085:.0095)*(x.nv?.70:1),(w==LU?.010:.0125)*(x.nv?.70:1),.006*(x.nv?.7:1),dk);
 if(x.nv){for(int s:{-1,1}){if(o.olho!=RISO){double r=o.olho==PASMO?.056:.030;for(double q:{.012,.036})risco({{s*(ex+r*.80),ez+q},{s*(ex+r+.026),ez+q+.016}},.0055,.0050,.002,dk,.004);}}}
 switch(tf){case GUANGTOU:break;case FAJI:case DUANFA:cabeloNi(tf==FAJI);break;case MAWEI:case PIFA:case SHUANGWAN:cabeloLu();break;case TOUJIN:cabeloDama();break;case LAOREN:cabeloZhou(false);break;default:break;}
 if(w==ZHOU&&o.dama){for(int s:{-1,1}){risco({{s*.050,.072+o.b1},{s*.10,.086},{s*.150,.068+o.b2}},.006,.009,.005,clay("#3A2A28"));}}if(lao){auto br=clay("#ECE7DD",nullptr,.9,.05,.16);for(int s:{-1,1}){V3 p0=pele(s*.040,.058+o.b1,.006),p1=pele(s*.105,.078+(o.b1+o.b2)/2,.008),p2=pele(s*.172,.048+o.b2,.012);auto Q=suave({p0,p1,p2,p2+V3(s*.030,.000,-.060)},8);vector<double>S;for(size_t i=0;i<Q.size();i++){double u=i/(Q.size()-1.);S.push_back(.009+.013*sin(PI*pow(u,.65))*(1-.3*u));}cano(Q,S,br,c,16,3.5);}
  auto ru=clay("#A9694A",nullptr,.8,.05,.1);for(int s:{-1,1}){risco({{s*.058,-.068},{s*.10,-.082},{s*.138,-.066}},.002,.0038,.002,ru,.001);risco({{s*.100,-.120},{s*.122,-.160},{s*.108,-.205}},.002,.0045,.002,ru,.001);}for(double z:{.140,.178})risco({{-.075,z-.008},{0,z},{.075,z-.008}},.002,.0042,.002,ru,.001);barba(br);}
 double mz=w==ZHOU?-.172:-.158;
 if(o.abre>.12){ // 说话：嘴形跟着表情走，只变开合。高兴时上沿平，平常时是小圆口
  bool ri=o.boca==SORR||o.boca==RIRA;double q=limita(o.abre,0.,1.),rx=ri?.042+.008*q:.026+.004*(1-q),rz=(ri?.012+.028*q:.009+.026*q);F3 bo=lin("#3A1014"),li=lin("#D85A52");adesivo(0,mz,[=](double a){double x=rx*cos(a),z=rz*sin(a);if(ri&&z>.005)z=.005+(z-.005)*.15;return V2{x,z};},.002,clay("#3A1014",[=](Aqui&h){double z=(h.p.z-mz)/rz,x=h.p.x/rx;F3 g=mixf(bo,li,q>.4?1-sst(-.60,-.42,z+.5*x*x):0.);h.cor=g;h.emi=g*.2f;}));}
 else if(!lao||o.boca==RIRA||o.boca==O_)switch(o.boca){
  case SORR:risco({{-.036,mz+.007},{0,mz-.008},{.036,mz+.007}},.005,.0068,.005,dk);break;
  case PING:risco({{-.030,mz},{0,mz-.002},{.030,mz}},.0048,.0062,.0048,dk);break;
  case RETA:risco({{-.034,mz-.006},{0,mz+.005},{.034,mz-.006}},.005,.0068,.005,dk);break;
  case TORTA:risco({{-.044,mz-.006},{-.016,mz+.008},{.012,mz-.007},{.040,mz+.008}},.005,.0068,.005,dk);break;
  case O_:case RIRA:{bool ri=o.boca==RIRA;F3 bo=lin("#3A1014"),li=lin("#D85A52"),de=lin("#FFFFFF");double rx=ri?.054:.030,rz=ri?.044:.040;adesivo(0,mz,[=](double a){double x=rx*cos(a),z=rz*sin(a);if(ri&&z>.006)z=.006+(z-.006)*.12;return V2{x,z};},.002,clay("#3A1014",[=](Aqui&h){double z=(h.p.z-mz)/rz,x=h.p.x/rx;F3 q=mixf(bo,li,1-sst(-.60,-.42,z+.5*x*x));if(ri)q=mixf(q,de,sst(-.04,.02,z));if(!ri)q=mixf(q,lin("#120E14"),sst(.78,.84,hypot(x,z)));h.cor=q;h.emi=q*.2f;}));}break;
  case CHEIA:{auto s2=clay(sk,nullptr,.8,.08,.22);V3 e=pele(-.175,-.140);part([=](V3 v){return ell(v,e+V3(0,.030,0),{.078,.070,.066});},e-V3(.12,.10,.10),e+V3(.12,.14,.10),s2,c,.008,5);risco({{-.026,mz-.002},{.004,mz+.006},{.036,mz-.004}},.005,.0068,.005,dk);auto ar=clay("#FFFDF4",nullptr,.6,.2,.25);for(V2 g:{V2{.052,-.172},V2{.0,-.200}})cano({pele(g.x,g.y,.005),pele(g.x+.008,g.y+.003,.005)},{.007,.007},ar,c,12,1.5);}break;}
 if(o.suor){V3 p=pele(w==NI?.225:.2,.045,.008);auto ag=clay("#A9E2FF",nullptr,.08,.9,.4);part([=](V3 v){return uniao(ell(v,p,{.020,.014,.022}),cone_(v,p,p+V3(-.003,.004,.048),.013,.002),.012);},p-V3(.03,.03,.03),p+V3(.03,.03,.06),ag,c,.0042,3);}
}
struct Me{V3 a,b,d;double r0,r1;};
Fd mechas(vector<Me>L,double kk){return [L,kk](V3 p){double d=9;for(auto&e:L){V3 q1=(e.a+e.b*2.+e.d)*.25,h1=(e.a+e.b)*.5,h2=(e.b+e.d)*.5;double r=(e.r0+e.r1)*.5;double t=min(cone_(p,e.a,q1,e.r0,r*1.08),cone_(p,q1,e.d,r*1.08,e.r1));(void)h1;(void)h2;d=d>8?t:uniao(d,t,kk);}return d;};}
void cabeloNi(bool ji){
 string co=se_(x.fa,"#17141C");F3 a=lin(co),b=x.fa.empty()?lin("#3A3A50"):mixf(a,F3(.9f,.9f,.95f),.22);auto t=clay(co,[=](Aqui&h){h.cor=mixf(a,b,sst(.10,.40,h.p.z)*.35);h.emi=h.cor*.12f;},.55,.25,.03);
 vector<Me>L;double X[7]={-.250,-.170,-.090,-.012,.070,.150,.235},Z[7]={.018,.052,.066,.090,.062,.056,.022};
 for(int i=0;i<7;i++){double x=X[i],y=-sqrt(max(0.,.3135*.3135-x*x*.96));L.push_back({{x*.72,y*.62,.235},{x*.98,y*.98,.165},{x*1.03+(i%2?.012:-.010),y*1.02,Z[i]},.074,.004});}
 for(int s:{-1,1}){L.push_back({{s*.22,-.05,.19},{s*.310,-.10,.08},{s*.306,-.115,-.070},.075,.004});L.push_back({{s*.20,.06,.17},{s*.320,.075,.03},{s*.312,.075,-.095},.090,.006});L.push_back({{s*.16,.16,.10},{s*.255,.205,-.03},{s*.225,.215,-.185},.105,.006});L.push_back({{s*.07,.20,.08},{s*.11,.295,-.07},{s*.095,.275,-.225},.105,.006});
  L.push_back({{s*.10,-.02,.27},{s*.17,-.04,.335},{s*.245,-.05,.335},.055,.004});L.push_back({{s*.17,.02,.22},{s*.27,.03,.26},{s*.340,.03,.225},.055,.004});}
 auto lk=mechas(L,.014);part([=](V3 p){double d=ell(p,{0,.018,.018},{.322,.312,.312});d=corte(d,-ell(p,{0,-.34,-.19},{.42,.36,.33}),.02);return uniao(d,lk(p),.016);},{-.40,-.38,-.28},{.40,.36,.40},t,c,.0095,6);
 if(!ji)return;
 part([=](V3 p){V3 w1{o.fx*.35,o.fy*.35,0},w2{o.fx*1.2,o.fy*1.2,-.2*fabs(o.fx)};double d=ell(p,V3(0,.055,.368)+w1,{.080,.078,.070});d=uniao(d,cone_(p,V3(.01,.08,.40)+w1,V3(.075,.145,.425)+w2*.7,.040,.020),.03);return uniao(d,cone_(p,V3(.075,.145,.425)+w2*.7,V3(.125,.205,.385)+w2*1.3,.020,.003),.02);},{-.21,-.14,.24},{.25,.33,.50},t,c,.0075,5);
 auto fi=clay(se_(x.shi,"#E2492F"),nullptr,.85,.06,.12);part([=](V3 p){V3 q=p-V3(0,.052,.318);return hypot(hypot(q.x,q.y)-.062,q.z)-.019;},{-.10,-.05,.28},{.10,.15,.36},fi,c,.006,3);
 for(int s:{-1,1})fita({{s*.02,.115,.318},{s*.055+o.fx*.6,.20+o.fy*.5,.30},{s*.075+o.fx*1.5,.265+o.fy*1.2,.22},{s*.095+o.fx*2.6,.325+o.fy*1.9,.10+.03*s+.4*fabs(o.fx)}},.018,.013,fi,c,4);
}
void cabeloDama(){auto t=clay(se_(x.fa,"#4A4248"),nullptr,.6,.2,.03);part([=](V3 p){double cp=ell(p,{0,.035,.040},{.288,.286,.276});return corte(cp,-ell(p,{0,-.26,-.10},{.33,.27,.37}),.03);},{-.32,-.30,-.30},{.32,.36,.36},t,c,.011);part([=](V3 p){return ell(p,{0,.27,.10},{.105,.090,.105});},{-.14,.15,-.04},{.14,.40,.24},t,c,.010);
 string lj=se_(x.shi,"#3F6FA0");F3 lz=lin(lj);auto le=clay(lj,[=](Aqui&h){double u=h.p.x*14,v=h.p.z*14+h.p.y*6;u-=floor(u)+.5;v-=floor(v)+.5;h.cor=mixf(lin("#F2EAD6"),lz,sst(.10,.14,hypot(u,v)));},.9,.05);part([=](V3 p){double d=ell(p,{0,.035,.045},{.298,.296,.285});d=corte(d,-(p.z-.10+.30*(p.y+.05)),.02);return d;},{-.33,-.30,.0},{.33,.36,.36},le,c,.0105);}
void cabeloZhou(bool){
 string co=se_(x.fa,"#C9C3BC");F3 a=lin(co),b=lin(an_(co,.78));auto t=clay(co,[=](Aqui&h){double f=Bloco::o().em(F3(h.p.x*7,h.p.y*7,h.p.z*1.0));h.cor=mixf(b,a,sst(.25,.6,f));},.85,.08,.09);
 vector<Me>L;for(int s:{-1,1}){L.push_back({{s*.17,.02,.17},{s*.29,.07,.08},{s*.285,.02,-.03},.060,.008});L.push_back({{s*.15,.12,.14},{s*.28,.17,.0},{s*.27,.15,-.15},.085,.010});L.push_back({{s*.07,.18,.12},{s*.15,.30,-.05},{s*.14,.27,-.22},.10,.012});}L.push_back({{0,.18,.1},{0,.32,-.06},{0,.28,-.24},.10,.012});
 auto lk=mechas(L,.02);part([=](V3 p){double cp=ell(p,{0,.035,.035},{.287,.285,.276});cp=corte(cp,-ell(p,{0,-.14,.10},{.315,.275,.40}),.03);return uniao(cp,lk(p),.02);},{-.36,-.12,-.32},{.36,.40,.36},t,c,.011);
 bola({0,.130,.312},{.060,.060,.052},t,c);fita({{-.125,.115,.302},{0,.130,.312},{.130,.145,.322}},.011,.009,clay("#7A4528"),c);
}
void barba(Tinta br){ // 胡子：两撇加一把长山羊胡
 for(int s:{-1,1}){auto Q=suave({pele(s*.010,-.122,.012),pele(s*.055,-.132,.018),pele(s*.105,-.165,.020)+V3(s*.01,-.005,0),pele(s*.105,-.19,.02)+V3(s*.035,-.02,-.055)},7);vector<double>S;for(size_t i=0;i<Q.size();i++){double u=i/(Q.size()-1.);S.push_back(.010+.016*sin(PI*pow(u,.7))*(1-.4*u));}cano(Q,S,br,c);}
 part([=](V3 p){double d=9;for(int i=-1;i<=1;i++)d=uniao(d,cone_(p,{i*.036,-.195,-.255},{i*.012+.01,-.235,-.44+abs(i)*.055},.046,.007),.02);return d;},{-.12,-.32,-.50},{.12,-.10,-.18},br,c,.008);
}
void cabeloLu(){
 string co=se_(x.fa,"#1B1C28");F3 a=lin(co),b=x.fa.empty()?lin("#4A5670"):mixf(a,F3(.9f,.9f,.95f),.30);auto t=clay(co,[=](Aqui&h){double f=Bloco::o().em(F3(h.p.x*7,h.p.y*7,h.p.z*.7));h.cor=mixf(a,b,sst(.45,.8,f)*.32+sst(.15,.4,h.p.z)*.18);},.42,.40,.04);
 vector<Me>L;for(int s:{-1,1}){L.push_back({{s*.03,-.16,.28},{s*.14,-.325,.21},{s*.225,-.265,.03},.080,.010});L.push_back({{s*.17,-.10,.20},{s*.315,-.15,.05},{s*.290,-.175,-.30},.070,.006});L.push_back({{s*.16,.05,.18},{s*.325,.06,.02},{s*.31,.03,-.16},.095,.010});L.push_back({{s*.10,.16,.05},{s*.24,.24,-.08},{s*.20,.22,-.27},.12,.012});}
 L.push_back({{.0,-.17,.285},{.035,-.34,.21},{.02,-.33,.085},.055,.006});L.push_back({{0,.18,.05},{0,.31,-.08},{0,.27,-.28},.12,.012});
 auto lk=mechas(L,.018);part([=](V3 p){double cp=ell(p,{0,.018,.020},{.310,.302,.302});cp=corte(cp,-ell(p,{0,-.34,-.15},{.37,.34,.33}),.02);return uniao(cp,lk(p),.02);},{-.40,-.42,-.36},{.40,.40,.42},t,c,.011);
 auto pr=clay(se_(x.shi,"#F4F8FA"),nullptr,.25,.6,.12);
 if(tf==PIFA){ // 披到背上的长发，后脑勺一根带子
  part([=](V3 p){double d=9;for(int i=-2;i<=2;i++){double h=i*.095;V3 A(h*1.25+o.fx*.8,.285+max(-.03,o.fy*.6),-.34),Z(h*1.35+o.fx*2.4,.27+max(-.05,o.fy*1.6),-.74-.05*cos(i*1.3));d=uniao(d,cone_(p,{h,.20,.02},A,.105,.095),.05);d=uniao(d,cone_(p,A,Z,.095,.022),.05);}return d;},{-.60,.05,-.86},{.60,.54,.16},t,c,.012);
  part([=](V3 p){double d=uniao(ell(p,{-.075,.300,.13},{.085,.035,.050}),ell(p,{.075,.300,.13},{.085,.035,.050}),.02);return uniao(d,ell(p,{0,.312,.13},{.030,.032,.032}),.01);},{-.20,.22,.04},{.20,.38,.22},pr,c,.007);return;}
 if(tf==SHUANGWAN){for(int s:{-1,1}){part([=](V3 p){double d=ell(p,{s*.225,.03,.300},{.125,.120,.118});return d+.006*sin(atan2(p.z-.300,p.x-s*.225)*3+tam(p-V3(s*.225,.03,.300))*60);},{s*.225-.17,-.13,.15},{s*.225+.17,.19,.46},t,c,.0095);part([=](V3 p){V3 q=p-V3(s*.170,.025,.225);V3 u=uni(V3(s*.6,0,.8));double z=ponto(q,u);return hypot(tam(q-u*z)-.078,z)-.019;},{s*.170-.13,-.10,.12},{s*.170+.13,.15,.33},pr,c,.0065);}return;}
 // 高马尾
 part([=](V3 p){double d=cone_(p,{0,.13,.335},{0,.22,.42},.060,.070);V3 P[5]={{0,.22,.42},{.03,.40,.36},{.05,.47,.12},{.03,.44,-.16},{.09,.50,-.42}};double R[5]={.072,.088,.092,.070,.008};for(int i=0;i<4;i++)d=uniao(d,cone_(p,P[i],P[i+1],R[i],R[i+1]),.05);d=uniao(d,cone_(p,{-.03,.42,.10},{-.07,.42,-.30},.060,.006),.03);return d;},{-.18,.02,-.46},{.20,.62,.54},t,c,.012);
 part([=](V3 p){V3 q=p-V3(0,.135,.345);double d=max(fabs(q.z-.45*q.y)-.034,hypot(q.x,q.y)-.076);return d-.008;},{-.1,.03,.26},{.1,.24,.44},pr,c,.007);bola({0,.052,.345},{.020,.014,.026},clay("#58C9B4",nullptr,.12,.8,.25),c);
 for(int s:{-1,1})fita({{s*.05,.20,.36},{s*.10,.33,.28},{s*.09,.42,.05},{s*.14,.47,-.15}},.014,.008,pr,c);
}
// ---- 四肢
V3 dobra(V3 a,V3&b,double l1,double l2,V3 h){V3 d=b-a;double L=tam(d),M=(l1+l2)*.99;if(L>M){b=a+d*(M/L);L=M;d=b-a;}V3 u=uni(d);double x=(l1*l1-l2*l2+L*L)/(2*L),y=sqrt(max(0.,l1*l1-x*x));return a+u*x+uni(h-u*ponto(h,u))*y;}
void braco(int s,V3 H,V3 dir,Tinta pano,Tinta punho,Tinta pele_){
 V3 S=em({s*k.sw,0,k.tl-.062});V3 E=dobra(S,H,k.l1,k.l2,dir);V3 u=uni(H-E),W=H-u*(k.mao*1.05);double r0=k.ar0,r1=k.ar1;auto lo=[](V3 a,V3 b,V3 c,double r){return V3(min(a.x,min(b.x,c.x))-r,min(a.y,min(b.y,c.y))-r,min(a.z,min(b.z,c.z))-r);};auto hi=[](V3 a,V3 b,V3 c,double r){return V3(max(a.x,max(b.x,c.x))+r,max(a.y,max(b.y,c.y))+r,max(a.z,max(b.z,c.z))+r);};
 V3 dr=w==LU?V3(0,0,-.10):V3();
 auto f=[=](V3 p){double d=uniao(cone_(p,S,E,r0*1.05,(r0+r1)*.5),cone_(p,E,W,(r0+r1)*.5,r1),.05);if(w==LU)d=uniao(d,cone_(p,E+dr*.4,W+dr,r0,r1*.62),.09);double ct=ponto(p-W,u)+.012;d=corte(d,ct,.018);double oco=cone_(p,W-u*.03,W+u*.1,r1*.72,r1*.80);return corte(d,-oco,.012);};
 F3 cp=pano->cor,cu=punho->cor;auto t=clay("#FFFFFF",[=](Aqui&h){double q=-ponto(V3(h.p)-W,u);h.cor=mixf(cu,cp,sst(w==LU?.040:.034,w==LU?.043:.037,q));h.emi=h.cor*.05f;},.85,.07,.05);
 part(f,lo(S,E,W,r1*2.),hi(S,E,W,r1*1.6),t,r,.010);
 double M=k.mao;V3 z=uni(cruz(u,V3(s,0,.2)));V3 th=H+uni(V3(-s*.9,-.5,.6))*(M*.72);part([=](V3 p){double d=uniao(ell(p,H,{M,M,M*.96}),cone_(p,W-u*.02,H,M*.62,M*.7),.03);return uniao(d,cone_(p,H,th+u*(M*.35),M*.42,M*.33),.018);},H-V3(1,1,1)*(M*2.3),H+V3(1,1,1)*(M*2.3),pele_,r,.0075);(void)z;mao[s>0]=H;du[s>0]=u;}
V3 mao[2],du[2];
void perna(int s,V3 F,Tinta cal,Tinta sap,Tinta pele_){double fi=rad(s<0?o.pL:o.pR),cf=cos(fi),sf=sin(fi);V3 E=F+V3(0,fi>0?-.095:.050,.0);auto gi=[=](V3 p){V3 d=p-E;return E+V3(d.x,d.y*cf-d.z*sf,d.y*sf+d.z*cf);};auto un=[=](V3 p){V3 d=p-E;return E+V3(d.x,d.y*cf+d.z*sf,-d.y*sf+d.z*cf);};V3 A0=F+V3(0,.015,.085),A=gi(A0),S{s*.060+o.px,0,o.pel-.02};double L=(k.pel-.085)*.503;if(w!=NI&&o.pel>k.pel*.9){S=A+V3(-A.x*.35+o.qx*.3,0,.15);L=.082;}V3 K=dobra(S,A,L,L,{s*o.kn,-1,.1});double rr=w==NI?.060:.052;
 auto f=[=](V3 p){double d=uniao(cone_(p,S,K,rr*1.12,rr),cone_(p,K,A,rr,rr*.80),.04);return corte(d,A.z-.015-p.z,.02);};V3 lo{min(S.x,min(K.x,A.x))-.13,min(S.y,min(K.y,A.y))-.13,0},hi{max(S.x,max(K.x,A.x))+.13,max(S.y,max(K.y,A.y))+.13,max(S.z,K.z)+.13};part(f,lo,hi,cal,r,.011);
 (void)pele_;V3 c0=F+V3(0,-.035,.036);bool nu=o.descalco;auto t=nu?pele_:sap;part([=](V3 w_){V3 p=un(w_);double d=ell(p,c0,{.050,.090,.046});d=uniao(d,cone_(p,F+V3(0,.03,.05),A0+V3(0,0,.02),.038,.036),.04);return corte(d,F.z+.004-p.z,.01);},F-V3(.09,.18,.06),F+V3(.09,.17,.26),t,r,.0085);
}
// ---- 身体
void corpo(){
 double tl=k.tl;No*t=m.vazio({},r);t->l=T;V3 hL=o.hL,hR=o.hR,fL=o.fL,fR=o.fR;
 if(hL.x>90)hL=w==NI?V3(-.215,-.02,.640):w==ZHOU?V3(-.19,-.12,.62):V3(-.22,-.03,.72);if(hR.x>90)hR={w==NI?.215:w==ZHOU?.19:.22,w==ZHOU?-.12:-.03,w==NI?.640:w==ZHOU?.62:.72};if(fL.x>90)fL={w==NI?-.125:-.085,0,0};if(fR.x>90)fR={w==NI?.125:.085,0,0};
 string s_=pele0();auto pl=clay(s_,nullptr,.8,.08,.22);
 if(w==NI){
  string y_=se_(x.yi,"#4E7288"),y2=se_(x.yi2,x.yi.empty()?"#3B586C":an_(y_,.78)),bi=se_(x.bian,"#22303E"),dai=se_(x.dai,"#E2492F");F3 A=lin(y_),A2=lin(y2),C=lin(bi),D=lin(se_(x.li,"#F0E6D2")),rem=mixf(A,F3(.6f,.6f,.55f),.45),li=lin("#E9DFC8");
  auto pt=clay(y_,[=](Aqui&h){V3 p=wan2_(V3(h.p));F3 q=mixf(A,A2,sst(.22,-.16,p.z)*.8);if(p.y<0){double z=p.z-.085,u=z/.27;double ra=.092*u-.020,la=-(.092*u-.020);if(z>0){if(p.x>la&&p.x<ra)q=D;double g=min(fabs(p.x-ra)-.013,p.x<ra?fabs(p.x-la)-.013:1.);q=mixf(C,q,sst(-.0015,.0015,g));}
    double e=fabs(p.x-.055-.10*(.03-p.z)*.2)-.002;if(p.z<.02)q=mixf(C,q,sst(.0,.002,e));
    double X=p.x+.070,Z=p.z+.085,bb=max(fabs(X+Z*.12),fabs(Z))-.030;q=mixf(rem,q,sst(-.0015,.0015,bb));if(bb<-.004&&bb>-.0085&&sin((X+Z)*300)>0)q=li;}
    if(p.z<-.158)q=C;h.cor=q;h.emi=q*.10f;},.88,.06,.08);
  part([=](V3 p){p=wan2_(p);double a=atan2(p.x,-p.y);double d=cone_(p,{0,0,-.02},{0,0,.27},.116,.098);d=uniao(d,cone_(p,{-k.sw*.72,0,.318},{k.sw*.72,0,.318},.054,.054),.06);double u=sst(.02,-.19,p.z);double sa=(hypot(p.x,p.y*1.12)-.112-.040*u-.0045*u*sin(a*7))*.9;sa=corte(sa,-.185-p.z,.014);sa=corte(sa,p.z-.04,.03);return uniao(d,sa,.02);},{-.27,-.25,-.21},{.27,.25,.41},pt,t,.009,6);
  {auto cr=clay(dai,nullptr,.85,.06,.12);part([=](V3 p){double d=hypot(p.x,p.y*1.03)-.123;d=max(d,fabs(p.z-.022)-.017);return d-.005;},{-.16,-.16,-.02},{.16,.16,.06},cr,t,.0075,3.5);fita({{.045,-.125,.02},{.065+o.qx*.5,-.155+o.qy*.3,-.03},{.060+o.qx*1.3,-.165+min(0.,o.qy),-.115}},.013,.017,cr,t,3.5);fita({{.045,-.125,.02},{.030+o.qx*.5,-.150,-.02},{.024+o.qx*1.1,-.160+min(0.,o.qy)*.8,-.080}},.012,.016,cr,t,3.5);}
  auto ma=clay(y_),mp=clay(bi);braco(-1,hL,o.cL,ma,mp,pl);braco(1,hR,o.cR,ma,mp,pl);auto cal=clay(se_(x.ku,"#2C2B38"),nullptr,.88,.06,.06);auto sp=clay(se_(x.xie,"#EDE8DE"),nullptr,.8,.1,.1);perna(-1,fL,cal,sp,pl);perna(1,fR,cal,sp,pl);
 }else{
  bool Z=w==ZHOU;string a0=o.dama?"#B8566A":Z?(o.noite?"#E9E2D2":"#7C6450"):"#EEF4F2",a1=o.dama?"#96445A":Z?(o.noite?"#CFC6B4":"#5E4A3C"):"#7FB9C2",b0=o.dama?"#5A2E40":Z?(o.noite?"#B8AD98":"#34282A"):"#2F6F80",cn=se_(x.li,Z?"#F1E8D6":"#FFFFFF"),xk=Z?"":"#7FB9C2",dk0="#2F6F80";if(!x.yi.empty()){a0=x.yi;a1=se_(x.yi2,an_(a0,.76));b0=an_(a0,.45);xk=a1;}if(!x.bian.empty()){b0=x.bian;if(!Z)xk=x.bian;}if(!x.yi2.empty())a1=x.yi2;string gg=x.bian.empty()&&x.yi.empty()?"#2F7C8C":b0;F3 A=lin(a0),B=lin(a1),C=lin(b0),D=lin(cn),G=lin(gg);
  double wa=Z?.112:.116;
  auto pt=clay(a0,[=](Aqui&h){V3 p=wan2_(V3(h.p));F3 q=A;if(p.y<0){double z=p.z-.10,x=p.x;double l1=x+ (z)*-.36+.030, l2=-x+z*-.36+.030; // 交领
     double e1=fabs(x-(.115*(z/(tl-.10))-.03))-.0,e2=0;(void)l1;(void)l2;(void)e1;(void)e2;double u=limita(z/(tl-.13),0.,1.2);double ra=.100*u-.035,la=-(.100*u-.035);bool in=x>la&&x<ra;if(in)q=D;double g1=fabs(x-ra)-.015,g2=(x<ra)?fabs(x-la)-.015:1;q=mixf(C,q,sst(-.0015,.0015,min(g1,g2)));}
    h.cor=q;h.emi=q*.05f;},.88,.06,.05);
  part([=](V3 p){p=wan2_(p);double d=cone_(p,{0,0,-.02},{0,0,tl-.105},wa,Z?.090:.094);d=uniao(d,cone_(p,{-k.sw*.8,0,tl-.085},{k.sw*.8,0,tl-.085},.052,.052),.06);if(Z)d=uniao(d,ell(p,{0,.050,tl-.12},{.100,.09,.12}),.06);return d;},{-.29,-.27,-.16},{.29,.29,tl+.07},pt,t,.0105);
  double sl=min(Z?.55:.70,o.pel-.035),fl=Z?.175:.225,cur=min(1.,sl/(Z?.55:.70));No*sk=m.vazio({0,0,o.pel},r);sk->l=lugar({o.px,o.pel<.5?.02:.0,o.pel},{rad(o.lean*.12)+o.qy*.9*cur,-o.qx*1.1*cur,0});double wide=fl+(1-cur)*.06;
  auto ps=clay(a0,[=](Aqui&h){V3 p(h.p);double u=-p.z/sl;F3 q=Z?mixf(A,B,sst(.1,1.,u)):mixf(A,B,sst(.25,1.05,u));if(p.y<0&&!Z){double e=fabs(p.x-.03-.03*u)-.012;q=mixf(D,q,sst(-.002,.002,e));}double hm=1-u;q=mixf(Z?C:G,q,sst(.045,.050,hm));if(!Z)q=mixf(D,q,sst(.006,.009,fabs(hm-.075)));h.cor=q;h.emi=q*.05f;},.88,.06,.05);
  part([=](V3 p){double a=atan2(p.x,-p.y),u=limita(-p.z/sl,0.,1.);double R=wa-.004+(wide-wa)*pow(u,Z?.8:1.25);double fo=(Z?.007:.013)*sin(a*(Z?8:9)+.6*sin(u*3))*sst(.1,1.,u);double d=(hypot(p.x,p.y*1.08)-R-fo)*.86;for(V3 F:{fL,fR})if(o.pel>.5&&fabs(F.y)>.015){V3 e{F.x*.9-o.px,F.y+.01,-o.pel+F.z+.06};d=uniao(d,cone_(p,{F.x*.6,0,-.10},e,.095,.098)+fo*.6,.10);if(F.z>.03&&o.zb>.05){V3 q{F.x*.7,min(F.y,0.)*.45-.02-F.z*.62,-o.pel*.52+F.z*.4};d=uniao(uniao(d,cone_(p,{F.x*.6,0,-.10},q,.095,.088),.12),cone_(p,q,e,.088,.085),.12);}} // 迈腿时袍子跟着腿鼓出去
   d=corte(d,-sl-p.z,.018);d=corte(d,p.z-.05,.03);return corte(d,-(hypot(p.x,p.y*1.08)-R*.86+ (p.z+sl)*1.6),.02);},{-.40,-.48,-sl-.02},{.40,.48,.08},ps,sk,.0115);
  auto ct=clay(se_(x.dai,Z?(o.noite?"#8F846E":x.yi.empty()?"#34282A":b0):x.yi.empty()?dk0:b0),nullptr,.85,.07);part([=](V3 p){double d=hypot(p.x,p.y*1.02)-wa-.010;d=max(d,fabs(p.z-.012)-(Z?.022:.038));return d-.006;},{-.2,-.2,-.06},{.2,.2,.08},ct,t,.009);
  auto ma=clay(a0),mp=clay(b0);if(!Z)mp=clay(xk);V3 zL=o.cL,zR=o.cR;if(w==LU){zL=V3(-.52,.55,-.62);zR=V3(.52,.55,-.62);}braco(-1,hL,zL,ma,mp,pl);braco(1,hR,zR,ma,mp,pl);
  auto cal=clay(se_(x.ku,Z?"#3E3638":"#E6EEF0")),sp=clay(se_(x.xie,Z?"#241E22":"#F6F8F8"));perna(-1,fL,cal,sp,pl);perna(1,fR,cal,sp,pl);
  if(x.weiqun<0?(Z&&!o.noite):x.weiqun>0){ // 麻布围裙
   F3 ap=lin("#CDBB98"),ap2=lin("#A8936C");auto ta=clay("#E6D6B4",[=](Aqui&h){V3 p(h.p);F3 q=ap;double z=p.z;q=mixf(q,ap2,sst(.004,.0,fabs(fabs(p.x)-.115)-.003)*.8);if(max(fabs(p.x-.02),fabs(z+.17))<.062){double e=max(fabs(p.x-.02),fabs(z+.17));q=mixf(q,ap2,sst(.052,.056,e)*.9);}h.cor=q;h.emi=q*.05f;},.95,.03);
   vector<V3>V;vector<Face>F;int n=26,K=14;for(int j=0;j<=K;j++)for(int i=0;i<=n;i++){double a=(i/double(n)-.5)*2.05,u=j/double(K),R=wa+.012+(wide-wa)*pow(u*.80,.8)+.006*sin(a*6+u*2)*u;V.push_back({R*sin(a),-R*cos(a)/1.06-.010,.02-(sl*.80+.02)*u-.012*cos(a*3)*u});if(i&&j){int e=j*(n+1)+i;F.push_back({e-n-2,e-1,e,e-n-1});}}m.malha(V,F,ta,{.pai=sk,.liso=1,.contorno=3.5});}
  if(x.chi<0?(Z&&!o.noite&&!o.dama):x.chi>0){ // 挂脖子上的软尺
   F3 am=lin("#FFD34E"),pr=lin("#4A3420");auto fi=clay("#FFD34E",[=](Aqui&h){double z=h.p.z*42;z-=floor(z);h.cor=mixf(pr,am,sst(.10,.16,z));},.6,.2,.08);
   for(int s:{-1,1}){vector<V3>P;for(int i=0;i<=18;i++){double u=i/18.;double z=tl-.035-u*(s>0?.40:.31),x=s*(.092-.012*sin(u*4));double R=.112+.02*sst(1.,0.,fabs(z-.05)*4);P.push_back({x,-sqrt(max(0.,R*R-x*x*.5))-.026-.01*sin(u*5),z});}vector<V3>V;vector<Face>F;for(size_t i=0;i<P.size();i++){V.push_back(P[i]+V3(-.017,.004*s,0));V.push_back(P[i]+V3(.017,-.004*s,0));if(i){int e=int(i)*2;F.push_back({e-2,e,e+1,e-1});}}m.malha(V,F,fi,{.pai=t,.liso=1,.contorno=3});}
  }
  if(x.yu<0?!Z:x.yu>0){auto j=clay("#58C9B4",nullptr,.12,.8,.2),wh=clay("#FFFFFF");part([=](V3 p){V3 q=p-V3(-.085,-.160,-.13);double d=hypot(hypot(q.x,q.z)-.024,q.y*1.4)-.0085;return d;},{-.14,-.20,-.18},{-.03,-.12,-.08},j,sk,.0045);fita({{-.07,-.135,.0},{-.083,-.158,-.06},{-.085,-.162,-.10}},.006,.006,wh,sk);fita({{-.085,-.168,-.155},{-.088,-.19,-.25}},.013,.017,wh,sk);}
 }
}
Ren(Mundo&W,Quem q,Ato a,Xiang X):m(W),w(q),o(a),x(X){k=tipo(q);if(o.pel<0)o.pel=k.pel;tf=x.tou!=YUANYANG?x.tou:o.dama?TOUJIN:w==NI?FAJI:w==ZHOU?LAOREN:MAWEI;lao=x.hu<0?(w==ZHOU&&!o.dama&&tf!=TOUJIN):x.hu>0;o.lean+=x.tuo>-90?x.tuo:w==ZHOU?12:0;r=m.vazio();double e=o.s*x.gao;r->l=lugar(o.pos,{0,0,rad(o.yaw)},{e*x.pang*(1-.5*o.sq),e*x.pang*(1-.5*o.sq),e*(1+o.sq)});T=lugar({o.px,0,o.pel},{rad(o.lean),rad(o.side),rad(o.tw)});Bx=rad(o.dbx)/k.tl;By=-rad(o.dby)/k.tl;corpo();cabeca();}
};
/// 常驻内存：表面的画法在渲染时还要用到人物数据
inline Ren& gente0_(Mundo&m,Quem q,Ato a,Xiang x={}){return *new Ren(m,q,a,x);}

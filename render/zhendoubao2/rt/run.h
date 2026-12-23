struct Cam{V o,t;F fov;}; struct Env{vector<L> l;V amb,sky,fog;F fogd,maxd;V sund,sunc;F sunr;F vol;};
static H map(V p);static Mat mat(V p,V n,int m);static V skyc(V d);static Env E;
static V nor(V p,F e){V k1(1,-1,-1),k2(-1,-1,1),k3(-1,1,-1),k4(1,1,1);return nrm(k1*map(p+k1*e).d+k2*map(p+k2*e).d+k3*map(p+k3*e).d+k4*map(p+k4*e).d);}
static H march(V o,V d,F tm,int n=260){F t=.02f;for(int i=0;i<n&&t<tm;i++){H h=map(o+d*t);if(h.d<.0006f*t+.0008f)return H{t,h.m};t+=h.d*.92f;}return H{1e9,-1};}
static F vis(V o,V d,F tm){F t=.03f;for(int i=0;i<90&&t<tm;i++){H h=map(o+d*t);if(h.m>=90){t+=max(h.d,.1f);continue;}if(h.d<.002f)return 0;t+=max(h.d,.012f);}return 1;}
static V dirL(V p,V n,V v,F spec,F rough,Rng&r,V*sp){V s;F tot=0;for(auto&l:E.l){V j(r()*2-1,r()*2-1,r()*2-1);V q=l.p+nrm(j)*l.r-p;F d2=dot(q,q),d=sqrtf(d2);V w=q/d;F c=dot(n,w);if(c<=0)continue;V e=l.c/(d2+.12f);if(max(e.x,max(e.y,e.z))*c<.0015f)continue;if(!vis(p+n*.012f,w,d-l.r-.03f))continue;s=s+e*c;if(sp&&spec>0){V h=nrm(w+v);*sp=*sp+e*(spec*powf(max(0.f,dot(n,h)),rough)*c);}}
 if(E.sunr>=0){V w=nrm(E.sund+V(r()-.5f,r()-.5f,r()-.5f)*E.sunr);F c=dot(n,w);if(c>0&&vis(p+n*.012f,w,E.maxd)){s=s+E.sunc*c;if(sp&&spec>0){V h=nrm(w+v);*sp=*sp+E.sunc*(spec*powf(max(0.f,dot(n,h)),rough)*c);}}}return s;}
static V hemi(V n,Rng&r){F u=r()*6.2831853f,z=r()*2-1,q=sqrtf(max(0.f,1-z*z));return nrm(n+V(q*cosf(u),q*sinf(u),z)*.999f);}
int render(const char*fn,Cam c,int W,int Hh,int spp){
 V f=nrm(c.t-c.o),rt=nrm(cross(f,V(0,1,0))),up=cross(rt,f);F k=tanf(c.fov*.5f*3.14159f/180);
 auto ray=[&](F x,F y){return nrm(f+rt*((x/W*2-1)*k)+up*((1-y/Hh*2)*k*Hh/W));};
 vector<F> G((size_t)W*Hh*11);int w=W/2,h=Hh/2;vector<F> I((size_t)w*h*9);
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<Hh;y++)for(int x=0;x<W;x++){V al,em,n;F dep=0;int m0=-1;for(int s=0;s<4;s++){V d=ray(x+.25f+.5f*(s&1),y+.25f+.5f*(s>>1));H t=march(c.o,d,E.maxd);if(t.m<0){em=em+skyc(d)*.25f;dep+=E.maxd*.25f;continue;}V p=c.o+d*t.d,nn=nor(p,.0012f+.0006f*t.d);Mat q=mat(p,nn,t.m);al=al+q.a*.25f;em=em+q.e*.25f;n=n+nn*.25f;dep+=t.d*.25f;m0=t.m;}F*g=&G[((size_t)y*W+x)*11];g[0]=al.x;g[1]=al.y;g[2]=al.z;g[3]=em.x;g[4]=em.y;g[5]=em.z;g[6]=n.x;g[7]=n.y;g[8]=n.z;g[9]=dep;g[10]=m0;}
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){Rng r{hs(y*7919u+x*104729u+17u)};V ir,sp,vo;for(int s=0;s<spp;s++){V d=ray((x+r())*2,(y+r())*2);H t=march(c.o,d,E.maxd,200);F T=t.m<0?E.maxd:t.d;
   if(t.m>=0){V p=c.o+d*t.d,n=nor(p,.0015f+.0008f*t.d);Mat q=mat(p,n,t.m);V sq;V a=dirL(p,n,d*-1.f,q.spec,q.rough,r,&sq);V b=hemi(n,r);H t2=march(p+n*.02f,b,14.f,70);V bo;if(t2.m<0)bo=E.amb*1.f+(E.sunr>=0?skyc(b)*.6f:V(0));else{V p2=p+n*.02f+b*t2.d,n2=nor(p2,.004f);Mat q2=mat(p2,n2,t2.m);bo=(dirL(p2,n2,b*-1.f,0,1,r,0)+E.amb)*q2.a+q2.e*.5f;}
     if(q.spec>.25f){V rf=d-n*(2*dot(d,n));rf=nrm(rf+V(r()-.5f,r()-.5f,r()-.5f)*(8.f/(q.rough+8)));H t3=march(p+n*.02f,rf,30.f,90);V rc;if(t3.m<0)rc=skyc(rf);else{V p3=p+n*.02f+rf*t3.d,n3=nor(p3,.004f);Mat q3=mat(p3,n3,t3.m);rc=(dirL(p3,n3,rf*-1.f,0,1,r,0)+E.amb)*q3.a+q3.e;}F fr=.25f+.75f*powf(1-max(0.f,-dot(d,n)),4);sq=sq+rc*(q.spec*fr);}
     ir=ir+a+bo;sp=sp+sq;}
   if(E.vol>0)for(int v=0;v<2;v++){F tv=min(T,E.fogd*3)*(v+r())/2;V p=c.o+d*tv;V s0;for(auto&l:E.l){V q=l.p-p;F d2=dot(q,q),dd=sqrtf(d2);V e=l.c/(d2+.35f);if(max(e.x,max(e.y,e.z))<.004f)continue;if(vis(p,q/dd,dd-l.r-.03f))s0=s0+e*.35f;}if(E.sunr>=0&&vis(p,E.sund,40))s0=s0+E.sunc*.6f;vo=vo+s0*(E.vol*min(T,E.fogd*3)/2*(.5f+fbm(p*.9f,3)));}
  }F q=1.f/spp;F*g=&I[((size_t)y*w+x)*9];V a[3]={ir*q,sp*q,vo*q};for(int i=0;i<3;i++){g[i*3]=a[i].x;g[i*3+1]=a[i].y;g[i*3+2]=a[i].z;}}
 FILE*o=fopen(fn,"wb");int hd[4]={W,Hh,w,h};fwrite(hd,4,4,o);fwrite(G.data(),4,G.size(),o);fwrite(I.data(),4,I.size(),o);F fg[5]={E.fog.x,E.fog.y,E.fog.z,E.fogd,E.maxd};fwrite(fg,4,5,o);fclose(o);return 0;}

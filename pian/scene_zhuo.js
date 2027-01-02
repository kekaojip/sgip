// 桌上没拆的围巾盒，特别大，当特写用
function paintCity(sites){
 yifu();flat(-900,-900,2600,2600,0,0x6b4a3c);
 const pl=(a,b,w,d,z,cs)=>{for(let j=0;j<d;j+=46){let i=-int(0,160);while(i<w){const l=int(180,330),x0=Math.max(0,i),x1=Math.min(w,i+l-2);if(x1>x0){const c=pick(cs);flat(a+x0,b+j,x1-x0,45,z,c);for(let k=0;k<7;k++)flat(a+x0+int(0,40),b+j+4+k*6,Math.max(0,Math.min(int(60,200),x1-x0-44)),1,z,dark(c,.07+.05*(k%2)))}i+=l}}}
 box(-300,-300,1,1500,1300,20,0xd99a5d,0xa96b40,0x7f4d33);pl(-300,-300,1500,1300,21,[0xd6975c,0xcb8a50,0xdfa468,0xc98b54])
 const Z=21
 // 盒子：米色硬纸盒，前面开一扇透明窗，里面是手织的黄围巾
 const a=150,b=150,w=210,d=190,h=92;box(a,b,Z,w,d,h,0xf3e6cf,0xe6d1b2,0xb99a80)
 const f=facade(0,a,b+d),s=facade(1,a+w,b+d)
 for(const [g,l] of [[f,w],[s,d]]){g.panel(16,Z+14,l-32,58,0x5a3b30,1);for(let x=0;x<l-36;x+=6)for(let z=0;z<54;z+=6){const u=(x/6+z/6)%2,sw=Math.sin(x*.05)*6;g.panel(18+x,Z+16+z,6,6,z<54&&(Math.floor((x+sw)/30)%2?[0xe8b84a,0xd9a238][u]:[0xf6e0a6,0xe9cd8a][u]),2);g.panel(19+x,Z+17+z,2,4,0xffeeb8,2)}
  for(let k=0;k<26;k++)g.panel(24+k,Z+20+k*2,3,2,0xfff8e4,3);for(let k=0;k<20;k++)g.panel(46+k,Z+20+k*2,2,2,0xfff8e4,3);g.slab(12,Z+10,l-24,4,2,0xfff3dc);g.slab(12,Z+70,l-24,4,2,0xfff3dc)}
 box(a-7,b-7,Z+h-12,w+14,d+14,24,0xfff2dd,0xefdcbc,0xc4a68a)
 // 丝带和蝴蝶结，一点没动过
 const R=0xd23a4c,T=Z+h+12;flat(a+w/2-13,b-7,26,d+14,T+1,R);flat(a-7,b+d/2-13,w+14,26,T+1,lit(R,.08));f.slab(w/2-13,Z,26,h+12,8,R);s.slab(d/2-13,Z,26,h+12,8,R)
 for(const [x,y,u,v] of [[-52,-10,40,20],[12,-10,40,20]])for(let k=0;k<5;k++)box(a+w/2+x+k*2,b+d/2+y+k,T+2+k*5,u-k*4,v-k*2,5,lit(R,.05+k*.07))
 box(a+w/2-13,b+d/2-12,T+2,26,24,24,lit(R,.2));for(const [x,y] of [[-30,26],[14,30]])for(let k=0;k<22;k++)flat(a+w/2+x+k*(x<0?-.5:.8),b+d/2+y+k*2,15,3,T+2,k%6<5?R:dark(R,.2))
 // 落了灰
 for(let i=0;i<260;i++)flat(a-4+int(0,w),b-4+int(0,d),int(1,4),1,T+1,0xffffff)
 // 桌上别的东西：台灯、书、杯子、笔
 const bk=(x,y,cs,w=150,d=110)=>cs.forEach((c,k)=>{box(x+(k%2)*7,y+(k*5)%9,Z+k*25,w,d,21,lit(c,.12),0xf6ecd6,0xe6d6b8);box(x+(k%2)*7-3,y+(k*5)%9-3,Z+k*25+20,w+6,d+6,4,c)})
 bk(430,-60,[0x3a6ea8,0xd8584e,0x4f8f6a]);bk(-120,250,[0x8a5a9a,0xe0a63c],160,120);bk(-60,-180,[0x4b86b4,0x6b9a7a,0xc9655a,0xe8dcc0],170,120)
 cyl(470,300,Z,34,58,0xf3efe2,0xdccfb8,0xa99a88);disk(470,300,Z+58,28,0x6b3f2a);cyl(620,90,Z,46,10,0x3f566f);line([620,90,Z+10],[620,60,Z+170],0x6f8aa5,7);line([620,60,Z+170],[560,90,Z+215],0x6f8aa5,7);cyl(545,98,Z+180,52,40,0xf0b64c,0xe09a2c,0xa86a1c)
 for(let k=0;k<3;k++)line([300+k*22,420+k*6,Z+4],[400+k*22,470+k*6,Z+4],[0xe0483e,0x3f7fae,0x3a4054][k],6)
 box(20,440,Z,120,150,3,0xfff8ea);for(let k=0;k<9;k++)flat(34,456+k*13,int(60,92),3,Z+4,0xa9b4c4)
}
function animateCity(){}

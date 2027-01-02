const {flat,box,wall,line,disk,cyl,sprite,pick,int,lit,dark,bulb,neon,cold,seed,dot,face}=Pixel
const {facade,glass}=Buildings
function court(a,b,w=330,d=190){ // 篮球场
 flat(a-14,b-14,w+28,d+28,2,0x4f8f6a);flat(a,b,w,d,3,0xc8674a);for(let i=0;i<260;i++)flat(a+int(0,w-5),b+int(0,d-3),int(2,5),1,3,pick([0xbf5f43,0xd17254]))
 const L=(x,y,u,v)=>flat(a+x,b+y,u,v,3,0xfff3dd);L(0,0,w,3);L(0,d-3,w,3);L(0,0,3,d);L(w-3,0,3,d);L(w/2-1,0,3,d)
 for(let i=0;i<60;i++){const t=i*Math.PI/30;L(w/2+Math.cos(t)*26,d/2+Math.sin(t)*26,3,3);if(Math.cos(t)>0)L(Math.cos(t)*60,d/2+Math.sin(t)*60,3,3);else L(w+Math.cos(t)*60,d/2+Math.sin(t)*60,3,3)}
 for(const [x,k] of [[4,1],[w-8,-1]]){box(a+x,b+d/2-2,3,5,5,62,0x5a6b85);line([a+x+2,b+d/2,64],[a+x+2+k*18,b+d/2,66],0x5a6b85,3);box(a+x+k*18,b+d/2-20,54,3,40,28,0xfff8ea,0xf3e7d2,0xe6d6bd);line([a+x+k*20,b+d/2-8,62],[a+x+k*20,b+d/2+8,62],0xd94b39,2);disk(a+x+k*28,b+d/2,60,7,0xe85b3a);disk(a+x+k*28,b+d/2,60,5,0x8a4a38)}
}
function shopzh(a,b,w,d,n,c,trim,key,type,side=''){ // 楼下是店的房子，中文招牌
 Buildings.building(a,b,w,d,n,c,trim,'',type,side);const f=facade(0,a,b+d),l=ZH[key][0].length;f.slab(w/2-l/2-8,67,l+16,22,8,dark(trim,.25));zh(f,w/2-l/2,69,key,1,0xfff0b8|bulb,9);Street.glow(a+w/2,b+d+20,30,70,2)
}
function snack(a,b,c,key){ // 小吃摊
 box(a,b,3,66,26,26,0xf0c27e,0xc9834f,0x94583a);const f=facade(0,a,b+26);f.panel(3,8,60,16,c,1);for(const x of [2,62])for(const y of [2,22])box(a+x,b+y,3,2,2,62,0x6b7a8c);for(let i=0;i<9;i++){const q=i%2?0xfff3d5:c;face([[a-6+i*8.7,b-6,70],[a+2.7+i*8.7,b-6,70],[a+2.7+i*8.7,b+34,62],[a-6+i*8.7,b+34,62]],q);wall(0,a-6+i*8.7,b+34,57,8.7,6,dark(q,.14))}
 for(let i=0;i<5;i++)disk(a+10+i*12,b+13,30,4,pick([0xe8a24a,0xfff0cf,0xc8553a]));box(a+6,b+5,29,14,14,9,0x8a94a5);f.slab(8,32,50,18,3,dark(c,.3));zh(f,33-ZH[key][0].length/2,32,key,1,0xffe9a8|bulb,4)
}
function bikes_(a,b,n){for(let i=0;i<n;i++){const x=a+i*13,c=pick([0xd8584e,0x3f7fae,0x5a9a72,0xe0a63c,0x3a4054]);for(const y of [0,20]){for(let k=0;k<24;k++){const t=k*Math.PI/12;dot(x,b+y+Math.cos(t)*7,10+Math.sin(t)*7,0x2b2f40,1)}}line([x,b,10],[x,b+12,20],c,2);line([x,b+12,20],[x,b+20,10],c,2);line([x,b+3,21],[x,b+14,21],c,2);line([x,b+14,20],[x,b+15,27],0x39405a,2);dot(x-1,b+3,24,0x2b2f40,3)}}
function pave(a,b,w,d,z=2,cs=[0xe9d8b8,0xe3d0ae,0xeddfc2,0xdfcba8],g=28){flat(a,b,w,d,z,0xc9b492);for(let i=0;i<w;i+=g)for(let j=0;j<d;j+=g)flat(a+i,b+j,Math.min(g-1,w-i),Math.min(g-1,d-j),z,pick(cs))}
function road_(a,b,w,d,ax=0){ // ax 0 沿 a 走，1 沿 b 走
 flat(a,b,w,d,0,0x55617a);for(let i=0;i<w*d/260;i++)flat(a+int(0,w-4),b+int(0,d-3),int(1,4),int(1,2),0,pick([0x4c5870,0x5d6a84,0x64718a]))
 if(ax)for(let j=10;j<d-30;j+=66)flat(a+w/2-2,b+j,5,38,0,0xffe7a0);else for(let i=10;i<w-30;i+=66)flat(a+i,b+d/2-2,38,5,0,0xffe7a0)
}
function track(a,b,w,d){ // 操场：跑道、草坪、球门、看台
 const R=d/2,cy=b+R;for(let j=0;j<d;j+=2)for(let i=0;i<w;i+=2){const x=Math.max(0,R-i,i-(w-R)),y=Math.abs(j-R),q=Math.hypot(x,y);if(q>R)continue;const k=R-q;let c;if(k<62)c=k<2||(k%15<2)?0xfbe3cf:((i*7+j*13)%11<2?0xbd5840:0xc8634a);else c=(Math.floor((a+i)/44)%2?0x6fae57:0x7cbb60);if(k>=62&&k<65)c=0xf4f8e8;flat(a+i,b+j,2,2,2,c)}
 const m=a+w/2;flat(m-1,b+64,3,d-128,3,0xf4f8e8);for(let i=0;i<50;i++){const t=i*Math.PI/25;flat(m+Math.cos(t)*30,cy+Math.sin(t)*30,3,3,3,0xf4f8e8)}
 for(const x of [a+R-20,a+w-R+20]){for(const y of [-24,24])box(x,cy+y,3,3,3,30,0xffffff);box(x,cy-24,32,3,51,3,0xffffff)}
 for(let k=0;k<5;k++)box(a+R,b-18-k*18,2,w-2*R,18,10+k*10,pick([0x3f7fae,0x4a8fbe]),0xd9e2e8,0xa5b4c0)
}
function lou(a,b,w,d,n,c,o={}){ // 普通楼：整排窗、楼梯间、空调、屋顶杂物
 const F=66,h=n*F+8;box(a,b,1,w,d,h,lit(c,.2),c,dark(c,.28));
 for(const sd of [0,1]){const l=sd?d:w,f=facade(sd,a+(sd?w:0),b+d),m=Math.max(1,Math.floor((l-16)/46)),g=(l-16)/m;
  for(let k=0;k<n;k++){f.slab(0,k*F+2,l,4,3,lit(c,.45));for(let i=0;i<m;i++){const x=10+i*g,z=k*F+18,on=Pixel.r()<.16;f.slab(x-2,z-3,g-9,40,2,0xf6ecd4);f.panel(x,z,g-13,34,on?0xffdf9a|bulb:sd?0x2f6c8c:0x3f8fae,3);f.panel(x+(g-13)/2-1,z,2,34,0xf6ecd4,4);if(!on)for(let y=0;y<12;y++)f.panel(x+4+(y>>1),z+6+y,4,1,0x8fd0e0,4);if(Pixel.r()<.2){f.slab(x+2,z-13,20,9,9,0xf0e9da);f.panel(x+4,z-12,11,7,0x7c8592,10)}}}}
 if(o.tile)Buildings.tileRoof(a-6,b-6,h,w+12,d+12,Math.min(48,d*.34),o.tile,w*.12);else Buildings.roof(a,b,h+1,w,d,o.solar?1:0)
 if(o.key){const f=facade(0,a,b+d),l=ZH[o.key][0].length;f.slab(w/2-l/2-10,h-36,l+20,24,6,0xa52c38);zh(f,w/2-l/2,h-33,o.key,1,0xffe9a8|bulb,7)}
}
const HALL=[0,0],DORM=[1700,1180]
const SEATS=[]
function floorwood(a,b,w,d,z,cs,step=11){
 for(let j=0;j<d;j+=step){let i=-int(0,60);while(i<w){const l=int(50,110),x0=Math.max(0,i),x1=Math.min(w,i+l-1);if(x1>x0){const c=pick(cs);flat(a+x0,b+j,x1-x0,Math.min(step-1,d-j),z,c);if(Pixel.r()<.5)flat(a+x0+4,b+j+4,Math.max(0,Math.min(26,x1-x0-8)),1,z,dark(c,.1))}i+=l}}
}
function hall(a,b){
 const W=560,D=640,H=196
 pave(a-620,b-620,1560,620);pave(a-620,b,606,900);pave(a+W,b-20,60,1000);pave(a+W+190,b-20,330,1000)
 road_(a+W+60,b-620,130,1700,1);for(let k=0;k<8;k++){flat(a+W+62,b-10+k*96,58,3,1,0xfff3dd)}
 // 后面一排楼：挨着礼堂，屋顶从墙头露出来
 lou(a+20,b-250,250,150,2,0xe8b184,{tile:0xc4523a});lou(a+300,b-250,230,150,2,0xe9d3a6,{solar:1,key:'教学楼'});lou(a-260,b-250,250,150,2,0xd9c3a8,{})
 lou(a+20,b-500,300,150,3,0xcfd8d6,{});lou(a+350,b-500,190,150,3,0xe0a884,{tile:0x3f7f86})
 // 左边一排
 lou(a-250,b-60,170,190,2,0xe6c08e,{tile:0xb4472f});lou(a-250,b+160,170,220,2,0xe8dcc0,{});lou(a-250,b+410,170,200,2,0xdd9f7c,{tile:0xc4523a})
 // 马路对面
 shopzh(a+W+215,b+20,230,170,1,0xf0c9a0,0xc0392f,'校园超市',1);shopzh(a+W+215,b+260,230,190,1,0xe9dcc0,0x2f7a5a,'书店',2);lou(a+W+215,b+500,220,190,2,0xe8b184,{})
 for(const [x,y,t] of [[285,-60,2],[542,-170,1],[W+204,222,1],[W+204,470,2]])Street.tree(a+x,b+y,t)
 box(a+W,b,1,7,D,10,0xf0c27e,0xb5713f,0x8f5337)
 bikes_(a+W+10,b+330,3);for(const y of [90,360,560])Street.lamp(a+W+50,b+y);Street.walk(a+W+205,b+10,a+W+205,b+660,6,3,8);Street.walk(a+W+28,b-10,a+W+28,b+D,6,3,9)
 flat(a,b,W,D,1,0x6e4636)
 floorwood(a,b+150,W,D-150,2,[0xb4784c,0xa96e45,0xbd8255,0xa2683f,0xb07349])
 // 过道红毯
 flat(a+252,b+150,56,D-150,3,0xa12f3a);flat(a+256,b+150,3,D-150,3,0xe2a64f);flat(a+301,b+150,3,D-150,3,0xe2a64f)
 // 后墙、左墙，屋顶掀掉
 box(a-14,b-14,0,W+14,14,H,0xf3dfb6,0xd9a877,0x8a6a5c)
 box(a-14,b,0,14,D,H,0xf3dfb6,0xd9a877,0xb98a68)
 const back=facade(0,a,b),left=facade(1,a,b+D)
 for(const [f,l] of [[back,W],[left,D]]){f.panel(0,0,l,46,0x7d4a37);for(let x=0;x<l;x+=28){f.panel(x+3,8,22,32,0x93593f);f.panel(x+3,38,22,2,0xb9764f)}f.slab(0,46,l,5,3,0xe8b878)}
 // 左墙高窗，亮着太阳
 for(let i=0;i<4;i++){const x=64+i*118;left.slab(x-5,62,72,118,3,0xf6e4bf);left.panel(x,67,62,108,0xfff0b8|bulb,4);for(const u of [19,41])left.panel(x+u,67,3,108,0xb98a68,5);for(const z of [100,137])left.panel(x,z,62,3,0xb98a68,5);left.panel(x-15,58,11,124,0xa33a42,5);left.panel(x+66,58,11,124,0xa33a42,5);for(let k=0;k<3;k++){left.panel(x-13+k*4,58,1,124,0x7a2733,6);left.panel(x+68+k*4,58,1,124,0x7a2733,6)}}
 // 舞台
 box(a,b,1,W,142,28,0xd69a5f,0x8f5337,0x6b3d30);floorwood(a,b,W,140,30,[0xdca067,0xd3955b,0xe3aa72,0xcd8d54],10)
 const st=facade(0,a,b+142);for(let x=0;x<W;x+=40){st.panel(x+4,6,32,18,0xa8623f,1);st.panel(x+4,22,32,2,0xd08f5c,1)}
 st.slab(0,27,W,4,4,0xf0c27e)
 for(const x of [60,430])for(let s=0;s<3;s++)box(a+x,b+142+s*13,1,70,13,21-s*7,0xc98a55,0x8f5337,0x6b3d30)
 // 大幕
 for(let x=0;x<W;x+=14){const c=[0xb52b38,0x8f1f31,0xa42536][x/14%3];back.slab(x,30,14,140,x%28?8:11,c,c,dark(c,.3));back.panel(x+3,32,2,136,lit(c,.16),12)}
 for(let x=0;x<W;x+=40){const n=20;for(let i=-n;i<=n;i++){const h=Math.round(26-i*i/n*1.1);back.panel(x+20+i,170-h,1,h+12,i%5?0xc43642:0x96222f,16)}}
 back.slab(0,182,W,8,18,0xe9b75a)
 // 横幅
 const bw=276;back.slab(W/2-bw/2-6,126,bw+12,46,20,0xf2c15d);back.panel(W/2-bw/2,129,bw,40,0xc5202f,21);zh(back,W/2-96*2/2-0,132,'异能觉醒仪式',2,0xffe48c|neon,22)
 // 台上：觉醒石
 const x=a+300,y=b+84
 cyl(x,y,30,27,6,0x8b7f9a,0x6c617f,0x473e5d);cyl(x,y,36,21,16,0xa79bb2,0x80759a,0x524868);cyl(x,y,52,24,4,0xe5c069,0xc2934a,0x8a6338)
 const g=(p,c)=>face(p.map(([u,v,z])=>[x+u,y+v,z]),c)
 const ring=[[12,0],[0,12],[-12,0],[0,-12]]
 for(const [i,c] of [[3,0xbfeaff],[2,0x9fd8ff],[1,0xffffff],[0,0xdcf6ff]]){const p=ring[i],q=ring[(i+1)%4];g([[...p,72],[...q,72],[0,0,106]],c|neon);g([[...p,72],[...q,72],[0,0,56]],lit(c,.1)|neon)}
 // 讲台、花、音箱
 box(a+430,b+66,30,44,26,38,0xb5713f,0x8f5330,0x6b3d30);box(a+426,b+62,68,52,34,4,0xe0a565)
 for(const u of [22,520]){box(a+u,b+98,30,24,22,54,0x3c3a4c,0x2c2a3a,0x211f30);const f=facade(0,a+u,b+120);f.panel(4,36,16,18,0x565469,1);f.panel(4,60,16,16,0x565469,1)}
 for(const u of [70,110,372,405])sprite('pot_flowers',a+u,b+132,30)
 // 椅子
 for(let r=0;r<9;r++)for(let k=0;k<14;k++){
  const u=a+22+k*34+(k>6?66:0),v=b+214+r*46
  if(u>a+W-14)continue
  box(u-13,v-10,2,26,20,13,0xc8404a,0x8e2733,0x6f1e2c);box(u-13,v+11,2,26,5,31,0xd9545a,0xa52f3b,0x7a2230);box(u-13,v+11,33,26,5,2,0xf0b46a)
  SEATS.push([u,v,r,k])
 }
}
function dorm(a,b){
 const W=680,D=112,F=70
 // 草地、路
 pave(a-900,b-1330,2000,1340);pave(a-900,b+316,2000,800)
 // 后面：篮球场旁边是跑道操场、看台、实验楼
 Street.grass(a-16,b-500,440,350,3,1);track(a-20,b-960,560,330);lou(a-360,b-560,270,170,2,0xe9d3a6,{key:'实验楼'});lou(a-380,b-830,280,170,2,0xe8b184,{tile:0xc4523a});lou(a-400,b-1110,300,170,3,0xcfd8d6,{solar:1});lou(a+60,b-1290,330,150,2,0xe6c08e,{tile:0x3f7f86});lou(a+600,b-980,200,200,3,0xe0a884,{});lou(a+600,b-740,220,170,2,0xe8dcc0,{tile:0xb4472f})
 // 前面：第二条街
 road_(a-900,b+590,2000,150);for(const [x,w,n,c,o] of [[-420,240,2,0xe8b184,{tile:0xc4523a}],[-150,260,2,0xe8dcc0,{}],[140,230,2,0xe6c08e,{tile:0x3f7f86}],[400,260,2,0xd9c3a8,{solar:1}],[690,250,2,0xe0a884,{tile:0xb4472f}]])lou(a+x,b+790,w,150,n,c,o)
 for(const x of [-300,-40,230,470,700])Street.tree(a+x,b+566,[1,0,2,3,0][(x+300)/100%5|0])
 road_(a-700,b+66,1900,244);flat(a-700,b+4,1900,56,2,0xe9d6b4)
 for(let i=-700;i<1200;i+=26)for(let j=4;j<56;j+=26)flat(a+i+1,b+j+1,25,25,2,pick([0xf3e3c4,0xeedcba,0xf0dfc0,0xe9d5b1]))
 flat(a-700,b+60,1900,6,2,0xfff3d8);flat(a-700,b+66,1900,244,0,0x55617a)
 for(let i=0;i<2200;i++)flat(a+int(-700,1190),b+int(67,305),int(1,4),int(1,2),0,pick([0x4c5870,0x5d6a84,0x64718a]))
 for(let i=-700;i<1200;i+=66)flat(a+i,b+184,38,5,0,0xffe7a0)
 flat(a-700,b+310,1900,6,2,0xfff3d8);Street.grass(a-700,b+318,1900,6,3,1)
 // 后面：小路、操场、教学楼；左边：小卖部和书店；右边：食堂
 flat(a-500,b-190,1500,40,2,0xead8b6);for(let i=-500;i<1000;i+=24)flat(a+i,b-189,23,38,2,pick([0xf3e3c4,0xeedcba,0xe6d2ad]))
 flat(a-58,b-700,40,690,2,0xead8b6);for(let j=-700;j<-30;j+=24)flat(a-57,b+j,38,23,2,pick([0xf3e3c4,0xeedcba,0xe6d2ad]))
 court(a+30,b-420)
 lou(a+440,b-520,290,190,3,0xf4ead2,{key:'教学楼',solar:1})
 shopzh(a-350,b-150,270,140,0,0xf0c9a0,0xc0392f,'校园超市',1);shopzh(a-640,b-150,270,140,1,0xe9dcc0,0x2f7a5a,'书店',2)
 shopzh(a+740,b-150,300,150,1,0xf6dfb0,0xd07a2a,'学生食堂',2)
 bikes_(a+300,b-165,14);bikes_(a+476,b+22,6)
 for(const [x,y] of [[20,-205],[120,-205],[400,-205]])Street.bench(a+x,b+y,0,true,2)
 // 马路对面：小吃摊、公交站、近处的屋顶
 snack(a-60,b+326,0xd8483e,'烤肠');snack(a+50,b+326,0xe09a2c,'煎饼');snack(a+160,b+326,0x3a8a72,'奶茶')
 box(a+330,b+330,2,120,4,58,0xb9d4dc,0x8fc0cf,0x5f8ea3);box(a+322,b+318,62,136,34,5,0xe8f0ee,0x3a78a0,0x2c5a7c);Street.bench(a+370,b+326,0,false,2)
 for(const [x,w] of [[-240,230],[30,250],[310,240],[580,260]]){box(a+x,b+430,1,w,110,46,0xe8cfa4,0xd9b184,0xa97a5c);Buildings.tileRoof(a+x-8,b+422,47,w+16,126,46,pick([0xc4523a,0xb4472f,0x3f7f86]),18)}
 for(const x of [-470,560]){for(let k=0;k<9;k++)flat(a+x,b+72+k*26,64,15,0,0xfff3e0)}
 Street.walk(a-330,b+38,a-20,b+38,3,3,8);Street.walk(a+380,b+44,a+670,b+44,2,3,7);Street.walk(a-300,b-170,a+640,b-170,5,3,9);Street.walk(a-38,b-560,a-38,b-20,3,3,8);Street.walk(a-180,b+376,a+620,b+376,6,3,9)
 // 一二层楼
 const wl=0xe8b184
 box(a,b-D,1,W,D,2*F,0xf6e2bd,wl,0xb6775f)
 const f=facade(0,a,b),s=facade(1,a+W,b)
 for(let i=0;i<W*5;i++)f.panel(int(1,W-10),int(4,2*F-5),9,3,Pixel.r()<.5?dark(wl,.07):lit(wl,.13))
 f.slab(0,0,W,10,3,0xb58a78)
 for(let n=0;n<2;n++)for(let i=0;i<7;i++){
  const x=18+i*96,z=8+n*F
  if(n===0&&i===3)continue
  f.panel(x-4,z+12,66,50,dark(wl,.3),0);f.slab(x-3,z+13,64,48,2,0xfff0cf);for(const u of [0,30]){const on=(i*3+n*5+u)%7===0,c=on?0xffdf9a|bulb:0x3f8fae;f.panel(x+u,z+16,27,42,c,3);f.panel(x+u,z+52,27,6,on?c:0x2c6d8c,3);f.panel(x+u,z+36,27,2,0xfff0cf,4);if(!on)for(let y=0;y<16;y++)f.panel(x+u+6+(y>>1),z+18+y,4,1,0x8fd0e0,4)};f.slab(x-7,z+8,72,5,8,0xf7dfb5)
  if((i+n)%2===0&&!(n===1&&i===3)&&!(n===0&&i===2)){f.slab(x+62,z+10,26,18,11,0xf2ead8);f.panel(x+66,z+13,15,12,0x8b93a0,12);for(let k=0;k<4;k++)f.panel(x+66,z+14+k*3,15,1,0x59606f,13)}
  else if(n===1){line(f.point(x-4,z+64,14),f.point(x+62,z+64,14),0x59606f,1);for(let k=0;k<4;k++){const c=pick([0xf3efe2,0x4b86b4,0xd8584e,0xf0b64c,0x6b9a7a]);f.panel(x+k*15,z+44,11,19,c,14);f.panel(x+k*15,z+44,11,3,dark(c,.2),14);f.panel(x-1+k*15,z+57,13,5,c,14)}}
 }
 f.slab(0,F-2,W,5,4,0xfbe8c4)
 // 大门
 const gx=300;f.slab(gx,2,84,62,3,0xfbe8c4);f.panel(gx+6,4,72,54,0x2b3c55,4);for(const u of [8,44]){f.panel(gx+u,6,32,48,0x3f7f96|cold,5);f.panel(gx+u+4,10,3,40,0x8fd0da,6)}f.slab(gx-14,62,112,5,26,0xe9d2a7)
 f.slab(gx-14,58,112,22,30,0xa52c38,0x8c2530,0x661a26);zh(f,gx-6,60,'三号男生宿舍',1,0xffe9a8|bulb,31)
 flat(a+gx-4,b+5,92,20,3,0xc9a98c);sprite('pot_green',a+gx-16,b+14,3);sprite('pot_green',a+gx+100,b+14,3)
 // 三楼：前墙切开，屋顶掀掉
 const z0=1+2*F,RH=82
 flat(a,b-D,W,D,z0,0xc9a67e)
 box(a-4,b-D-8,z0,W+8,8,RH,0xfff0d0,0xefe0bd,0xb6775f)           // 后墙
 box(a-4,b-D,z0,8,D,RH,0xfff0d0,0xefe0bd,0xcdb994)
 const rooms=[[4,176,0],[184,256,1],[448,228,2]]
 for(const x of [180,444])box(a+x-4,b-D,z0,8,D,RH,0xfff0d0,0xc97b5c,0xdccaa2)
 for(const [x0,w,kind] of rooms){
  const A=a+x0,B=b-D
  for(let i=0;i<w;i+=20)for(let j=0;j<D;j+=20)flat(A+i,B+j,Math.min(19,w-i),Math.min(19,D-j),z0+1,((i+j)/20)%2?0xd8c6a0:0xcbb58c)
  const g=facade(0,A,B),q=facade(1,A,b)
  g.panel(0,z0+1,w,30,0x86b0a0,0);g.panel(0,z0+31,w,2,0x5f8a7c,0);q.panel(0,z0+1,D,30,0x6f9a8b,0);q.panel(0,z0+31,D,2,0x50776b,0)
 }
 function bunk(x,y,c,c2){for(const [u,v] of [[0,0],[88,0],[0,34],[88,34]])box(x+u,y+v,z0+1,3,3,66,0x6f8aa5,0x55708c,0x3f566f)
  for(const [z,k] of [[16,c],[46,c2]]){box(x,y,z0+z,91,37,3,0x7d9ab5,0x55708c,0x3f566f);box(x+2,y+2,z0+z+3,87,33,6,k,dark(k,.15),dark(k,.3));box(x+4,y+6,z0+z+9,18,24,4,0xfff6e2);for(let i=0;i<4;i++)flat(x+30+i*14,y+2,6,33,z0+z+10,lit(k,.25))}
  line([x+70,y+38,z0+2],[x+70,y+38,z0+56],0x8fa9c0,2);line([x+82,y+38,z0+2],[x+82,y+38,z0+56],0x8fa9c0,2);for(let i=0;i<5;i++)line([x+70,y+38,z0+10+i*9],[x+82,y+38,z0+10+i*9],0x8fa9c0,2)}
 function desk(x,y){box(x,y,z0+1,64,28,24,0xd99a5d,0xa96b40,0x7f4d33);box(x-2,y-2,z0+25,68,32,3,0xefb877,0xc68650,0x8d5837);box(x+8,y+6,z0+28,20,3,15,0x303a4c);wall(0,x+10,y+9,z0+30,16,11,0x8fe0ea|cold);box(x+40,y+6,z0+28,14,12,4,0xd8584e);box(x+41,y+7,z0+32,12,10,4,0x4b86b4);box(x+40,y+6,z0+36,13,11,3,0xf0b64c)}
 const M=a+184,B=b-D
 bunk(M+8,B+2,0x4b79ad,0xc9655a)
 const g=facade(0,M,B);g.slab(126,z0+34,50,38,3,0xfff0cf);g.panel(129,z0+37,44,32,0x8fd0ea|bulb,4);g.panel(150,z0+37,2,32,0xfff0cf,5)
 desk(M+112,B+3)
 for(const [x,z,c] of [[192,40,0xe6b84f],[214,46,0x5f8fb8]]){g.panel(x,z0+z,16,22,c,1);g.panel(x+3,z0+z+10,10,8,lit(c,.4),2)}
 box(M+214,B+4,z0+1,32,24,40,0xd6945a,0x9f6238,0x7a482e)
 // 左右两间
 bunk(a+70,B+2,0x6b9a7a,0xe0a848);desk(a+12,B+3);bunk(a+458,B+2,0xb76a8a,0x5f7fa8);desk(a+570,B+3)
 // 切口的断面：红砖茬
 for(let i=0;i<W;i+=12)box(a+i,b-5,z0,11,5,int(4,8),pick([0xcf7452,0xbf6446,0xdb8862]))
 for(const x of [0,180,444])for(let h=0;h<RH;h+=8){const c=pick([0xcf7452,0xbf6446,0xdb8862]);wall(0,a+x-4,b,z0+h,8,7,c)}
 // 树、灯、自行车棚
 for(const [x,y,t] of [[-86,-210,2],[-90,-330,1],[-8,-470,0],[200,-470,1],[330,-480,2],[400,-260,0],[600,-240,2],[706,-40,1],[706,20,0],[-120,356,0],[262,352,3],[520,356,2],[690,352,0],[-150,-260,0],[-300,-250,2]])Street.tree(a+x,b+y,t)
 for(const x of [40,520])Street.lamp(a+x,b+52)
 Street.bed(a+70,b+13,120,24);Street.bed(a+560,b+13,110,24)
}
const UNI=[0x2f5f9f,0x35689f,0x2b5890,0x3c6ea8]
function paintCity(sites){
 const wd=Street.data.wardrobe={},hb=['crop','part','fringe','swept','cap','crop','curl'],hg=['bob','tail','bun','plait','wave']
 for(let i=0;i<40;i++){const girl=i%2;wd[i]={hair:girl?hg[(i>>1)%5]:hb[(i>>1)%7]==='cap'?'part':hb[(i>>1)%7],dye:[0,2,0,8,5][i%5],tone:[0,2,4,2,0][i%5],role:girl?'skirt':['zip','polo','glasses','tee'][(i>>1)%4],coat:i%5===4?0xf2efe6:UNI[i%4],leg:girl?0x24344f:0x27324c,trim:0xd84a43,shoe:0xf1ead8}}
 // 江澈 5 号黄衣；林薇 3 号红衣；赵峥 7 号黑衣；老师 9 号
 wd[5]={hair:'swept',dye:0,tone:2,role:'zip',coat:0xffc02e,leg:0x2b4876,trim:0xfff3d5,shoe:0xf6efe0}
 wd[3]={hair:'wave',dye:5,tone:2,role:'skirt',coat:0xe2405a,leg:0x8f2347,trim:0xff8475,shoe:0x7a2038}
 wd[7]={hair:'part',dye:6,tone:0,role:'glasses',coat:0x1b1d28,coatLength:4,leg:0x171922,trim:0xe8c058,shoe:0x0f1016}
 wd[9]={hair:'part',dye:7,tone:0,role:'glasses',coat:0x4a4f60,coatLength:6,leg:0x2e3242,trim:0xc6a35a,shoe:0x23202a}
 flat(-3000,-3000,8000,8000,0,0x1c1b2c)
 dorm(...DORM);hall(...HALL)
}
function animateCity(t,sites,{person,roadCar}){
 {const [a,b]=HALL
  for(const [u,v,r,k] of SEATS){
   let id=(r*31+k*17)%40;if((r*7+k*13)%23===0&&r>1)continue
   if([5,3,7,9].includes(id))id=(id+20)%40
   // 平时看台上；字一冒出来，一个个扭头跟旁边的人说笑
   const h=((r*37+k*53)%97)/97,T=3.3+h*2.2
   let d=3;if(t>T){const q=Math.floor((t-T)/(.7+h*.9))%3;d=[k%2?2:4,3,k%2?4:2][q]}
   person(u,v-2,3,id,8+(d>>2),8+(d&3),false,false)
  }
  if(t<.45||t>3.5)person(a+271,b+94,31,5,1,0,false,true);else person(a+271,b+94,31,5,14,t<.6?0:1,false,false)     // 江澈，手按石头
  for(const [k,y] of [[0,40],[5,232],[6,420],[10,520]])roadCar({id:'p'+k,index:k,a:a+560+88,b:b+y,z:1,dx:0,dy:1,travel:0});{const q=(t*90)%1500;roadCar({id:'hm',index:2,a:a+560+158,b:b+900-q,z:1,dx:0,dy:-1,travel:q})}
  person(a+446,b+50,31,9,7,0,false,true)     // 老师在讲台后
  person(a+120,b+70,31,20,1,0,false,true);person(a+84,b+92,31,31,1,0,false,true);person(a+54,b+64,31,12,1,0,false,true)
 }
 {const [a,b]=DORM,z=1+2*70+1
  person(a+284,b-22,z,5,1,0,false,true)
  person(a+332,b-60,z,3,7,0,false,true)
roadCar({id:'zz',index:1,a:a+262,b:b+104,z:1,dx:1,dy:0,travel:0,signal:0})
  // 路上的车：靠楼这条往右开，对面往左开
  const W=1500;[[4,0,92],[2,520,84],[9,980,96]].forEach(([k,o,v],i)=>{const q=((o+t*v)%W+W)%W;roadCar({id:'e'+i,index:k,a:a-500+q,b:b+158,z:1,dx:1,dy:0,travel:q})});
  [[5,200,88],[0,760,80],[11,1180,92]].forEach(([k,o,v],i)=>{const q=((o+t*v)%W+W)%W;roadCar({id:'w'+i,index:k,a:a+900-q,b:b+244,z:1,dx:-1,dy:0,travel:q})});
  // 打球的
  const u=t*.55%2,x=u<1?u:2-u;person(a+90+x*150,b-330,4,13,u<1?1:5,Math.floor(t*13)%12);person(a+120+x*130,b-296,4,24,u<1?1:5,Math.floor(t*12+4)%12);person(a+250,b-350,4,16,6,0,false,true);person(a+300,b-290,4,28,14,Math.floor(t*4)%4);person(a+70,b-380,4,21,1,0,false,true)
  // 买小吃的、等车的
  for(const [x,i,y] of [[-34,10,372],[-8,22,380],[84,27,374],[190,32,372],[214,35,382],[360,14,352],[392,26,356]])person(a+x,b+y,3,i,x>300?7:3,0,false,true)
  person(a+345,b+100,1,7,2,0,false,true)
  person(a+212,b+46,3,20,3,0,false,true);person(a+238,b+34,3,31,3,0,false,true);person(a+470,b+40,3,12,5,0,false,true);person(a+446,b+52,3,18,5,4)
 }
}

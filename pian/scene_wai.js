// 礼堂门口：大礼堂、台阶、广场、秋天的树、马路
function litangwai(a,b){ // 礼堂正面，a 是左边，b 是正面
 const W=440,D=230,H=170;box(a,b-D,1,W,D,H,0xf3dfb6,0xe9b98a,0xb07a5e);const f=facade(0,a,b),s=facade(1,a+W,b)
 for(let i=0;i<W*5;i++)f.panel(int(1,W-10),int(4,H-5),9,3,Pixel.r()<.5?0xdfae80:0xf0c69a)
 f.slab(0,0,W,14,4,0xc9a98c);f.slab(0,H-26,W,8,8,0xfff0d0);f.slab(0,H-6,W,10,12,0xfff3dc)
 for(const u of [18,74,322,378]){f.slab(u,34,44,86,3,0xfff0cf);f.panel(u+4,38,36,78,0xffdf9a|bulb,4);f.panel(u+21,38,2,78,0xfff0cf,5);for(const z of [62,90])f.panel(u+4,z,36,2,0xfff0cf,5)}
 for(let i=0;i<3;i++){const u=30+i*70;s.slab(u,34,44,86,3,0xe0cfae);s.panel(u+4,38,36,78,0x3a7592,4)}
 // 门廊：柱子、门、台阶、招牌
 f.slab(128,0,184,12,70,0xe6d2b0,0xcdb18e,0xa88a70);for(let k=0;k<3;k++)box(a+128-k*5,b+70+k*12,1,184+k*10,12,9-k*3,0xefdfc0,0xd2b795,0xa88a70)
 for(const u of [146,206,266]){f.slab(u,14,30,78,3,0x6b2f2a);f.panel(u+3,16,24,72,0x8f3b33,4);f.panel(u+13,16,3,72,0x6b2f2a,5);f.panel(u+5,50,7,26,0xffd98a|bulb,5);f.panel(u+18,50,7,26,0xffd98a|bulb,5)}
 for(const u of [134,186,240,292])cyl(a+u+7,b+60,13,8,92,0xfff6e2,0xf3e1c0,0xc4a88a)
 f.slab(122,104,196,30,74,0xfff0d0,0xf2dcb4,0xc4a27e);const g=facade(0,a+122,b+74);g.slab(58,107,80,26,3,0xa52c38);zh(g,82,110,'礼堂',1,0xffe48c|neon,5)
 Buildings.tileRoof(a-10,b-D-8,H+2,W+20,D+18,76,0xb4472f,60)
 for(const u of [112,318])sprite('pot_flowers',a+u,b+92,3)
}
function paintCity(sites){
 yifu();const W=3000
 pave(-1500,-900,W,1200);litangwai(-250,0)
 for(const [x,y,w,d,n,c,o] of [[-620,-60,230,150,2,0xe8b184,{tile:0xc4523a,key:'教学楼'}],[290,-70,240,160,2,0xe8dcc0,{solar:1,key:'图书馆'}],[-620,-330,240,170,3,0xcfd8d6,{}],[-270,-470,250,160,3,0xe9d3a6,{solar:1}],[40,-470,230,160,3,0xdd9f7c,{tile:0x3f7f86}],[330,-360,250,180,3,0xd9c3a8,{}],[-900,-60,210,160,2,0xe6c08e,{tile:0x3f7f86}],[600,-90,240,170,3,0xe0a884,{}]])lou(x,y-d,w,d,n,c,o)
 // 花坛、长椅、路灯、校旗
 Street.bed(-240,128,120,28);Street.bed(80,128,120,28);for(const x of [-330,-60,230,470])Street.lamp(x,232);Street.bench(-200,196);Street.bench(130,196)
 for(const x of [-40,0,40]){box(x-3,112,2,6,6,5,0xe6d2b0);line([x,115,6],[x,115,118],0xe8eef2,2);for(let k=0;k<26;k++)line([x+1,115,116-k%18-(k>17?0:0)],[x+27,115,112-k%18],[0xd8434a,0x3f7fae,0xe8b84f][(x+40)/40],1)}
 // 马路
 flat(-1500,292,W,8,2,0xfff3d8);road_(-1500,300,W,170);flat(-1500,470,W,8,2,0xfff3d8);pave(-1500,478,W,900);for(const x of [-420,330])for(let k=0;k<7;k++)flat(x,308+k*23,58,13,0,0xfff3e0)
 snack(-300,500,0xe09a2c,'煎饼');snack(-190,500,0xd8483e,'烤肠');for(const [x,w,t] of [[-620,240,0xc4523a],[-340,260,0x3f7f86],[-40,240,0xb4472f],[240,260,0xc4523a],[540,240,0x3f7f86]]){box(x,600,1,w,110,50,0xe8cfa4,0xd9b184,0xa97a5c);Buildings.tileRoof(x-8,592,51,w+16,126,46,t,18)}
 for(const [x,y,t] of [[-300,176,1],[-400,120,0],[-355,250,1],[262,170,0],[420,150,1],[330,262,1],[560,220,0],[-520,200,1],[-40,536,0],[120,530,1],[300,540,0],[470,530,1],[-440,530,1],[-290,-250,0],[250,-200,1],[-650,140,0]])Street.tree(x,y,t)
 // 房子后面：第二条街、几排楼，拉高了才看得见
 road_(-1500,760,W,140);for(const [x,y,w,d,n,c,o] of [[-760,950,250,160,2,0xe8b184,{tile:0xc4523a}],[-470,950,230,160,3,0xcfd8d6,{solar:1}],[-200,950,260,160,2,0xe8dcc0,{tile:0x3f7f86}],[100,950,240,160,3,0xdd9f7c,{}],[380,950,260,160,2,0xe6c08e,{tile:0xb4472f}],[-620,1180,260,170,3,0xe9d3a6,{}],[-320,1180,240,170,2,0xe0a884,{tile:0xc4523a}],[-40,1180,260,170,3,0xd9c3a8,{solar:1}],[260,1180,250,170,2,0xe8b184,{tile:0x3f7f86}],[-1040,640,230,100,2,0xe6c08e,{tile:0xb4472f}],[-1060,950,250,160,3,0xe8dcc0,{}],[-900,440,1,1,1,0xe8dcc0,{}]].slice(0,11))lou(x,y,w,d,n,c,o)
 for(const [x,y,t] of [[-800,740,1],[-560,738,0],[-300,740,3],[-60,738,1],[200,740,0],[450,738,1],[-500,922,0],[-215,924,1],[85,922,0],[360,924,3],[-820,560,0],[-900,620,1],[-660,1140,1],[-60,1145,0]])Street.tree(x,y,t)
 Street.walk(-700,745,500,745,8,3,8);Street.walk(-700,925,500,925,8,3,9)
 Street.walk(-520,268,-120,268,4,3,8);Street.walk(60,272,520,272,4,3,8);Street.walk(-480,574,420,574,4,3,5)
}
function animateCity(t,sites,{person,roadCar}){
 const act={person,roadCar},guo=JING.startsWith('2b'),xie=JING.startsWith('2c'),kai=xie?0:5.3,d=t<kai?0:(xie?150:85)*(t-kai)**2+(xie?60*t:0),xu=JING.startsWith('2x')
 const ren=[[-130,240,12,1],[-108,256,31,1],[-150,262,24,1],[112,250,22,7],[134,262,35,7],[-10,196,16,0],[24,180,27,0],[-200,236,2,1]]
 person(-96,282,3,5,1,0,false,true)
 if(xu){changpeng(act,'hao',20,330,1,0,0,7,-1);for(const [x,y,i,r] of ren)person(x,y,3,i,r,0,false,true)}else if(xie){ // 车开走，话掉在他脚边；接着一年飞快过去
  if(d<1500)changpeng(act,'hao',20+d,330,1,0,d,7,3)
  const n=Math.floor(t*6),R=k=>{const x=Math.sin(k*127.1+n*311.7)*43758.5;return x-Math.floor(x)};if(t<.95)for(const [x,y,i,r] of ren)person(x,y,3,i,r,0,false,true);else for(const {k,p:[[x,y]]} of sa('c'+n,14,(k,c)=>{const x=-330+R(k+c*41)*620,y=190+R(k+40+c*41)*96;return Math.hypot(x+96,y-282)<44?null:[[x,y]]},[],20))person(x,y,3,10+(k*7+n*3)%30,k%2?1:5,n%12)
 }else if(!guo){ // 她从他身边走开 → 上车 → 开走
  if(t<3.15)zoulu(person,t,3,[[0,-70,288,3],[.5,-70,288,3],[2.5,10,312,3,0],[2.55,10,312,3,11],[3.15,23,338,6]],5)
  if(d<1400)changpeng(act,'hao',20+d,330,1,0,d,7,t<3.15?-1:3)
  for(const [x,y,i,r] of ren)person(x,y,3,i,r,0,false,true)
 }else{    // 一年飞快过去：路人来来去去，只有他站着
  const n=Math.floor(t*5),R=k=>{const x=Math.sin(k*127.1+n*311.7)*43758.5;return x-Math.floor(x)};if(t<.7)for(const [x,y,i,r] of ren)person(x,y,3,i,r,0,false,true);else for(const {k,p:[[x,y]]} of sa('ren'+n,14,(k,c)=>{const x=-330+R(k+c*41)*620,y=190+R(k+40+c*41)*96;return Math.hypot(x+96,y-282)<40?null:[[x,y]]},[],20))person(x,y,3,10+(k*7+n*3)%30,k%2?1:5,n%12)
 }
 for(const [k,o,v,i] of [[5,200,90,0],[9,900,84,1]]){const q=((o+(guo?8.4+t*(1+t*2):t)*v)%1700+1700)%1700;roadCar({id:'w'+i,index:k,a:850-q,b:428,z:1,dx:-1,dy:0,travel:q})}
}

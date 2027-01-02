// 搭景零件库，每座城自动带上
const {flat,box,wall,line,disk,cyl,sprite,pick,int,lit,dark,bulb,neon,cold,seed,dot,face}=Pixel
const {facade,glass}=Buildings
globalThis.JING??="";let LIANG=.16   // 楼里亮灯的比例，夜戏调高
// 中文招牌：f 是 Buildings.facade 的面，u 往右，z 高度，key 是 film.py 里 ZHAOPAI 写过的字，m 一格几点，c 颜色，e 往外凸多少
function zh(f,u,z,key,m,c,e){const b=ZH[key];for(let y=0;y<b.length;y++)for(let x=0;x<b[y].length;x++)if(b[y][x]==='1')f.panel(u+x*m,z+(b.length-1-y)*m,m,m,c,e)}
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
  for(let k=0;k<n;k++){f.slab(0,k*F+2,l,4,3,lit(c,.45));for(let i=0;i<m;i++){const x=10+i*g,z=k*F+18,on=Pixel.r()<LIANG;f.slab(x-2,z-3,g-9,40,2,0xf6ecd4);f.panel(x,z,g-13,34,on?0xffdf9a|bulb:sd?0x2f6c8c:0x3f8fae,3);f.panel(x+(g-13)/2-1,z,2,34,0xf6ecd4,4);if(!on)for(let y=0;y<12;y++)f.panel(x+4+(y>>1),z+6+y,4,1,0x8fd0e0,4);if(Pixel.r()<.2){f.slab(x+2,z-13,20,9,9,0xf0e9da);f.panel(x+4,z-12,11,7,0x7c8592,10)}}}}
 if(o.tile)Buildings.tileRoof(a-6,b-6,h,w+12,d+12,Math.min(48,d*.34),o.tile,w*.12);else Buildings.roof(a,b,h+1,w,d,o.solar?1:0)
 if(o.key){const f=facade(0,a,b+d),l=ZH[o.key][0].length;f.slab(w/2-l/2-10,h-36,l+20,24,6,0xa52c38);zh(f,w/2-l/2,h-33,o.key,1,0xffe9a8|bulb,7)}
}
const UNI=[0x2f5f9f,0x35689f,0x2b5890,0x3c6ea8]
function yifu(city=0){ // 衣服：学生校服；city=1 时路人穿便服。5 江澈 3 林薇 7 赵峥 9 老师
 const wd=Street.data.wardrobe={},hb=['crop','part','fringe','swept','part','crop','curl'],hg=['bob','tail','bun','plait','wave'],C=[0x6b7686,0x8a6f5e,0x55708a,0x7d8a6a,0x9a7f6a,0x5d5a70,0xa58a6c,0x4c6670]
 for(let i=0;i<40;i++){const girl=i%2;wd[i]={hair:girl?hg[(i>>1)%5]:hb[(i>>1)%7],dye:[0,2,0,8,5][i%5],tone:[0,2,4,2,0][i%5],role:girl?'skirt':['zip','polo','glasses','tee'][(i>>1)%4],coat:city?C[i*5%8]:i%5===4?0xf2efe6:UNI[i%4],leg:city?[0x2c3144,0x3c3a42,0x4a4038][i%3]:girl?0x24344f:0x27324c,trim:0xd84a43,shoe:city?0x2c2a33:0xf1ead8}}
 wd[5]={hair:'swept',dye:0,tone:2,role:'zip',coat:0xffc02e,leg:0x2b4876,trim:0xfff3d5,shoe:0xf6efe0}
 wd[3]={hair:'wave',dye:5,tone:2,role:'skirt',coat:0xe2405a,leg:0x8f2347,trim:0xff8475,shoe:0x7a2038}
 wd[7]={hair:'part',dye:6,tone:0,role:'glasses',coat:0x1b1d28,coatLength:4,leg:0x171922,trim:0xe8c058,shoe:0x0f1016}
 wd[9]={hair:'part',dye:7,tone:0,role:'glasses',coat:0x4a4f60,coatLength:6,leg:0x2e3242,trim:0xc6a35a,shoe:0x23202a}
}
// 敞篷车，车里能坐人。沿 a 走 dx=1，沿 b 走 dx=0,dy=1。kai 开车的编号，zuo 旁边的编号（没有填 -1）
function changpeng(act,id,a,b,dx,dy,travel,kai,zuo=-1,row=null){
 const r=row??(dx>0?1:dx<0?5:dy>0?7:3);act.roadCar({id,index:16,a,b,z:1,dx,dy,travel,signal:0})
 const at=(x,y)=>[a+dx*x-dy*y,b+dx*y+dy*x];if(kai>=0)act.person(...at(3,-8),6,kai,r,0,false,true);if(zuo>=0)act.person(...at(3,8),6,zuo,r,0,false,true)
}

// 一个人沿着几个点走：K=[[秒,a,b,高,跳多高],…]，朝向自己算，停下朝 ting 站着
function zoulu(person,t,id,K,ting,a=0,b=0){let n=0;while(n<K.length-1&&t>=K[n+1][0])n++;const p=K[n],q=K[n+1];if(!q||(p[1]===q[1]&&p[2]===q[2]))return person(a+p[1],b+p[2],p[3],id,ting,0,false,true)
 const u=Math.max(0,Math.min(1,(t-p[0])/(q[0]-p[0]))),L=(k)=>p[k]+(q[k]-p[k])*u,da=q[1]-p[1],db=q[2]-p[2],an=Math.atan2((da+db)/2,da-db),r=[2,1,0,7,6,5,4,3][((Math.round(an/(Math.PI/4))%8)+8)%8];person(a+L(1),b+L(2),L(3)+(p[4]?Math.sin(u*3.14)*p[4]:0),id,r,Math.floor(t*13)%12)}
// 这个点能不能站人：不在楼、家具、树、车里。che=[[a,b,沿a吗],…]
let KB=null
function kong(x,y,z=1,che=[],pad=5){
 KB??=(globalThis.__box||[]).filter(([a,b,bz,w,d,h])=>!(b>-26&&b<-22&&a<-80&&a>-95)&&bz+h>z+9&&bz<z+34)
 for(const [a,b,,w,d] of KB)if(x>a-pad&&x<a+w+pad&&y>b-pad&&y<b+d+pad)return false
 for(const [a,b,h] of che)if(Math.abs(x-a)<(h?52:28)&&Math.abs(y-b)<(h?28:52))return false
 return true
}
// 撒一群人：gei(k,第几次试) 给出这个人要经过的几个点，全都站得下、又不贴着别人才要。只算一次
const SA={}
function sa(ming,n,gei,che=[],jian=15){
 if(SA[ming])return SA[ming];const o=[];for(let k=0;k<n;k++)for(let c=0;c<40;c++){const p=gei(k,c);if(!p||!p.every(([x,y])=>kong(x,y,1,che)))continue;if(o.some(q=>p.some(([x,y],i)=>Math.hypot(x-q.p[i][0],y-q.p[i][1])<jian)))continue;o.push({k,p});break}
 return SA[ming]=o
}

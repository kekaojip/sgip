// 大城市：楼后高前低，挡不住街；怪人从后面压过来
function paintCity(sites){
 yifu(1);LIANG=.30
 flat(-3000,-3000,8000,8000,0,0x3b3f52)
 const P=520,C=[0xc9b79c,0xa9b4be,0xd6a988,0xb8a8a0,0xdccfb0,0x9fb0b0,0xc99078]
 for(let i=-3;i<=4;i++)for(let j=-3;j<=4;j++){const a=i*P,b=j*P;if(Math.abs(a-b)>1750||a+b<-1500||a+b>2400)continue
  road_(a,b,P,140);road_(a,b+140,140,P-140,1)
  for(let k=0;k<5;k++){flat(a+148,b+10+k*26,40,14,0,0xe8e0cc);flat(a+10+k*26,b+148,14,40,0,0xe8e0cc)}
  pave(a+140,b+140,P-140,P-140,2,[0xb7ab98,0xaea28f,0xc0b4a0,0xa79b89],26)
  if(i===0&&j===0){Street.grass(a+176,b+176,310,310,3,1);pave(a+300,b+140,60,380,3);pave(a+140,b+300,380,60,3);for(const [x,y,t] of [[190,470,1],[470,190,0],[470,470,1]])Street.tree(a+x,b+y,t);for(const [x,y] of [[152,300],[300,152],[152,470],[470,152]])Street.lamp(a+x,b+y);continue}
  const near=a+b
  for(let u=0;u<2;u++)for(let v=0;v<2;v++){const x=a+166+u*176,y=b+166+v*176,w=150,d=150,h=Math.max(1,Math.min(6,Math.round(3.6-near/520-(u+v)*.6+Pixel.r()*1.6)))
   if(i===0&&j===0&&u+v===2&&0)continue
   if(h<=1&&Pixel.r()<.5){Buildings.building(x,y,w,d,0,pick(C),pick([0x2f6f8f,0xc0392f,0x2f7a5a,0xd07a2a]),'',Pixel.r()*3|0,'')}else lou(x,y,w,d,h,pick(C),Pixel.r()<.35?{tile:pick([0xb4472f,0x3f7f86])}:{solar:Pixel.r()<.3})}
  for(const [x,y] of [[152,300],[300,152],[152,470],[470,152]]){Street.lamp(a+x,b+y)}
  for(const [x,y] of [[152,388],[388,152]])Street.tree(a+x,b+y,pick([0,0,1]))
 }
}
function animateCity(t,sites,{person,roadCar}){
 const zhan=JING.startsWith('4')
 // 逃命的人：往画面下边、两边跑
 const R=(k,s)=>{const x=Math.sin(k*127.1+s*311.7)*43758.5453;return x-Math.floor(x)}
 if(!zhan){
  for(let k=0;k<190;k++){const along=k%2,c=(k%5-2)*520,o=[8,14,66,74,126,132][k%6],v=52+R(k%30,3)*34,s=-900+Math.floor(k/30)*330+R(k,4)*130+Math.max(0,t-.9-R(k,5)*.7)*v;const go=t>.9+R(k,5)*.7
   person(along?c+o:s,along?s:c+o,1,k%40,along?7:1,go?Math.floor(t*14+k)%12:0,false,!go)}
  const ting=k=>(Math.floor(R(k,7)*4)-2)*520+230+R(k,8)*200   // 车停在两个路口中间
  for(let k=0;k<16;k++){const along=k%2,c=(k%5-2)*520,o=(k>>1)%2?40:100,d=o===40?1:-1;roadCar({id:'c'+k,index:[0,2,3,4,5,6,9,13][k%8],a:along?c+o:ting(k),b:along?ting(k):c+o,z:1,dx:along?0:(d>0?-1:1),dy:along?(d>0?1:-1):0,travel:0,braking:true})}
 }else{
  // 他沿着大路往镜头走，别人往两边和后面退
  const w=Math.max(0,Math.min(1,t/3.2)),d=w*70,ting=t>3.2
  if(!JING.startsWith('4x'))person(70+d*.5,40+d*.5,1,5,0,ting?0:Math.floor(t*11)%12,false,ting)
  const CHE=[[-60,98,1],[98,-90,0],[300,40,1],[40,330,0]]
  for(const {k,p} of sa('wei',46,(k,c)=>{const an=R(k,1+c*9)*6.283,r=86+R(k,2+c*9)*190,f=q=>[105+Math.cos(an)*(r+q),75+Math.sin(an)*(r+q)],[x,y]=f(34);return x+y>300&&Math.abs(x-y)<150?null:[f(0),f(11),f(22),f(34)]},CHE)){
   const q=Math.min(1,Math.max(0,(t-.1-R(k,3)*.5)/2.2)),[x0,y0]=p[0],[x1,y1]=p[3],x=x0+(x1-x0)*q,y=y0+(y1-y0)*q,hx=105-x,hy=75-y,row=((Math.round(Math.atan2(hx-hy,hx+hy)/(Math.PI/4))%8)+8)%8,zou=q>0&&q<1
   person(x,y,x>140&&y>140?3:1,k%40===5?25:k%40===3?23:k%40===7?27:k%40,row,zou?11-Math.floor(t*9+k)%12:0,false,!zou)}
  for(const [i,a,b,x,y] of [[9,-60,98,-1,0],[5,98,-90,0,1],[2,300,40,1,0],[13,40,330,0,1]])roadCar({id:'s'+i,index:i,a,b,z:1,dx:x,dy:y,travel:0,braking:true})
 }
}

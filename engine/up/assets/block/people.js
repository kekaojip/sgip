const People=(()=>{
// Pixel puppets. Screen-space silhouettes with a projected foot rig. Each
// side has its own lighting, so travelling west never mirrors sunlight.

const {min,max,abs,round,floor,sin,cos,PI,sqrt}=Math
const ink=0x261f37,ivory=0xfff5de,teal=0x157970
function tint(a,b,t){
 let x=0
 for(let k of [0,8,16])x|=round((a>>k&255)*(1-t)+(b>>k&255)*t)<<k
 return x
}
const dark=(a,t=.34)=>tint(a,0x231837,t),hi=(a,t=.36)=>tint(a,0xffefc1,t)
const skin=[0xffce95,0xc77749,0xffdab0,0x96513c,0xe99e67,0xb96543]
const hair=[0x433045,0xbe6032,0x30263d,0x745039,0x973e33,0x492838,0xefac50,0xb2a8ab,0x315363]
const shirts=[0xf4a72e,0x158776,0x3883ca,0xf5e6c8,0x8e70c9,0xe35752,0x3276a2,0x269485,0xffb93e,0x354369,0xf2ead1,0xb23a5f,0xe3d7b8,0x125e68,0xe86142,0x699ee9,0x7273af,0xb2d759,0xf4906f,0x437c6c,0x426caa,0xffc942,0x1c848a,0xe87697]
const pants=[0x435481,0x34364d,0xa66b3a,0x473352,0x333355,0x385e85,0x975146,0x674055,0x655082,0x446892,0x45415c,0x304965]
const heads=['tail','cap','curl','bob','part','bun','bob','crop','plait','part','cap','afro','crop','wave','curl','bob','tail','headset','wave','bun','headset','brim','curl','brim','cap','crop','part','afro','tail','wave','headset','bun','crop','brim','plait','part','afro','cap','wave','bob']
const colors=[0,2,2,3,0,1,0,7,4,2,3,0,7,6,3,0,2,2,6,3,8,4,0,2,3,7,5,0,3,6,2,4,7,0,4,8,0,6,5,1]
const roles=['pack','zip','bag','stripe','glasses','camera','scarf','glasses','skirt','pack','bag','zip','vest','stripe','zip','skirt','pack','stripe','bag','apron','hood','skirt','jersey','camera','apron','scarf','glasses','pack','hood','vest','zip','bag','glasses','stripe','hood','camera','bag','jersey','skirt','pack']
const count=heads.length,frames=12
function pose(id,row,frame){
 const p=new Uint32Array(4096)
 const still=row>=8,sit=row===10,act=row===11
 const dir=still?(sit||act?1:frame):row,dir8=dir%8
 const dx=[0,1,1,1,0,-1,-1,-1][dir8],side=abs(dx),back=dir8>=3&&dir8<=5,profile=dir8===2||dir8===6
 const phase=(frame/frames)*PI*2,walk=still?0:cos(phase),bob=still?0:round(Math.sin(phase)**2*1.8)
 const kind=heads[id],role=roles[id],sk=skin[[0,4,3,2,1,0,4,0,1,4,2,3,1,4,2,0,4,1,2,3,1,4,3,0][id%24]],hc=hair[colors[id]]
 const shirt=shirts[(id+floor(id/24)*7)%24],leg=pants[id%12],accent=[0xdf4938,0xe65436,0xffbf30,0x208588,0xe4be70,0x25858d,0xf47b51,0x4471aa][id%8]
 const shoe=id%4===1?0xa95730:id%3===0?0x374c71:0xffefc6
 const R=(x,y,w,d,c)=>{
   x=round(x);y=round(y)
   for(let j=max(0,y);j<min(y+d,64);j++)for(let i=max(0,x);i<min(x+w,64);i++)p[i+64*j]=c
 }
 const dot=(x,y,c)=>R(x,y,1,1,c)
 function disk(x,y,w,d,c){
  x=round(x);y=round(y)
  for(let j=-d;j<=d;j++){let v=floor((w+.36)*sqrt(1-j*j/(d+.37)**2));R(x-v,y+j,2*v+1,1,c)}
 }
 function ball(x,y,w,d,c){
   disk(x,y,w,d,dark(c,.53));disk(x-1,y-1,w-1,d-1,c)
   if(w>3&&d>3){disk(x-2,y-2,w-3,d-3,hi(c,.21));R(x-w+2,y-d+2,min(4,w-1),1,hi(c,.45))}
 }
 function bar(x,y,a,b,w,c){
   let n=max(1,abs(round(x-a)),abs(round(y-b)))
   for(let i=0;i<=n;i++)disk(x+(a-x)*i/n,y+(b-y)*i/n,w,w,c)
 }
 function limb(x,y,a,b,w,c){
    bar(x,y,a,b,w,dark(c,.56));bar(x-.6,y-.6,a-.6,b-.6,w-1,c)
    if(w>2)bar(x-w*.39,y-1,a-w*.39,b-1,0,hi(c,.34))
 }
 function patch(x,y,w,d,c){
   R(x+1,y,w-2,d,c);R(x,y+1,w,d-2,c)
 }
 // The torso rises once per support step. Project feet separately so that
 // each planted foot travels backwards linearly through the camera plane.
 const chest=[-1,0,1,0,0,0,1,-1][id%8]
 const rise=sit?5:(id%5===0?1:id%5===2?-1:0)-round(bob*.55)
 const X=32+(still?0:round(sin(phase)*.57)),Y=rise
 const q=profile?1:side ? .86 : 0,depth=profile?0:back?-.62:.62
 const near=dx===0?(walk*depth>=0?1:-1):back?dx:-dx,far=-near
 // Cross sections taper from seam to cuff with local cloth highlights.
 function fabric(x,y,u,v,a,b,c){
   const count=max(1,abs(round(v-y)),abs(round(u-x)))
   for(let i=0;i<=count;i++){
     const t=i/count,l=round(x+(u-x)*t),k=round(y+(v-y)*t),w=round(a+(b-a)*t)
     R(l-w,k,2*w+1,1,dark(c,.48));R(l-w,k,w*2-1,1,c)
     R(l-w,k,1,1,hi(c,.24))
     if(w>2)R(l+w-1,k,1,1,dark(c,.24))
   }
 }
 function legAt(s){
   const lift=still?0:max(0,-sin(phase)*s),stride=lift>0?walk*s:Math.asin(walk*s)*2/PI
   let x=X+(profile?s:s*3),y=Y+33
   let foot=round(32+(profile?0:s*3)+stride*dx*q*8),fy=round(57+depth*stride*5-lift*4-s*dx)
   if(sit){foot=x+7;fy=57-s}
   const knee=round((foot+x)*.5+dx*(sit?6:1+lift*3)),ky=round((y+fy)*.5-(sit?4:lift*2))
   const c=s===far?dark(leg,.22):leg
   const short=role==='skirt'||role==='jersey',calf=short?sk:c
   if(sit)limb(x,y,knee,ky,3,c)
   else fabric(x,y,knee,ky,3,2.35,c)
   R(knee-2,ky-2,3,1,dark(c,.45));R(knee-1,ky-1,3,1,hi(c,.32))
   fabric(knee,ky,foot,fy-3,2.48,1.8,calf)
   R(foot-2,fy-5,5,1,hi(calf,.28));R(foot-2,fy-4,4,1,short?ivory:dark(c,.5))
   const d=dx||s,u=foot+d-3
   patch(u,fy-3,7,4,dark(shoe,.5));R(foot-2,fy-3,4,3,shoe)
   R(u,fy-1,7,2,shoe);R(u,fy+1,7,1,dark(shoe,.66))
   R(u,fy,6,1,ivory);R(foot-1,fy-2,3,1,hi(shoe,.55))
   R(foot+(d<0?-5:3),fy-1,3,2,dark(shoe,.2));R(foot+(d<0?-5:3),fy,3,1,ivory);dot(foot+d*4,fy-1,hi(shoe))
 }
 const wide=profile?5:6+chest
 const cx=X+dx*(profile?4:3)
 const ty=Y+19
 const shortSleeve=['jersey','apron','bag','camera'].includes(role)
 const jacket=['zip','pack','vest','hood','glasses'].includes(role)
 function arm(s){
   const x=X+(profile?s*2:side?s*(wide-1):s*wide),y=ty+2-s*dx
   let fx=round(x+s*2+dx*(1-q*walk*s*7)),fy=ty+17-s*dx-round(walk*s*depth+abs(walk)*1.2)
   if(sit){fx=X+6+s*5;fy=ty+12}
   if((act&&frame===0||sit&&frame===1)&&s===-1){fx=X+6;fy=Y+17}
   if(act&&frame===1){fx=X+5+s*5;fy=Y+14}
   const wave=act&&frame===2&&s===1
   if(wave){fx=X+13;fy=Y+8}
   if(act&&frame===3&&s===-1){fx=X+7;fy=Y+25}
   const ex=wave?X+13:round((x+fx)*.5-dx*2+s),ey=min(ty+13,round((y+fy)*.5+3))
   const c=s===far?dark(shirt,.19):shirt,fore=shortSleeve?sk:c
   disk(x,y+2,2,3,c)
   if(ey-y<5)limb(x,y+1,ex,ey,2,c)
   else fabric(x,y+1,ex,ey,2.35,2,c)
   R(x-2,y,3,1,hi(c,.38));R(ex-2,ey-2,4,1,dark(c,.42))
   R(ex-1,ey-1,3,1,hi(c,.2))
   if(fy<ey+4)limb(ex,ey,fx,fy,2,fore)
   else fabric(ex,ey,fx,fy-1,2,1.2,fore)
   if(fy>ey)R(fx-1,fy-2,3,1,shortSleeve&&id%2?ink:dark(c,.26))
   patch(fx-2,fy-1,4,5,dark(sk,.46));patch(fx-2,fy-1,3,4,sk)
   dot(fx-1,fy,hi(sk));dot(fx+s,fy+1,dark(sk,.22))
   if(wave){R(fx-2,fy-3,3,4,sk);R(fx-4,fy-1,2,2,sk);R(fx-1,fy-3,1,2,hi(sk))}
   if(role==='bag'&&s===-1&&!act&&!sit){
     bar(fx-3,fy+5,fx,fy+2,0,ink);bar(fx+3,fy+5,fx,fy+2,0,ink)
     if(id===2||id===31){
       // A short rigid case with a flap and brass catch.
       const leather=id===2?0x865046:0x384965
       patch(fx-6,fy+4,13,9,dark(leather,.55));R(fx-5,fy+5,10,7,leather)
       R(fx-5,fy+5,10,2,hi(leather,.24));R(fx-5,fy+7,10,1,dark(leather))
       R(fx-1,fy+7,2,2,0xffcb68)
     }else{
       const cloth=id===10?0xf29a49:id===18?0x368b82:0xe3c595
       patch(fx-4,fy+4,10,10,dark(cloth,.57));R(fx-4,fy+4,8,9,cloth);R(fx-3,fy+5,6,7,hi(cloth,.28))
       R(fx-4,fy+5,8,1,ivory);R(fx+4,fy+6,1,6,dark(cloth,.28));dot(fx,fy+8,ivory)
     }
   }
 }
 function pack(){
   let x=X-dx*(profile?7:back?3:6),y=ty+8
   const c=[0xb56732,0x2b5d88,0xb83c46][id%3],w=profile?4:6
   ball(x,y-1,w,7,c)
   patch(x-w,y-3,2*w+1,11,dark(c,.48));patch(x-w,y-3,2*w-1,9,c)
   patch(x-w+1,y+1,2*w-2,6,dark(c,.28));R(x-w+1,y+2,2*w-3,3,hi(c,.1))
   R(x-w+1,y+1,2*w-2,1,0xf8bb63);R(x-2,y-4,4,2,ivory)
   dot(x+2,y+2,ink)
 }
 if(!sit){legAt(far);legAt(near)}
 if(role==='pack'&&!back)pack()
 arm(far)
 const base=role==='apron'?0xffedc7:shirt
 disk(X,ty+15,wide,3,dark(leg,.27))
 for(let j=0;j<17;j++){
   const w=wide+(j<2?j-2:j>=10&&j<14?-1:0),l=X-w
   const c=j===16?dark(base,.42):j===15?dark(base,.18):base
   R(l,ty+j,w*2+1,1,dark(c,.43));R(l,ty+j,w*2-2,1,c)
   R(l,ty+j,j<7?2:1,1,hi(c,.24));R(l+2*w-2,ty+j,1,1,dark(c,.19))
   if(role==='stripe'&&j>3&&j%4<2)R(l,ty+j,w*2,1,id%2?0xfef0cd:0x245579)
 }
 R(X-4,ty+2,5,1,hi(base,.2))
 R(X-3,ty+13,5,1,dark(base,.23));R(X-5,ty+14,4,1,hi(base,.21))
 R(X+1,ty+11,4,1,dark(base,.2));R(X+3,ty+10,2,1,dark(base,.17))
 disk(X,ty+1,4,2,dark(base,.53));R(X-2,ty-4,5,6,dark(sk,.33))
 if(!back)R(X-2,ty-1,4,3,sk)
 if(role==='skirt'||role==='apron'){
   const c=role==='apron'?teal:leg
   for(let j=0;j<9;j++){
     const w=wide+floor(j/3)
     R(X-w,ty+15+j,w*2+1,1,j===8?dark(c):c)
     for(let d of [-1,0,1])R(X+d*(w-2),ty+15+j,2,1,dark(c,.24))
   }
   if(role==='apron'){R(cx-4,ty+5,9,11,c);R(cx-3,ty+10,6,1,ivory)}
 }
 if(jacket&&!back&&!profile){
   const w=role==='vest'?3:1
   R(cx-w,ty+3,w*2,12,ivory);R(cx,ty+5,1,9,dark(shirt,.45))
   for(let d of [-1,1])bar(X+d*3,ty,cx+d,ty+5,1,hi(base,.32))
   R(cx-5,ty+7,3,2,ivory);R(cx-5,ty+7,3,1,accent)
 }
 if(role==='pack')for(let s of [-1,1])bar(X+s*4,ty+1,X+s*4,ty+10,1,0x623c34)
 if(role==='camera'&&!back&&!profile){
   bar(X-4,ty,cx,ty+9,0,ink);bar(X+4,ty,cx,ty+10,0,ink)
   patch(cx-5,ty+9,10,6,ink);disk(cx+1,ty+11,2,2,0x5f94b6);dot(cx,ty+10,ivory)
 }
 if(role==='scarf'||role==='hood'){
   patch(X-wide,ty-1,wide*2,5,dark(accent));R(X-wide,ty,wide*2-1,2,accent)
   if(back)disk(X,ty+3,4,4,accent)
   else{R(cx-4,ty+2,3,6,accent);R(cx-4,ty+7,3,1,ivory)}
 }
 if(sit){legAt(1);legAt(-1)}
 if(back&&role==='pack')pack()
 arm(near)
 // Sculpt the skull, jaw, brow and hair separately in each view. Keep the
 // forehead foreshortened and the visible ear behind the eye line.
 const x=X+(still?0:dx),y=Y+11,face=x+dx*(profile?4:2),ear=x-(dx||1)*(profile?1:4)
 const long=kind==='bob'||kind==='wave'
 const braid=(u,v)=>{
   if(kind==='tail'){ball(u,v+5,3,6,hc);ball(u,v,2,2,accent)}
   if(kind==='plait'){
     for(let j=0;j<5;j++)ball(u+sin(j*2+walk),v+3*j,2,3,hc)
     R(u-1,v+11,4,2,accent)
   }
 }
 if(!back)braid(x-(dx||1)*7,y+1)
 disk(x,y,6,7,dark(hc,.47));disk(x-1,y-1,5,6,hc)
 if(long)for(const s of [-1,1])ball(x+s*5,y+3,3,6,hc)
 if(!back){
   const w=profile?3:5
   disk(face,y+2,w,6,dark(sk,.43));disk(face-1,y+1,w-1,6,sk)
   R(face-w+1,y,w*2-2,6,sk);R(face-2,y+6,4,2,sk)
   R(face-w+1,y+3,w,2,hi(sk,.18))
   disk(ear,y+3,1,2,dark(sk,.38));R(ear-1,y+2,2,3,sk);dot(ear,y+3,dark(sk,.26))
   const nose=face+dx*(profile?3:1)
   R(nose,y+2,1,2,hi(sk,.4));R(nose,y+4,2,1,dark(sk,.24))
   R(nose-1,y+5,3,1,tint(sk,0x862c41,.67));dot(nose,y+6,hi(sk,.26))
   if([7,25,35,9,22].includes(id)){
     R(face-3,y+5,6,2,tint(sk,hc,.68));R(face-2,y+7,5,1,hc)
     R(nose-1,y+5,3,1,dark(sk,.35))
   }
   for(const xo of (profile?[dx]:[-2,2])){
     let u=face+xo,v=y+1
     R(u-1,v-1,3,1,dark(hc,.28))
     if(row===9||act&&frame===2)R(u-1,v+1,2,1,ink)
     else {R(u-1,v+1,2,1,hi(sk,.58));R(u,v,1,2,ink);dot(u-1,v,dark(hc,.4))}
     R(u-1,v+2,2,1,tint(sk,0xe8494f,.27))
     if(role==='glasses'){
        R(u-2,v-1,5,1,ink);R(u-2,v+2,5,1,ink);R(u-2,v,1,2,ink);R(u+2,v,1,2,ink);dot(u-1,v,ivory)
     }
   }
 }
 disk(x,y-4,6,3,dark(hc,.33));disk(x-1,y-4,5,3,hc)
 if(kind==='afro'||kind==='curl'){
   for(let j=0;j<8;j++)ball(x+cos(PI*j/7)*6,y-4*sin(PI*j/7)-1,kind==='afro'?3:2,3,hc)
   for(let j=-1;j<2;j++)ball(x+j*4,y-4+abs(j),3,2,hc)
 }else{
   if(!back){
     if(kind!=='crop'){
       R(x-5,y-3,9,2,hc);R(x-5+dx,y-2,4,2,hc);dot(x-6+dx,y,hc)
     }
     R(ear-1,y-3,2,5,hc)
   }else{
     disk(x,y-1,5,5,hc);R(x-4,y+4,7,1,dark(hc,.3))
     for(let i=-1;i<=1;i++)R(x+i*3,y+2,1,3,hi(hc,.08))
   }
   R(x-4,y-5,6,2,hi(hc,.18));R(x-4,y-5,3,1,hi(hc,.39))
   R(x+2,y-3,2,1,hi(hc,.24))
   if(kind==='bun'){ball(x-3,y-6,3,3,hc);R(x-5,y-4,5,1,accent)}
   if(long||kind==='plait'){R(ear-2,y-2,3,1,accent);dot(ear,y-2,ivory)}
 }
 if(kind==='headset'){
   for(let i=-6;i<=6;i++)R(x+i,y-1-round(sqrt(36-i*i)),1,2,0x296098)
   for(let s of [-1,1])if(!side||s===-dx){ball(x+5*s,y+2,3,3,0x2e79c6);R(x+5*s-1,y+1,2,3,ivory)}
 }
 if(kind==='cap'||kind==='brim'){
   const c=kind==='brim'?0xffc755:accent
   disk(x,y-4,6,4,dark(c,.38));disk(x-1,y-4,5,4,c)
   R(x-4,y-7,4,1,hi(c));R(x-5,y-6,2,1,hi(c))
   if(!back){
     const bx=x+dx*3
     R(bx-6,y-2,13,2,dark(c,.6));R(bx-6,y-2,12,1,c)
     R(x+dx*2-1,y-6,3,3,ivory);dot(x+dx*2,y-5,c)
   }else R(x-2,y-2,5,2,ink)
   if(kind==='brim'){R(x-6,y-4,13,2,0xc75a23);R(x-9,y-2,19,2,0xfda33e);R(x-8,y-2,16,1,0xffeea3)}
 }
 if(back)braid(x-dx*3,y+1)
 if(sit&&frame===2){
   patch(X-7,Y+28,18,9,0x3e677b);R(X-6,Y+28,7,6,ivory);R(X+2,Y+28,8,6,ivory)
   for(let i=0;i<2;i++)R(X+3,Y+30+i*2,5,1,0x9e7059)
 }
 if(sit&&frame!==2||act&&frame===0){
   let u=frame===1&&sit||act?X+5:X-1,v=frame===1&&sit||act?Y+16:Y+27
   R(u,v,6,7,ivory);R(u,v+2,6,3,teal);R(u-1,v-1,8,2,0x553537)
 }
 if(act&&frame===1){patch(X-1,Y+10,13,8,ink);disk(X+6,Y+14,3,3,0x4d6f93);R(X+5,Y+12,2,2,ivory)}
 if(act&&frame===3){patch(X+3,Y+23,6,9,ink);R(X+4,Y+24,4,6,0x83d9ea);dot(X+6,Y+30,ivory);R(X+3,Y+27,2,2,sk)}
 const out=p.slice()
 for(let j=1;j<63;j++)for(let i=1;i<63;i++){
   let k=j*64+i
   if(!p[k]&&(p[k-1]||p[k+1]||p[k+64]||p[k-64]))out[k]=ink
 }
 return out
}
return {pose,count,frames}
})()

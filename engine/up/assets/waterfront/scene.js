// Fictional canal study. The banks run along b, the bridge along a.
// Keep the arch profile common to the deck, posts, shadows and foot traffic.
function deck(a){return 5+41*Math.max(0,1-(a/204)**2)}
function paintCity(places){
 const {flat,line,face,box,cyl,bulb,ink,seed,int}=Pixel
 const {building,pot}=Buildings
 seed(1873)
 flat(-2400,-2400,4800,4800,0,0x82ad62)
 flat(-176,-2400,352,4800,1,Water.color('lake',0x218495))
 function lamp(a,b){
   cyl(a,b,5,7,12,0x214149)
   cyl(a,b,17,3,58,0x283745)
   cyl(a,b,75,11,5,0x2d4d4e)
   cyl(a,b,80,9,19,bulb|0xffce73,bulb|0xffedab,bulb|0xffb367)
   cyl(a,b,99,13,5,0x265254)
   cyl(a,b,104,7,5,0x448577)
   cyl(a,b,109,3,6,0xf6ae49)
 }
 for(const side of [-1,1]){
   const u=side<0?-288:176
   flat(u,-2000,112,4000,4,0xb6a188)
   for(let j=-44;j<44;j++){
     const b=j*48
     for(let n=0;n<3;n++)flat(u+12+32*n,b+1+(n%2)*24,31,47,5,int(0,1)?0xe2cda7:0xecd9b7)
     box(side<0?-186:176,b,1,10,47,4,0xfce6c0,0xc78a62,0x906d5d)
   }
   for(let j=-7;j<=7;j++){
     const b=j*221
     const i=Math.abs(j+7)
     if(side<0)building(-590,b-196,194,194,i%2+1,i%2?0xf5ca8d:0xd88d68,0x26716d,'',1)
     else building(414,b-196,198,194,1,0xf9bc99,0x246475,'',1)
     if(j!==0)drawTree(side*336,b-62,i%4,i%3)
     if(j!==0&&j!==1)drawTree(side*334,b-155,1,i%3)
     if(j!==0)lamp(side*197,b-5)
     pot(side*272,b+63,5)
   }
   // Widen the bridge landings and leave through lanes for the towpaths.
   flat(side<0?-385:288,-39,97,78,4,0xe0c599)
   for(const b of [-54,54])lamp(side*196,b)
   for(let j=-22;j<22;j++){
     const b=j*64
     if(Math.abs(b+32)<92||side<0&&Math.abs(b+32-places.quay.at[1])<32)continue
     const a=side*184
     for(let k of [0,32,64])cyl(a,b+k,4,2,28,0x365158)
     for(let z of [18,32])line([a,b,z],[a,b+64,z],0x345258,2)
   }
   box(side<0?-181:152,-42,1,29,84,8,0xe1b784,0xab7559,0x855454)
 }
 const [qa,qb]=places.quay.at
 flat(qa+23,qb-31,13,62,5,0xf2d7aa)
 for(let i=0;i<3;i++)box(qa+36+i*9,qb-31,1,9,62,3-i,0xdfbd99,0xaf8265,0x83655c)
 for(const b of [qb-32,qb+32])cyl(qa+28,b,5,3,31,0x334648)
 for(let a=-204;a<204;a+=6){
   const z=deck(a),h=deck(a+6)
   const point=(x,b,d)=>[x,b,deck(x)+d]
   face([[a,-38,z],[a+6,-38,h],[a+6,38,h],[a,38,z]],a%18?0xf3d7ad:0xedc997)
   face([point(a,38,-11),point(a+6,38,-11),point(a+6,38,0),point(a,38,0)],a%18?0x9c735c:0x89604f)
   for(let b of [-38,38]){
     line([a,b,z],[a+6,b,h],0xffefc5,3)
     if(a%12===0)line([a,b,z],[a,b,z+28],0x144449,3)
     if(a%48===0)cyl(a,b,z,3,33,0x31545c)
     for(let dz of [9,26])line([a,b,z+dz],[a+6,b,h+dz],0x225157,3)
     line([a,b,z+29],[a+6,b,h+29],0xb85842,3)
     line([a,b,z+30],[a+6,b,h+30],0xffbf7b)
   }
 }
}
function animateCity(t,places,{person,walk}){
 // A returning walker turns beyond the arch. Speed and gait share a distance.
 for(let i=0;i<5;i++){
   const clock=(t+i*8.4)%42,back=clock>=21,d=Math.min(20,clock%21)*32
   const a=(back?-1:1)*(d-320),f=Math.max(0,clock%21-20)
   const dir=((back?5:1)+Math.round(4*f))%8
   person(a,(back?12:-12)*Math.cos(f*Math.PI),deck(a)+1,3+i*7,f?8:dir,f?dir:Math.floor(d*12/31.6)%12)
 }
 for(let side of [-1,1])for(let j=0;j<7;j++)
   walk([side*241,-1050,6],[side*241,1070,6],j*3+(side+1),t+j*10+side*3,30,10)
}

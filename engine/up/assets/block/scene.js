// Fictional calibration block. Replace its plan, footprints, palette, traffic
// rules, details and behavior with those of the requested city.
function paintCity(places){
 const {seed,flat,line,disk,box,cyl,neon,bulb,ink,dot,int}=Pixel
 const {building,office,facade,pot}=Buildings
 seed(713)
 flat(-3000,-3000,6000,6000,0,0xdbbd93)
 for(let j=-9;j<10;j++)for(let i=-7;i<8;i++)
   flat(i*210,j*118,208,116,1,0xe2ccaa)
 // Road and sidewalk share kerb lines.
 for(const y of [125,-467,718]){
   flat(-2800,y,5600,172,2,0x495267)
   for(const k of [0,169])flat(-2800,y+k,5600,3,2,0xffecbc)
   for(let i=-40;i<40;i++)flat(i*70,y+85,39,3,2,0xf9bb55)
   for(let j of [-410,382])for(let i=0;i<10;i++)flat(j,y+6+i*16,42,9,2,0xffecdf)
 }
 for(let i=-6;i<=6;i++){
   seed(891+i*921)
   const a=225*i-113
   office(a,-753,213,201,int(3,7),0xa0c7d0,'',i%2?1:0)
   if(Math.abs(i)>1)building(a,-185,223,185,2,0xc7784c,0x176c72,'',1)
   building(a,422,221,198,i%2?1:2,0xf1c684,0x28706e,'',1)
   drawTree(a+63,-235,0,Math.abs(i)%3)
   if(i!==0)drawTree(a+143,372,0,1)
   drawTree(a+1,100,3,Math.abs(i)%3)
   for(const b of [115,314]){
     const x=a+85
     cyl(x,b,2,4,85,ink);cyl(x,b,3,8,17,0x2b5358)
     cyl(x,b,85,10,5,0x193a45)
     cyl(x,b,90,8,15,bulb|0xf5ca7c,bulb|0xffe8ad,bulb|0xf1b875)
     cyl(x,b,105,13,5,0x24675d);dot(x,b,114,ink,5)
   }
 }
 const shops=[
   ['books',218,2,0xca7656,0x316574,'BOOKS'],
   ['coffee',224,1,0xffd590,0x0c7667,'CAFE'],
   ['market',202,2,0xedd9b1,0xca513a,'MARKET']
 ]
 for(const [id,w,n,c,trim,text] of shops){
   seed(w)
   const [a,b]=places[id].at,x=a-Math.round(w*.52)
   building(x,b-196,w,196,n,c,trim,text,1,'',1)
   pot(x+18,b+22,2);pot(x+w-19,b+18,2)
   const f=facade(0,x,b)
   for(let i=0;i<19;i++)f.slab(i*(w-6)/19+3,90+n*70,5,7,5,0xffebc7)
 }
 // An explicit entrance has a matching walkable approach in animateCity.
 const [a,b]=places.coffee.at
 for(let i=0;i<15;i++){
   const h=144-Math.round(19*Math.sin(Math.PI*i/14))
   const x=a-107+i*15
   line([x,b+35,h],[x+15,b+35,144-Math.round(19*Math.sin(Math.PI*(i+1)/14))],ink,2)
   dot(x,b+35,h-4,neon|0xffda7c,5)
 }
 for(let x of [a-107,a+118])cyl(x,b+35,2,2,142,ink)
}
function animateCity(t,places,actors){
 const {walk,visit,car,person}=actors
 const [a,b,z]=places.coffee.at
 visit(a,b,z,17,t)
 // Near and far lanes run in opposite directions. Keep queue zones clear.
 for(let i=0;i<13;i++){
   walk([-1040,75,3],[1090,75,3],i*3,t+11*i,31,7)
   walk([-1120,337,3],[940,337,3],i*3+1,t+11*i,33,9)
   walk([-1050,-261,3],[1000,-261,3],i*3+2,t+10*i,36,8)
 }
 person(-194,36,3,5,11,1)
 person(170,34,3,22,11,3)
 for(let i=0;i<9;i++){
   const s=i%2?-1:1
   car(s*((t*90+i*335)%3015-1507),211+s*40,3,i,s<0)
   car(s*((t*83+i*335)%3015-1507),-381+s*40,3,10-i,s<0)
 }
}

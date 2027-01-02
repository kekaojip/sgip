'use strict'
// Local traffic has many bearings. Project each model into the atlas' pixel
// and elevation format at the angle of the road, including through bends.
const RoadCars=(()=>{
 const {abs,min,max,round,floor,ceil,hypot,cos,sin,atan2,PI}=Math
 const ink=0x20263e,tread=0x191c2b,steel=0x8293a7,chrome=0xdce8ed,glass=0x18334c
 const pack=c=>(0xff000000|((c&255)<<16)|(c&0xff00)|(c>>16&255))>>>0
 const mix=(a,b,t)=>((a>>16)*(1-t)+(b>>16)*t)<<16|((a>>8&255)*(1-t)+(b>>8&255)*t)<<8|((a&255)*(1-t)+(b&255)*t)
 const dark=(c,t=.25)=>mix(c,0x1c2142,t),lit=(c,t=.31)=>mix(c,0xfff8db,t)
 // Half-length, half-track envelope, belt, crown, base and top of the
 // rear screen, base and top of the windshield, B-pillar, axles and tire.
 const profiles={
   sedan:[50,18,24,39,-35,-20,25,8,-5,-31,31,8],
   suv:[51,19,27,45,-46,-36,28,11,-4,-32,31,9],
   hatch:[43,18,23,39,-40,-30,25,8,-4,-27,27,8],
   ev:[52,19,23,37,-42,-22,26,6,-6,-32,32,8],
   mpv:[54,19,26,48,-51,-43,33,17,0,-34,34,9],
   cab:[49,18,24,40,-37,-23,26,10,-4,-30,31,8],
   van:[54,19,27,51,-52,-48,34,22,4,-34,34,9]
 }
 const fleet=[
   ['suv',0xf8f1df],['ev',0xe53c37],['van',0xffefd4],['hatch',0xffb635],
   ['cab',0x19b292],['sedan',0x4477bb],['mpv',0x4a597a],['ev',0x95d4c5],
   ['sedan',0xf9f5eb],['hatch',0xe66442],['suv',0x3972a3],['cab',0x0ba389],
   ['ev',0xf6f0dd],['mpv',0xafbecb],['sedan',0xbd4552],['hatch',0x54b8cb]
 ].map(([type,paint],i)=>{
   const [l,w,belt,h,rear,back,front,top,post,axle,nose,r]=profiles[type]
   return {type,paint,l,w,belt,h,rear,back,front,top,post,axle,nose,r,ev:type==='ev'||type==='cab'||i%4===3}
 })
 const cache=new Map()
 function sprite(index,angle){
   const step=((round(angle*180/PI)%360)+360)%360,key=index*512+step
   let s=cache.get(key)
   if(!s){
     s=paintCar(fleet[index],step*PI/180)
     if(cache.size>=80)cache.delete(cache.keys().next().value)
     cache.set(key,s)
   }
   return s
 }
 // The local y axis points to the passenger side. Use sub-pixel heights
 // until the final pass so chrome, trim, tires and glass share crisp edges.
 function raster(angle){
   const fx=cos(angle)-sin(angle),fy=cos(angle)+sin(angle)
   const w=176,h=144,x=88,y=96,N=w*h
   const data=new Uint32Array(N),z=new Float32Array(N),map=new Uint16Array(N)
   const project=([u,v,h])=>[x+u*fx-v*fy,y+(u*fy+v*fx)*.5-h,h]
   function face(points,c,light=0){
     const p=points.map(project),color=pack(c)
     let t=h,b=0
     for(const q of p){t=min(t,q[1]);b=max(b,q[1])}
     for(let j=ceil(t);j<b;j++){
       let l=w,r=-1,lo=0,hi=0
       for(let i=0;i<p.length;i++){
         const a=p[i],b=p[i?i-1:p.length-1]
         if((a[1]>j)===(b[1]>j))continue
         const k=(j-a[1])/(b[1]-a[1]),v=a[0]+(b[0]-a[0])*k,d=a[2]+(b[2]-a[2])*k
         if(v<l){l=v;lo=d}
         if(v>r){r=v;hi=d}
       }
       const dz=(hi-lo)/(r-l)
       for(let i=ceil(l),u=j*w+i;i<r;i++,u++){
         const depth=lo+(i-l)*dz
         if(depth+.06>=z[u]){data[u]=color;z[u]=depth;map[u]=light<<8}
       }
     }
   }
   function line(p,q,c,width=1,light=0){
     const a=project(p),b=project(q),dx=b[0]-a[0],dy=b[1]-a[1]
     const count=max(1,ceil(max(abs(dx),abs(dy)))),col=pack(c)
     for(let j=0;j<=count;j++){
       const t=j/count,start=round(a[0]+dx*t)+w*round(a[1]+dy*t),depth=a[2]+(b[2]-a[2])*t
       for(let v=0;v<width;v++)for(let u=0;u<width;u++){
         const k=start+u+w*v
         if(z[k]<=depth+1.05){data[k]=col;z[k]=max(depth,z[k]);map[k]=light<<8}
       }
     }
   }
   function finish(){
     const signals=[]
     for(let i=0;i<N;i++)if(data[i]){
       if(!data[i-1]||!data[i+1]||!data[i-w]||!data[i+w]){
         data[i]=pack(ink);map[i]=0
       }
       if(map[i]>=1024){signals.push(i,map[i]>>8);map[i]=0}
       map[i]|=round(z[i])
     }
     return {w,h,x,y,data,map,signals}
   }
   return {face,line,finish,fx,fy}
 }
 function paintCar(car,angle){
   const {face:F,line:L,finish,fx,fy}=raster(angle)
   const {type,paint:c,l,w,belt,h,rear,back,front,top,post,axle,nose,r}=car
   const cab=type==='cab',van=type==='van',suv=type==='suv',mpv=type==='mpv'
   const sport=type==='ev',hatch=type==='hatch',tall=van||suv||mpv,compact=hatch||suv||mpv||van
   const rock=tall?8:6,hood=belt-(van?3:suv?4:sport?7:6),tail=belt-2
   const roofW=w-(tall?3:4),light=lit(c,.55),shade=dark(c,.37)
   const side=fx>=0?1:-1,fore=fy>=0?1:-1
   const glassBlue=0x30597c
   function horizontal(a,b,u,v,z,color,kind=0){
     F([[a,b,z],[u,b,z],[u,v,z],[a,v,z]],color,kind)
   }
   function panel(a,b,u,v,d,color,kind=0){
     F([[a,d,b],[u,d,b],[u,d,v],[a,d,v]],color,kind)
   }
   function end(a,b,u,v,x,color,kind=0){
     F([[x,a,b],[x,u,b],[x,u,v],[x,a,v]],color,kind)
   }
   // Closed lower shell. Both ends taper in plan, with a separate rocker,
   // recessed lower door, shoulder ridge, fender and crowned bonnet.
   const stations=[[-l,w-6,tail],[-l+2,w-2,tail+1],[-l+7,w,belt],[-l+18,w,belt],
     [front-4,w,belt],[l-15,w,belt-1],[l-6,w-1,hood+2],[l-2,w-3,hood],[l,w-7,hood-1]]
   const cross=([x,y,b],s)=>[[x,s*(y-1),rock],[x,s*y,rock+2],[x,s*y,b-7],
     [x,s*y,b-3],[x,s*(y-.6),b-1],[x,s*(y-3),b],[x,0,b+1]]
   for(const s of [-1,1]){
     const metal=cab?0xf3efe1:c
     const colors=[ink,dark(c,.37),dark(metal,.1),c,lit(c,.4),lit(c,s===side?.18:.28)]
     for(let j=1;j<stations.length;j++){
       const a=cross(stations[j-1],s),b=cross(stations[j],s)
       for(let k=0;k<6;k++){
         let paint=colors[k]
         if(j===1||j===8)paint=dark(paint,.24)
         if(j===2||j===7)paint=dark(paint,.09)
         F([a[k],b[k],b[k+1],a[k+1]],paint)
       }
     }
     L([front,s*12,belt+1],[l-6,s*10,hood+3],light)
     L([front,s*13,belt+1],[l-6,s*11,hood+3],dark(c,.12))
   }
   for(const j of [0,8])F([...cross(stations[j],1),...cross(stations[j],-1).reverse()],shade)
   panel(axle-6,4,nose+6,rock+2,side*(w-3),tread)
   // Wraparound glass and a dark dashboard below the reflected sky.
   for(const dir of [-1,1]){
     const a=dir>0?front:rear,b=dir>0?top:back
     const at=(k,t)=>[a+(b-a)*t,k*(w-1-(w-1-roofW)*t),belt+(h-belt)*t]
     const band=(l,r,y,z,col,light=0)=>F([at(l,y),at(r,y),at(r,z),at(l,z)],col,light)
     band(-1,1,0,1,c)
     band(-.94,.94,.03,.97,tread)
     band(-.87,.87,.12,.9,dir>0?glassBlue:glass)
     band(-.87,.87,.57,.9,dir>0?0x6198b1:0x386686)
     for(const d of [-.46,.46]){
       band(d-.16,d+.16,.14,.39,0x274461)
       band(d-.11,d+.11,.39,.48,0x294967)
     }
     if(dir>0){
       band(-.84,.84,.1,.18,ink)
       L(at(-.69,.17),at(-.03,.2),0x121a2d)
       L(at(.14,.17),at(.72,.2),0x121a2d)
       band(-.12,.12,.71,.81,ink)
     }else if(compact)L(at(-.12,.19),at(.62,.28),ink,2)
     for(const [a,d] of [[-.72,.19],[-.46,.055],[.46,.09]]){
       F([at(a,.2),at(a+d,.2),at(a+d+.24,.9),at(a+.24,.9)],dir>0?0x92c6d9:0x5483a2)
     }
     if(dir<0&&!van)band(-.28,.28,.11,.19,0xa52834,4)
     if(dir<0&&van){
       band(-.05,.05,.04,.96,ink)
       band(-.034,.034,.05,.94,dark(c,.26))
     }
   }
   // Sidelights taper with the A and C pillars. Paint individual panes
   // on the visible side and keep the far side closed at oblique angles.
   for(const s of [-1,1]){
     const at=(x,t)=>[x,s*(w-.55+(roofW-w+.55)*t),belt+(h-belt)*t]
     function window(a,b,d,e,y,z,color){
       const p=t=>at(a+(d-a)*t,t),q=t=>at(b+(e-b)*t,t)
       F([p(y),q(y),q(z),p(z)],color)
     }
     window(rear,front,back,top,0,1,c)
     if(s!==side)continue
     const start=van?post:rear,upper=van?post:back
     window(start+2,front-2,upper+1,top-1,.055,.94,ink)
     const panes=[[post+1,front-4,post+1,top-3]]
     if(!van)panes.push([rear+5,post-2,back+4,post-2])
     for(const [a,b,d,e] of panes){
       window(a,b,d,e,.14,.86,glass)
       window(a,b,d,e,.33,.86,glassBlue)
       window(a,b,d,e,.67,.86,0x548cac)
       window(a+1,a+4,d+4,d+7,.15,.83,0x5689a2)
     }
     if(suv||mpv||hatch)L(at(-23,.08),at(-23,.92),ink,2)
     L(at(back,.98),at(top,.98),light)
     L([rear,s*(w-.25),belt],[front,s*(w-.25),belt],light)
     const m=s*(w+.2)
     for(const x of [post,front-6,van?-36:-21])L([x,m,rock+2],[x,m,belt-2],shade)
     panel(axle+10,rock+1,nose-10,rock+3,m,tall?ink:shade)
     for(const x of [post+3,...(van?[]:[-20])]){
       panel(x,belt-6,x+6,belt-4,m,dark(c,.68))
       L([x,m,belt-4],[x+5,m,belt-4],chrome)
     }
     if(van){
       window(-41,-2,-41,-2,.12,.82,0xcac7be)
       window(-40,-3,-40,-3,.17,.78,0xf8f2e5)
       window(-40,-3,-40,-3,.24,.43,0x238e91)
       window(-30,-24,-24,-18,.24,.7,0xe87736)
     }else if(cab){
       for(let i=0;i<5;i++)panel(-18+i*6,17, -15+i*6,20,m,0x24625f)
       panel(1,10,10,17,m,0xfff5ca);panel(3,11,8,16,m,0x167461)
     }
   }
   // The roof crown overhangs the glass by one pixel.
   const cap=hatch?ink:lit(c,.31)
   horizontal(back,-roofW,top,roofW,h,cap)
   horizontal(back+2,2-roofW,top-2,roofW-2,h+.8,hatch?0x364863:lit(c,.17))
   if(sport||suv||mpv){
     const a=back+4,b=top-2
     horizontal(a,-12,b,12,h+1,ink)
     horizontal(a+1,-10,b-1,10,h+1,0x294667)
     F([[a+2,2,h+1],[a+2,8,h+1],[b-2,-4,h+1],[b-2,-9,h+1]],0x507a98)
     if(mpv)horizontal(-18,-12,-14,12,h+1,ink)
   }
   if(suv||mpv)for(const s of [-1,1]){
     L([back+4,s*14,h+1],[top-5,s*14,h+1],ink,2)
     L([back+4,s*14,h+2],[top-5,s*14,h+2],chrome)
   }
   if(van)for(let y=-12;y<=12;y+=6)L([back+4,y,h+1],[top-5,y,h+1],dark(c,.16))
   if(compact&&!van){
     horizontal(back-4,1-roofW,back+2,roofW-1,h+1,cap)
     end(-10,h-1,10,h+1,back-4,ink)
     end(-6,h-1,6,h,back-4,0xbd3030,4)
   }
   if(cab){
     horizontal(-10,-9,0,9,h+1,ink)
     for(const s of [-1,1]){
       end(-8,h+1,8,h+7,s===1?-1:-9,ink)
       end(-7,h+2,7,h+6,s===1?-1:-9,0xffce53,1)
       for(let i=-5;i<6;i+=3)end(i,h+3,i+1,h+5,s===1?-1:-9,ink)
       panel(-9,h+1,-1,h+7,s*8,ink)
     }
     horizontal(-9,-8,-1,8,h+7,0xffdf75,1)
   }
   // Both mirrors are visible when driving directly toward the viewer.
   for(const s of [-1,1]){
     const x=front-6,y=s*(w+3),z=belt+4
     F([[x-4,s*(w-2),z-5],[x-1,s*(w-2),z],[x+1,y,z+1],[x-2,y,z-2]],ink)
     L([x,s*(w-2),z-2],[x,y,z],ink,2)
     L([x-1,s*(w-2),z-2],[x-1,y,z],ink,2)
     panel(x-3,z-2,x+3,z+2,y+s*1.5,ink)
     end(y-3,z-2,y+3,z+2,x+fore*3,ink)
     end(y-2,z-1,y+2,z+2,x+fore*3,fore<0?0x86afc4:c)
     horizontal(x-3,y-2,x+3,y+2,z+2,lit(c))
   }

   // Model the two fascias separately. Curved lenses wrap back onto the
   // fenders, so a turn signal remains visible even from the pavement.
   const frontView=fore===1,f=frontView?hood:tail
   const trim=(a,b,y,z,color,kind=0)=>end(a,y,b,z,fore*(l+.2),color,kind)
   trim(-12,12,rock,rock+2,ink)
   trim(-11,11,rock+2,rock+5,tread)
   if(frontView){
     if(!sport){
       trim(-10,10,f-6,f-1,ink)
       for(let k=f-5;k<f-1;k+=2)trim(-9,9,k,k+1,steel)
     }else trim(-11,11,f-2,f-1,0x507b89)
     trim(-2,2,f-4,f-2,chrome)
   }else{
     trim(-12,12,f-6,f-4,dark(c,.55))
     if(sport||mpv)trim(-12,12,f-5,f-3,0xdf303b,4)
     trim(-2,2,f-4,f-2,chrome)
     if(van)L([-l-1,0,rock],[-l-1,0,tail-1],ink)
   }
   const level=frontView?rock+3:rock+5
   trim(-6,6,level-1,level+5,ink)
   trim(-5,5,level,level+4,car.ev?0x7ada96:0x2067c6)
   for(let j=-4;j<=4;j+=2)trim(j,j+1,level+1,level+3,car.ev?0x237c74:chrome)
   for(let d of [-1,1]){
     for(const dir of [-1,1]){
       const base=dir>0?hood:tail
       function lens(inner,outer,z,v,color,kind=0){
         const at=(x,y,h)=>[dir*(l-x),y*d,h]
         F([at(-1,inner,z),at(.65,outer,z),at(.65,outer,v),at(-1,inner,v)],color,kind)
         F([at(.65,outer,z),at(7,w+.35,z+2),at(7,w+.35,v+2),at(.65,outer,v)],color,kind)
       }
       const low=base-(sport?5:7)
       lens(7,w-2,low,base,ink)
       lens(8,w-2,low+1,base-1,dir>0?0xffefb0:0xd92337,dir>0?2:4)
       lens(8,w-2,base-3,base-1,dir>0?0xfffce8:0xff7359,dir>0?2:4)
       lens(w-5,w-2,low+1,low+3,0xe6932b,d<0?5:6)
     }
     const at=(u,v,z)=>[fore*u,d*v,z]
     F([at(l,5,rock-1),at(l-2,w-3,rock),at(l-2,w-3,rock+3),at(l,5,rock+2)],ink)
     L(at(l,7,rock+3),at(l-2,w-4,rock+3),chrome)
   }
   // Tread has real width. The two far tires are visible under the bumper
   // when viewed along the bridge. Only the near face needs spokes.
   for(const x of [axle,nose])for(const s of [-1,1]){
     const rw=r*1.16
     const at=(u,v,d,t)=>[x+u*cos(t),s*d,rw+v*sin(t)]
     function oval(u,v,d,col,arch=false){
       const points=[]
       for(let i=0;i<(arch?13:24);i++)points.push(at(u,v,d,i*PI/12))
       F(points,col)
     }
     oval(r,rw,w-5,tread)
     for(let k=0;k<12;k++){
       const a=k*PI/6,b=a+PI/6,p=(d,t)=>at(r,rw,d,t)
       F([p(w-5,a),p(w+.4,a),p(w+.4,b),p(w-5,b)],k%3===1?0x27293d:tread)
     }
     if(s!==side)continue
     oval(r+2,rw+2,w+.4,tall?ink:dark(c,.48),true)
     oval(r+1,rw+1,w+.5,tread,true)
     oval(r,rw,w+.7,0x323449)
     oval(r-1,rw-1,w+1,tread)
     oval(r-2.3,rw-2.6,w+1.1,chrome)
     oval(r-3,rw-3.6,w+1.2,0x485874)
     // Store the angular phase of each hub pixel. The drawing pass can
     // rotate the spokes by distance without rebuilding the entire body.
     for(let k=0;k<40;k++){
       const p=t=>at(r-3,rw-3.6,w+1.35,t*PI/20)
       F([[x,s*(w+1.35),rw],p(k),p(k+1)],0x465574,8+k)
     }
     oval(2,2.1,w+1.6,chrome)
     oval(.9,1,w+1.75,steel)
   }
   return finish()
 }

 // Both shadow and throw are evaluated on the road plane. Project back
 // into the car's frame for soft edges and clip against railings and trees.
 function lighting(car,state,x,y,api){
   const {W,H,pixels,depth,mood,z}=api
   const {dx,dy,braking}=state,{l,w}=car
   const A=dx-dy,B=dx+dy
   function ground(center,half,width,shift,kind){
     const cx=x+center*A+shift,cy=y+center*B*.5+shift*.35+1
     const hw=ceil(abs(A)*half+abs(B)*width),hh=ceil((abs(B)*half+abs(A)*width)*.5)
     const left=max(0,round(cx)-hw),right=min(W-1,round(cx)+hw)
     for(let j=max(0,round(cy)-hh);j<=min(H-1,round(cy)+hh);j++){
       let a=(left-cx)*A*.5+(j-cy)*B,b=(cx-left)*B*.5+(j-cy)*A
       for(let i=left,k=j*W+left;i<=right;i++,k++,a+=A*.5,b-=B*.5){
         if(abs(a)>half||abs(b)>width||depth[k]>z+1)continue
         const p=pixels[k],r=p&255,g=p>>8&255,blue=p>>16&255
         if(kind<2){
           const d=min(half-abs(a),width-abs(b)),q=min(1,d*.18)*(kind?.44:.23)
           pixels[k]=0xff000000|((blue+(25-blue)*q)<<16)|((g+(17-g)*q)<<8)|(r+(15-r)*q)
         }else{
           const tail=kind===3,t=.5+(tail?-a:a)/(half*2)
           const f=max(0,1-abs(abs(b)-12-t*4)/(tail?9:8+18*t))
           const e=f*(.52+.48*f)*(1-t)**1.45*(tail?(braking?1:.56):1)*(mood===2?1:.38)
           pixels[k]=0xff000000|(min(255,blue+e*(tail?6:103))<<16)|(min(255,g+e*(tail?19:138))<<8)|min(255,r+e*151)
         }
       }
     }
   }
   if(mood===2||braking)ground(-l-11,12,23,0,3)
   if(mood)ground(l+32,34,40,0,2)
   if(mood!==2)ground(0,l,w+2,mood===1?19:10,0)
   ground(0,l+2,w+3,0,1)
 }
 const wheels=[chrome,chrome,0xa2b7c6,0x506279,0x445067,0x39485e,0x48526a,0x6c819a].map(pack)
 function draw(state,x,y,api){
   const {index,dx,dy,travel,braking,signal}=state
   const car=fleet[index],s=sprite(index,atan2(dy,dx))
   const {W,H,depth,pixels,shade,mood}=api
   lighting(car,state,x,y,api)
   api.blit(s,x,y,api.z)
   if(mood===2){
     // Sample the same pools of light as the pedestrians. The roof and hood
     // warm up under the lamps while the chassis stays in shade.
     const lamp=api.localLight
     const f=dx-dy,g=(dx+dy)/2
     const front=lamp(x+f*34,y+g*34,api.z+2),rear=lamp(x-f*34,y-g*34,api.z+2)
     const roof=lamp(x,y,api.z+2)
     const a=.065+max(0,(front+rear+roof)*.19-.106)
     for(let j=0;j<s.h;j++){
       const v=y-s.y+j
       if(v<0||v>=H)continue
       for(let i=max(0,s.x-x),end=min(s.w,W-x+s.x);i<end;i++){
         const q=j*s.w+i,c=s.data[q]
         if(!c||s.map[q]>=256)continue
         const k=v*W+x-s.x+i,h=s.map[q]
         if(depth[k]!==h+api.z+1||h<8)continue
         const p=pixels[k],gain=a*min(1,(h-6)*.047)
         pixels[k]=0xff000000|(min(255,(p>>16&255)+(c>>16&255)*gain*.4)<<16)|
           (min(255,(p>>8&255)+(c>>8&255)*gain*.79)<<8)|min(255,(p&255)+(c&255)*gain)
       }
     }
   }
   const phase=round(travel*20/(PI*car.r))
   for(let i=0;i<s.signals.length;i+=2){
     const j=s.signals[i],tag=s.signals[i+1],u=x-s.x+j%s.w,v=y-s.y+floor(j/s.w)
     if(u<0||u>=W||v<0||v>=H)continue
     const k=u+v*W
     if(depth[k]!==api.z+1+(s.map[j]&255))continue
     if(tag>=8)pixels[k]=shade(wheels[(tag+phase)&7],mood,0)
     else if(tag===4){
       if(braking)pixels[k]=pack(0xff4930)
       else if(mood===2)pixels[k]=pack(0xef3029)
     }else if(signal===(tag===5?-1:1))pixels[k]=pack(0xffbd38)
   }
   return s
 }
 return {fleet,sprite,draw}
})()
if(typeof module!=='undefined'&&module.exports)module.exports=RoadCars

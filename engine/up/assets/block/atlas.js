// Rasterize the static world once. Dynamic objects share its elevation buffer.
const atlas=(()=>{
 const {min,max,round,floor,sin,cos,PI,hypot}=Math
 const {init,move,wstate,shadeMap,plot,ellipse,wall,ink,bulb}=Pixel
 const get=id=>document.getElementById(id),view=get('view'),ctx=view.getContext('2d',{alpha:false})
 const places=Object.fromEntries(PLAN.places.map(p=>[p.id,p]))
 document.title=get('brand').textContent=PLAN.title
 document.documentElement.lang=PLAN.lang||'en'
 const menu=get('stops')
 for(let p of PLAN.places)menu.add(new Option(p.name,p.id))
 const [X,Y,WW,HH]=PLAN.bounds,cache=new Map(),cars=[]
 const colors=[0x50a09b,0xd64533,0xe4e6de,0xefb654,0x214566,0xe8e1ce,0xc4c5be,0x496581,0xed6a43,0x31545f,0x848bb4,0xf4d9be]
 const mod=(a,n)=>(a%n+n)%n,limit=(a,b,c)=>max(b,min(a,c))
 for(let i=0;i<Vehicles.models.length;i++)for(let rev of [false,true]){
   init(160,132,-80,-88);Vehicles.car(colors[i],rev,i)
   cars.push({pic:wstate.pic,z:wstate.Z})
 }
 init(WW,HH,X,Y);paintCity(places);shadeMap()
 const world={...wstate}
 const surface=Water.prepare(world,PLAN.water)
 // Scatter emissive materials at low resolution, then interpolate at pixel scale.
 const gw=Math.ceil(WW/8)+2, gh=Math.ceil(HH/8)+2
 let light=new Float32Array(gw*gh)
 for(let j=0;j<HH;j++)for(let i=0;i<WW;i++){
   const k=j*WW+i,tag=world.pic[k]>>>24
   if(tag===1||tag===2){
     const x=1+(i>>3),y=1+(j>>3)
     light[y*gw+x]+=tag===2?.095:.048
     const ground=1+((j+world.Z[k])>>3)
     if(ground<gh-1)light[ground*gw+x]+=.047
   }
 }
 for(let pass=0;pass<9;pass++){
   const buf=new Float32Array(light.length)
   for(let k=gw+1;k<buf.length-gw-1;k++)
     if(k%gw!==0&&k%gw!==gw-1)
       buf[k]=(light[k]+light[k-1]+light[k+1]+light[k-gw]+light[k+gw])*.2
   light=buf
 }
 let W,H,L,T,camX,camY,zoom=1,mood=0,paused=false,time=0,image,last=performance.now()
 function resize(){
   const base=limit(innerWidth/940,.82,2.6)
   const s=max(zoom*base,innerWidth/WW,innerHeight/HH,Math.sqrt(innerWidth*innerHeight/1650000))
   W=view.width=min(WW,max(1,round(innerWidth/s)))
   H=view.height=min(HH,max(1,round(innerHeight/s)))
   init(W,H,0,0);image=ctx.createImageData(W,H)
 }
 function go(id){
   const {at:[a,b,z],aim:[dx,dy]=[0,0]}=places[id]
   camX=a-b+dx;camY=(a+b)/2-z+dy;menu.value=id;surface?.reset()
 }
 function lighting(value){
   mood=value
   document.querySelectorAll('[data-m]').forEach(e=>e.setAttribute('aria-pressed',String(+e.dataset.m===value)))
 }
 function pause(value){
   paused=value;get('pause').textContent=paused?'▶':'Ⅱ'
   get('pause').setAttribute('aria-label',paused?'Resume':'Pause')
 }
 function person(a,b,z,id,row,step){
   a=round(a);b=round(b);z=round(z)
   const x=a-b,y=round((a+b)/2)-z
   if(x<L-36||x>L+W+36||y<T-10||y>T+H+65)return
   id=mod(id,People.count)
   const key=(id*12+row)*12+step
   if(!cache.has(key)){
     if(cache.size>=640)cache.delete(cache.keys().next().value)
     cache.set(key,People.pose(id,row,step))
   }
   const pixels=cache.get(key)
   ellipse(x+3,y,12,4,z,0x766662)
   for(let j=0;j<64;j++)for(let i=0;i<64;i++){
     const c=pixels[j*64+i]
     if(c)plot(x-32+i,y-58+j,z+max(3,58-j),c)
   }
 }
 function walk([a,b,z],[u,v,h],id,t,speed=32,lane=5){
   const da=u-a,db=v-b,d=hypot(da,db)
   if(d===0||speed<=0)return
   const turn=1,half=d/speed+turn,f=mod(t,half*2),rev=f>=half,sign=rev?-1:1
   const l=min(d,f%half*speed),p=limit((f%half-half+turn)/turn,0,1)
   const q=rev?1-l/d:l/d,side=lane*sign*cos(PI*p)
   const x=a+da*q-db/d*side,y=b+db*q+da/d*side
   const dir=mod(round(4*Math.atan2(da-db,da+db)/PI+4*p)+(rev?4:0),8)
   person(x,y,z+(h-z)*q,id,p>0?8:dir,p>0?dir:floor(l/31.6*12)%12)
 }
 function car(a,b,z,id,reverse){
   const x=round(a-b),y=round((a+b)/2-z)
   if(x<L-81||x>L+W+81||y<T-48||y>T+H+88)return
   const im=cars[mod(id,colors.length)*2+Number(reverse)]
   for(let i=-36;i<40;i+=6)ellipse(x+i+3,y+i/2,23,11,z,0x373d53)
   for(let j=0;j<im.pic.length;j++){
     if(im.pic[j])plot(x-80+j%160,y-88+floor(j/160),z+im.z[j],im.pic[j])
   }
 }
 // A local shop example on a +b wall. Crossing and door leaves use one clock.
 function visit(a,b,z,id,t){
   // Leave the shop shut during the stay and fully open around either crossing.
   const f=mod(t+3,20),arrive=f<9
   const dist=limit(arrive?54-27*(f-3):-54+27*(f-10),-54,54)
   const ratio=limit((43-Math.abs(dist))/24,0,1)
   const open=ratio*ratio*(3-2*ratio)
   wall(0,a-17,b+1,z+2,34,56,0x342d40)
   wall(0,a-11,b+2,z+8,22,42,bulb|0xba773a)
   wall(0,a-13,b+2,z+2,26,8,0xe2b384)
   for(let s of [-1,1]){
     const left=a+(s<0?-16:0)+round(s*15*open)
     wall(0,left,b+3,z+3,16,53,ink)
     wall(0,left+1,b+4,z+6,14,49,0x367289)
     wall(0,left+3,b+5,z+9,2,41,0x72b6bd)
     wall(0,left+(s<0?12:2),b+5,z+21,2,12,0xffe1b0)
   }
   if(dist<=-14)return
   const dx=-78*limit(f<3?1-f/3:(f-14)/3,0,1)
   const x=a+dx,y=b+max(5,dist),dir=f<3?1:f>=14?5:arrive?3:7
   const travelled=f<3?78+dx:f<9?78+54-dist:f<14?dist+54:108-dx
   if(f>=17)person(x,y,z+1,id,8,7)
   else if(dist>=5)person(x,y,z+1,id,dir,mod(floor(travelled*12/31.6),12))
   else{
     // Hide only the part of the silhouette passing behind the threshold.
     const data=People.pose(mod(id,People.count),dir,mod(floor(travelled*12/31.6),12))
     const half=round(16*(14+dist)/19)
     for(let j=3;j<58;j++)for(let i=-half;i<=half;i++){
       let c=data[j*64+i+32]
       if(c)plot(a-b-5+i,(a+b+5)/2-z-58+j,z+60-j,c)
     }
   }
 }
 const actors={person,walk,car,visit}
 function render(){
   L=round(limit(camX-W/2,X,X+WW-W));T=round(limit(camY-H/2,Y,Y+HH-H))
   camX=L+W/2;camY=T+H/2;move(L,T)
   const {pic,Z}=wstate
   for(let j=0;j<H;j++){
     const k=(T-Y+j)*WW+L-X
     pic.set(world.pic.subarray(k,k+W),j*W)
     Z.set(world.Z.subarray(k,k+W),j*W)
   }
   surface?.paint(wstate,time,mood)
   animateCity(time,places,actors)
   const out=image.data
   for(let i=0,k=0;i<pic.length;i++){
     const c=pic[i],tag=c>>>24,r=c>>16&255,g=c>>8&255,b=c&255
     let x=r,y=g,z=b
     if(mood&&tag<4){
       if(tag===1){x=215+r*.4;y=113+g*.58;z=42+b*.45}
       else if(tag===2){x=49+r*1.45;y=22+g*1.24;z=b*1.14}
       else if(tag===3){x=65+r*.52;y=120+g*.64;z=155+b*.59}
       else if(mood===1){x=r*1.05+28;y=g*.83+11;z=b*.54+40}
       else{x=r*.19+g*.06+9;y=g*.29+b*.04+12;z=b*.44+36+r*.07}
     }
     if(mood&&tag===0){
       const u=L-X+i%W,v=T-Y+floor(i/W)
       const p=(1+(v>>3))*gw+1+(u>>3),fu=u%8/8,fv=v%8/8
       const glow=min(1,(light[p]*(1-fu)+light[p+1]*fu)*(1-fv)+(light[p+gw]*(1-fu)+light[p+gw+1]*fu)*fv)
       const f=glow*(mood===1?.22:.72)
       x+=f*(55+r*.64);y+=f*(21+g*.51);z+=f*9
     }
     out[k++]=x;out[k++]=y;out[k++]=z;out[k++]=255
   }
   ctx.putImageData(image,0,0)
 }
 function scale(by,x=innerWidth/2,y=innerHeight/2){
   const w=W,h=H
   zoom=limit(zoom*by,.55,4);resize()
   camX+=(x/innerWidth-.5)*(w-W);camY+=(y/innerHeight-.5)*(h-H)
   render()
 }
 const pointers=new Map()
 let tap=null
 view.onpointerdown=e=>{
   tap=!pointers.size&&e.button===0?[e.clientX,e.clientY]:null
   view.setPointerCapture(e.pointerId);pointers.set(e.pointerId,[e.clientX,e.clientY])
 }
 const gap=()=>{const [[x,y],[a,b]]=[...pointers.values()];return hypot(x-a,y-b)}
 view.onpointermove=e=>{
   const p=pointers.get(e.pointerId)
   if(!p)return
   const n=pointers.size===2?gap():0,x=e.clientX,y=e.clientY
   if(tap&&hypot(x-tap[0],y-tap[1])>5)tap=null
   pointers.set(e.pointerId,[x,y])
   if(n>2){const [[l,t],[r,b]]=[...pointers.values()];scale(gap()/n,(l+r)/2,(t+b)/2)}
   else {camX-=(x-p[0])*W/innerWidth;camY-=(y-p[1])*H/innerHeight;render()}
 }
 view.onpointerup=view.onpointercancel=view.onlostpointercapture=e=>{
   if(!pointers.has(e.pointerId))return
   if(tap&&e.type==='pointerup'&&hypot(e.clientX-tap[0],e.clientY-tap[1])<=5){
     const r=view.getBoundingClientRect()
     const x=floor((e.clientX-r.left)*W/r.width),y=floor((e.clientY-r.top)*H/r.height)
     if(surface?.tap(wstate,x,y,time))render()
   }
   pointers.delete(e.pointerId);tap=null
 }
 view.addEventListener('wheel',e=>{e.preventDefault();scale(Math.exp(-e.deltaY*.0014),e.clientX,e.clientY)},{passive:false})
 menu.onchange=()=>{go(menu.value);render()}
 get('more').onclick=()=>scale(1.22);get('less').onclick=()=>scale(1/1.22)
 get('home').onclick=()=>{go(PLAN.places[0].id);zoom=1;resize();render()}
 get('pause').onclick=()=>pause(!paused)
 document.querySelectorAll('[data-m]').forEach(b=>b.onclick=()=>{lighting(+b.dataset.m);render()})
 window.onresize=()=>{resize();render()}
 window.onkeydown=e=>{
   if(e.target===menu||e.altKey||e.metaKey||e.ctrlKey)return
   const v={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1]}[e.key]
   if(v){e.preventDefault();camX+=v[0]*W*.12;camY+=v[1]*H*.12;render()}
   if('123'.includes(e.key)){lighting(+e.key-1);render()}
   if(e.key==='Home')get('home').click()
 }
 function tick(now){
   if(!paused&&now-last>32){time+=min(.1,(now-last)/1000);render();last=now}
   if(paused)last=now
   requestAnimationFrame(tick)
 }
 resize();go(menu.value);lighting(0);render();requestAnimationFrame(tick)
 return {go,render,seek(id,t=0,m=0){pause(true);go(id);time=t;lighting(m);render()},
   state(){return {time,paused,mood,zoom,L,T,W,H}}}
})()

const Vehicles=(()=>{
// Body stations run from the tail to the nose. Keep both the front and
// rear views in world coordinates, so lighting and depth stay consistent.
const {face,line,dark,lit,neon,ink,box,wall}=Pixel
const {sin,cos,PI}=Math
const rubber=0x202035,chrome=0xdbe6ec
// Roofline, belt height, rear and front glazing, roof length and pillars.
const profiles={
  sedan:[39,24,-37,25,-20,9,-4],
  sport:[35,22,-41,23,-20,5,-7],
  hatch:[41,25,-45,27,-33,10,-4],
  suv:[46,28,-46,26,-37,11,-4],
  van:[54,28,-47,32,-43,20,0],
  pickup:[45,28,-14,22,-11,9,1]
}
const models=['suv','sport','sedan','hatch','pickup','van','sedan','suv','hatch','sport','sedan','van']
function car(c,reverse,id){
 const model=models[id]
 const [roof,belt,rear,front,back,top,post]=profiles[model]
 const suv=model==='suv',van=model==='van',truck=model==='pickup',sport=model==='sport'
 const tall=van||truck||suv,sgn=reverse?-1:1,wt=van?17:15
 const nose=belt-(tall?4:6),tail=belt-2,rock=tall?8:6
 const paint=dark(c,.12),shade=dark(c,.32),litEdge=lit(c,.48)
 const P=([x,y,z])=>[x*sgn,y,z],F=(verts,t)=>face(verts.map(P),t)
 const L=(a,b,t,w=1)=>line(P(a),P(b),t,w)
 const panel=(l,r,b,t,y,k)=>F([[l,y,b],[r,y,b],[r,y,t],[l,y,t]],k)
 // Cross-sections give the bumpers a tapered footprint and separate the
 // bright character line, the doors, the lower sill and the bevelled hood.
 const sections=[[-50,15,tail],[-47,20,tail+1],[-40,21,belt],[-24,21,belt],[20,21,belt],[32,21,belt-1],[43,20,nose+2],[49,17,nose],[50,13,nose-1]]
 const section=([x,w,h])=>[[x,w-2,rock],[x,w,rock+2],[x,w,h-7],[x,w,h-3],[x,w-1,h-1],[x,w-4,h],[x,0,h+1]]
 const far=([x,y,z])=>[x,-y,z]
 for(let i=1;i<sections.length;i++){
   const a=section(sections[i-1]),b=section(sections[i])
   const colors=[rubber,shade,paint,c,lit(c,.33),lit(c,.18)]
   for(let j=0;j<colors.length;j++){
     const points=[a[j],b[j],b[j+1],a[j+1]]
     const col=colors[j]
     F(points,i===1||i===8?dark(col,.23):col)
     F(points.map(far),j===5?lit(c,.26):dark(col,.23))
   }
 }
 for(const i of [0,sections.length-1]){
   const end=section(sections[i])
   F([...end,...end.slice().reverse().map(far)],shade)
 }
 // Underside and the far tires seen below the bumper.
 for(const x of [-32,31]){
   for(const y of [-16,19])wheel(x*sgn,y,tall?9:8,false)
 }
 panel(-37,37,5,10,13,rubber)
 for(let s of [-1,1]){
   L([front,s*12,belt+1],[44,s*11,nose+3],litEdge)
   L([front,s*13,belt+1],[44,s*12,nose+3],dark(c,.1))
 }
 // The bed of a pickup sits below its two raised side rails.
 if(truck){
   F([[-46,-17,29],[-13,-17,29],[-13,17,29],[-46,17,29]],rubber)
   for(let y=-13;y<14;y+=5)L([-43,y,29],[-14,y,29],0x494856,2)
   for(const s of [-1,1])L([-46,17*s,30],[-13,17*s,30],litEdge,2)
 }
 // Windows. Interpolate both sill width and roof rake on the sloping panes.
 const glass=0x214363,sky=0x578ba9
 for(const end of [0,1]){
   const lo=end?front:rear,hi=end?top:back
   const pos=(s,t)=>[lo+(hi-lo)*t,s*(19+(wt-19)*t),belt+(roof-belt)*t]
   const band=(a,b,t,u,col)=>F([pos(a,t),pos(b,t),pos(b,u),pos(a,u)],col)
   band(-1,1,0,1,c)
   band(-.94,.94,.02,.98,rubber)
   band(-.86,.86,.12,.91,end?0x325d7b:glass)
   band(-.86,.86,.58,.91,end?sky:0x366681)
   for(let s of [-.54,-.30,.55]){
     const w=s===-.54?.16:.05
     F([pos(s,.13),pos(s+w,.13),pos(s+.23+w,.9),pos(s+.23,.9)],end?0x93c6d8:0x5e91a9)
   }
   if(end)L(pos(-.73,.15),pos(.24,.15),0x253750)
   if(!end&&(suv||van))L(pos(-.54,.2),pos(.15,.24),0x1e2d41,2)
 }
 // Side glass, individual door frames, swept A and C pillars.
 const side=(x,t)=>[x,19.6+(wt-19.6)*t,belt+(roof-belt)*t]
 const pane=(a,b,d,e,t,u,k)=>{
   const A=v=>side(a+(d-a)*v,v),B=v=>side(b+(e-b)*v,v)
   F([A(t),B(t),B(u),A(u)],k)
 }
 pane(rear,front,back,top,0,1,c)
 pane(rear+3,front-2,back+2,top-2,.04,.96,rubber)
 const left=rear+5,lTop=back+4,right=front-4,rTop=top-3
 for(const [a,b,d,e] of [[left,post-2,lTop,post-2],[post+1,right,post+1,rTop]]){
   pane(a,b,d,e,.14,.86,glass)
   pane(a,b,d,e,.58,.86,0x397190)
   pane(a,b,d,e,.77,.86,sky)
   pane(a+1,a+4,d+5,d+8,.16,.83,0x5087a1)
 }
 if(van||suv)L(side(-25,.08),side(-25,.9),rubber,2)
 L(side(back,.98),side(top,.98),litEdge)
 L([rear,20,belt-1],[front,20,belt-1],litEdge)
 for(let x of [post,19,...(truck?[-13]:[-23])]){
   panel(x,x+1,rock+2,belt-1,21.5,shade)
 }
 panel(-19,19,rock+2,rock+4,21.25,tall?ink:shade)
 for(const x of (sport||truck?[post+3]:[post+3,-22])){
   panel(x,x+5,belt-6,belt-4,21.4,dark(c,.56))
   L([x,22,belt-4],[x+4,22,belt-4],chrome)
 }
 // Crown and panoramic glass, or fluted van roof.
 F([[back,-wt,roof],[top,-wt,roof],[top,wt,roof],[back,wt,roof]],lit(c,.29))
 F([[back+3,-wt+2,roof+1],[top-2,-wt+2,roof+1],[top-2,wt-2,roof+1],[back+3,wt-2,roof+1]],lit(c,.18))
 if(suv||sport||id===6){
   F([[back+5,-12,roof+2],[top-2,-12,roof+2],[top-2,12,roof+2],[back+5,12,roof+2]],rubber)
   F([[back+6,-11,roof+2],[top-4,-11,roof+2],[top-4,11,roof+2],[back+6,11,roof+2]],0x30506b)
   L([back+7,10,roof+2],[top-5,-4,roof+2],0x54728a,2)
 }
 if(suv)for(let y of [-14,14]){
   L([back+4,y,roof+2],[top-5,y,roof+2],rubber,2)
   L([back+5,y,roof+3],[top-6,y,roof+3],chrome)
 }
 if(van)for(let y of [-12,-6,0,6,12])L([back+5,y,roof+2],[top-8,y,roof+2],litEdge)
 for(const s of [-1,1]){
   L([front-8,16*s,belt+1],[front-6,24*s,belt+5],ink,2)
   box((front-6)*sgn-3,23*s-2,belt+3,6,4,4,lit(c,.4),paint,reverse?sky:shade)
 }
 // Bumper, license plate recess, lights wrapping around both corners.
 const h=reverse?tail:nose
 const trim=(l,r,z,w,col,x=50.35)=>wall(1,x,-l,z,r-l,w,col)
 trim(-16,16,rock,3,0x28293a)
 trim(-12,12,rock+3,3,rubber)
 if(!reverse){
   trim(-9,9,h-6,5,ink)
   trim(-8,8,h-5,1,0x738493)
   trim(-2,2,h-5,3,chrome)
 }else{
   trim(-12,12,h-5,2,dark(c,.57))
   trim(-2,2,h-3,2,chrome)
 }
 for(let d of [-1,1]){
   // The visible fascia already faces the camera, independent of travel.
   const at=(x,y,z)=>[x,d*y,z]
   const lamp=reverse?0xe52526:0xfdf8cf
   const cover=(lo,hi,z,t,k)=>{
     face([at(51,lo,z),at(49,hi,z),at(49,hi,t),at(51,lo,t)],k)
     if(d>0)face([at(49,hi,z),at(44,20,z+2),at(44,20,t+2),at(49,hi,t)],k)
   }
   cover(8,18,h-7,h,rubber)
   cover(9,18,h-6,h-1,lamp|neon)
   cover(9,18,h-3,h-2,(reverse?0xff9f77:0xffffff)|neon)
   if(!reverse&&d>0)face([at(47,20,h-5),at(44,21,h-4),at(44,21,h),at(47,20,h-1)],neon|0xffb23c)
 }
 trim(-5,5,rock+3,4,0xe3e5dc,51)
 trim(-3,3,rock+4,1,0x607486,51)
 // Separate arches and machined wheel faces.
 for(const x of [-32,31])wheel(x*sgn,21.4,tall?9:8,true,paint)
}
function wheel(x,y,r,near,paint){
 const h=r*1.17
 function oval(rx,ry,delta,c,top=false){
   const p=[]
   for(let k=0;k<(top?13:24);k++)p.push([x+rx*cos(k*PI/12),y+delta,h+ry*sin(k*PI/12)])
   face(p,c)
 }
 if(!near){oval(r,h,0,rubber);return}
 oval(r+2.4,h+2.4,0,dark(paint,.45),true)
 oval(r+1.5,h+1.5,.5,rubber,true)
 oval(r,h,1,0x303143)
 oval(r-1,h-1,1.2,0x1d1e2c)
 oval(r-2.6,h-3,1.6,0xaabac4)
 oval(r-3.6,h-4,1.8,0x465062)
 for(let k=0;k<5;k++){
   let t=2*PI*k/5
   line([x,y+2,h],[x+(r-3)*cos(t),y+2,h+(h-3)*sin(t)],chrome)
 }
 oval(2.1,2.4,2.2,0xc5d0d9)
}
return {car,models}
})()

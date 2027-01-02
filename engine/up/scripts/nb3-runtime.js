// Optional native art. Initialized before paintCity, no file or network reads.
const NB3=(()=>{
 const items=new Map(),used=new Set()
 for(const [id,rec] of Object.entries(ATLAS_NB3)){
   const {w,h,anchor:[x,y],kind,count,palette}=rec
   const bytes=Uint8Array.from(atob(rec.data),ch=>ch.charCodeAt(0))
   const item={...rec,data:null}
   if(kind==='prop'){
     item.key=(rec.plant?'nb3:tree:':'nb3:')+items.size
     Props[item.key]={width:w,height:h,anchor:[x,y],data:bytes}
   }else{
     const data=palette?Uint32Array.from(bytes,n=>palette[n]):new Uint32Array(bytes.buffer)
     for(let i=0;i<data.length;i++)if(!(data[i]>>>24))data[i]=0
     item.cells=Array.from({length:count},(_,i)=>({x,y,w,h,data:data.subarray(i*w*h,(i+1)*w*h)}))
     if(kind==='loop')item.period=rec.ms.reduce((a,b)=>a+b,0)
   }
   items.set(id,item)
 }
 function get(id,allowed){
   const item=items.get(id)
   if(!item||!allowed.includes(item.kind))throw Error('Check NB3 asset id / kind: '+id)
   used.add(id)
   return item
 }
 function prop(id,a,b,z=1){Pixel.sprite(get(id,['prop']).key,a,b,z)}
 function draw(im,a,b,z,flip,human,walker=null){
   actor(a,b,z,(x,y,h)=>{
     const warm=localLight(x,y,h)
     if(human&&im.w===64&&im.h===64&&im.x===32&&im.y===58){
       walkingShadow(im,0,0,x,y,h,flip)
       probe('person',im,x,y,32,58,flip)
       blob(x,y,h,10,3,.2)
     }
     if(!human&&im.h<64&&im.y>=im.h-2)blob(x,y,h,max(3,round(im.w*.26)),3,.24)
     if(walker){
       walker.pose={s:im,u:0,v:0,x,y,z:h,flip}
       crowd.push({x,y,walker})
     }
     blit(im,x,y,h,flip,0,0,im.w,im.h,im.x,im.y,warm)
   },max(im.w,im.h))
 }
 function loop(id,a,b,z,seconds,flip=false){
   const q=get(id,['loop'])
   let k=0,t=mod(seconds*1000,q.period)
   while(k<q.ms.length-1&&t>=q.ms[k])t-=q.ms[k++]
   draw(q.cells[q.order[k]],a,b,z,flip,q.h===64&&q.anchor[1]===58)
 }
 function walk(id,a,b,z,direction,step,walker=null){
   const q=get(id,['doll','walk','pet'])
   const dir=mod(round(direction),8),flip=q.kind==='doll'&&dir>4
   draw(q.cells[(flip?8-dir:dir)*8+mod(floor(step),8)],a,b,z,flip,q.kind!=='pet',walker)
 }
 function route(id,key,nodes,seconds){
   const p=sampleRoute(nodes,seconds),{a,b,z,row,step,stop}=p
   const x=a-b,y=(a+b)/2-z-30,u=round(x-L),v=round(y-T)
   const walker={key:'nb3:'+key,id,x,y,row,step,stop,open:u>=0&&v>15&&u<W&&v<H&&heights[(v-14)*W+u]<z+45}
   walkers.push(walker)
   walk(id,a,b,z,row,stop?2:floor(step*8/12),walker)
   return p
 }
 return {prop,loop,walk,route,ids:()=>[...items.keys()],unused:()=>[...items.keys()].filter(id=>!used.has(id))}
})()

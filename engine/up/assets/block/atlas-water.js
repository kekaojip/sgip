// Same 2:1 projection and 0xRRGGBB packing as Pixel. The high byte is a
// material, never opacity. Tag visible water when drawing the ground.
const Water=(()=>{
 const {min,max,abs,cos,sin,round,floor,imul,PI}=Math
 const {mix}=Pixel
 const styles={lake:4,harbor:5,marsh:6}
 function color(style,rgb){
   if(!Object.hasOwn(styles,style))throw Error('Unknown water style '+style)
   return (styles[style]<<24)|(rgb&0xffffff)
 }
 const wet=c=>((c>>>24)&7)>=4&&((c>>>24)&7)<=6
 function hash(x,y){
   let n=imul(x,0x1f1f1f1f)^imul(y,0x35a3f455)
   n=imul(n^(n>>>16),0x7feb352d)
   n=imul(n^(n>>>15),0x846ca68b)
   return (n^(n>>>16))>>>0
 }
 // Two superposed currents at different scales. Tables are periodic in
 // world space, so camera motion and tile changes never reset their phases.
 const NX=1024,NY=512
 function field(octaves,seed){
   const grid=new Float32Array(NX*NY)
   for(const [w,h,weight] of octaves){
     const r=NX/w,s=NY/h,noise=new Float32Array((r+1)*(s+1))
     for(let y=0;y<=s;y++)for(let x=0;x<=r;x++)
       noise[y*(r+1)+x]=(hash(x%r+seed,y%s+seed)/2147483648-1)*weight
     for(let y=0,j=0;y<NY;y++){
       const f=(y%h)/h,q=f*f*(3-2*f),row=floor(y/h)*(r+1)
       for(let k=0;k<r;k++){
         const a=noise[row+k]*(1-q)+noise[row+r+1+k]*q
         const b=noise[row+k+1]*(1-q)+noise[row+r+2+k]*q
         for(let i=0;i<w;i++){
           const v=i/w
           grid[j++]+=a+(b-a)*v*v*(3-2*v)
         }
       }
     }
   }
   return Int8Array.from(grid,v=>round(v))
 }
 let swell,chop
 function initFields(){
   if(swell)return
   swell=field([[64,32,24],[32,8,21],[16,4,18],[8,2,12],[4,1,9]],491)
   chop=field([[32,16,14],[16,4,15],[8,2,15],[8,1,13],[4,1,13]],192)
 }
 // Precompute shoreline distance and projected reflections once. The row
 // index lets dry blocks skip the animation loop. Distance costs reflect
 // the vertical foreshortening. A tall silhouette is not a shoreline.
 function prepare({W,H,L,T,pic,Z},config={}){
   let level=-1
   for(let i=0;i<pic.length;i++)if(wet(pic[i]))level=max(level,Z[i])
   if(level<0)return null
   const d=new Uint8Array(pic.length),rows=Array.from({length:H},()=>[])
   for(let y=0;y<H;y++){
     const row=rows[y]
     let open=false
     for(let x=0,i=y*W;x<W;x++,i++){
       const water=wet(pic[i])
       if(water!==open){row.push(x);open=water}
       else if(water&&(pic[i]>>>24)!==(pic[i-1]>>>24))row.push(x,x)
       if(water||Z[i]>level+6)d[i]=255
     }
     if(open)row.push(W)
   }
   for(let y=0;y<H;y++)for(let x=0,i=y*W;x<W;x++,i++){
     if(x)d[i]=min(d[i],d[i-1]+1)
     if(y)d[i]=min(d[i],d[i-W]+2)
   }
   for(let y=H-1;y>=0;y--)for(let x=W-1,i=y*W+x;x>=0;x--,i--){
     if(x+1<W)d[i]=min(d[i],d[i+1]+1)
     if(y+1<H)d[i]=min(d[i],d[i+W]+2)
   }
   // Mirror a column in virtual rows y+2*z. Sample it at y+2*waterZ.
   const strip=new Uint32Array(H+2*level+2)
   const height=new Uint16Array(strip.length),lampHeight=new Uint16Array(strip.length)
   const glow=new Uint8Array(strip.length)
   for(let x=0;x<W;x++){
     strip.fill(0);glow.fill(0)
     for(let y=0,i=x;y<H;y++,i+=W){
       const z=Z[i],j=y+2*z
       if(z<4||wet(pic[i])||j>=strip.length)continue
       const c=pic[i]|0x80000000
       strip[j]=c;height[j]=z
       if(!strip[j-1]){strip[j-1]=c;height[j-1]=z}
       const tag=pic[i]>>>24
       if(tag===1||tag===2||tag===3){
         for(let k=max(0,j-46);k<=min(j+46,glow.length-1);k++){
           const weight=15-floor(abs(k-j)/3.1)
           if((glow[k]&15)<weight){glow[k]=weight|(tag===3?16:0);lampHeight[k]=z}
         }
       }
     }
     for(let y=0,i=x;y<H;y++,i+=W){
       if(!wet(pic[i]))continue
       const style=pic[i]>>>24,near=max(0,1-d[i]/(style===4?66:145))
       const tint=style===5?0x6ad5c8:style===6?0xacdbad:0x72ccab
       let c=mix(pic[i],tint,near*near*.85)
       if(d[i]<4)c=mix(c,0x154660,.46)
       const row=y+2*Z[i],r=strip[row]
       const light=lampHeight[row]>Z[i]?glow[row]<<3:0
       if(r&&height[row]>Z[i]){
         c=mix(c,mix(r,0x12344c,.28),.54-min(190,d[i])*.001)
       }
       pic[i]=((style|light)<<24)|c
     }
   }
   initFields()
   const taps=[]
   function tap(frame,x,y,t){
     if(x<0||x>=frame.W||y<0||y>=frame.H||!wet(frame.pic[y*frame.W+x]))return false
     if(taps.length&&t-taps[taps.length-1].t<.12)return false
     taps.push({x:x+frame.L,y:y+frame.T,t})
     if(taps.length>12)taps.shift()
     return true
   }
   const sunset=Number.isFinite(config.sunX)?config.sunX:L+W*.5
   const crests=[0xbff5ed,0xffdc9e,0x75afd2]
   function paint(frame,t,m){
     const {W:w,H:h,pic:out}=frame,left=frame.L-L,top=frame.T-T
     const dark=[0x133d60,0x362e5c,0x07162d][m]
     const bright=crests[m]
     for(let y=0;y<h;y++){
       const row=rows[y+top]
       if(!row.length)continue
       const wy=y+frame.T,band=wy>>1,src=(y+top)*W
       const i=(band&511)<<10,j=((band+39)&511)<<10
       const skew=sin(band*.68+t*1.72)*4+sin(band*.26-t*1.07)*4+sin(wy*.84+t*2)*1.9
       const gleam=.47+.29*sin(wy*.46+t*2.1)+.18*cos(wy*.87-t*1.6)+.13*sin(wy*1.83+t*2.3)
       const sun=sunset+58*sin(wy*.015)+14*sin(wy*.24+t*.9)
       for(let r=0;r<row.length;r+=2){
         const lo=row[r],hi=row[r+1],end=min(hi,left+w)
         if(hi<=left||lo>=left+w)continue
         const open=(pic[src+lo]>>>24&7)===5,amp=open?1:.62
         const a=t*(open?4.1:2.2)+2*sin(wy*.021+t*.37)
         const b=t*(open?2.9:1.4)+1.8*cos(wy*.039-t*.34)
         const a0=floor(a),b0=floor(b),fa=a-a0,fb=b-b0
         for(let x=max(left,lo);x<end;){
           // Sample from the full plate so pans do not slide the pattern.
           const X=(x+L)&~3,k=X>>2,u=k+a0,v=k-b0
           const p=swell[i+(u&1023)],q=chop[j+(v&1023)]
           const f=p+(swell[i+((u+1)&1023)]-p)*fa
           const g=q+(chop[j+((v-1)&1023)]-q)*fb
           const n=f+g,shift=round((skew+g*.11)*amp)
           const sample=max(lo,X-L)+shift
           const at=sample<lo||sample>=hi?max(lo,X-L):sample
           const raw=pic[src+at],tag=raw>>>24
           let c=raw&0xffffff
           if(m===1){
             c=mix(c,0x875980,.54)
             const k=max(0,1-abs(X-sun)/480)
             c=mix(c,0xffac69,k*k*min(.79,max(0,.35+g*.008+f*.004)))
             if(n+54*k>66)c=mix(c,0xffeda5,min(.82,(n+54*k-66)*.018))
           }else if(m===2)c=mix(mix(c,0x10234b,.78),0x132647,.14)
           if(n< -14)c=mix(c,dark,amp*(n< -43?.26:n< -28?.16:.09))
           if(n>12)c=mix(c,bright,amp*(n>48?.26:n>30?.14:n>21?.08:.04))
           if(g>27&&n>27)c=mix(c,bright,min(.66,(g-27)*.017)*amp)
           if(tag>7){
             const glow=(tag>>3&15)/15
             const strength=(m===2?.93:m?.54:.15)*glow*max(.03,gleam)
             c=mix(c,tag&128?0x89e5ff:gleam>.78?0xffdd83:0xffae42,strength)
           }
           const stop=min(end,X-L+4)
           for(let dst=y*w+x-left;x<stop;x++)out[dst++]=(tag<<24)|c
         }
       }
     }
     // Small, sparse highlights stay in the same patch of water as we pan.
     for(let j=floor(frame.T/16);j<=floor((frame.T+h)/16);j++){
       for(let i=floor((frame.L-26)/75);i<=floor((frame.L+w+26)/75);i++){
         const seed=hash(i,j),y=j*16+(seed&15)-frame.T
         if(y<0||y>=h)continue
         const phase=t*(.87+(seed>>16&7)*.06)+(seed>>4&255)
         const f=sin(phase)
         if(f<.16)continue
         const x=i*75+(seed>>12&63)-frame.L+round(cos(phase)*7)
         const radius=round(f*(3+(seed>>19&7)))
         for(let u=max(0,x-radius);u<min(w,x+radius);u++){
           const k=y*w+u,c=out[k]
           if(wet(c))out[k]=(c&0xff000000)|mix(c,bright,(f-.16)*(m===2?.43:.65))
         }
       }
     }
     for(let j=taps.length-1;j>=0;j--){
       const e=taps[j],age=t-e.t
       if(age<0||age>=2.2){taps.splice(j,1);continue}
       for(let n=0;n<3;n++){
         const f=(age-n*.18)/1.82
         if(f<0||f>=1)continue
         const radius=4+83*f*(1.45-.45*f),steps=round(20+radius*2.6)
         for(let i=0;i<steps;i++){
           const angle=2*PI*i/steps,wave=sin(angle*9+age*2)+cos(angle*16-age*3)
           if(wave+1.1<f*1.85)continue
           const dist=radius+wave*f
           const x=round(e.x-frame.L+cos(angle)*dist),y=round(e.y-frame.T+sin(angle)*dist*.5)
           if(y<0||y>=h)continue
           for(let a=max(0,x-1);a<min(w,x+2);a++){
             const pos=y*w+a,c=out[pos]
             if(wet(c))out[pos]=(c&0xff000000)|mix(c,bright,(1-f)**1.3*(.82-n*.16))
           }
         }
       }
     }
   }
   return {paint,tap,reset(){taps.length=0}}
 }
 return {color,prepare}
})()

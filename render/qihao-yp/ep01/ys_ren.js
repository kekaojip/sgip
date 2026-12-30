// 验收：四个人（鹅）正面、侧面、背面
import {T,sc,cam,LUO,XM,ZH,goose,at,std,box,sun,hemi,render} from './ku.js';
export const T0=1300,LEN=9,FPS=25;box(sc,30,.1,30,std({color:0x8e9298}),{p:[0,-.05,0]});box(sc,30,12,.2,std({color:0x9ba1a8}),{p:[0,5,-4]});
const P=(f,o,x0,s)=>[[0,0],[.95,.8],[1.9,1.57],[2.85,3.14]].forEach(([x,r])=>at(f(o),[x0+x,0,0],r,s));P(LUO,{face:{brow:.05,by:.28}},-9.4,1.08);P(XM,{face:{brow:-.02}},-4.4,1);P(ZH,{face:{brow:-.01,by:.32}},.6,1.08);P(goose,{},5.6,1.2);
sun(sc,[-.5,.9,.8],0xfff1e0,2.9,14);hemi(0xd5e0f0,0x8d8a86,1.45);
export function frame(t){const x=[-8,-3,2,7][Math.min(3,Math.floor(t))];render(sc,cam([x,1.15,6.2],[x,t>=3?.62:.82,0],t>=3?24:27),{ex:.95,ao:.3,vig:.25,fog:{level:-99,hz:0x9ba1a8,top:0x9ba1a8,bot:0x9ba1a8}})}

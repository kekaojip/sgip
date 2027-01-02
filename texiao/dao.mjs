// 从 Jeff-FX 导出某几层：node dao.mjs <jeff目录> <特效编号> <层号,层号> <输出.png>
import fs from "node:fs";import {pathToFileURL} from "node:url";import path from "node:path";
const [J,id,ls,out]=process.argv.slice(2),U=p=>pathToFileURL(path.resolve(J,p)).href
const {get,renderAll}=await import(U("src/index.js")),{encodePNG}=await import(U("tools/png.mjs"))
const e=structuredClone(get(id));e.layers=ls.split(",").map(i=>e.layers[+i]);const r=renderAll(e,{globals:{}}),n=r.frames.length,C=12,R=Math.ceil(n/C),W=C*r.w,S=new Uint8ClampedArray(W*R*r.h*4)
r.frames.forEach((f,i)=>{for(let y=0;y<r.h;y++)S.set(f.subarray(y*r.w*4,(y+1)*r.w*4),((Math.floor(i/C)*r.h+y)*W+(i%C)*r.w)*4)})
fs.writeFileSync(out,encodePNG(W,R*r.h,S));fs.writeFileSync(out.replace(".png",".json"),JSON.stringify({n,w:r.w,h:r.h,cols:C,ox:r.origin[0],oy:r.origin[1],fps:r.fps}));console.log(out,n,r.w,r.h)

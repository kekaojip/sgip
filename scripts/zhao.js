// 中文招牌：f 是 Buildings.facade 的面，u 往右，z 高度，key 是 film.py 里 ZHAOPAI 写过的字，m 一格几点，c 颜色，e 往外凸多少
function zh(f,u,z,key,m,c,e){const b=ZH[key];for(let y=0;y<b.length;y++)for(let x=0;x<b[y].length;x++)if(b[y][x]==='1')f.panel(u+x*m,z+(b.length-1-y)*m,m,m,c,e)}

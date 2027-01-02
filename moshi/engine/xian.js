// 描线画风的脸和衣服。脸：白眼珠黑圈、小瞳仁带高光、腮红、月牙嘴；衣服：一整块颜色，条纹或扣子。
import * as T from 'three';
import {rng} from './core.js';
const S=512,K='#15100f';
export function lianX(f){const c=document.createElement('canvas');c.width=c.height=S;const g=c.getContext('2d'),R=S/2;g.translate(R,R);g.scale(R,R);g.lineCap=g.lineJoin='round';
  const el=(x,y,a,b,r=0)=>{g.beginPath();g.ellipse(x,y,a,b,r,0,7)},[lx,ly]=f.look||[0,0],eye=f.eye||'dian',br=f.brow||'wu',X=.3,Y=.06,zs=eye=='kong';
  if(!zs)for(const s of[-1,1]){const q=g.createRadialGradient(s*.5,.36,0,s*.5,.36,.13);q.addColorStop(0,f.hong?'rgba(240,92,74,.75)':'rgba(244,128,98,.5)');q.addColorStop(.7,f.hong?'rgba(240,92,74,.6)':'rgba(244,128,98,.36)');q.addColorStop(1,'rgba(244,128,98,0)');g.fillStyle=q;el(s*.5,.36,.13,.085);g.fill()}
  if(f.heiyan){g.fillStyle='rgba(84,52,70,.3)';for(const s of[-1,1]){el(s*X,Y+.17,.19,.11);g.fill()}}
  const A={dian:[.165,.205,.066],deng:[.2,.25,.052],kong:[.155,.175,.05],mi:[.17,.19,.066]}[eye];
  for(const s of[-1,1]){const x=s*X;g.strokeStyle=g.fillStyle=K;
    if(A){const[a,b,p]=A;g.save();el(x,Y,a,b);g.fillStyle=zs?'#f1e7a4':'#fffefb';g.fill();g.clip();
      const px=x+lx*.1+(eye=='deng'?-s*.012:0),py=Y+ly*.1;g.fillStyle=zs?'#5a1d10':K;el(px,py,p,p*1.12);g.fill();g.fillStyle='#fff';el(px+p*.32,py-p*.4,p*.3,p*.3);g.fill();
      // 眼皮：眯着、生气、发愁，都靠它切一刀
      let y0=-1,y1=-1;if(eye=='mi')y0=y1=Y-.04;if(br=='nu'&&eye!='deng'){y0=Y-b*(s>0?.25:.95);y1=Y-b*(s>0?.95:.25)}if(br=='chou'&&eye=='dian'){y0=Y-b*(s>0?.95:.6);y1=Y-b*(s>0?.6:.95)}
      if(y0>-1){g.fillStyle=zs?'#8fa9a0':'#f3c9a0';g.beginPath();g.moveTo(x-.3,-1);g.lineTo(x+.3,-1);g.lineTo(x+.3,y1);g.lineTo(x-.3,y0);g.fill();g.strokeStyle=K;g.lineWidth=.036;g.beginPath();g.moveTo(x-.3,y0);g.lineTo(x+.3,y1);g.stroke()}
      g.restore();g.lineWidth=.03;el(x,Y,a,b);g.stroke()}
    else{g.lineWidth=.046;g.beginPath();if(eye=='bi'){g.moveTo(x-.15,Y+.03);g.quadraticCurveTo(x,Y+.15,x+.15,Y+.03)}else if(eye=='xiao'){g.moveTo(x-.15,Y+.09);g.quadraticCurveTo(x,Y-.13,x+.15,Y+.09)}else{g.moveTo(x+s*.13,Y-.1);g.lineTo(x-s*.1,Y+.01);g.lineTo(x+s*.13,Y+.12)}g.stroke()}}
  const B={ping:[0,0],chou:[-.085,.03],nu:[.1,-.05],tiao:null,jing:[-.05,-.03],wu:[0,0]}[br]||[0,0],by=eye=='deng'?-.3:-.24;g.strokeStyle=K;g.lineWidth=br=='wu'||br=='jing'?.036:.055;const bl=br=='wu'?.075:br=='jing'?.07:.14;
  for(const s of[-1,1]){let[a,b]=B;if(br=='tiao'){a=s>0?-.1:0;b=s>0?-.05:0}g.beginPath();g.moveTo(s*(X-bl),by+a);g.lineTo(s*(X+bl),by+b);g.stroke()}
  // 嘴
  const m=f.mouth||'ping',y=.47;g.save();g.translate(lx*.05,y);g.fillStyle=K;g.strokeStyle=K;
  const kou=(a,t,b,she)=>{g.save();g.beginPath();g.moveTo(-a,t);g.quadraticCurveTo(0,t+.03,a,t);g.quadraticCurveTo(a*.72,b,0,b);g.quadraticCurveTo(-a*.72,b,-a,t);g.fillStyle='#4a0f12';g.fill();g.clip();g.fillStyle='#d8434a';el(0,b+.02,a*.62,she);g.fill();g.restore();g.lineWidth=.03;g.beginPath();g.moveTo(-a,t);g.quadraticCurveTo(0,t+.03,a,t);g.quadraticCurveTo(a*.72,b,0,b);g.quadraticCurveTo(-a*.72,b,-a,t);g.stroke()},
    gu=(a,t,b,she)=>{g.save();g.beginPath();g.moveTo(-a,b);g.quadraticCurveTo(-a*.8,t,0,t);g.quadraticCurveTo(a*.8,t,a,b);g.quadraticCurveTo(0,b-.05,-a,b);g.fillStyle='#4a0f12';g.fill();g.clip();g.fillStyle='#d8434a';el(0,b-.01,a*.6,she);g.fill();g.restore();g.lineWidth=.03;g.beginPath();g.moveTo(-a,b);g.quadraticCurveTo(-a*.8,t,0,t);g.quadraticCurveTo(a*.8,t,a,b);g.quadraticCurveTo(0,b-.05,-a,b);g.stroke()};
  if(m=='ping'){el(0,0,.13,.022);g.fill()}else if(m=='bie'){g.beginPath();g.moveTo(-.14,.06);g.quadraticCurveTo(0,-.1,.14,.06);g.quadraticCurveTo(0,-.02,-.14,.06);g.fill();g.lineWidth=.02;g.stroke()}
  else if(m=='xiao'){g.beginPath();g.moveTo(-.17,-.03);g.quadraticCurveTo(0,.03,.17,-.03);g.quadraticCurveTo(0,.14,-.17,-.03);g.fill();g.lineWidth=.02;g.stroke()}
  else if(m=='huai')kou(.21,-.06,.17,.08);else if(m=='da')gu(.135,-.11,.13,.07);else if(m=='yao')gu(.19,-.07,.11,.05);else if(m=='o')gu(.075,-.05,.08,.035);else if(m=='a')gu(.11,-.05,.07,.035);
  else if(m=='wai'){g.lineWidth=.04;g.beginPath();g.moveTo(-.11,.03);g.quadraticCurveTo(.05,.05,.14,-.05);g.stroke()}
  else if(m=='lang'){g.lineWidth=.036;g.beginPath();for(let i=0;i<=24;i++)g.lineTo(-.15+i/24*.3,Math.sin(i/24*Math.PI*6)*.026);g.stroke()}
  else if(m=='ya'){if(zs){gu(.13,-.1,.11,.05);g.fillStyle='#efe9c9';for(const q of[-.05,.05]){g.beginPath();g.moveTo(q-.025,-.075);g.lineTo(q+.025,-.075);g.lineTo(q,-.03);g.fill()}}else{g.fillStyle='#fdf8e8';g.lineWidth=.03;g.beginPath();g.roundRect(-.16,-.06,.32,.13,.04);g.fill();g.stroke();g.lineWidth=.018;for(const q of[-.08,0,.08]){g.beginPath();g.moveTo(q,-.055);g.lineTo(q,.065);g.stroke()}g.beginPath();g.moveTo(-.16,.005);g.lineTo(.16,.005);g.stroke()}}
  g.restore();
  const di=(x,y,r)=>{g.fillStyle='#9ddcf7';g.strokeStyle=K;g.lineWidth=.018;g.beginPath();g.moveTo(x,y-r*1.8);g.bezierCurveTo(x+r*1.2,y-r*.1,x+r,y+r,x,y+r);g.bezierCurveTo(x-r,y+r,x-r*1.2,y-r*.1,x,y-r*1.8);g.fill();g.stroke()};
  if(f.han)di(.66,.12+(f.han>1?.14:0),.07);if(f.lei){di(-X-.06,.4,.06);di(X+.06,.45,.06)}
  const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return t}
// 衣服：jiake/dayi 一排扣子，maoyi/weiyi 两道白条，别的素色。o.tiao 条纹颜色（写 0 就不要），o.kou 扣子颜色
export function buX(kind,color,o){const c=document.createElement('canvas');c.width=1024;c.height=768;const g=c.getContext('2d'),W=1024,H=768,M=W/2,r=rng(7+(o.seed||0));g.fillStyle='#'+new T.Color(color).getHexString();g.fillRect(0,0,W,H);
  let q=g.createLinearGradient(0,0,0,H);q.addColorStop(0,'rgba(255,250,235,.1)');q.addColorStop(.5,'rgba(0,0,0,0)');q.addColorStop(1,'rgba(20,10,30,.22)');g.fillStyle=q;g.fillRect(0,0,W,H);
  g.globalAlpha=.045;for(let y=0;y<H;y+=9)for(let x=(y/9%2)*7;x<W;x+=14){g.fillStyle='#000';g.fillRect(x,y,6,5)}g.globalAlpha=1;
  const mao=kind=='maoyi'||kind=='weiyi',kou=kind=='jiake'||kind=='dayi',tc=o.tiao??(mao?'#f4efe4':0);if(tc)for(const y of[430,535]){g.fillStyle=tc;g.fillRect(0,y,W,34)}
  if(kou){g.strokeStyle='rgba(15,10,12,.8)';g.lineWidth=5;g.beginPath();g.moveTo(M+2,90);g.lineTo(M+2,H);g.stroke();for(const y of[230,350,470,590]){g.fillStyle=o.kou||'#efc14a';g.strokeStyle='#15100f';g.lineWidth=7;g.beginPath();g.ellipse(M-30,y,19,17,0,0,7);g.fill();g.stroke()}}
  if(o.zang){const z=rng(o.zang);for(let i=0;i<16;i++){g.fillStyle=`rgba(40,26,20,${.08+z()*.12})`;g.beginPath();g.ellipse(z()*W,260+z()*480,14+z()*60,8+z()*30,z()*3,0,7);g.fill()}}
  const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t}

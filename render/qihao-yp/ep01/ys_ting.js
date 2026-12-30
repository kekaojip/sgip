import {T,sc,cam} from './ku.js';import {kill} from './dh.js';import * as W from './ting.js';import {yan,e,na} from './yan.js';import * as D from './dao.js';
export const T0=1200,LEN=20,FPS=25;const MZ=D.maozi(),BG=D.baoguo();sc.add(MZ,BG);
export function frame(t){kill();W.GAN.visible=true;const n=Math.floor(t);let c;BG.position.set(1.4,.03,3.2);BG.rotation.y=.5;MZ.position.set(-.3,.1,-3.6);MZ.rotation.set(.1,-2.4,.1);
 yan('boy',t,{way:[[0,.7,1.9],[20,.7,1.89]],ry:n==0?3.0:3.2,face:{eye:'wide',brow:-.1,by:.43,mouth:n==2?'open':undefined,mo:.9}});
 if(n<2)yan('zhang',t,{way:n?[[0,-.4,-1.4],[1,-.4,-1.4],[3,-.35,-3.2]]:[[0,-1.2,.4],[20,-1.2,.39]],ry:n?undefined:.4,face:{brow:.03},handR:n?[-.2,.85,.4]:undefined});
 if(n==0){c=cam([-.2,1.5,6.4],[-.2,1.0,-.6],46);return W.pai(c,{wu:-6})}
 if(n==1){c=cam([-1.7,1.35,3.9],[.0,.95,-1.6],40);return W.pai(c,{wu:-3.4})}
 W.GAN.visible=false;c=cam([-.5,.9,-1.7],[.6,1.15,2.0],42);W.pai(c,{wu:-.9})}

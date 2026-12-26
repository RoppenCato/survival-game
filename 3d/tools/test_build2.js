(async()=>{const G=I3,B=G.B,P=G.Play,v=G.view,bd=G.bd,h=G.hero,out=[],T=[];G.clock(9);P.S.seen.bench=1;P.S.day.t=9;for(const k of ['wood','stone','fiber'])P.give(k,400);B.clear();while(B.warm());const A0=B.aim;let aT=0,aN=0,aM=0;
let now='';const slowF=[];const X=window.HX??-24,Z=window.HZ??36,cv=G.R.domElement,f=n=>{for(let i=0;i<n;i++){const t=performance.now();G.frame(1/60);const q=performance.now()-t;T.push(q);if(q>14)slowF.push(q.toFixed(0)+' '+now);}};
h.p.set(X,G.height(X,Z+6),Z+6);h.yaw=v.yaw=0;v.want=v.dist=v.got=5;f(10);G.building(true);
// turn the camera until the middle of the screen looks at a place
const look=(x,y,z)=>{for(let i=0;i<40;i++){f(1);const c=G.cam.position,d=G.cam.getWorldDirection(new c.constructor());const wy=Math.atan2(x-c.x,z-c.z),wp=Math.asin((y-c.y)/Math.hypot(x-c.x,y-c.y,z-c.z)),dy=wy-Math.atan2(d.x,d.z),dp=wp-Math.asin(d.y);v.yaw+=Math.atan2(Math.sin(dy),Math.cos(dy))*.8;v.pitch-=dp*.8;if(Math.abs(dy)<.002&&Math.abs(dp)<.002)break;}f(2);};
const click=(b=0)=>{cv.dispatchEvent(new MouseEvent('mousedown',{button:b,bubbles:true}));f(2);dispatchEvent(new MouseEvent('mouseup',{button:b}));f(12);};
const want=(what,k,at,ex)=>{now=what;G.choose(k);f(1);look(...at);const g=bd.g,n=B.pieces.length;let ok=g&&g.h>0&&Math.hypot(g.x-ex[0],g.y-ex[1],g.z-ex[2])<.25&&(ex[3]==null||Math.abs(Math.sin((g.a-ex[3])/2))<.05||(ex[4]&&Math.abs(Math.sin(g.a-ex[3]))<.05));out.push((ok?'ok ':'!! ')+what+(ok?'':' got '+(g?[g.x-X,g.y-Y,g.z-Z,g.a,g.h].map(q=>q.toFixed(2)).join():'nothing')+' want '+ex.slice(0,4).map((q,i)=>q==null?'':(q-[X,Y,Z,0][i]).toFixed(2)).join()));click();if(B.pieces.length!==n+1)out.push('!! not laid: '+what);return B.pieces[B.pieces.length-1];};
let Y=0;const H=Math.PI/2,W=2.8;

const Q=(x,y,z)=>x,down=()=>cv.dispatchEvent(new MouseEvent('mousedown',{button:0,bubbles:true})),up=()=>dispatchEvent(new MouseEvent('mouseup',{button:0})),key=(c,t='keydown')=>dispatchEvent(new KeyboardEvent(t,{code:c,bubbles:true})),roll=s=>dispatchEvent(new WheelEvent('wheel',{deltaY:s*100}));
const count=k=>B.pieces.filter(p=>p.k===k).length,wood0=()=>P.count('wood');const aimT=[];const sh=B.aim;
// turned plot
h.p.set(X,G.height(X,Z+5),Z+5);v.yaw=0.9+Math.PI*0;f(8);G.choose('floor');let c0=[X+Math.sin(.9)*4,Z+5+Math.cos(.9)*4];look(c0[0],G.height(...c0),c0[1]);click();const p=B.pieces[0];Y=p.y;const a0=p.a,ox=p.x,oz=p.z;out.push('first floor faces him: a='+a0.toFixed(2)+' for a look of 0.9');
const at=(x,y,z)=>{const c=Math.cos(a0),s=Math.sin(a0);return [ox+x*c+z*s,Y+y,oz-x*s+z*c];};
// hold and sweep: a row of floors
const sweep=(A,B_,n,k)=>{G.choose(k);f(1);look(...A);const n0=B.pieces.length;down();const s=n;for(let i=0;i<=s;i++){const u=i/s;const q=[0,1,2].map(j=>A[j]+(B_[j]-A[j])*u);look1(...q);}up();f(10);return B.pieces.length-n0;};
const look1=(x,y,z)=>{const c=G.cam.position,d=G.cam.getWorldDirection(new c.constructor());const wy=Math.atan2(x-c.x,z-c.z),wp=Math.asin((y-c.y)/Math.hypot(x-c.x,y-c.y,z-c.z));let dy=wy-Math.atan2(d.x,d.z);v.yaw+=Math.atan2(Math.sin(dy),Math.cos(dy))*.5;v.pitch-=(wp-Math.asin(d.y))*.5;f(1);};
const ax=-1;  // which way is away
out.push('floors by a sweep of 1.5 s: '+sweep(at(2,0,0),at(6,0,0),90,'floor')+' (3 wanted)');
out.push('second row: '+sweep(at(6,0,-2),at(0,0,-2),110,'floor')+' (4 wanted)');
await SNAP('row');
out.push('walls by a sweep along the edge: '+sweep(at(0,0,-2.95),at(6,0,-2.95),110,'logs')+' (4 wanted)');
await SNAP('wallrow');
const w0=B.pieces.length;key('KeyZ');f(12);out.push('undo: '+(w0-B.pieces.length));
// q: the same as that
G.choose('floor');look(...at(2,1.2,-3));key('KeyQ');f(2);out.push('copy gives '+bd.k);
// wheel turns
G.choose('beam');h.p.set(at(3,0,6)[0],0,at(3,0,6)[2]);h.p.y=G.height(h.p.x,h.p.z);f(10);look(...at(1,2.75,-3));out.push('beam on the wall: '+(bd.g.held?'held ':'free ')+bd.g.h.toFixed(0));const g0=bd.g.a;roll(1);f(20);out.push('wheel turned it '+(bd.g.a-g0).toFixed(2));key('KeyR');f(3);
// post and upper floor
G.choose('post');look(...at(1,.1,1));out.push('post at the corner: '+bd.g.held+' '+[bd.g.x-at(1,0,1)[0],bd.g.y-Y,bd.g.z-at(1,0,1)[2]].map(q=>q.toFixed(2)));click();
G.choose('beam');look(...at(2,2.8,-3));f(2);G.choose('floor');look(...at(2,2.8,-2.4));out.push('upper floor on the wall: '+bd.g.held+' y '+(bd.g.y-Y).toFixed(2)+' holds '+bd.g.h.toFixed(0));click();
await SNAP('upper');
G.choose('stair');look(...at(5,.2,0));out.push('stair '+(bd.g.held?'held ':'free ')+bd.g.h.toFixed(0)+' foot '+(bd.g.y-Y).toFixed(2));
G.choose('bed');look(...at(.6,.05,-2.3));out.push('bed by the wall: y '+(bd.g.y-Y).toFixed(2)+' a '+(bd.g.a-a0).toFixed(2)+' from the wall '+(()=>{const c=Math.cos(a0),s=Math.sin(a0);return ((bd.g.x-ox)*s+(bd.g.z-oz)*c+3).toFixed(2);})());click();
G.choose('chest');look(...at(2.4,.05,-2.2));click();G.choose('torch');look(...at(6,.05,-2));click();
await SNAP('inside');
// fences by a sweep on open ground
{const q=at(3,0,8);h.p.set(q[0],G.height(q[0],q[2]),q[2]);v.yaw=2.4;f(10);const gy=(x,z)=>{const q=at(x,0,z);return [q[0],G.height(q[0],q[2]),q[2]];};out.push('fences by a sweep: '+sweep(gy(-2,5),gy(6,5),140,'wattle'));}
await SNAP('fence');
// paint
G.choose('earth');{const q=at(3,0,12);h.p.set(q[0],G.height(q[0],q[2]),q[2]);f(10);const gy=(x,z)=>{const q=at(x,0,z);return [q[0],G.height(q[0],q[2]),q[2]];};look(...gy(3,9));down();const t0=performance.now();for(let i=0;i<=100;i++){const u=i/100;look1(...gy(3+Math.sin(u*5)*1.5,9-u*7.5));}up();f(60);out.push('path painted: '+G.Paint.kindAt(...[gy(3,8.9)[0],gy(3,8.9)[2]])+' 100 frames in '+(performance.now()-t0).toFixed(0)+' ms');
G.choose('gravel');look(...gy(-1,9));down();for(let i=0;i<=80;i++){const u=i/80;look1(...gy(-1-u*4,9-u*3));}up();f(60);}
G.building(false);f(20);await SNAP('path');
v.pitch=.9;v.want=v.dist=v.got=9;f(20);await SNAP('path2');
T.sort((a,b)=>a-b);return JSON.stringify({out,n:B.pieces.length,frame:{mid:T[T.length>>1].toFixed(1),p95:T[T.length*.95|0].toFixed(1),max:T[T.length-1].toFixed(1)},saved:(localStorage.getItem('island3d.ground')||'').length});})()
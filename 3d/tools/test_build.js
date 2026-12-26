(async()=>{const G=I3,B=G.B,P=G.Play,v=G.view,bd=G.bd,h=G.hero,out=[],T=[];G.clock(9);P.S.seen.bench=1;P.S.day.t=9;for(const k of ['wood','stone','fiber'])P.give(k,400);B.clear();while(B.warm());const A0=B.aim;let aT=0,aN=0,aM=0;
let now='';const slowF=[];const X=window.HX??-24,Z=window.HZ??36,cv=G.R.domElement,f=n=>{for(let i=0;i<n;i++){const t=performance.now();G.frame(1/60);const q=performance.now()-t;T.push(q);if(q>14)slowF.push(q.toFixed(0)+' '+now);}};
h.p.set(X,G.height(X,Z+6),Z+6);h.yaw=v.yaw=0;v.want=v.dist=v.got=5;f(10);G.building(true);
// turn the camera until the middle of the screen looks at a place
const look=(x,y,z)=>{for(let i=0;i<40;i++){f(1);const c=G.cam.position,d=G.cam.getWorldDirection(new c.constructor());const wy=Math.atan2(x-c.x,z-c.z),wp=Math.asin((y-c.y)/Math.hypot(x-c.x,y-c.y,z-c.z)),dy=wy-Math.atan2(d.x,d.z),dp=wp-Math.asin(d.y);v.yaw+=Math.atan2(Math.sin(dy),Math.cos(dy))*.8;v.pitch-=dp*.8;if(Math.abs(dy)<.002&&Math.abs(dp)<.002)break;}f(2);};
const click=(b=0)=>{cv.dispatchEvent(new MouseEvent('mousedown',{button:b,bubbles:true}));f(2);dispatchEvent(new MouseEvent('mouseup',{button:b}));f(12);};
const want=(what,k,at,ex)=>{now=what;G.choose(k);f(1);look(...at);const g=bd.g,n=B.pieces.length;let ok=g&&g.h>0&&Math.hypot(g.x-ex[0],g.y-ex[1],g.z-ex[2])<.25&&(ex[3]==null||Math.abs(Math.sin((g.a-ex[3])/2))<.05||(ex[4]&&Math.abs(Math.sin(g.a-ex[3]))<.05));out.push((ok?'ok ':'!! ')+what+(ok?'':' got '+(g?[g.x-X,g.y-Y,g.z-Z,g.a,g.h].map(q=>q.toFixed(2)).join():'nothing')+' want '+ex.slice(0,4).map((q,i)=>q==null?'':(q-[X,Y,Z,0][i]).toFixed(2)).join()));click();if(B.pieces.length!==n+1)out.push('!! not laid: '+what);return B.pieces[B.pieces.length-1];};
let Y=0;const H=Math.PI/2,W=2.8;
G.choose('floor');look(X,G.height(X,Z),Z);click();let p=B.pieces[0];if(!p)return 'no floor '+JSON.stringify(bd.g);Y=p.y;const ox=p.x,oz=p.z,a0=p.a;out.push('first floor a='+a0.toFixed(2)+' y over ground '+(Y-G.height(ox,oz)).toFixed(2));
const at=(x,y,z)=>{const c=Math.cos(a0),s=Math.sin(a0);return [ox+x*c+z*s,Y+y,oz-x*s+z*c];};
want('floor right, looking at the ground there','floor',at(2,-.1,0),at(2,0,0));want('floor behind','floor',at(0,-.1,-2),at(0,0,-2));want('floor behind right','floor',at(2,-.1,-2),at(2,0,-2));
await SNAP('floors');
want('back wall, looking at the floor edge','wall',at(0,0,-2.95),[...at(0,0,-3),a0,1]);want('back wall 2, looking where it will stand','wall',at(2,1.4,-3),[...at(2,0,-3),a0,1]);
want('left wall, floor edge','wall',at(-.95,0,-2),[...at(-1,0,-2),a0+H,1]);want('left wall 2','window',at(-1,1,0),[...at(-1,0,0),a0+H,1]);
want('right wall','wall',at(3,1,-2),[...at(3,0,-2),a0+H,1]);want('right wall 2','wall',at(3,.4,0),[...at(3,0,0),a0+H,1]);
want('front door','door',at(0,.02,.95),[...at(0,0,1),a0,1]);want('front wall','wall',at(2,.8,1),[...at(2,0,1),a0,1]);
await SNAP('walls');
// step back for the roof
{const q=at(1,0,8);h.p.set(q[0],G.height(q[0],q[2]),q[2]);f(20);}
want('front gable left, looking over the wall','gable',at(.2,W+.4,1),[...at(0,W,1)]);want('front gable right','gable',at(1.8,W+.4,1),[...at(2,W,1)]);
{const q=at(-6,0,0);h.p.set(q[0],G.height(q[0],q[2]),q[2]);f(20);}
want('roof left front, looking at the wall top','roof',at(-1,W+.1,0),[...at(0,W,0),a0-H]);want('roof left back','roof',at(-1,W+.2,-2),[...at(0,W,-2),a0-H]);
{const q=at(8,0,0);h.p.set(q[0],G.height(q[0],q[2]),q[2]);f(20);}
want('roof right front','roof',at(3,W+.1,0),[...at(2,W,0),a0+H]);want('roof right back, looking at its middle','roof',at(2,W+1,-2),[...at(2,W,-2),a0+H]);
want('ridge','ridge',at(1,W+2,0),[...at(1,W+2,0),a0+H,1]);want('ridge 2','ridge',at(1,W+2,-2),[...at(1,W+2,-2),a0+H,1]);
await SNAP('roof');
{const q=at(0,0,-9);h.p.set(q[0],G.height(q[0],q[2]),q[2]);f(20);}
want('back gable','gable',at(.2,W+.4,-3),[...at(0,W,-3)]);want('back gable 2','gable',at(1.8,W+.4,-3),[...at(2,W,-3)]);await SNAP('back');
T.sort((a,b)=>a-b);return JSON.stringify({out,n:B.pieces.length,frame:{mid:T[T.length>>1].toFixed(1),p95:T[T.length*.95|0].toFixed(1),max:T[T.length-1].toFixed(1)},slowF:slowF.slice(0,20)});})()

(async()=>{const G=I3,h=G.hero,v=G.view,F=G.Fight,P=G.Play,out=[];const cv=document.querySelector('canvas');
const dt=1/60,f=n=>{for(let i=0;i<n;i++)G.frame(dt)};P.S.slots[0]={it:'woodSword',n:1};P.S.hand=0;P.wear();
const boar=G.beasts.find(b=>b.k==='boar'),deer=G.beasts.filter(b=>b!==boar);for(const b of deer)b.wait=1e9;
const X=-24,Z=42;const md=(b=0)=>cv.dispatchEvent(new MouseEvent('mousedown',{button:b,bubbles:true})),mu=(b=0)=>dispatchEvent(new MouseEvent('mouseup',{button:b}));
const reset=(d=1.6,st='rest',t=99)=>{mu();mu(2);h.one=null;h.dash=null;h.shove=null;P.S.hp=99;P.S.st=P.S.stamina=100;h.p.set(X,G.height(X,Z),Z);h.v.set(0,0,0);v.yaw=h.yaw=Math.PI;v.pitch=.15;boar.wait=0;boar.hp=9999;boar.x=X;boar.z=Z-d;boar.hx=X;boar.hz=Z;boar.y=null;boar.st=st;boar.t=t;boar.vx=boar.vz=0;boar.yaw=0;boar.one=null;boar.flash=0;f(2);if(st==='rest'){boar.st='rest';boar.t=99;}f(30);boar.hp=9999;};
const hits=n=>{const L=[];let hp=boar.hp;for(let i=0;i<n;i++){f(1);if(boar.hp<hp-.5){L.push(Math.round((i+1)*dt*1000));hp=boar.hp;}boar.st='rest';boar.t=99;}return L;};
reset();md();mu();out.push('press to hit '+hits(50)+' ms');
reset();{md();mu();const L=[];let hp=boar.hp;for(let i=0;i<150;i++){if(i%8===4){md();mu();}f(1);if(boar.hp<hp-.5){L.push(Math.round((i+1)*dt*1000));hp=boar.hp;}boar.st='rest';boar.t=99;}out.push('mashing: hits at '+L);}
for(const g of [3,6,9,14,20]){reset();md();mu();f(g);md();mu();out.push('second press after '+Math.round(g*dt*1000)+' ms: hits '+hits(80));}
reset(3.2);G.I.k.w=1;f(1);F.dash();f(8);md();mu();G.I.k.w=0;out.push('press in a dash: hits '+hits(70));
for(const d of [1.4,1.9,2.3,2.7,3.1]){reset(d);md();mu();const H=hits(45);out.push('from '+d+' m: '+(H.length?'hit '+H:'miss')+' ends '+Math.hypot(h.p.x-boar.x,h.p.z-boar.z).toFixed(2));}
reset();md();mu();f(14);md(2);{let n=0;for(;n<60;n++){f(1);if(!h.one)break;}out.push('guard up '+Math.round(n*dt*1000)+' ms after the button, 230 ms into a swing');}mu(2);
reset();md();mu();f(14);F.dash();{f(1);out.push('dash out of a swing: '+!!h.dash);}
// the boar's own fight: how often he can answer
reset(7,'turn',0.1);{const L=[];let s0=boar.st,hp=P.S.hp;for(let i=0;i<900;i++){f(1);if(boar.st!==s0){L.push(boar.st+'@'+(i*dt).toFixed(1));s0=boar.st;}if(P.S.hp<30)P.S.hp=99;}out.push('boar 15 s: '+L.slice(0,16).join(' '));}
return JSON.stringify(out)})()

/* a turf-roofed log house on a footing, a railed deck and every fence, laid with the building pieces, for pictures (window.R0 says what would not stand) */
window.R0=(()=>{const B=I3.B,X=-23,Z=37,H=Math.PI/2,W=2.8,bad=[];B.clear();let y=-9;for(let i=-3;i<=3;i++)for(let j=-4;j<=4;j++)y=Math.max(y,I3.height(X+i,Z+j));y+=0.3;const P=(k,x,h,z,a=0)=>{const p=B.place(k,X+x,y+h,Z+z,a);if(!p)bad.push([k,x,h,z]);return p;};
for(const x of [-1,1])for(const z of [-1,1]){P('found',x,0,z);P('floor',x,0,z);}
P('door',-1,0,2);P('logs',1,0,2);P('logs',-1,0,-2);P('window',1,0,-2,Math.PI);for(const s of [-1,1])for(const z of [-1,1])P('logs',2*s,0,z,H);
for(const z of [-2,2]){P('gable',1,W,z,0);P('gable',-1,W,z,Math.PI);}
for(const z of [-1,1]){P('roofT',1,W,z,H);P('roofT',-1,W,z,-H);P('ridge',0,W+2,z,H);P('beam',0,W+2,z,H);}
for(const z of [1,3]){P('found',5,0,z);P('floor',5,0,z);}P('rail',5,0,4);P('rail',6,0,1,H);P('rail',6,0,3,H);P('post',4,0,4);P('beam',5,W,4);
const g=(k,x,z,a=0)=>{const p=B.place(k,X+x,I3.height(X+x,Z+z),Z+z,a);if(!p)bad.push([k,x,z]);};
for(let i=0;i<3;i++){g('fence',-5+i*2,5.5);g('wattle',-5+i*2,7);g('stoneW',1.6+i*2,7);g('wall',-9.6,-4+i*2,H);}
g('torch',2.6,4.9);g('seat',-3.6,3.6);g('seat',-3.4,1.6,H);g('stair',-7,2);g('postS',-7.9,3.4);g('post',-8.4,3.6);g('rake',-8.6,5);
return {y,n:B.pieces.length,bad}})();

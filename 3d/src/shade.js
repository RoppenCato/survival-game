/* The look: the game's art direction in 3D. Flat washes with two or three steps of light, shadows cooler than the light, grain in
   every fill, and a warm brown-black ink line drawn over the finished picture where things end (an edge found in the depth). */
import * as THREE from 'three';
export const U = { time: { value: 0 }, wind: { value: new THREE.Vector2(0.8, 0.35) }, noise: { value: null }, hTex: { value: null }, sTex: { value: null }, aTex: { value: null }, fTex: { value: null }, sunDir: { value: new THREE.Vector3(0, 1, 0) }, sunCol: { value: new THREE.Color() }, skyTop: { value: new THREE.Color() }, skyHor: { value: new THREE.Color() }, cloud: { value: new THREE.Color() }, night: { value: 0 }, hero: { value: new THREE.Vector3() }, chest: { value: new THREE.Vector3(0, 0, -5) }, fogC: { value: new THREE.Color() } };
export const LAND = 'uniform sampler2D uH,uS,uA,uN; const vec4 NB=vec4(-132.,-133.5,270.,541.);\nvec2 hAt(vec2 p){ vec2 u=((p-NB.xy)/.5+.5)/NB.w; return texture2D(uH,u).rg; }\nvec4 paintAt(vec2 p){ return texture2D(uS,(p-NB.xy)/NB.z); }\nfloat aoAt(vec2 p){ return texture2D(uA,(p-NB.xy)/NB.z).r; }\nfloat nz(vec2 p){ return texture2D(uN,p).r; }\n' +
/* the ground's colour at a place: sand by the water, grass in three greens laid in strokes, moss in the woods, earth, gravel, ash; rock where it is steep */
`vec3 groundCol(vec2 p,float h,float coast,float up,out float grass){
  float a=nz(p*.011), b=nz(p*.043+.3), c=nz(p*.17+.7), d=nz(vec2(p.x*.9+p.y*.25,p.y*.33-p.x*.1)*.35);
  vec4 s=paintAt(p); float j=(b-.5)*.55+(c-.5)*.5;
  vec3 g=mix(vec3(.128,.212,.060),vec3(.225,.318,.088),smoothstep(.34,.62,a*.6+b*.4)); g=mix(g,vec3(.345,.392,.138),smoothstep(.56,.74,b*.5+d*.5)*.65); g*=.88+.24*step(.52,d*.6+c*.4);
  g=mix(g,vec3(.096,.176,.062),smoothstep(.25,.62,s.a+j*.4)*.75);
  vec3 earth=mix(vec3(.268,.168,.090),vec3(.372,.250,.142),smoothstep(.4,.65,c*.5+d*.5)), grav=mix(vec3(.300,.272,.232),vec3(.455,.420,.360),step(.55,nz(p*.62))), ash=mix(vec3(.050,.042,.040),vec3(.135,.122,.115),smoothstep(.35,.7,c*.6+b*.4));
  float we=smoothstep(.42,.56,s.r+j*.42), wg=smoothstep(.42,.56,s.g+j*.42), wa=smoothstep(.34,.6,s.b+j*.42);
  vec3 col=mix(g,earth,we); col=mix(col,grav,wg); col=mix(col,ash,wa);
  float sandE=coast/1.5+(b-.5)*3.2+(c-.5)*1.6; float sand=1.-smoothstep(3.7,4.25,sandE);
  vec3 sc=mix(vec3(.640,.480,.290),vec3(.770,.610,.390),smoothstep(.35,.65,d*.5+c*.5)); sc=mix(vec3(.330,.240,.150),sc,smoothstep(.02,.34,h+(c-.5)*.16)); sc=mix(sc,vec3(.86,.72,.50),(1.-smoothstep(.0,.05,abs(h-.52-(b-.5)*.3)))*.35);
  col=mix(col,sc,sand); float rock=smoothstep(.30,.42,(1.-up)+(c-.5)*.16)*(1.-sand*.6); vec3 rc=mix(vec3(.205,.205,.212),vec3(.365,.350,.325),smoothstep(.38,.62,nz(vec2(p.x*.12,h*.22+p.y*.05)))); rc=mix(rc,vec3(.19,.24,.08),smoothstep(.55,.7,b)*.6); col=mix(col,rc,rock);
  col=mix(col,col*vec3(.44,.50,.66),aoAt(p)*.8); grass=(1.-we)*(1.-wg)*(1.-wa)*(1.-sand)*(1.-rock); return col; }
`;
THREE.ShaderChunk.fog_fragment = '#ifdef USE_FOG\n float fogFactor = (1.-exp(-fogDensity*fogDensity*vFogDepth*vFogDepth))*.86+.14*(1.-exp(-vFogDepth*.0009));\n gl_FragColor.rgb = mix(gl_FragColor.rgb, fogColor, fogFactor);\n#endif';
let GRAD = null;
function grad() { if (GRAD) return GRAD; const n = 64, d = new Uint8Array(n * 4); for (let i = 0; i < n; i++) { const l = (i + 0.5) / n * 2 - 1, st = (a, b) => { const t = Math.min(1, Math.max(0, (l - a) / (b - a))); return t * t * (3 - 2 * t); }; d[i * 4] = Math.round(255 * (st(-0.02, 0.1) * 0.62 + st(0.38, 0.54) * 0.38)); d[i * 4 + 3] = 255; } GRAD = new THREE.DataTexture(d, n, 1); GRAD.minFilter = GRAD.magFilter = THREE.LinearFilter; GRAD.needsUpdate = true; return GRAD; }
/* o: vc (colours on the corners), map, ink 0..1 (how much of the line it takes), sway (its leaves move), fade (thins out right before the camera), grain, ground (the land's own shader) */
export function toon(o = {}) {
  const m = new THREE.MeshToonMaterial({ vertexColors: o.vc !== false && !o.ground, map: o.map || null, color: o.color || 0xffffff, gradientMap: grad(), side: o.leaf ? THREE.DoubleSide : o.side || THREE.FrontSide, emissive: o.emissive || 0, emissiveIntensity: o.glow || 1 });
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, { uTime: U.time, uWind: U.wind, uN: U.noise, uH: U.hTex, uS: U.sTex, uA: U.aTex, uChest: U.chest });
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nuniform float uTime; uniform vec2 uWind; varying vec3 vW;' + (o.sway ? 'attribute float sway;' : '') + (o.ground ? 'attribute float coast; varying float vCo; varying vec3 vNo;' : ''))
      .replace('#include <begin_vertex>', '#include <begin_vertex>\n vec4 wq=vec4(transformed,1.);\n#ifdef USE_INSTANCING\n wq=instanceMatrix*wq;\n#endif\n wq=modelMatrix*wq; vW=wq.xyz;\n' + (o.ground ? 'vCo=coast; vNo=normal;\n' : '') + (o.sway ? ' { float ph=uTime*1.5+wq.x*.23+wq.z*.19; float g=.55+.45*sin(uTime*.37+wq.x*.02); float k=sway*' + o.sway.toFixed(3) + '*g; transformed.x+=(sin(ph)+.5*sin(ph*2.3+position.y*3.)+.6)*k*uWind.x; transformed.z+=(cos(ph*.8)+.4*sin(ph*2.9+position.x*4.))*k*uWind.y; transformed.y+=sin(ph*1.7+position.x*3.)*k*.35; }\n' : ''));
    /* the people: lifted in the shade and edged with the sky's light from the upper left, so that they never sink into the woods behind them */
    if (o.fig) s.fragmentShader = s.fragmentShader.replace('#include <lights_fragment_end>', '#include <lights_fragment_end>\n { float fr=1.-clamp(dot(normalize(vViewPosition),normal),0.,1.), ul=clamp(dot(normal,normalize(vec3(-.62,.70,.25)))*1.3,0.,1.); reflectedLight.indirectDiffuse*=1.32; reflectedLight.indirectDiffuse+=irradiance*vec3(.085,.105,.120)*smoothstep(.52,.74,fr)*ul; }');
    /* under the thatch the light has come off straw and clay: the shadows are brown there, not the sky's blue */
    if (!o.leaf && !o.ground) s.fragmentShader = s.fragmentShader.replace('#include <lights_fragment_end>', '#include <lights_fragment_end>\n { float inn=step(abs(vW.x),3.16)*step(7.58,vW.z)*step(vW.z,16.42)*step(3.,vW.y); reflectedLight.indirectDiffuse*=mix(vec3(1.),vec3(1.30,.93,.62),inn); }');
    if (o.leaf) s.fragmentShader = s.fragmentShader.replace('#include <normal_fragment_begin>', THREE.ShaderChunk.normal_fragment_begin.replace('gl_FrontFacing ? 1.0 : - 1.0', '1.0'));   /* a leaf is lit as its crown is, whichever side is seen */
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vW;\n' + (o.fade ? 'uniform vec3 uChest;\n' : '') + (o.ground ? 'varying float vCo; varying vec3 vNo;\n' + LAND : o.grain ? 'uniform sampler2D uN;\n' : ''))
      .replace('#include <color_fragment>', '#include <color_fragment>\n' + (o.fade ? ' { vec3 fp=-vViewPosition; float cl=length(uChest), al=dot(fp,uChest)/cl; float keep=clamp((length(fp)-1.1)/1.5,0.,1.); if(al<cl-.35) keep=min(keep,clamp((length(fp-uChest*(al/cl))-.38)/.55,0.,1.)+.10); float dt=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))); if(dt>keep) discard; }\n' : '') + (o.ground ? ' float gg; diffuseColor.rgb=groundCol(vW.xz,vW.y,vCo,normalize(vNo).y,gg);\n' : '') + (o.grain ? ' { float q=texture2D(uN,vec2(vW.x+vW.z*.6,vW.y*1.3+vW.z*.3)*.21).r*.6+texture2D(uN,vec2(vW.z-vW.x*.4,vW.y*.5)*.9).r*.4; diffuseColor.rgb*=1.+(q-.5)*' + (o.grain * 1).toFixed(2) + '; }\n' : ''))
      .replace('#include <dithering_fragment>', '#include <dithering_fragment>\n gl_FragColor.a=' + (o.ink ?? 1).toFixed(2) + ';'); };
  m.customProgramCacheKey = () => JSON.stringify([o.ink, o.sway, o.fade, o.grain, o.ground, !!o.map, !!o.leaf, !!o.fig]); return m; }
export function noiseTex(noise) { const n = 256, d = new Uint8Array(n * n * 4); const wrap = (f, x, y, s) => { let v = 0, a = 0.5, t = 0; for (let o = 0; o < 5; o++) { const p = f << o, X = x * p, Y = y * p, i = Math.floor(X), j = Math.floor(Y), u = X - i, w = Y - j, U2 = u * u * (3 - 2 * u), V2 = w * w * (3 - 2 * w), h = (q, r) => noise((q % p + p) % p + 0.0, (r % p + p) % p + 0.0, s + o); v += a * ((h(i, j) * (1 - U2) + h(i + 1, j) * U2) * (1 - V2) + (h(i, j + 1) * (1 - U2) + h(i + 1, j + 1) * U2) * V2); t += a; a *= 0.55; } return v / t; };
  for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const k = (y * n + x) * 4, a = wrap(6, x / n, y / n, 3), b = wrap(12, x / n, y / n, 9), st = v => Math.max(0, Math.min(255, Math.round(((v - 0.5) * 1.5 + 0.5) * 255))); d[k] = st(a); d[k + 1] = st(b); d[k + 2] = st(wrap(24, x / n, y / n, 17)); d[k + 3] = 255; }
  const t = new THREE.DataTexture(d, n, n); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.anisotropy = 4; t.needsUpdate = true; return t; }
/* the finished picture: the ink where the depth breaks, a little warmth, paper grain */
export class Ink {
  constructor(r) { this.r = r; this.on = 1; this.rt = null; this.scene = new THREE.Scene(); this.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
    this.m = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, uniforms: { tC: { value: null }, tD: { value: null }, px: { value: new THREE.Vector2() }, nf: { value: new THREE.Vector2() }, ink: { value: 1 }, w: { value: 1 }, night: U.night, uN: U.noise },
      vertexShader: 'varying vec2 v; void main(){ v=uv; gl_Position=vec4(position.xy,0.,1.); }',
      fragmentShader: `varying vec2 v; uniform sampler2D tC,tD,uN; uniform vec2 px,nf; uniform float ink,w,night;
      float iz(vec2 u){ float d=texture2D(tD,u).r; return (nf.y-(nf.y-nf.x)*d)/(nf.x*nf.y); }
      void main(){ vec4 c=texture2D(tC,v); vec3 col=max(c.rgb,0.); float z=iz(v), d=1./z;
        vec2 a=px*w, b=px*w*.75; float e=0.; e=max(e,2.*z-iz(v+vec2(a.x,0.))-iz(v-vec2(a.x,0.))); e=max(e,2.*z-iz(v+vec2(0.,a.y))-iz(v-vec2(0.,a.y))); e=max(e,2.*z-iz(v+b)-iz(v-b)); e=max(e,2.*z-iz(v+vec2(b.x,-b.y))-iz(v-vec2(b.x,-b.y)));
        float k=smoothstep(.018,.075,e/z)*clamp(c.a,0.,1.)*(1.-smoothstep(16.,95.,d))*ink; col=mix(col,col*.16+vec3(.012,.007,.005),k*.86);
        float lum=dot(col,vec3(.2126,.7152,.0722)); col=mix(vec3(lum),col,.95); col=col/(1.+max(vec3(0.),col-.82)*.55);
        float g=texture2D(uN,gl_FragCoord.xy/256.*1.7).b-.5; col*=1.+g*.055; vec2 q=v-.5; col*=1.-dot(q,q)*mix(.20,.45,night);
        gl_FragColor=vec4(mix(col*12.92,1.055*pow(max(col,vec3(1e-5)),vec3(1./2.4))-.055,step(.0031308,col)),1.); }` });
    this.scene.add(new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.m)); this.scene.children[0].frustumCulled = false; }
  size(w, h) { this.rt?.dispose(); this.rt = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, samples: 4, depthTexture: new THREE.DepthTexture(w, h, THREE.FloatType) }); this.m.uniforms.tC.value = this.rt.texture; this.m.uniforms.tD.value = this.rt.depthTexture; this.m.uniforms.px.value.set(1 / w, 1 / h); this.m.uniforms.w.value = Math.max(1, h / 900); }
  render(scene, cam) { this.m.uniforms.nf.value.set(cam.near, cam.far); this.m.uniforms.ink.value = this.on; this.r.setRenderTarget(this.rt); this.r.render(scene, cam); this.r.setRenderTarget(null); this.r.render(this.scene, this.cam); } }

/* Sprites: the Blender models' sheets drawn in the game and the editors (2026-10-09, the first foundation of docs/moving-to-blender.md;
   Robin: the new character model in every editor and the game). A sheet set is what tools/sprites.js packs into assets/sprites/<name>/
   and tools/build.py inlines as the page's sprite table ({ name: { meta, images: { file: path } } }). `hero(SP)` loads the game's hero model
   (game.heroSet in storage, else the kit, else the first sheet); `attach(Combat, H, opts)` makes it the engine's hero
   through Combat.api.heroSprite, with the clips chosen from the engine's own state (walk and run, the attack's phases for the
   slashes, chop and mine by the tool in hand, the hit, sitting, the bow's shot, death) and the cast shadow laid as the props throw
   theirs; `play(H, name, then)` queues a one-shot clip; `drawDead(c, H, ...)` draws the fallen hero where a page lists it (the engine
   draws no hero when dead). Loads in the browser and in Node (nothing touches the document until a sheet is drawn). */
(function (root, factory) { if (typeof module === 'object' && module.exports) module.exports = factory(); else root.Sprites = factory(); })(typeof self !== 'undefined' ? self : this, function () {
  var PX = 3;                                                     // the sheets are rendered at the game's 3 px a unit
  var DIRS8 = ['s', 'sw', 'w', 'nw', 'n', 'ne', 'e', 'se'], DIRS4 = ['s', 'w', 'n', 'e'];
  function load(SP, name) {
    var set = SP && SP[name]; if (!set) return null;
    var H = { name: name, meta: set.meta, img: {}, sil: {}, rc: {}, clip: null, fireT: 0, deadT: 0, last: null };
    for (var f in set.images) { var im = new Image(); im.src = set.images[f]; H.img[f] = im; }
    return H;
  }
  function heroName(SP, storage) {        /* the hero's set: game.heroSet (since 2026-10-20; game.blenderHero named the old sets), else the kit (the old Mixamo hero, hero2-mixamo, deleted on Robin's word, 2026-10-26) */
    var want = null; try { want = storage && storage.getItem('game.heroSet'); } catch (e) {}
    if (want && SP && SP[want]) return want;
    if (SP && SP['hero-kit']) return 'hero-kit';
    var names = SP ? Object.keys(SP).filter(function (k) { return k !== 'people'; }) : []; return names.length ? names[0] : null;
  }
  function isKit(SP, name) { var st = SP && SP[name]; return !!(st && st.meta && st.meta.boxed); }   // a set in the people's format (an atlas cut per frame, layers in a pile)
  /* The hero on the people's kit (2026-10-20, Robin: a base body with every garment an equippable layer; the Art Director's
     hero-kit): loaded lazily like the people, drawn by drawKit through person(), the clip and frame chosen by pick() as before. */
  function hero(SP, storage) { var nm = heroName(SP, storage); if (!nm) return null; if (!isKit(SP, nm)) return load(SP, nm); var H = loadLazy(SP, nm); H.kit = true; H.clip = null; H.fireT = 0; H.deadT = 0; H.last = null; return H; }
  function scaleOf(storage) { var s = 1; try { var v = parseFloat(storage && storage.getItem('game.blenderScale')); if (v > 0) s = v; } catch (e) {} return s; }
  function dirOf(M, face, A) {   /* (A: the clip, when it has facings of its own, `dirs`: Colin, AD's row clip at 32, 2026-11-13: row r of its rects is direction r, in the set's turning order from the south) */
    if (A && A.dirs) { var nA = A.dirs.length, iA = Math.round((face - Math.PI / 2) / (2 * Math.PI / nA)); return ((iA % nA) + nA) % nA; }
    var n = M.dirs.length, i = Math.round((face - Math.PI / 2) / (2 * Math.PI / n)); i = ((i % n) + n) % n;
    var want = (n === 8 ? DIRS8 : DIRS4)[i], k = M.dirs.indexOf(want); return k < 0 ? 0 : k;
  }
  function play(H, name, then, dur) { if (!H || !H.meta.anims[name]) return false; H.clip = { name: name, t0: now(), then: then || null, dur: dur || 0 }; return true; }   // dur: the clip spread over this many seconds instead of its own pace (the hero's pick-up in the take's time, 2026-10-21)
  function now() { return (typeof performance !== 'undefined' ? performance.now() : Date.now()) / 1000; }
  function frameAt(A, k) { return Math.max(0, Math.min(A.frames - 1, Math.floor(k * A.frames))); }
  function loopFrame(A, t) { return Math.floor(t * A.fps) % A.frames; }
  /* The feet locked to the ground (Robin, 2026-10-21, "the moon walk": the walk and run were picked by the clock while the hero
     moves at 84 units a second, so every planted foot crept over the ground). A clip with a stride (anims.<clip>.stride: the ground
     its figure covers in one loop, in game units, the studio's) is picked by the distance walked: odo keeps a running ground
     distance for a thing from its world position (a jump of 60 units or more in one frame, a teleport or a landing, is not walked);
     strideFrame turns it into the frame, the stride grown with the figure's drawn size. A clip without one keeps the clock. */
  /* The ground as the sheets see it (2026-10-21, the Art Director's catch): a figure is rendered from 35 degrees up, so a ground step
     north or south shows in its sheet at sin 35 of its length, while the game draws the world's north-south at GROUND_K (0.75). The
     odometer counts each step as the sheet sees it, its north-south part times GROUND_K / sin(elev) (1.31 at 35 degrees), so the feet
     stay planted on every heading; od.v stays the world's speed. */
  var GROUND_K = 0.75;
  function nsOf(elev) { return GROUND_K / Math.sin((elev || 35) * Math.PI / 180); }
  function odo(o, x, y, ns) { var od = o._odo || (o._odo = { x: x, y: y, d: 0, t: now(), v: 0 }), dx = x - od.x, dy = y - od.y, step = Math.hypot(dx, dy), t = now(), dt = t - od.t; if (step < 60) { od.d += Math.hypot(dx, dy * (ns || nsOf(35))); if (dt > 0.001 && dt < 0.5) od.v += (step / dt - od.v) * Math.min(1, dt * 6); } od.t = t; od.x = x; od.y = y; return od.d; }   /* (od.v: the speed, smoothed, units a second) */
  function odoSpeed(o) { return o && o._odo ? o._odo.v : 0; }
  /* walk, jog or run by the speed (2026-10-21, the studio's people's gaits: a stroll made for 40, a jog for 60, a run for 80, each
     with its stride): a set that has a jog clip is picked by how fast the figure really moves, with a hold at each edge so it does
     not flicker; a set without one keeps its old choice */
  var GAIT = { jogAt: 50, runAt: 62, hold: 4 };   /* (a stroll to about 54, a jog from there to about 66, a run above: villagers at 38 to 44 walk, the men at 60 jog, fleeing at 70 and the men at 94 run) */
  function gaitClip(A, v, prev) {
    var h = GAIT.hold, runAt = GAIT.runAt + (prev === 'run' ? -h : h), jogAt = GAIT.jogAt + (prev === 'jog' || prev === 'run' ? -h : h);
    if (A.run && v > runAt) return 'run'; if (A.jog && v > jogAt) return 'jog'; return 'walk';
  }
  function strideFrame(A, d, scale) { var L = A.stride * (scale || 1), p = (d % L + L) % L; return Math.min(A.frames - 1, Math.floor(p / L * A.frames)); }
  function gait(A, d, t, scale) { return A.stride > 0 && d != null ? strideFrame(A, d, scale) : loopFrame(A, t); }
  /* Slow clips are melted from one frame into the next (2026-10-12, Robin: the new creatures' idles looked laggy; they are
     rendered at five to eight frames a second, and more frames would be sheets of many megabytes). loopAt says which two
     frames the clock lies between and how far; mixTo draws the two into a small canvas, each at its share and added, which
     is the true in-between of the two pictures, edges and all. Only clips that move little: a walk would show two sets of legs. */
  var BLEND = { idle: 1, idle_look: 1, sit: 1, play: 1 };
  var CROSSFADE = false;   /* no blending between two frames (Robin, 2026-10-20: the added blend faded the idle in and out "like a drunken thing", the laid-over one left the last frame's outline as a shadow following him): an inked frame cannot be faded into the next, so a slow loop shows whole frames */
  function blends(nm, A) { return CROSSFADE && !!A && A.frames > 1 && (BLEND[nm] || A.blend) && typeof document !== 'undefined'; }
  function loopAt(A, t) { var p = (t * A.fps) % A.frames; if (p < 0) p += A.frames; var f = Math.floor(p) % A.frames; return { f: f, f2: (f + 1) % A.frames, w: p - Math.floor(p) }; }
  function mixTo(H, im, fw, fh, d, f, f2, w) {
    var MB = H.mixBy || (H.mixBy = {}), mk = fw + 'x' + fh, cv2 = MB[mk]; if (!cv2) { cv2 = MB[mk] = document.createElement('canvas'); cv2.width = fw; cv2.height = fh; }   /* (a canvas a size: a layer in a box of its own is another size than the body, every frame) */
    var g = cv2.getContext('2d'); g.globalCompositeOperation = 'copy'; g.globalAlpha = 1; g.drawImage(im, f * fw, d * fh, fw, fh, 0, 0, fw, fh);
    g.globalCompositeOperation = 'source-over'; g.globalAlpha = w; g.drawImage(im, f2 * fw, d * fh, fw, fh, 0, 0, fw, fh); g.globalAlpha = 1; return cv2;   /* (the first whole, the next laid over: 2026-10-20) */
  }
  function holds(layers, name) { for (var i = 0; i < layers.length; i++) { var n = typeof layers[i] === 'string' ? layers[i] : layers[i] && layers[i].layer; if (n === name) return true; } return false; }
  function shows(A, layers) { var sh = A.sheets || {}, i, n; for (i = 0; i < layers.length; i++) { n = typeof layers[i] === 'string' ? layers[i] : layers[i] && layers[i].layer; if (!n || n === 'body' || /^shield/.test(n)) continue; if (!sh[n]) return false; } return true; }   /* does the clip hold every layer of what is in the hand */
  // which clip and frame the hero's state asks for. opts: stepData() (the engine's attack step), tool() ('pick', 'axe', ... or null)
  function pick(H, P, an, opts) {
    var A = H.meta.anims, t = now(), a = P.atk, dd = odo(P, P.x, P.y, nsOf(H.meta.elev)), sc = opts.scale || 1;
    var twoH = !!(opts.layers && (holds(opts.layers, 'greataxeWood') || holds(opts.layers, 'maulWood'))); function h2(n) { var rn = n === 'walk_fast' ? 'walk' : n === 'run' ? 'jog' : n; if (rodH && (rn === 'idle' || rn === 'walk' || rn === 'jog') && A[rn + '_rod']) return rn + '_rod'; return twoH && A[n + '_2h'] ? n + '_2h' : n; }   /* a rod in hand: Colin, AD's idle_rod, walk_rod and jog_rod (2026-10-25), the rod on his shoulder; no run_rod, so a sprint runs on jog_rod by stride */ var rodH = !!(opts.layers && holds(opts.layers, 'rodWood'));   /* a two-handed weapon in hand (the Dane axe, the maul) takes a clip's _2h twin where the set has one (Colin, AD's two-handed set, asked 2026-10-24: idle, idle_look, walk, jog, run, attack1 the overhead smash, attack2 the side sweep, hit, block_wpn and its walk), else the one-handed clip */
    if (P.dead) { if (!A.death) return null; return { a: 'death', f: Math.min(A.death.frames - 1, Math.floor((t - H.deadT) * A.death.fps)) }; }
    if (a && a.ph !== 'none' && opts.stepData) {                     // the attack's phases drive the clip: windup, the blow, the recovery
      var sd = opts.stepData(), tot = sd.wu + sd.ac + sd.rec, el = a.ph === 'windup' ? a.t : a.ph === 'active' ? sd.wu + a.t : sd.wu + sd.ac + a.t, k = Math.max(0, Math.min(0.999, el / tot)), nm;
      if (P.mode === 'gather') { var tl = opts.tool ? opts.tool() : null; nm = tl === 'pick' ? 'mine' : 'chop'; }
      else nm = h2((a.combo % 2) ? 'attack2' : 'attack1');
      if (A[nm] && A.chop && opts.layers && !shows(A[nm], opts.layers) && shows(A.chop, opts.layers)) nm = 'chop';
      var onContact = function (nmC) { var AC = A[nmC], cn = AC.contact, n = AC.frames, ph0 = a.ph, u0 = ph0 === 'windup' ? a.t / Math.max(0.001, sd.wu) : ph0 === 'active' ? a.t / Math.max(0.001, sd.ac) : a.t / Math.max(0.001, sd.rec); u0 = Math.max(0, Math.min(0.999, u0)); return { a: nmC, f: ph0 === 'windup' ? Math.min(cn, Math.floor(u0 * cn)) : ph0 === 'active' ? cn : Math.min(n - 1, cn + 1 + Math.floor(u0 * (n - 1 - cn))) }; };   /* (2026-10-20: the kit's clips carry anims.<clip>.contact, the frame the blow lands on) */
      if (P.mode !== 'gather' && a.bash) { var bsn0 = (!opts.layers || holds(opts.layers, 'shieldRim')) ? 'bash' : 'bash_wpn'; if (A[bsn0] && A[bsn0].contact != null) return onContact(bsn0); }   /* a bash started as a blow (the page's trigger path): Colin, AD's clip on the blow's own phases, contact 3 (2026-10-24; the shove path plays it by P.bashT below) */
      if (P.mode !== 'gather' && a.clipRune && A[a.clipRune] && A[a.clipRune].contact != null && opts.layers && shows(A[a.clipRune], opts.layers)) return onContact(a.clipRune);   /* the Lunge's and the Overhead's own blows (Colin, AD's clips, 2026-10-24), before the spear's thrust */
      if (P.mode !== 'gather' && A.thrust && opts.layers && holds(opts.layers, 'spearWood') && shows(A.thrust, opts.layers)) {
        if (A.thrust.contact != null) return onContact('thrust');   /* the spear stabs (2026-10-15, Robin: "he should also be doing a stabbing motion with spear, not swing"): the art studio's thrust, its drive (frames 5 to 7) on the moment the blow lands, which is the windup's end */
        var ph = a.ph, uu = ph === 'windup' ? a.t / Math.max(0.001, sd.wu) : ph === 'active' ? a.t / Math.max(0.001, sd.ac) : a.t / Math.max(0.001, sd.rec); uu = Math.max(0, Math.min(1, uu));
        return { a: 'thrust', f: frameAt(A.thrust, Math.min(0.999, ph === 'windup' ? 0.38 * uu : ph === 'active' ? 0.38 + 0.22 * uu : 0.6 + 0.4 * uu)) };
      }   /* a clip that cannot show what is in the hand (the hero's slashes have no axe: Robin, 2026-10-15, "the axe seems invisible when hitting") gives way to one that can: the chop, an overhead axe blow */
      if (A[nm] && A[nm].contact != null) return onContact(nm);
      if (A[nm]) return { a: nm, f: frameAt(A[nm], k) };
    }
    if (P.fishPose) { var FP = { charge: A.fish_cast ? 'fish_cast' : 'throw', cast: A.fish_cast ? 'fish_cast' : 'throw', wait: A.fish_wait ? 'fish_wait' : 'idle', fight: A.fish_reel ? 'fish_reel' : 'block_wpn', land: A.fish_land ? 'fish_land' : 'pickup' }[P.fishPose], CL = FP && A[FP];   /* fishing (2026-10-24): Colin, AD's fish_* clips when they come; until then the throw for the cast, the idle while waiting, the weapon held braced across with a fish on, the pick-up as the catch is lifted */
      if (CL) { H.clip = null; if (P.fishPose === 'charge') return { a: FP, f: Math.min(3, Math.floor(4 * Math.min(0.999, P.fishK || 0))) }; if (P.fishPose === 'cast' || P.fishPose === 'land') { var FD = P.fishPose === 'cast' ? 0.6 : 0.7; return { a: FP, f: Math.min(CL.frames - 1, Math.floor(CL.frames * (1 - Math.max(0, P.fishT) / FD))) }; } if (FP === 'idle' || FP === 'fish_wait') { var lf = loopAt(CL, t); return { a: FP, f: lf.f, f2: lf.f2, w: lf.w }; } return { a: FP, f: P.fishPose === 'fight' && FP === 'block_wpn' ? Math.min(CL.frames - 1, Math.floor(CL.frames * 0.9)) : loopFrame(CL, t) }; } }
    if (P.throwT > 0 && A.throw) { H.clip = null; var TC = (typeof Combat !== 'undefined' && Combat.api && Combat.api.throwSpec) || { clip: 0.6 }; return { a: 'throw', f: Math.min(A.throw.frames - 1, Math.floor(A.throw.frames * (1 - P.throwT / TC.clip))) }; }   /* the throw (Colin, AD's clip, 2026-10-24): before any clip the page has played (the bow's loose); the axe or the trap goes at its contact, frame 5 */
    if (H.clip && !A[H.clip.name]) H.clip = null;
    if (H.clip && H.clip.name === 'bow_shoot' && Math.hypot(P.vx || 0, P.vy || 0) > 12) H.clip = null;   /* a shot on the move: the loose is let go as soon as he walks, so the walk shows (Robin, 2026-10-24: the body locked in a pose after shooting while walking) */
    if (H.clip) { var C = A[H.clip.name], cf = Math.floor(H.clip.dur > 0 ? (t - H.clip.t0) / H.clip.dur * C.frames : (t - H.clip.t0) * C.fps); if (cf >= C.frames) { var nx = H.clip.then; H.clip = null; if (nx) play(H, nx.name, nx.then); } else return { a: H.clip.name, f: cf }; }
    if (P.hurtT > 0 && A.hit) { var hk = 1 - P.hurtT / 0.35, hn = h2('hit'); return { a: hn, f: frameAt(A[hn], Math.max(0, Math.min(0.999, hk * 0.6))) }; }
    var bkS = !opts.layers || holds(opts.layers, 'shieldRim'), bk = bkS ? 'block' : h2('block_wpn'), bkW = bk + '_walk';   /* with a shield on the arm the shield's block; without, the weapon raised across (the art studio's block_wpn, 2026-10-20: Robin, "you should just raise your weapon, not the other arm") */
    if (an && an.row != null && A.row) return { a: 'row', f: frameAt(A.row, an.row) };   // at the oars alone (2026-10-21, the studio's row clip): the stroke's phase picks the frame, no blending
    if (P.slide && P.roll && P.roll.t > 0 && A.slide) return { a: 'slide', f: frameAt(A.slide, Math.min(0.999, 1 - P.roll.t / (P.roll.len || 1))) };   /* the Slide's clip, when it comes */
    if (A.leap) { var LP = (typeof Combat !== 'undefined' && Combat.LEAP) || { crouch: 0.14, land: 0.18 }; if (P.leap && P.leapCrouch > 0) return { a: 'leap', f: Math.min(2, Math.floor(3 * (1 - P.leapCrouch / LP.crouch))) }; if (P.leap && P.roll && P.roll.t > 0) return { a: 'leap', f: 3 + Math.min(4, Math.floor(5 * (1 - P.roll.t / (P.roll.len || 1)))) }; if (P.leapLand > 0) return { a: 'leap', f: 8 + Math.min(3, Math.floor(4 * (1 - P.leapLand / LP.land))) }; }   /* the Long leap (Colin, AD's clip, 2026-10-24): frames 0 to 2 the crouch, 3 to 7 the push-off and the flight, 8 to 11 the landing, each on its own phase of the engine's LEAP */
    if (P.bowDraw > 0) { if (an && an.amt > 0.3 && A.bow_draw_walk) return { a: 'bow_draw_walk', f: A.bow_draw_walk.stride > 0 ? strideFrame(A.bow_draw_walk, dd, sc) : loopFrame(A.bow_draw_walk, t * 0.62) };   /* aiming on the move: Colin, AD's bow_draw_walk (2026-10-24), the guard walk's legs under the full draw, by stride */
      if (A.bow_draw) return { a: 'bow_draw', f: frameAt(A.bow_draw, Math.min(0.999, P.bowDraw / 1.5)) }; if (A.bow_shoot) return { a: 'bow_shoot', f: 0 }; }   /* the bow drawn and held (BOW, 2026-10-23): the draw clip to the frame the charge has reached */
    if (P.cryT > 0 && A.war_cry) return { a: 'war_cry', f: frameAt(A.war_cry, Math.min(0.999, 1 - P.cryT / 1.1)) };   /* the War-cry (Colin, AD's clip, 2026-10-24) */
    if (P.bashT > 0) { var bsn = bkS ? 'bash' : 'bash_wpn'; if (A[bsn]) return { a: bsn, f: frameAt(A[bsn], Math.min(0.999, 1 - P.bashT / 0.3)) }; }   /* the bash (CROWD.bashT): the shield driven forward, or the shoulder (Colin, AD's clips of 2026-10-23, in KEEP_HERO) */
    if (opts.carry && opts.carry() && A.carry) { if (an && an.amt > 0.3 && A.carry_walk) return { a: 'carry_walk', f: A.carry_walk.stride > 0 ? strideFrame(A.carry_walk, dd, sc) : loopFrame(A.carry_walk, t * 0.62) }; var lc = loopAt(A.carry, t); return { a: 'carry', f: lc.f, f2: lc.f2, w: lc.w }; }   /* a beast out cold over his shoulders (the cudgel, Colin, AD's carry clips, 2026-10-23): standing with it, or the guard walk's steps under it */
    if ((H.blk || 0) > 0.02 && A[bk] && !(an && an.sit)) {          // the guard is up (H.blk, eased in tick): the arm brought across as he stands, held
      if (!(an && an.amt > 0.3)) return { a: bk, f: frameAt(A[bk], Math.min(0.999, H.blk)) };
      if (H.blk > 0.5 && A[bkW]) return { a: bkW, f: A[bkW].stride > 0 ? strideFrame(A[bkW], dd, sc) : loopFrame(A[bkW], t * 0.62) };   /* (he walks at about half his pace with it up) */
    }
    if (an && an.sit && A.sit) { var ls = loopAt(A.sit, t); return { a: 'sit', f: ls.f, f2: ls.f2, w: ls.w }; }
    if (an && an.sneak) { var snc = an.amt > 0.12 ? 'sneak_walk' : 'sneak';   /* (the creep at 39 a second only just reaches the walk's 0.35 of the measure: 0.12 here) */ if (A[snc]) return { a: snc, f: gait(A[snc], dd, t, sc) }; }   /* sneaking (Colin, AD's clips when they come; without them the walk, crouched by the drawing) */
    var moving = an && an.amt > 0.35, nm2 = moving ? (P.sprinting && A.run ? 'run' : (opts.walkClip && A[opts.walkClip] ? opts.walkClip : (A.jog ? 'jog' : (A.walk_fast ? 'walk_fast' : (A.walk ? 'walk' : 'idle'))))) : 'idle';   /* (the kit walks on walk_fast since 2026-10-21; walkClip: a page's other walk, the kept jog's 'walk') */
    nm2 = h2(nm2); if (!A[nm2]) return null;                           // a sheet set with no such clip draws nothing (it threw)
    if (nm2 === 'idle' || nm2 === 'idle_2h' || nm2 === 'idle_rod') { var li = loopAt(A[nm2], t); return { a: nm2, f: li.f, f2: li.f2, w: li.w }; }
    return { a: nm2, f: gait(A[nm2], dd, t, sc) };
  }
  // a sheet recoloured once per tint (the metal of a thing in the hand, by its material): the colour laid over the pixels at 0.6
  function tinted(H, im, file, tint) {
    var key = file + '|' + tint, cv2 = H.sil[key]; if (cv2) return cv2;
    cv2 = document.createElement('canvas'); cv2.width = im.naturalWidth; cv2.height = im.naturalHeight; var g = cv2.getContext('2d');
    g.drawImage(im, 0, 0); g.globalCompositeOperation = 'source-atop'; g.globalAlpha = 0.6; g.fillStyle = tint; g.fillRect(0, 0, cv2.width, cv2.height);
    g.globalCompositeOperation = 'multiply'; g.globalAlpha = 0.35; g.drawImage(im, 0, 0); H.sil[key] = cv2; return cv2;
  }
  // a colour multiplied into one frame (2026-10-13, the shield's face: rendered near white, so the colour comes out shaded as the
  // render shaded it). Done a frame at a time into a small canvas: a whole sheet recoloured, as tinted() does, is a canvas of
  // twenty million pixels for the idle alone. src is a sheet (sx, sy: the frame's corner) or a frame already mixed (0, 0).
  function mulTo(H, src, sx, sy, fw, fh, tint) {
    if (typeof document === 'undefined') return null;
    var UB = H.mulBy || (H.mulBy = {}), uk = fw + 'x' + fh, cv2 = UB[uk]; if (!cv2) { cv2 = UB[uk] = document.createElement('canvas'); cv2.width = fw; cv2.height = fh; }
    var g = cv2.getContext('2d'); g.globalAlpha = 1; g.globalCompositeOperation = 'copy'; g.drawImage(src, sx, sy, fw, fh, 0, 0, fw, fh);
    g.globalCompositeOperation = 'multiply'; g.fillStyle = tint; g.fillRect(0, 0, fw, fh);
    g.globalCompositeOperation = 'destination-in'; g.drawImage(src, sx, sy, fw, fh, 0, 0, fw, fh); g.globalCompositeOperation = 'source-over'; return cv2;
  }
  // the same for a whole sheet, kept (an editor's sheet view)
  function tintedMul(H, im, file, tint) {
    var key = file + '|m|' + tint, cv2 = H.sil[key]; if (cv2) return cv2;
    cv2 = document.createElement('canvas'); cv2.width = im.naturalWidth; cv2.height = im.naturalHeight; var g = cv2.getContext('2d');
    g.drawImage(im, 0, 0); g.globalCompositeOperation = 'multiply'; g.fillStyle = tint; g.fillRect(0, 0, cv2.width, cv2.height);
    g.globalCompositeOperation = 'destination-in'; g.drawImage(im, 0, 0); H.sil[key] = cv2; return cv2;
  }
  /* The hero's shield (2026-10-13, Robin: "create a shield and implement it"; art/build/shield_build.py): three layers on his
     left forearm. shieldRim is what is never coloured (the boards' back, the rawhide rim, the iron boss, the seams);
     shieldFace takes a colour multiplied in (bare limewood, or paint); shieldMark is two opposite quarters for a second
     colour (the device of a painted shield). shieldInto puts them among a hero's layers: over the thing in his right hand
     when his left side is toward us (he faces west or toward us), under it when it is the far side. paint: { face, mark }. */
  var SHIELD_WOOD = '#b98a5a', SHIELD_MARK = '#e4dac2';
  function shieldInto(out, M, face, paint) {
    if (!M || M.layers.indexOf('shieldRim') < 0) return out; paint = paint || {};
    var Sh = ['shieldRim', { layer: 'shieldFace', tint: paint.face || SHIELD_WOOD, mul: true }]; if (paint.mark) Sh.push({ layer: 'shieldMark', tint: paint.mark, mul: true });
    var d = M.dirs[dirOf(M, face == null ? Math.PI / 2 : face)], near = d === 'w' || d === 'sw' || d === 'nw' || d === 's';
    return near ? out.concat(Sh) : [out[0]].concat(Sh, out.slice(1));
  }
  // where a hand is for a drawn frame: [dx, dy, depth] from the feet in world units (null when the sheet has no hands); which is 0 right, 1 left
  function hand(H, pk, face, which, scale) {
    var M = H.meta, A = M.anims[pk.a]; if (!A.hands) return null; var d = (A.dirs || M.dirs)[dirOf(M, face, A)], rows = A.hands[d]; if (!rows || !rows[pk.f]) return null;
    var h = rows[pk.f][which || 0], s = (scale || 1) / PX, AN = A.anchor || M.anchor; return h ? [(h[0] - AN.x) * s, (h[1] - AN.y) * s, h[2]] : null;
  }
  function tip(H, pk, face, scale) {        /* the rod's end on a fishing or rod-carrying clip (Colin, AD's tip meta, 2026-10-25: laid out as hands, one point a frame) */
    var M = H.meta, A = M.anims[pk.a]; if (!A || !A.tip) return null; var d = (A.dirs || M.dirs)[dirOf(M, face, A)], rows = A.tip[d]; if (!rows || !rows[pk.f]) return null;
    var h = rows[pk.f], s = (scale || 1) / PX, AN = A.anchor || M.anchor; return [(h[0] - AN.x) * s, (h[1] - AN.y) * s, h[2]];
  }
  function silOf(H, im, file, hue) {
    var cv2 = H.sil[file]; if (cv2) return cv2;
    cv2 = document.createElement('canvas'); cv2.width = im.naturalWidth; cv2.height = im.naturalHeight; var g = cv2.getContext('2d');
    g.drawImage(im, 0, 0); g.globalCompositeOperation = 'source-in'; g.fillStyle = 'hsl(' + (hue || 222) + ',40%,8%)'; g.fillRect(0, 0, cv2.width, cv2.height); H.sil[file] = cv2; return cv2;
  }
  // the frame's silhouette laid on the ground as the props' long shadows lie: to the lower right, a point h up lands at (0.5 h, 0.14 h)
  function cast(c, H, im, file, hue, sx0, sy0, sw, sh, dx, dy, dw, dh, to) {
    var sil = silOf(H, im, file, hue); c.save();
    if (to) { c.globalAlpha *= to.a; c.transform(1, 0, -to.kx, -to.ky, 0, 0); }                    // thrown by a fire: away from it, the page says how far (a point h up lands at (kx h, ky h))
    else { c.globalAlpha = 0.3; c.beginPath(); c.rect(-200, -400, 400, 400); c.clip(); c.transform(1, 0, -0.5, -0.14, 0, 0); }
    c.drawImage(sil, sx0, sy0, sw, sh, dx, dy, dw, dh); c.restore();
  }
  // the frame's shape in one colour (made once a sheet and colour): for the side of a figure a fire lights, and the side it does not
  function silC(H, im, file, col) {
    var key = file + '|c|' + col, cv2 = H.sil[key]; if (cv2) return cv2;
    cv2 = document.createElement('canvas'); cv2.width = im.naturalWidth; cv2.height = im.naturalHeight; var g = cv2.getContext('2d');
    g.drawImage(im, 0, 0); g.globalCompositeOperation = 'source-in'; g.fillStyle = col; g.fillRect(0, 0, cv2.width, cv2.height); H.sil[key] = cv2; return cv2;
  }
  // lit: what a fire near the figure does to it (the page works it out): { cast: { kx, ky, a }, rim: { a, ox, oy }, dark, warm }
  function litUnder(c, H, im, file, lit, sx0, sy0, sw, sh, dx, dy, dw, dh) { if (lit && lit.rim) { var ga = c.globalAlpha; c.globalAlpha = ga * lit.rim.a; c.drawImage(silC(H, im, file, '#ffb45e'), sx0, sy0, sw, sh, dx + lit.rim.ox, dy + lit.rim.oy, dw, dh); c.globalAlpha = ga; } }
  function litOver(c, H, im, file, lit, sx0, sy0, sw, sh, dx, dy, dw, dh) {
    if (!lit) return; var ga = c.globalAlpha;
    if (lit.dark) { c.globalAlpha = ga * lit.dark; c.drawImage(silC(H, im, file, '#060a1c'), sx0, sy0, sw, sh, dx, dy, dw, dh); }
    else if (lit.warm) { var op = c.globalCompositeOperation; c.globalCompositeOperation = 'lighter'; c.globalAlpha = ga * lit.warm; c.drawImage(silC(H, im, file, '#ff8a2a'), sx0, sy0, sw, sh, dx, dy, dw, dh); c.globalCompositeOperation = op; }
    c.globalAlpha = ga;
  }
  // draws the hero at (x, y) (the feet, in the camera's space). opts: scale (1 is the render's size), shadow (true), shadowHue, layers (['body'] plus gear)
  function draw(c, H, x, y, face, an, dashing, P, opts) {
    opts = opts || {}; var M = H.meta, pk = pick(H, P, an, opts); H.last = pk; if (!pk) return;
    var A = M.anims[pk.a], d = dirOf(M, face, A), F0 = A.frame || M.frame, AN = A.anchor || M.anchor, fw = F0.w, fh = F0.h,   /* (a clip may have a frame and an anchor of its own: the death, which no other clip's frame holds) */
        s = (opts.scale || 1) * (M.scale || 1) / PX, layers = opts.layers || ['body'];
    var im = H.img[A.sheets.body]; if (!im || !im.complete || !im.naturalWidth) return;
    c.save(); c.translate(x, y); if (dashing && !(dashing === 3 && /^sneak/.test(pk.a))) c.scale(dashing === 2 ? 1.3 : dashing === 3 ? 1.03 : 1.1, dashing === 2 ? 0.7 : dashing === 3 ? 0.9 : 0.92);   /* (3: sneaking, a little crouched where the set has no sneak clip; Colin, AD's clips crouch for themselves) */
    c.imageSmoothingEnabled = true; c.imageSmoothingQuality = 'high';
    var lit = opts.lit || null, mixW = pk.w > 0.03 && pk.w < 0.97 && opts.blend !== false && blends(pk.a, A) && !A.rects;
    if (pk.w >= 0.97) pk = { a: pk.a, f: pk.f2 };                                                   // all but the next frame already
    var pb = pieceOf(H, A, pk.a, 'body', d, pk.f, DP), bx0 = (pb.ox - AN.x) * s, by0 = (pb.oy - AN.y) * s;
    if (pb.w && opts.shadow !== false && !P.dead) cast(c, H, im, A.sheets.body, opts.shadowHue, pb.sx, pb.sy, pb.w, pb.h, bx0, by0, pb.w * s, pb.h * s, lit && lit.cast);
    if (pb.w) litUnder(c, H, im, A.sheets.body, lit, pb.sx, pb.sy, pb.w, pb.h, bx0, by0, pb.w * s, pb.h * s);
    for (var i = 0; i < layers.length; i++) {                     // a layer is a name, or { layer, tint } for a recoloured one
      var L = layers[i], ln = typeof L === 'string' ? L : L.layer, file = A.sheets[ln]; if (!file) continue;
      var li = H.img[file]; if (!li || !li.complete || !li.naturalWidth) continue;
      var mulL = typeof L !== 'string' && L.tint && L.mul, src = typeof L === 'string' || !L.tint || mulL ? li : tinted(H, li, file, L.tint);
      var lp = pieceOf(H, A, pk.a, ln, d, pk.f, LP), lw = lp.w, lh = lp.h, dx = (lp.ox - AN.x) * s, dy = (lp.oy - AN.y) * s; if (!lw) continue;   /* (the layer's piece of this frame: on the grid, in a box of its own, or cut to its pixels) */
      if (mulL) { var mx = mixW ? mixTo(H, li, lw, lh, d, pk.f, pk.f2, pk.w) : null, mc = mulTo(H, mx || li, mx ? 0 : lp.sx, mx ? 0 : lp.sy, lw, lh, L.tint); c.drawImage(mc || mx || li, mc || mx ? 0 : lp.sx, mc || mx ? 0 : lp.sy, lw, lh, dx, dy, lw * s, lh * s); }   /* (a colour multiplied in, a frame at a time: the shield's face) */
      else if (mixW) c.drawImage(mixTo(H, src, lw, lh, d, pk.f, pk.f2, pk.w), 0, 0, lw, lh, dx, dy, lw * s, lh * s);
      else c.drawImage(src, lp.sx, lp.sy, lw, lh, dx, dy, lw * s, lh * s);
    }
    if (pb.w) litOver(c, H, im, A.sheets.body, lit, pb.sx, pb.sy, pb.w, pb.h, bx0, by0, pb.w * s, pb.h * s);
    c.restore();
  }
  // once a frame: the one-shot clips the engine's state does not carry (the bow's shot) and the moment of death
  function tick(H, P) {
    if (!H) return;
    if (P.fireT > H.fireT) play(H, 'bow_shoot'); H.fireT = P.fireT;
    if (P.dead && !H.deadT) H.deadT = now(); if (!P.dead) H.deadT = 0;
    var tb = now(), db = Math.min(0.1, Math.max(0, tb - (H.blkAt || tb))); H.blkAt = tb;          // the guard: up in an eighth of a second, down a little slower (pick plays the block clip by it)
    H.blk = Math.max(0, Math.min(1, (H.blk || 0) + (P.guard && !P.dead ? db / 0.12 : -db / 0.16)));
  }
  // the engine's hero: Combat.api.heroSprite draws from the sheet; opts may give scale(), tool(), shadow(), shadowHue, layers()
  function attach(Combat, H, opts) {
    opts = opts || {};
    if (!H) { Combat.api.heroSprite = null; return null; }
    if (H.kit) peopleWarm(H, opts.warmLook ? opts.warmLook() || kitLook(H, null) : kitLook(H, null), ['idle', 'walk', 'run', 'attack1', 'attack2', 'hit', 'block', 'block_wpn', 'bash', 'bash_wpn', 'chop', 'mine', 'death']);   // the first look's sheets asked for at once (the bash clips with them, 2026-10-23: a bash is over in 0.3 s, too short to wait for a sheet)
    Combat.api.heroSprite = function (c, x, y, face, an, dashing) {
      var P = Combat.dbg().P; tick(H, P);
      var o = { scale: opts.scale ? opts.scale() : 1, shadow: opts.shadow ? opts.shadow() : true, shadowDy: opts.shadowDy ? opts.shadowDy() : 0, shadowHue: opts.shadowHue, lit: opts.lit ? opts.lit(P) : null, layers: opts.layers ? opts.layers(face) : null, stepData: Combat.api.stepData, tool: opts.tool, walkClip: opts.walkClip ? opts.walkClip() : null, carry: opts.carry };
      if (H.kit) { drawKit(c, H, x, y, face, an, dashing && !(P.leap && P.roll && P.roll.t > 0 && H.meta.anims.leap) && !(P.slide && P.roll && P.roll.t > 0 && H.meta.anims.slide), P, o, (opts.look && opts.look(face)) || kitLook(H, o.layers)); return; }   /* (no dash squash over the leap clip) */
      draw(c, H, x, y, face, an, dashing, P, o);
    };
    return H;
  }
  /* The beasts (2026-10-11, the animals as Blender models: boar, deer, wolf). One sheet set per kind, shared by every animal of it;
     what one animal is doing is kept on the enemy itself (e._bs). The clip comes from the engine's state: death by the time since
     it fell, the windup and the lunge (looped for a charge, or spread over the state's length for a leap), the hit while the flash
     is fresh, and otherwise idle, walk or run by how fast it is really moving. The heading eases round as the drawn creatures' did.
     opts: scale, shadow, shadowHue, windupLoop, attackLoop; clip and clipK (a clip the page asks for and how far through it: the
     troll shielding its eyes), tint { color, a } (laid over the frame: the troll turned to stone), deadFor (how long it lies). Returns false while the sheets are still loading (the page then draws
     the old creature). A sheet's marked points (a wolf's eyes) are left on e.eyes, about (e.x, e.y * K), for the night glow. */
  function ready(H) { var A = H && H.meta.anims.idle; return !!(A && (H.src ? imgOf(H, A.sheets.body) : (H.img[A.sheets.body] && H.img[A.sheets.body].complete && H.img[A.sheets.body].naturalWidth))); }
  function beast(c, H, e, K, opts) {
    if (!ready(H)) return false; opts = opts || {};
    var M = H.meta, A = M.anims, t = now(), st = e._bs || (e._bs = { x: e.x, y: e.y, t: t, spd: 0, face: null }), dt = t - st.t;
    if (dt > 0.004) { var sp = Math.hypot(e.x - st.x, e.y - st.y) / dt; st.spd += (sp - st.spd) * Math.min(1, dt * 8); st.x = e.x; st.y = e.y; st.t = t; }
    var dd = odo(e, e.x, e.y, nsOf(M.elev));   /* (the ground walked as the sheet sees it, for a clip with a stride) */
    var a = e.face || 0; if (st.face == null) st.face = a; var dA = Math.atan2(Math.sin(a - st.face), Math.cos(a - st.face)); st.face += Math.max(-0.22, Math.min(0.22, dA));
    var nm, f, k = e.dur ? Math.max(0, Math.min(0.999, e.t / e.dur)) : 0, ph = t + (e.seed || 0), loopN = null, mixB = null;
    var lie = opts.deadFor || 1.5;
    if (e.dead && !A.death && opts.deathClip && A[opts.deathClip]) { e.deadFor = lie; nm = opts.deathClip; f = Math.min(A[nm].frames - 1, Math.floor(e.deadT / (lie * 0.6) * A[nm].frames)); }   // a creature with no death of its own (the bysen folds into his stump)
    else if (e.dead && A.death) { e.deadFor = lie; nm = 'death'; f = opts.deadFor ? Math.min(A.death.frames - 1, Math.floor(e.deadT / (Math.min(lie, 2.5) * 0.6) * A.death.frames)) : Math.min(A.death.frames - 1, Math.floor(e.deadT * A.death.fps)); }
    else if (opts.clip && A[opts.clip]) { nm = opts.clip; f = opts.clipK != null ? frameAt(A[nm], Math.max(0, Math.min(0.999, opts.clipK))) : loopFrame(A[nm], ph); }
    else if (e.state === 'windup' && A.windup) { nm = 'windup'; f = opts.windupLoop ? loopFrame(A.windup, ph) : frameAt(A.windup, k); }
    else if (e.state === 'lunge' && A.attack) { nm = 'attack'; f = opts.attackLoop ? loopFrame(A.attack, ph) : frameAt(A.attack, k); }
    else if ((e.state === 'windup' || e.state === 'lunge') && A.butt) { nm = 'butt'; f = frameAt(A.butt, e.state === 'windup' ? k * 0.5 : 0.5 + k * 0.5); }   // the goat: one clip for the gathering and the shove (the villages' animals, 2026-10-21)
    else if ((e.state === 'stunned' || e.flash > 0.3) && A.hit) { nm = 'hit'; f = e.state === 'stunned' ? loopFrame(A.hit, ph * 0.5) : frameAt(A.hit, 1 - e.flash); }
    else {                                                           // the gait by the real speed, with a little hold so it does not flicker at the edge
      st.run = st.run ? st.spd > 28 : st.spd > 40; st.walk = st.walk ? st.spd > 3 : st.spd > 7;
      nm = st.run && A.run ? 'run' : st.walk && A.walk ? 'walk' : (opts.idleClip && A[opts.idleClip] ? opts.idleClip : 'idle'); if (A[nm].stride > 0) f = strideFrame(A[nm], dd, opts.scale); else { f = loopFrame(A[nm], ph); loopN = nm; }   /* (idleClip: what the page says it does standing still: graze, peck) */
    }
    if (opts.clip && A[opts.clip] && opts.clipK == null) loopN = nm;
    if (loopN && opts.blend !== false && blends(nm, A[nm])) { var lp = loopAt(A[nm], ph); f = lp.f; if (lp.w >= 0.97) f = lp.f2; else if (lp.w > 0.03) mixB = lp; }   // a slow loop: between two frames
    if (H.src && !imgOf(H, A[nm].sheets.body)) { nm = 'idle'; f = loopFrame(A.idle, ph); mixB = null; }   // this clip's sheet is still on its way: the idle, which is there
    var An = A[nm], d = dirOf(M, st.face, An), F0 = An.frame || M.frame, AN = An.anchor || M.anchor, fw = F0.w, fh = F0.h, s = (opts.scale || 1) * (M.scale || 1) / PX, file = An.sheets.body, im = H.src ? imgOf(H, file) : H.img[file];
    if (!im || !im.complete || !im.naturalWidth) return false;
    var p = pieceOf(H, An, nm, 'body', d, f, BP); if (An.rects) mixB = null; if (!p.w) return true;   /* (a packed clip: the frame's own piece; an empty frame draws nothing) */
    var sx = p.sx, sy = p.sy, pw = p.w, ph = p.h, dx0 = (p.ox - AN.x) * s, dy0 = (p.oy - AN.y) * s, dw0 = pw * s, dh0 = ph * s;
    c.save(); c.translate(e.x, e.y * K); c.imageSmoothingEnabled = true; c.imageSmoothingQuality = 'high';
    if (e.dead) c.globalAlpha = Math.max(0, Math.min(1, (lie - e.deadT) / 0.4));
    if (opts.shadow !== false && !e.dead) cast(c, H, im, file, opts.shadowHue, sx, sy, pw, ph, dx0, dy0 + (opts.shadowDy || 0), dw0, dh0, opts.lit && opts.lit.cast);   /* (shadowDy: the shadow kept on the ground under a body in the air, the Long leap) */
    litUnder(c, H, im, file, opts.lit, sx, sy, pw, ph, dx0, dy0, dw0, dh0);
    if (mixB) c.drawImage(mixTo(H, im, fw, fh, d, mixB.f, mixB.f2, mixB.w), 0, 0, fw, fh, -AN.x * s, -AN.y * s, fw * s, fh * s);
    else c.drawImage(im, sx, sy, pw, ph, dx0, dy0, dw0, dh0);
    litOver(c, H, im, file, opts.lit, sx, sy, pw, ph, dx0, dy0, dw0, dh0);
    if (opts.tint) { var ga = c.globalAlpha; c.globalAlpha = ga * opts.tint.a; c.drawImage(tinted(H, im, file, opts.tint.color), sx, sy, pw, ph, dx0, dy0, dw0, dh0); c.globalAlpha = ga; }
    if (e.flash > 0.02 && !e.dead) { c.globalAlpha = Math.min(1, e.flash) * 0.75; c.drawImage(tinted(H, im, file, '#ffffff'), sx, sy, pw, ph, dx0, dy0, dw0, dh0); }
    c.restore();
    if (An.hands) { var rows = An.hands[(An.dirs || M.dirs)[d]], row = rows && rows[f]; if (row && row.length) e.eyes = row.map(function (h) { return [(h[0] - AN.x) * s, (h[1] - AN.y) * s]; }); }
    return true;
  }
  function drawDead(c, H, x, y, face, an, P, opts) { if (H) { tick(H, P); if (H.kit) drawKit(c, H, x, y, face, an, false, P, opts || {}, (opts && opts.look) || kitLook(H, null)); else draw(c, H, x, y, face, an, false, P, opts || {}); } }
  /* The kit's starter look (Robin's picks of 2026-10-20: the undyed cream tunic, the dark trousers, tied-back hair and the short
     beard in red-brown, the plain wooden shield) with what an older page's layers list holds in the hand; a page that knows what
     the hero wears gives its own look (the game's heroLook). */
  var KIT_START = { tunic: '#c9b897', legs: '#5a4a3c', hair: '#9a4b26', shield: '#9a7048' };
  function kitLook(H, layers) {
    var has = function (l) { return H.meta.layers.indexOf(l) >= 0; }, L = [{ l: 'body' }, { l: 'legs', t: KIT_START.legs }, { l: 'tunic', t: KIT_START.tunic }, { l: 'shoes' }, { l: 'belt' }, { l: 'beardA', t: KIT_START.hair }, { l: 'hairA', t: KIT_START.hair }];
    (layers || []).forEach(function (q) {
      var n = typeof q === 'string' ? q : q && q.layer; if (!n || n === 'body' || !has(n)) return;
      if (n === 'shieldFace') L.push({ l: n, t: !q.tint || q.tint === SHIELD_WOOD ? KIT_START.shield : q.tint });
      else if (n === 'shieldMark') L.push({ l: n, t: q.tint || SHIELD_MARK });
      else if (n === 'shieldRim') L.push({ l: n });
      else if (/Metal$/.test(n)) L.push({ l: n, t: (q && q.tint) || '#c4cbd4', metal: 1, hand: 1 });
      else L.push({ l: n, hand: 1 });
    });
    return idOf({ L: L.filter(function (q) { return has(q.l); }), s: 1, sx: 1, sy: 1 });
  }
  // the kit hero drawn: pick() chooses the clip and frame from the engine's state as for the old hero, person() piles the layers
  function drawKit(c, H, x, y, face, an, dashing, P, o, look) {
    if (!look) return; o.layers = look.L.map(function (q) { return q.l; });
    var pk = pick(H, P, an, o); H.last = pk; if (!pk) return; var dead = !!P.dead;
    var ok = person(c, H, look, { clip: pk.a, face: face, f: pk.f, f2: pk.f2, w: pk.w || 0 }, x, y, { scale: o.scale || 1, shadow: o.shadow !== false && !dead, lying: dead && o.shadow !== false ? 1 : 0, shadowHue: o.shadowHue, lit: o.lit, shadowDy: o.shadowDy || 0, sx: dashing === 2 ? 1.3 : dashing ? 1.1 : 1, sy: dashing === 2 ? 0.7 : dashing ? 0.92 : 1 });   /* (2: the Slide drawn low and long where no slide clip is; the kit has Colin, AD's) */
    if (!ok && typeof c.ellipse === 'function') { c.save(); c.fillStyle = 'rgba(20,24,40,0.22)'; c.beginPath(); c.ellipse(x, y, 9, 3.2, 0, 0, 6.283); c.fill(); c.restore(); }   /* while his sheets load: a soft shadow where he stands, never the old drawn figure (the Art Director, 2026-10-20) */
  }
  /* The people (2026-10-12, docs/archive/battle-plan.md rung 0; Robin: Blender the hirdmen and other humans; one body, with layers).
     Everybody is the one sheet set (assets/sprites/people, packed by tools/people.js: a sheet is an atlas, every frame of
     every layer trimmed to its own pixels; rectsOf lays the pieces out again by the packer's own shelf rule): a body, a tunic and trousers in near white that are coloured here, and hair, beards, a hood, a cap, a helmet,
     mail, a cloak, a dress, a shield and the things for the hand as layers. A LOOK is a short list of layers and colours
     (lookOf turns the figure specs the game already rolls into one), so thirty different people cost thirty short lists and
     the same sheets. A person's frame is put together once (the layers in the order they lie for that direction, the
     colours multiplied in) and kept in a small store of finished frames, so a crowd standing about is one picture a head
     a frame; the oldest are forgotten. The sheets are fetched when a look first asks for them (loadLazy).
       person(c, H, look, st, x, y, opts): st = { clip, face, and k (0..1 through the clip) or t (a clock for a loop) };
         opts: scale, sx, sy, alpha, shadow, shadowHue, lit, flash, tint, blend. False while the sheets it needs are
         still loading (the page draws the old figure meanwhile). */
  /* The cast (2026-10-21, the Art Editor's clean-up with the Art Director, Robin's yes): every figure set by group with the name
     the editors show and whether the game spawns it (game) and in which chapter (ch); one table for the models scene, the editors
     and the studio's viewer. The väsen's names are the Lore Director's canon. The things in the hand and the worn icons are no
     figures and stay out. */
  var CAST = [
    /* the chapters as stages of progression (Robin, 2026-10-26): 0 the starter island, 1 the big island and its first village, 2 the next band (the trolls in the north); the bear and the moose saved for later */
    { id: 'hero-kit', name: 'The hero', group: 'The hero', game: true, ch: 0 },
    { id: 'people', name: 'People', group: 'People', game: true, ch: 1 },
    { id: 'boar', name: 'Wild boar', group: 'Beasts', game: true, ch: 0 }, { id: 'deer', name: 'Deer', group: 'Beasts', game: true, ch: 0 },
    { id: 'wolf', name: 'Wolf', group: 'Beasts', game: true, ch: 1 }, { id: 'snake', name: 'Adder', group: 'Beasts', game: true, ch: 1 },
    { id: 'bear', name: 'Bear', group: 'Beasts' }, { id: 'bearOld', name: 'The Old Man', group: 'Beasts', game: true, ch: 1 }, { id: 'moose', name: 'Moose', group: 'Beasts' },   /* (the Old Man: chapter 1's named old bear; he had no entry and showed as bearOld under Compare, 2026-11-15) */
    { id: 'hen', name: 'Hen', group: 'Farm animals', game: true, ch: 1 }, { id: 'goat', name: 'Goat', group: 'Farm animals', game: true, ch: 1 },
    { id: 'sheep', name: 'Sheep', group: 'Farm animals', game: true, ch: 1 }, { id: 'cow', name: 'Cow', group: 'Farm animals', game: true, ch: 1 },
    { id: 'troll_boulder', name: 'Mountain troll', group: 'Trolls', game: true, ch: 2 }, { id: 'troll_unge', name: 'H\u00e5rungen', group: 'Trolls', game: true, ch: 2 },
    { id: 'tusse_far', name: 'House troll, the father', group: 'Trolls', game: true, ch: 2 }, { id: 'tusse_mor', name: 'House troll, the mother', group: 'Trolls', game: true, ch: 2 }, { id: 'tusse_gammel', name: 'House troll, the old one', group: 'Trolls', game: true, ch: 2 },   /* (the tussar, Colin, AD, 2026-11-30: in the north scene only) */
    { id: 'troll_mor', name: 'Trollmor', group: 'Trolls' }, { id: 'troll_forest', name: 'Forest troll', group: 'Trolls' },
    { id: 'troll_maw', name: 'The Gape', group: 'Trolls' }, { id: 'troll_three', name: 'Three-headed troll', group: 'Trolls' },
    { id: 'bysen', name: 'Bysen', group: 'V\u00e4sen' }, { id: 'huldra', name: 'Huldra', group: 'V\u00e4sen' },
    { id: 'nacken', name: 'N\u00e4cken', group: 'V\u00e4sen' }, { id: 'draugr', name: 'Draugr', group: 'V\u00e4sen' }
  ], GROUPS = ['The hero', 'People', 'Beasts', 'Farm animals', 'Trolls', 'V\u00e4sen', 'Backup', 'Compare'], NOT_FIGURES = { items: 1, worn: 1 };
  function castOf(SP, id) {                // a set's entry: the table's, else what an override entry says (label, group), else its id under Compare
    var set = SP && SP[id], i; for (i = 0; i < CAST.length; i++) if (CAST[i].id === id) { var c = CAST[i]; return set && (set.label || set.group) ? { id: id, name: set.label || c.name, group: set.group || c.group, game: c.game, ch: c.ch } : c; }
    return { id: id, name: (set && set.label) || id, group: (set && set.group) || 'Compare' };
  }
  function castStatus(c) { return c.group === 'Backup' ? 'backup' : c.group === 'Compare' ? 'to compare' : c.game ? 'in the game, chapter ' + c.ch : 'waiting' + (c.ch ? ': chapter ' + c.ch : ', its chapter open'); }
  function castList(SP) {                  // every figure set there is, in the table's order, then the rest under Compare
    var out = [], seen = {}; CAST.forEach(function (c) { if (SP && SP[c.id]) { out.push(castOf(SP, c.id)); seen[c.id] = 1; } });
    Object.keys(SP || {}).forEach(function (id) { if (!seen[id] && !NOT_FIGURES[id]) out.push(castOf(SP, id)); });
    return out;
  }
  /* the studio's viewer lays its sheets over the game's (window.__SPRITES_OVERRIDE__, injected before the page's scripts): the same
     shape as the game's table, { set: { meta, images, label?, group? } }; a set of the game's name stands in for it, a new one is
     added (the studio's "<name>.game" for the game's own copy, group "compare") */
  function withOverride(SP, over) { if (!over || typeof over !== 'object') return SP || {}; var out = {}, k; for (k in SP || {}) out[k] = SP[k]; for (k in over) out[k] = over[k]; return out; }
  function loadLazy(SP, name) { var set = SP && SP[name]; if (!set) return null; return { name: name, meta: set.meta, img: {}, src: set.images, sil: {}, lazy: true, ubox: {}, rc: {} }; }
  function b64(s) { var i, a; if (typeof atob === 'function') { var bin = atob(s); a = new Uint8Array(bin.length); for (i = 0; i < bin.length; i++) a[i] = bin.charCodeAt(i); return a; } return new Uint8Array(Buffer.from(s, 'base64')); }
  // where every frame's piece lies: six numbers a frame (its place in the sheet, its size, its place in the frame), a row of directions after another
  function rectsOf(H, A, clip, layer) {
    var key = clip + '|' + layer, R = H.rc[key]; if (R) return R;
    var s = A.rects && A.rects[layer]; if (!s) return null;
    var u = b64(s), two = A.rectBytes === 2, n = two ? u.length >> 3 : u.length >> 2, out = new Int16Array(n * 6), x = 0, y = 0, sh = 0, MAXW = H.meta.shelf || 1024, i, w, h, ox, oy, b;   /* (two bytes a number, little-endian, where a clip's own frame is over 255 px: the kit's thrust, 2026-10-20) */
    for (i = 0; i < n; i++) { if (two) { b = i * 8; w = u[b] | (u[b + 1] << 8); h = u[b + 2] | (u[b + 3] << 8); ox = u[b + 4] | (u[b + 5] << 8); oy = u[b + 6] | (u[b + 7] << 8); } else { w = u[i * 4]; h = u[i * 4 + 1]; ox = u[i * 4 + 2]; oy = u[i * 4 + 3]; } if (w && x + w > MAXW && x > 0) { x = 0; y += sh; sh = 0; } out[i * 6] = x; out[i * 6 + 1] = y; out[i * 6 + 2] = w; out[i * 6 + 3] = h; out[i * 6 + 4] = ox; out[i * 6 + 5] = oy; if (w) { x += w; if (h > sh) sh = h; } }
    return (H.rc[key] = out);
  }
  /* where a frame's picture lies in its sheet (2026-10-21, the per-frame packer: tools/framepack.js): for a packed clip its piece
     (rectsOf: its place in the sheet, its size, its corner in the frame; w 0 for an empty frame), else the whole box on the grid
     (a layer in a box of its own at its corner). Into `o`, so a frame's drawing makes no garbage. */
  function pieceOf(H, A, clip, layer, d, f, o) {
    o = o || {};
    if (A.rects && A.rects[layer]) { if (!H.rc) H.rc = {}; var R = rectsOf(H, A, clip, layer), i = (d * A.frames + f) * 6; if (!R) { o.w = 0; return o; } o.sx = R[i]; o.sy = R[i + 1]; o.w = R[i + 2]; o.h = R[i + 3]; o.ox = R[i + 4]; o.oy = R[i + 5]; return o; }
    var F0 = A.frame || H.meta.frame, LB = A.boxes && A.boxes[layer], lw = LB ? LB[2] : F0.w, lh = LB ? LB[3] : F0.h;
    o.sx = f * lw; o.sy = d * lh; o.w = lw; o.h = lh; o.ox = LB ? LB[0] : 0; o.oy = LB ? LB[1] : 0; return o;
  }
  var BP = {}, DP = {}, LP = {};
  function imgOf(H, file) { var im = H.img[file]; if (!im && H.src && H.src[file] && typeof Image !== 'undefined') { im = new Image(); im.src = H.src[file]; H.img[file] = im; if (im.decode) im.decode().catch(function () {}); } return im && im.complete && im.naturalWidth ? im : null; }   /* (a sheet asked for is decoded off the frame as it arrives, 2026-10-20: the first draw of a big sheet was a spike) */
  function warm(H) { var n = 0, f; if (!H || !H.src) return 0; for (f in H.src) { if (!H.img[f]) n++; imgOf(H, f); } return n; }   // a lazy set's every sheet asked for (a beast coming near)
  function unload(H) { if (!H || !H.lazy) return; H.img = {}; H.sil = {}; if (H.rc) H.rc = {}; }   // a lazy set let go (no beast of it near for a while): its sheets, silhouettes and tints
  function trim(H, keep, after) {        /* the sheets of clips not drawn for `after` seconds let go (the hero's kit and the people, 2026-10-21: what he holds and does warms its clips as he goes, so the resident set is what the last minutes used); keep: clips never let go. Returns how many sheets went. */
    if (!H || !H.lazy || !H.use) return 0; var t = now(), A = H.meta.anims, n = 0, cl, f, k;
    for (cl in A) { if (keep.indexOf(cl) >= 0) continue; var u = H.use[cl]; if (u == null || t - u < after) continue; var sh = A[cl].sheets || {}; for (f in sh) if (H.img[sh[f]]) { delete H.img[sh[f]]; n++; } H.use[cl] = null; }
    if (n) { H.sil = {}; if (H.rc) H.rc = {}; if (H.ubox) H.ubox = {}; }
    return n;
  }
  function sheetBytes(H) { var b = 0, f; if (!H || !H.img) return 0; for (f in H.img) { var im = H.img[f]; if (im && (im.naturalWidth || im.width)) b += (im.naturalWidth || im.width) * (im.naturalHeight || im.height) * 4; } return b; }   // what a set's loaded sheets take decoded
  function loaded(H) { var n = 0, f; if (H) for (f in H.img) n++; return n; }
  var HAIRS = { 0: 'hairA', 1: 'hairA', 2: 'hairB', 3: 'hairB', 4: 'hairC', 5: null, 6: 'hairC', 7: 'hairB', 8: 'hairB' }, BEARDS = { 0: null, 1: 'beardA', 2: 'beardA', 3: 'beardB', 4: null }, HATS = { 0: null, 1: 'hood', 2: 'cap', 3: 'helm', 4: 'cap', 5: null };
  function idOf(look) { look.id = look.L.map(function (q) { return q.l + (q.t || ''); }).join(','); return look; }
  // spec: a figure spec (hair, beard, hat, clothes, scale, bodyW, legL and col, as lib.folkSpec and Hird.figureSpec give them);
  // x: { mail, helm, shield (its paint), cloak (a colour: everybody of one band wears it), hand: { kind, tint } }
  function lookOf(spec, x) {
    x = x || {}; spec = spec || {}; if (x.hallveig) return idOf({ L: [{ l: 'body' }, { l: 'legs', t: '#3e3630' }, { l: 'hallveig' }], s: 1, sx: 1, sy: 1 });   /* Hallveig, the village's gydja (Colin, AD's layer, 2026-11-24): the body, dark legs and her own layer, baked on every clip of the set */ if (x.eadric) return idOf({ L: [{ l: 'body' }, { l: 'legs', t: '#3e3630' }, { l: 'eadric' }], s: 1, sx: 1, sy: 1 });   /* Eadric the copper-man (Colin, AD's layer, 2026-11-10): the body, dark trousers and his own layer, which holds his head, his long blue tunic and the shop on his back */
    var col = spec.col || {}, L = [{ l: 'body' }, { l: 'legs', t: col.pants || '#4a4038' }, { l: 'tunic', t: col.coat || '#6b7d8a' }];
    var hat = x.helm ? 'helm' : HATS[spec.hat || 0], hair = HAIRS[spec.hair == null ? 0 : spec.hair], beard = BEARDS[spec.beard || 0];
    if (hat === 'hood') hair = null;                                 // a hood is over everything
    if (spec.clothes === 3 && !x.mail && !beard) L.push({ l: 'dress', t: col.dress || '#8a4a4a' });   // the apron dress (the looks are rolled apart: never on a bearded man)
    if (x.mail) L.push({ l: 'mail' });
    if (x.apron) L.push({ l: 'apron', t: x.apron === true ? '#e8dcc0' : x.apron });   // the villagers' step 5B (2026-10-21): the apron over the tunic or the dress, coloured by the role (linen, or the smith's leather)
    if (x.kerchief && hat !== 'helm') { L.push({ l: 'kerchief', t: x.kerchief === true ? '#e8dcc0' : x.kerchief }); hat = null; }   // a woman's head cloth: under no hat
    if (x.strawHat && !hat && !x.kerchief) hat = 'strawHat';   // the fields' and the fishing hamlet's hat
    if (x.cloak || spec.clothes === 2) L.push({ l: 'cloak', t: x.cloak || col.cloak || '#7a3b3b' });
    if (beard) L.push({ l: beard, t: col.hair || '#5a3a28' });
    if (hair) L.push({ l: hair, t: col.hair || '#5a3a28' });
    if (hat) L.push(hat === 'hood' ? { l: 'hood', t: x.cloak || col.cloak || '#6b4a2e' } : { l: hat });
    if (x.shield) { L.push({ l: 'shieldRim' }); L.push({ l: 'shieldFace', t: x.shield }); }
    var dwarf = spec.legL != null && spec.legL < 0.8;              // a dwarf's spec: the same man made short and broad (nobody in the game is one since 2026-10-16)
    var look = { L: L, s: Math.max(0.62, Math.min(1.12, (spec.scale || 0.8) / 0.8)) * (dwarf ? 0.8 : 1), sx: dwarf ? 1.24 : Math.max(0.9, Math.min(1.2, spec.bodyW || 1)), sy: 1 };
    idOf(look); return x.hand ? withHand(look, x.hand) : look;
  }
  function withLayers(look, list) {          // the same person with a cut-scene's hand things drawn last (the horn, the torch, the bowl and twigs, the ring); kept, as withHand's
    var arr = typeof list === 'string' ? [list] : list, key = 'w:' + arr.join('+'), hit = look._h && look._h[key]; if (hit) return hit;
    var L = look.L.filter(function (q) { return !q.hand; }); arr.forEach(function (l) { L.push({ l: l, hand: 1 }); });
    var o = idOf({ L: L, s: look.s, sx: look.sx, sy: look.sy }); (look._h || (look._h = {}))[key] = o; o._h = look._h; return o;
  }
  function withHand(look, hand) {            // the same person with another thing in the hand (or none); kept, so asking every frame costs nothing
    var key = hand && hand.kind ? hand.kind + (hand.tint || '') : '', hit = look._h && look._h[key]; if (hit) return hit;
    var L = look.L.filter(function (q) { return !q.hand; });
    if (hand && hand.kind) { L.push({ l: hand.kind + 'Wood', hand: 1 }); L.push({ l: hand.kind + 'Metal', t: hand.tint || null, metal: 1, hand: 1 }); }
    var o = idOf({ L: L, s: look.s, sx: look.sx, sy: look.sy }); (look._h || (look._h = {}))[key] = o; o._h = look._h; return o;
  }
  var RANK = { body: 0, shoes: 0.5, boots: 0.5, underwear: 0.6, legs: 1, shortsRag: 1, shirt: 1.9, shirtRag: 1.9, tunic: 2, belt: 2.5, dress: 3, apron: 3.5, coat: 4, eadric: 4, mail: 4.1, cloak: 5, kerchief: 7.5, strawHat: 8, brooch: 5.1, armring: 5.2, beardA: 6, beardB: 6, hairA: 7, hairB: 7, hairC: 7, hairHatA: 7, hairHatB: 7, hairHatC: 7, hood: 8, cap: 8, helm: 8, capA: 8, capB: 8, capC: 8, helmA: 8, helmB: 8, helmC: 8, hoodA: 8, hoodB: 8, hoodC: 8, shieldRim: 9, shieldFace: 9.1, shieldMark: 9.2 };
  // Where a layer lies in the pile. The body hides what is behind it already (every layer was rendered with the body held
  // out); this is only about a layer against another: an arm on the far side carries its shield or weapon under the
  // cloak and the mail, an arm on the near side over them. dirs: s sw w nw n ne e se.
  function rankOf(q, d) {
    var r = RANK[q.l];
    if (q.l === 'carryLog') return d >= 2 && d <= 4 ? -1 : 11;   /* the log on his right shoulder: behind him when he faces west, north-west or north (Colin, AD, 2026-11-10) */
    if (q.hand) { var left = q.l.charAt(0) === 'b' && q.l.charAt(1) === 'o'; return (left ? d <= 3 : d === 0 || d >= 5) ? 11 : 3.5; }      // the bow is in the left hand; the far side under the armour and the cloak, over the tunic and the dress (2026-10-20)
    if (r == null) return 11;
    if (r >= 9) return d <= 3 ? r : 3.6 + (r - 9);
    return r;
  }
  var PC = { map: new Map(), max: 1400, pool: {}, made: 0 };   /* (700 until 2026-11-30: thirty people standing about, each in a look of his own, are 960 poses of the idle clip alone, so every pose was let go before it came round again and made anew, four a frame for ever; a pose is 55 kB) */
  function cvOf(w, h) { var k = w + 'x' + h, a = PC.pool[k], cv2 = a && a.length ? a.pop() : null; if (!cv2) { cv2 = document.createElement('canvas'); cv2.width = w; cv2.height = h; } else cv2.getContext('2d').clearRect(0, 0, w, h); return cv2; }
  function scratch(name, w, h) { var cv2 = PC[name]; if (!cv2) { cv2 = PC[name] = document.createElement('canvas'); cv2.width = 8; cv2.height = 8; } if (cv2.width < w || cv2.height < h) { cv2.width = Math.max(cv2.width, w); cv2.height = Math.max(cv2.height, h); } return cv2; }
  function personFrame(H, look, clip, d, f) {
    var key = look.id + '|' + clip + '|' + d + '|' + f, e = PC.map.get(key);
    if (e) { PC.map.delete(key); PC.map.set(key, e); return e; }
    var A = H.meta.anims[clip]; if (!A || !A.rects) return null;
    var uk = look.id + '|' + clip + '|' + d, U = H.ubox[uk], i, j, q, R, im, n = A.frames, o;
    if (!U) {                                                        // the box this look needs for this clip seen from this side: every layer's pieces over every frame
      var x0 = 1e9, y0 = 1e9, x1 = -1, y1 = -1;
      for (i = 0; i < look.L.length; i++) { R = rectsOf(H, A, clip, look.L[i].l); if (!R) continue; for (j = 0; j < n; j++) { o = (d * n + j) * 6; if (!R[o + 2]) continue; x0 = Math.min(x0, R[o + 4]); y0 = Math.min(y0, R[o + 5]); x1 = Math.max(x1, R[o + 4] + R[o + 2]); y1 = Math.max(y1, R[o + 5] + R[o + 3]); } }
      if (x1 < 0) return null; U = H.ubox[uk] = { x: x0, y: y0, w: x1 - x0, h: y1 - y0 };
    }
    var ord = [], ok = true;
    for (i = 0; i < look.L.length; i++) { q = look.L[i]; if (!A.sheets[q.l]) continue; if (!imgOf(H, A.sheets[q.l])) ok = false; ord.push({ z: q, r: rankOf(q, A.dirs ? Math.round(d * 8 / A.dirs.length) % 8 : d) + i * 0.001 }); }   /* (a clip with facings of its own: the pile's order from the nearest of the eight) */
    if (!ok) return null;                                            // still loading (every sheet has been asked for now): nothing is kept
    ord.sort(function (m, k) { return m.r - k.r; });
    var cv2 = cvOf(U.w, U.h), g = cv2.getContext('2d');
    for (i = 0; i < ord.length; i++) {
      q = ord[i].z; R = rectsOf(H, A, clip, q.l); o = (d * n + f) * 6; var w = R[o + 2], h = R[o + 3]; if (!w) continue;
      im = H.img[A.sheets[q.l]]; var sx = R[o], sy = R[o + 1], dx = R[o + 4] - U.x, dy = R[o + 5] - U.y;
      if (!q.t) { g.drawImage(im, sx, sy, w, h, dx, dy, w, h); continue; }
      var sc = scratch('scratch', w, h), tg = sc.getContext('2d');                                             // the colour: multiplied into cloth, hair and paint; laid over metal as on the things the hero holds
      tg.globalCompositeOperation = 'source-over'; tg.globalAlpha = 1; tg.clearRect(0, 0, w, h); tg.drawImage(im, sx, sy, w, h, 0, 0, w, h);
      if (q.metal) { tg.globalCompositeOperation = 'source-atop'; tg.globalAlpha = 0.6; tg.fillStyle = q.t; tg.fillRect(0, 0, w, h); tg.globalCompositeOperation = 'multiply'; tg.globalAlpha = 0.35; tg.drawImage(im, sx, sy, w, h, 0, 0, w, h); }
      else { tg.globalCompositeOperation = 'multiply'; tg.fillStyle = q.t; tg.fillRect(0, 0, w, h); tg.globalCompositeOperation = 'destination-in'; tg.drawImage(im, sx, sy, w, h, 0, 0, w, h); }
      tg.globalCompositeOperation = 'source-over'; tg.globalAlpha = 1;
      g.drawImage(sc, 0, 0, w, h, dx, dy, w, h);
    }
    e = { cv: cv2, x: U.x, y: U.y, w: U.w, h: U.h, sil: null }; PC.map.set(key, e); PC.made++;
    if (PC.map.size > PC.max) { var old = PC.map.keys().next().value, oe = PC.map.get(old); PC.map.delete(old); var pk = oe.w + 'x' + oe.h; (PC.pool[pk] || (PC.pool[pk] = [])).push(oe.cv); }
    return e;
  }
  function silP(e, hue) {                    // the frame's shape, dark, at half size: for the shadow it throws
    if (e.sil) return e.sil; var w = Math.ceil(e.w / 2), h = Math.ceil(e.h / 2), cv2 = document.createElement('canvas'); cv2.width = w; cv2.height = h; var g = cv2.getContext('2d');
    g.drawImage(e.cv, 0, 0, e.w, e.h, 0, 0, w, h); g.globalCompositeOperation = 'source-in'; g.fillStyle = 'hsl(' + (hue || 222) + ',40%,8%)'; g.fillRect(0, 0, w, h); e.sil = cv2; return cv2;
  }
  function silCol(e, col) {                  // the same shape in a colour (the side a fire lights or does not, a flash, a tint): made when asked for, in one shared sheet
    var s0 = silP(e), sc = scratch('mix2', s0.width, s0.height), g = sc.getContext('2d'); g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1; g.clearRect(0, 0, sc.width, sc.height); g.drawImage(s0, 0, 0); g.globalCompositeOperation = 'source-in'; g.fillStyle = col; g.fillRect(0, 0, s0.width, s0.height); g.globalCompositeOperation = 'source-over'; return sc;
  }
  function person(c, H, look, st, x, y, opts) {
    opts = opts || {}; var M = H.meta, clip = M.anims[st.clip] ? st.clip : 'idle', A = M.anims[clip]; if (!A) return false;
    if (H.lazy) { if (!H.use) H.use = {}; H.use[clip] = now(); }
    var d = dirOf(M, st.face || 0, A), f, f2 = -1, w = 0;
    if (st.f != null) { f = Math.max(0, Math.min(A.frames - 1, st.f)); if (st.f2 != null && opts.blend !== false && blends(clip, A)) { if (st.w >= 0.97) f = st.f2; else if (st.w > 0.03) { f2 = st.f2; w = st.w; } } }   /* (the kit hero: pick() gives the frame) */
    else if (st.k != null) f = frameAt(A, Math.max(0, Math.min(0.999, st.k)));
    else if (A.stride > 0 && st.d != null) f = strideFrame(A, st.d, (look.s || 1) * (opts.scale || 1));   /* (feet locked to the ground: st.d, the ground he has walked) */
    else { var lp = loopAt(A, st.t || 0); f = lp.f; if (opts.blend !== false && blends(clip, A)) { if (lp.w >= 0.97) f = lp.f2; else if (lp.w > 0.03) { f2 = lp.f2; w = lp.w; } } }
    var e = personFrame(H, look, clip, d, f);
    if (!e && clip !== 'idle' && M.anims.idle) { clip = 'idle'; A = M.anims.idle; f = loopAt(A, st.t || 0).f; f2 = -1; e = personFrame(H, look, clip, d, f); }   // the sheets of this clip are still on their way: he stands as he stood
    if (!e) return false;
    var AN = A.anchor || M.anchor, s = (opts.scale || 1) * (look.s || 1) / PX, dx = (e.x - AN.x) * s, dy = (e.y - AN.y) * s, dw = e.w * s, dh = e.h * s, lit = opts.lit || null, src = e.cv, hw, hh;
    if (f2 >= 0) { var e2 = personFrame(H, look, clip, d, f2); if (e2) { var mx = scratch('mix', e.w, e.h), mg = mx.getContext('2d'); mg.globalCompositeOperation = 'source-over'; mg.globalAlpha = 1; mg.clearRect(0, 0, mx.width, mx.height); mg.globalAlpha = 1; mg.drawImage(e.cv, 0, 0); mg.globalAlpha = w; mg.drawImage(e2.cv, 0, 0); mg.globalCompositeOperation = 'source-over'; mg.globalAlpha = 1; src = mx; } }
    c.save(); c.translate(x, y); c.scale((look.sx || 1) * (opts.sx || 1), (look.sy || 1) * (opts.sy || 1)); c.imageSmoothingEnabled = true; c.imageSmoothingQuality = 'high';
    if (opts.alpha != null) c.globalAlpha *= opts.alpha;
    var ga = c.globalAlpha;
    if (opts.shadow !== false) {              // the shadow: laid as the props' long shadows lie, or thrown away from a fire
      var sl = silP(e, opts.shadowHue); c.save();
      if (lit && lit.cast) { c.globalAlpha = ga * lit.cast.a; c.transform(1, 0, -lit.cast.kx, -lit.cast.ky, 0, 0); }
      else { c.globalAlpha = ga * 0.3; c.beginPath(); c.rect(-200, -400, 400, 400); c.clip(); c.transform(1, 0, -0.5, -0.14, 0, 0); }
      c.drawImage(sl, 0, 0, sl.width, sl.height, dx, dy, dw, dh); c.restore();
    }
    if (opts.lying > 0) { var sl2 = silP(e, opts.shadowHue); c.globalAlpha = ga * 0.24 * opts.lying; c.drawImage(sl2, 0, 0, sl2.width, sl2.height, dx + 1.4, dy + 1.8, dw, dh); c.globalAlpha = ga; }   /* (a man on the ground: the shadow he lies on, a little down and right of him, where the sun puts it) */
    hw = Math.ceil(e.w / 2); hh = Math.ceil(e.h / 2);
    if (lit && lit.rim) { c.globalAlpha = ga * lit.rim.a; c.drawImage(silCol(e, '#ffb45e'), 0, 0, hw, hh, dx + lit.rim.ox, dy + lit.rim.oy, dw, dh); c.globalAlpha = ga; }
    c.drawImage(src, 0, 0, e.w, e.h, dx, dy, dw, dh);
    if (lit && lit.dark) { c.globalAlpha = ga * lit.dark; c.drawImage(silCol(e, '#060a1c'), 0, 0, hw, hh, dx, dy, dw, dh); c.globalAlpha = ga; }
    else if (lit && lit.warm) { c.globalCompositeOperation = 'lighter'; c.globalAlpha = ga * lit.warm; c.drawImage(silCol(e, '#ff8a2a'), 0, 0, hw, hh, dx, dy, dw, dh); c.globalCompositeOperation = 'source-over'; c.globalAlpha = ga; }
    if (opts.tint) { c.globalAlpha = ga * opts.tint.a; c.drawImage(silCol(e, opts.tint.color), 0, 0, hw, hh, dx, dy, dw, dh); c.globalAlpha = ga; }
    if (opts.flash > 0.02) { c.globalAlpha = ga * Math.min(1, opts.flash) * 0.7; c.drawImage(silCol(e, '#ffffff'), 0, 0, hw, hh, dx, dy, dw, dh); c.globalAlpha = ga; }
    c.restore(); return true;
  }
  /* A fighting man from the people's sheets: the engine's human enemies and the hero's own men (docs/archive/battle-plan.md).
     The clip follows the engine's state as a beast's does: the death by the time since he fell (he lies as long as
     e.deadFor says), getting up again (e.riseT), on his knees (state 'yield'), the blow spread over its windup, strike
     and recovery (e.sw = { wu, ac, rec, clip }, set by the engine when a soldier begins a blow; a plain guard's lunge
     without it), the shield up (e.guard), a flinch, and otherwise idle, walk or run by how fast he is really moving.
     The thing in his hand is e.wpn = { kind, tint }. */
  var BEATS = { attack1: [0.39, 0.6], attack2: [0.3, 0.55], chop: [0.3, 0.62], mine: [0.39, 0.55] };   // where in each clip the weapon is drawn back, and where the blow is over (tools/visual/people.js blows)
  var FIGHT = ['idle', 'walk', 'jog', 'run', 'attack1', 'attack2', 'chop', 'mine', 'hit', 'block'];
  function fighter(c, H, e, K, look, opts) {
    if (!peopleReady(H)) return false; opts = opts || {};
    var A = H.meta.anims, t = now(), st = e._bs || (e._bs = { x: e.x, y: e.y, t: t, spd: 0, face: null, ph: Math.random() * 10, wp: 0 }), dt = t - st.t;
    if (dt > 0.004) { var sp = Math.hypot(e.x - st.x, e.y - st.y) / dt; st.spd += (sp - st.spd) * Math.min(1, dt * 8); st.x = e.x; st.y = e.y; st.t = t; } else dt = 0;
    var a = e.face || 0; if (st.face == null) st.face = a; var dA = Math.atan2(Math.sin(a - st.face), Math.cos(a - st.face)); st.face += Math.max(-0.3, Math.min(0.3, dA));
    if (!st.warm) { st.warm = 1; peopleWarm(H, withHand(look, e.wpn || opts.hand || null), e.bow ? ['idle', 'walk', 'run', 'bow_draw', 'bow_shoot', 'hit'] : FIGHT); peopleWarm(H, withHand(look, null), ['death', 'pickup']); }   // everything a fight will ask of him, asked for now
    var s = { face: st.face, clip: 'idle', t: t + st.ph }, hand = opts.sheathed ? null : (e.wpn || opts.hand || null), sw = e.sw,   /* (sheathed: his weapon is away: a man of yours walking into a place at peace) */
       k = e.dur ? Math.max(0, Math.min(0.999, e.t / e.dur)) : 0, alpha = 1, flash = e.flash || 0;
    if (e.dead || e.down) { var lie = e.deadFor || 1.5; s.clip = 'death'; s.k = Math.min(0.999, (e.deadT || 0) / 0.9); hand = null; if (e.dead) alpha = Math.max(0, Math.min(1, (lie - e.deadT) / 1.2)); flash = 0; }
    else if (e.asleep) { s.clip = 'death'; s.k = 0.999; hand = null; flash = 0; }                    // asleep: he lies as the fallen lie
    else if (e.riseT > 0) { s.clip = 'death'; s.k = Math.max(0, Math.min(0.999, e.riseT / 0.8)); hand = null; }
    else if (e.state === 'yield') { s.clip = 'pickup'; s.k = Math.min(0.42, e.t / 0.6 * 0.42); hand = null; }
    else if (e.state === 'aim') { s.clip = 'bow_draw'; s.k = Math.min(0.999, e.t / Math.max(0.01, e.dur)); }
    else if (e.state === 'loose') { s.clip = 'bow_shoot'; s.k = k; }
    else if (sw && (e.state === 'windup' || e.state === 'lunge' || (e.state === 'recover' && e.swung))) {      // the clip's own beats: the blow lands a little before its middle
      var B = BEATS[sw.clip] || BEATS.attack1, u = Math.min(1, e.t / (e.state === 'windup' ? sw.wu : e.state === 'lunge' ? sw.ac : sw.rec));
      s.clip = sw.clip; s.k = e.state === 'windup' ? B[0] * (1 - (1 - u) * (1 - u)) : e.state === 'lunge' ? B[0] + (B[1] - B[0]) * u : B[1] + (0.995 - B[1]) * u;   // the windup goes quickly to the drawn-back pose and holds it: that is what is read
    }
    else if (!sw && e.state === 'windup') { s.clip = 'attack1'; s.k = 0.39 * (1 - (1 - k) * (1 - k)); }
    else if (!sw && e.state === 'lunge') { s.clip = 'attack1'; s.k = 0.39 + 0.3 * k; }
    else if (e.guard > 0) { s.clip = 'block'; s.k = Math.min(0.999, (e.guardAge || 0) / 0.16); }
    else if (e.state === 'stunned') { s.clip = 'hit'; s.k = 0.42 + 0.14 * Math.sin((e.t || 0) * 6.5); }   // parried: reeling, a sway in the recoil (2026-10-15)
    else if (e.state === 'stagger' || flash > 0.35) { s.clip = 'hit'; s.k = e.state === 'stagger' ? 0.15 + 0.6 * k : Math.min(0.999, (1 - flash) * 0.8); }
    else {
      st.run = st.run ? st.spd > 50 : st.spd > 62; st.walk = st.walk ? st.spd > 3 : st.spd > 7;
      if (A.jog && (st.run || st.walk)) { st.g = gaitClip(A, st.spd, st.g); st.wp += dt; s.clip = st.g; s.t = st.wp; s.d = odo(e, e.x, e.y, nsOf(H.meta.elev)); }   /* (a set with a jog: the gait by the real speed) */
      else if (st.run) { st.wp += dt * Math.max(0.8, Math.min(1.4, st.spd / 100)); s.clip = 'run'; s.t = st.wp; s.d = odo(e, e.x, e.y, nsOf(H.meta.elev)); }
      else if (st.walk) { st.wp += dt * Math.max(0.7, Math.min(1.9, st.spd / 36)); s.clip = 'walk'; s.t = st.wp; s.d = odo(e, e.x, e.y, nsOf(H.meta.elev)); }
      else odo(e, e.x, e.y, nsOf(H.meta.elev));
    }
    if (!A[s.clip]) s.clip = 'idle';
    return person(c, H, withHand(look, hand), s, e.x, e.y * K, { scale: opts.scale, shadow: opts.shadow !== false && !(e.dead || e.down || e.asleep), lying: opts.shadow !== false && (e.dead || e.down || e.asleep) ? s.k : 0, shadowHue: opts.shadowHue, lit: opts.lit, flash: flash, alpha: alpha, tint: opts.tint });
  }
  function peopleReady(H) { if (!H) return false; var A = H.meta.anims.idle; return !!(A && imgOf(H, A.sheets.body)); }
  function peopleStats() { return { kept: PC.map.size, made: PC.made }; }
  function peopleWarm(H, look, clips) { var A = H.meta.anims, n = 0; if (H.lazy && !H.use) H.use = {}; (clips || Object.keys(A)).forEach(function (cl) { if (!A[cl]) return; if (H.use && H.use[cl] == null) H.use[cl] = now();   /* (a warmed clip counts as used now, so one never drawn is let go in its time) */ look.L.forEach(function (q) { var f = A[cl].sheets[q.l]; if (f) { imgOf(H, f); n++; } }); }); return n; }   // ask for a look's sheets ahead of the moment they are needed
  return { isKit: isKit, kitLook: kitLook, drawKit: drawKit, lookId: idOf, KIT_START: KIT_START, loadLazy: loadLazy, warm: warm, unload: unload, trim: trim, sheetBytes: sheetBytes, loaded: loaded, beastReady: ready, lookOf: lookOf, withHand: withHand, withLayers: withLayers, person: person, fighter: fighter, personFrame: personFrame, peopleReady: peopleReady, peopleStats: peopleStats, peopleWarm: peopleWarm, loopAt: loopAt, mixTo: mixTo, blends: blends, PX: PX, load: load, hero: hero, heroName: heroName, scaleOf: scaleOf, dirOf: dirOf, play: play, pick: pick, pieceOf: pieceOf, odo: odo, nsOf: nsOf, odoSpeed: odoSpeed, gaitClip: gaitClip, GAIT: GAIT, strideFrame: strideFrame, CAST: CAST, GROUPS: GROUPS, castOf: castOf, castStatus: castStatus, castList: castList, withOverride: withOverride, draw: draw, tick: tick, attach: attach, drawDead: drawDead, cast: cast, hand: hand, tip: tip, tinted: tinted, tintedMul: tintedMul, shieldInto: shieldInto, SHIELD_WOOD: SHIELD_WOOD, SHIELD_MARK: SHIELD_MARK, beast: beast, ready: ready };
});

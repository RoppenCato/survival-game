/* What the building pieces look like, apart from what they do (src/build.js): each variant is one sculpted model (tools/sculpt/build.py, data/build), new-hewn in pine and
   oak. A side is two metres, a wall 2.8, its middle line at z 0 and its foot at y 0; a roof rises as much as it runs, its low edge toward +z. What runs along a side stops at
   its end and goes on a little thinner, so two in line hide it and a corner is closed. DRAW[k](h, v) draws variant v of piece k into a Heap; VARS[k] says how many variants it
   has (1 where it is not named). `leaf` is the door's own, hung at its left edge. The measures, the tones and the variants are mine. */
import * as THREE from 'three';
export const VARS = { wall: 3, half: 3, daub: 3, logs: 2, window: 2, door: 2, gable: 2, post: 2, postS: 2, beam: 2, rake: 2, floor: 3, floorS: 2, roof: 3, roofS: 2, roofT: 3, roofL: 2, roofO: 1, roofI: 1, roofTO: 1, roofTI: 1, roofLO: 1, roofLI: 1, ridgeL: 1, gableL: 1, ridge: 2, logBig: 2, floorBig: 1, elmW: 2, floorE: 1, pier: 1, fence: 3, wattle: 3, rail: 2, found: 3, stoneW: 3, stoneT: 3, seat: 2 };
const ONE = new THREE.Matrix4(), PART = k => k === 'elmW' ? 'bElm_' : 'b' + k[0].toUpperCase() + k.slice(1) + '_';
export const DRAW = {}; for (const k of [...Object.keys(VARS), 'leaf', 'stair', 'torch']) DRAW[k] = (h, v = 0) => h.part(PART(k) + (1 + v % (VARS[k] || 1)), ONE, 1, 0);
/* the high stone wall is the low one laid three times, each course a little in and turned */ DRAW.stoneT = (h, v = 0) => { for (let r = 0; r < 3; r++) h.part('bStoneW_' + (1 + (v + r) % 3), new THREE.Matrix4().makeRotationY(r % 2 ? Math.PI : 0).scale(new THREE.Vector3(1, 1.02, 1.12 - r * 0.1)).setPosition(0, r * 0.93, 0), 1, 0); };

# The starter island in 3D (a trial, branch `3d-island`)

Robin, 2026-12-26: "make a 3D version of the starter island and show me how it could look. Im thinking 3D like moving around like in
Valheim", then: "I want it to have the same smooth movement people love so much in world of warcraft". Nothing here touches the game;
it is one page of its own, `dist/island3d.html`, which opens from disk with a double click.

**Build:** `npm install` once in this folder, then `npm run build` (packs `data/`, bundles `src/` with three.js into the one page).
**Pictures:** `node tools/shot.js <folder> "name=at=x,z&yaw=..&pitch=..&dist=..&t=Evening"` (a Chrome of its own, from disk).
**The movement, measured:** the text of `tools/move.js` (without its first line) after `run=` in a shot.

## What is the game's own
- The coast, the painted ground, every tree, bush, rock, grave, wall, floor and thing: `data/world-raw.json`, a dump of the real game's
  world. The islands round it are the game's sea chart.
- The set pieces are the studio's meshes, the ones the game's pictures were rendered from (`tools/export_props.py` runs each builder
  and takes the mesh in place of the picture); the hero in his rags with his clips, Arnor's rig, the deer and the boar
  (`tools/export_figure.py`). The music and `src/ambient.js` are the game's.

## What is mine, to judge
- Every height: the game is flat. Hills to about seven metres, a level shelf for the steading, a lookout knoll in the north-west.
- The trees at twice their drawn size (10 to 13 m): at 5 to 6 m they are a hedge at eye height.
- The houses, raised from the floor plan in code (`src/houses.js`), the roof's height among them; the undergrowth, the shore's stones.
- The light of four hours, the colours a little warmer and quieter than the small pictures', the ink line at a distance of up to 95 m.
- The movement (`MOVE` in `src/hero.js`): run 6.1 m/s, sprint 8.4, a jump of 1.3 m and 0.8 s. The game's jog is 3.7 and its sprint 6.1.
- Arnor is the village folk's body with an apron and grey hair, a stand-in.

## Not here
Gathering, building, fighting, the bag, saving, weather, seasons, the boat. No swimming clip: he wades and treads water.

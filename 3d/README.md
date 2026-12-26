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
- The clips' skeleton (the kit's rig), the deer's and the boar's rigs, the music and `src/ambient.js`.

## What is mine, to judge
- **Every model** (`tools/sculpt/`, Blender in the background, distance fields into meshes with painted colour): the hero in his rags, Arnor after
  his portrait, the deer, the boar, the trees, stones, plants, gear and house parts. Each was reviewed by an agent and reworked (Robin's order).
  Build: `blender -b --factory-startup -P tools/sculpt/<x>.py -- <out>`; look: `node tools/look.js`.
- Every height: the game is flat. Hills to about seven metres, a level shelf for the steading, a lookout knoll in the north-west.
- The trees at twice their drawn size (10 to 13 m): at 5 to 6 m they are a hedge at eye height.
- **The houses' scale** (Robin: "The houses will need to have a better scale"): drawn in across to 0.72 (`HS` in `src/land.js`), so 6.5 by 9 m with
  walls of 2.15 m and a door a man fills; everything in and beside them moves with them (`sit`).
- The undergrowth, the shore's stones, the light of four hours, the ink line at a distance of up to 95 m.
- The movement (`MOVE` in `src/hero.js`): run 6.1 m/s, sprint 8.4, a jump of 1.3 m and 0.8 s. The game's jog is 3.7 and its sprint 6.1.
- **Building** (`src/build.js`; Robin: "the building system should probably be more valheim like"): B. Twenty-four pieces on a side of two metres
  (`KIND`), a ghost where he looks, corners that take hold of corners, turned by an eighth of a half turn, free with Shift. **What holds a piece:**
  100 on the ground, less through each piece on the way (`loss`), the ghost's colour from green to red; at nought it comes down. Doors open (F),
  floors, stairs and roofs carry him, walls stop him, no grass grows on a laid floor. Free of cost; kept in the browser (`island3d.built`).
  `tools/demo_house.js` lays a small house for a picture.

## How it draws fast enough
Every model has a near and a far mesh; only what is in view is drawn (`sort` in `src/things.js`), the shadows by the far ones. 5 to 7 ms a frame at
3440 by 1440 on Robin's machine. The data is packed with gzip into the page.

## Not here
Gathering, fighting, the bag, weather, seasons, the boat.

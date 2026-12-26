# The starter island in 3D (a trial, branch `3d-island`)

Robin, 2026-12-26: "make a 3D version of the starter island and show me how it could look. Im thinking 3D like moving around like in
Valheim", then: "I want it to have the same smooth movement people love so much in world of warcraft". Nothing here touches the game;
it is one page of its own, `dist/island3d.html`, which opens from disk with a double click.

**Build:** `npm install` once in this folder, then `npm run build` (packs `data/`, bundles `src/` with three.js into the one page).
**Played by itself:** `tools/bot.js` (real key and mouse events) + `tools/play0.js` put together play all of chapter 0, about 7 minutes of the
game's time in half a minute: `node tools/shot.js <folder> "g=at=80,3&yaw=-1.4&hud=1&clock=8&run=@<the two files joined>"` with `T=400`; a line with
`!!` is a fault. `node tools/live.js <folder>` opens the page as Robin does (3440 by 1440, real time), plays, saves, reloads.
**Pictures:** `node tools/shot.js <folder> "name=at=x,z&yaw=..&pitch=..&dist=..&t=Evening"` (a Chrome of its own, from disk).
**The movement, measured:** the text of `tools/move.js` (without its first line) after `run=` in a shot.

## What is the game's own
- The coast, the painted ground, every tree, bush, rock, grave, wall, floor and thing: `data/world-raw.json`, a dump of the real game's
  world. The islands round it are the game's sea chart.
- The clips' skeleton (the kit's rig), the deer's and the boar's rigs, the music and `src/ambient.js`.

## Chapter 0, playable (Robin, 2026-12-26: "Dont stop until you feel the starter island (chapter 0) is fully playable and able to complete")
The chain is the 2D game's own, in Arnor's words and the book's pages from the lore (`src/play.js`, `CHAIN`): wake at the wreck, tools by hand,
Arnor, his house mended (four walls, six stretches of roof), a boar to the butcher's table and over the fire, the bow at the bench, a deer and its
roast, the night in his straw bed, his boat by morning, and the row east. There the 3D trial ends with a card, and he can go back to the island.
- `play.js` the bag, making, quests, E, sleep, food, falling, the save (`localStorage`); `gather.js` picking up, felling, quarrying; `fight.js`
  blows, guard, bow, carrying, butchering; `beasts.js` boar and deer; `boat.js`; `ui.js`; `sound.js` (the game's own recorded sounds and music);
  `bits.js` chips, dust, sparks.
- **Keys:** WASD, Shift sprint, Space jump, Q dodge, C sneak, E use, left mouse strike (held for a heavy blow; looses the arrow), right mouse guard
  or draw, 1 to 6 in hand (again: away), T torch, X walk, Tab bag, B build, M map, L book, Esc menu. "Turn with A and D" in the menu gives the other steering.
- **Mine, all the numbers:** health 100, a boar five or six blows with the wooden sword, a deer one full-drawn arrow, a day of play (`DAYLONG` in
  `src/main.js`), what each thing costs (`RECIPES`, `COST` in `build.js`), what a fall costs (he wakes at his bed or the wreck with 60 of 100, and keeps
  what he has), a boar that goes for him by itself only while he hunts one for Arnor, no beast within 30 m of the steading, the camera that steps
  aside when a boar is near, a brand on the wall of the mended house in the evening.
- **Building costs now** (it was free) and only a bench, a fire, a bed, a table and a chest can be had before there is a bench; taking a piece away gives all
  of it back.
- Thorgunna's stone has a line of runes I made up (`LORE?`, Alistair, LD to give the right one).

## What is mine, to judge
- **Every model** (`tools/sculpt/`, Blender in the background, distance fields into meshes with painted colour): the hero in his rags, Arnor after
  his portrait, the deer, the boar, the trees, stones, plants, gear and house parts. Each was reviewed by an agent and reworked (Robin's order).
  Build: `blender -b --factory-startup -P tools/sculpt/<x>.py -- <out>`; look: `node tools/look.js`.
- Every height: the game is flat. Hills to about seven metres, a level shelf for the steading, a lookout knoll in the north-west.
- The trees at twice their drawn size (10 to 13 m): at 5 to 6 m they are a hedge at eye height.
- **The houses' scale** (Robin: "The houses will need to have a better scale", then "Doesnt the house look to small to be in? Normally walls are much
  taller than the person?"): the walls are 2.9 m, the hero 1.8, the doors and the pieces he builds after them (`src/land.js`, `src/houses.js`).
- The undergrowth, the shore's stones, the light of four hours, the ink line at a distance of up to 95 m.
- The movement (`MOVE` in `src/hero.js`): run 6.1 m/s, sprint 8.4, a jump of 1.3 m and 0.8 s. The game's jog is 3.7 and its sprint 6.1.
- **Building** (`src/build.js`; Robin: "the building system should probably be more valheim like"): B. Twenty-four pieces on a side of two metres
  (`KIND`), a ghost where he looks, corners that take hold of corners, turned by an eighth of a half turn, free with Shift. **What holds a piece:**
  100 on the ground, less through each piece on the way (`loss`), the ghost's colour from green to red; at nought it comes down. Doors open (F),
  floors, stairs and roofs carry him, walls stop him, no grass grows on a laid floor. Kept in the browser beside the save (`island3d.built2`).
  `tools/demo_house.js` lays a small house for a picture.

- **The kraken** (Robin: "do the big kraken in 3D and show me what that would look like"; `src/kraken.js`, `tools/sculpt/kraken.py` to `data/kraken`, `ship.py` to `data/ship`):
  "Out to the kraken" in the Esc menu takes him to a longship out at open sea and home again (`#kraken` in the address opens there). After Colin, AD's kraken and Robin's words
  of 2026-10-21: arms spread round the sea with the ship between them, then a big round uneven head with hollow eyes. Mine: the storm (an hour
  of its own, not among N's), the swell (one sum of waves made alike for the water's shader and for the ship that rides it), nine arms of 34 to
  49 m on 36 bones each, the head 29 m across, and when things come: arms from 2 s, the crown at about 12, the eyes and the whole head by 22,
  the maw at 27 and every 27 s after; two arms beat the sea and rock the ship. **The eyes** (Robin: "more powerful, haunting, glowing, dead, mystical"; `EYE`, `EYEF`): black wet globes deep under heavy slanted lids, a torn ring of cold light behind the
  glass, a black slit with a few lights adrift far down, a dead cloud over it, and a film that slides across from the nose; they burn under the water, come up shut, open at 22.8 s
  with a flare, turn slowly after him, close to the maw. Their light falls on the skin, the sea, the deck and the rain. It is only seen: no hurt, no fight, no steering of the ship, no
  sound of its own (a sound needs a reference Robin likes).
- **Arnor's bench** by the wall of the house he mends, so that his hammer strikes something.

## How it draws fast enough
Every model has a near and a far mesh; only what is in view is drawn (`sort` in `src/things.js`), the shadows by the far ones. 5 to 7 ms a frame at
3440 by 1440 on Robin's machine. The data is packed with gzip into the page.

## Not here
The big island, seasons, runes, wind and rain (weather only in the kraken's storm), Thorgunna's graves as more than a line of Arnor's.
**Not tried by anybody yet:** the mouse as the browser grabs it (a headless Chrome refuses it), the sounds by ear, how it feels in the hand.

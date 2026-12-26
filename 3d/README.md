# The starter island in 3D (a trial, branch `3d-island`)

Robin, 2026-12-26: "make a 3D version of the starter island and show me how it could look. Im thinking 3D like moving around like in
Valheim", then: "I want it to have the same smooth movement people love so much in world of warcraft". Nothing here touches the game;
it is one page of its own, `dist/island3d.html`, which opens from disk with a double click.

**Build:** `npm install` once in this folder, then `npm run build` (packs `data/`, bundles `src/` with three.js into the one page).
**Played by itself:** `tools/bot.js` (real key and mouse events) + `tools/play0.js` put together play all of chapter 0, about 7 minutes of the
game's time in half a minute: `node tools/shot.js <folder> "g=at=80,3&yaw=-1.4&hud=1&clock=8&run=@<the two files joined>"` with `T=400`; a line with
`!!` is a fault. `node tools/live.js <folder>` opens the page as Robin does (3440 by 1440, real time), plays, saves, reloads.
**Pictures:** `node tools/shot.js <folder> "name=at=x,z&yaw=..&pitch=..&dist=..&t=Evening"` (a Chrome of its own, from disk).
**The trailer (Robin, 2026-12-26: "Make like a video trailer of the features of the starter island"):** `trailer/scenes.js` holds its 17 shots, `trailer/film.js`
steps the real page frame by frame and films it (`W=2560 H=1440 RATE=70 T=570 node trailer/film.js <folder> [scene ...]`; without the settings a quick look),
`trailer/cut.js <folder> <out.mp4>` lays words, the day's music, the game's own sounds and wind under and cuts it (the order and the lengths are its `CUT`). The
films land in `trailer/` at the repo's root and are not committed.
**The movement, measured:** the text of `tools/move.js` (without its first line) after `run=` in a shot.

## What is the game's own
- The coast, the painted ground, every tree, bush, rock, grave, wall, floor and thing: `data/world-raw.json`, a dump of the real game's
  world. The islands round it are the game's sea chart.
- The clips' skeleton (the kit's rig), the deer's and the boar's rigs, the music and `src/ambient.js`.

## Chapter 0, playable (Robin, 2026-12-26: "Dont stop until you feel the starter island (chapter 0) is fully playable and able to complete")
The chain is the 2D game's own, in Arnor's words and the book's pages from the lore (`src/play.js`, `CHAIN`): wake at the wreck, tools by hand,
Arnor, his house mended (five walls, and the roof laid piece by piece), a boar to the butcher's table and over the fire, the bow at the bench, a deer and its
roast, the night in his straw bed, his boat by morning, and the row east. There the 3D trial ends with a card, and he can go back to the island.
- `play.js` the bag, making, quests, E, sleep, food, falling, the save (`localStorage`); `gather.js` picking up, felling, quarrying; `fight.js`
  blows, guard, bow, carrying, butchering; `beasts.js` boar and deer; `boat.js`; `ui.js`; `sound.js` (the game's own recorded sounds and music);
  `bits.js` chips, dust, sparks.
- **Keys:** WASD, Shift sprint, Space jump, Q dodge, C sneak, E use, left mouse strike (held for a heavy blow; looses the arrow), right mouse guard
  or draw, 1 to 6 in hand (again: away), T torch, X walk, Tab bag, B build, M map, L book, Esc menu. "Turn with A and D" in the menu gives the other steering.
- **Mine, all the numbers:** health 100, a boar six or seven blows with the wooden sword, a deer one full-drawn arrow, a day of play (`DAYLONG` in
  `src/main.js`), what each thing costs (`RECIPES`, `COST` in `build.js`), what a fall costs (he wakes at his bed or the wreck with 60 of 100, and keeps
  what he has), a boar that goes for him by itself only while he hunts one for Arnor, no beast within 30 m of the steading, the camera that steps
  aside when a boar is near, a brand on the wall of the mended house in the evening.
- **Building costs now** (it was free) and only a bench, a fire, a bed, a table and a chest can be had before there is a bench; taking a piece away gives all
  of it back.
- Thorgunna's stone has a line of runes I made up (`LORE?`, Alistair, LD to give the right one).

## What is mine, to judge
- **Every model** (`tools/sculpt/`, Blender in the background, distance fields into meshes with painted colour): the hero in his rags, Arnor after
  his portrait, the deer, the boar, the trees, stones, plants, gear and house parts. Each was reviewed by an agent and reworked (Robin's order).
  Build: `blender -b --factory-startup -P tools/sculpt/<x>.py -- <out>`; look: `node tools/look.js`. `each=1` in its options gives every piece a picture of its own size;
  `TRY=<folder> node tools/bake.js` packs trials over the made set. `tools/sculpt/logs.py`: bark of each tree, stumps, riven and burnt wood, stone laid dry (`ashlar`, `rubble`).
- Every height: the game is flat. Hills to about seven metres, a level shelf for the steading, a lookout knoll in the north-west.
- The trees at twice their drawn size (10 to 13 m): at 5 to 6 m they are a hedge at eye height.
- **The houses' scale** (Robin: "The houses will need to have a better scale", then "Doesnt the house look to small to be in? Normally walls are much
  taller than the person?"): the walls are 2.9 m, the hero 1.8, the doors and the pieces he builds after them (`src/land.js`, `src/houses.js`).
- The undergrowth, the shore's stones, the light of four hours, the ink line at a distance of up to 95 m.
- The movement (`MOVE` in `src/hero.js`): run 6.1 m/s, sprint 8.4, a jump of 1.3 m and 0.8 s. The game's jog is 3.7 and its sprint 6.1.
- **Building** (`src/build.js`, the pieces' looks `src/pieces.js` and `tools/sculpt/build.py`; Robin: "more valheim like", then "building feels easy, smooth and
  snappy", "Pieces needs depth and variation"): B. Forty pieces and the four brushes, on a side of two metres (`KIND`), most of them in two or three
  variants picked by where they stand. **He looks, the piece finds its place** (`aim`): of every corner that would meet a corner, and every way it could be turned,
  the one nearest his line of sight wins, with a nudge for what makes sense (a wall wants a floor's edge under it, a roof a room, a ridge a roof, furniture
  its back to a wall). Left places; held, a row goes on the way it began, a fence bends after his look; the wheel turns; Q takes the same as what he looks at; Shift
  frees; Z undoes; middle takes away, all of it given back; 1 to 6 are the six pieces last used; right opens the board. He turns to the work with a mallet
  in hand. **What holds a piece:** 100 on the ground, less through each piece on the way (`loss`), the ghost shades toward red; at nought it comes
  down. Bushes and flowers give way under a floor (`cover` in `src/things.js`). Kept in the browser (`island3d.built2`).
- **Roofs** (Robin, 2026-12-26: "In 3D you should build roof pieces (like valheim)"): nothing roofs itself; every roof is laid piece by piece. Thatch at 45 degrees and
  low (one up for two along), turf at 45, each with an outer corner (a hip) and an inner one (a valley); ridges and gables for both slopes. A corner turns itself to meet the
  roofs beside it (`meets`), and a roof does not run on down past the wall that bears it. A roof piece may be laid from 13 m off, other pieces from 10.
  **Arnor's house is mended the same way**: E at a gap or under the rafters takes up the mallet with the right piece; boards go in the five gaps of his walls
  (`mends` in `src/houses.js`), then 20 pieces of thatch or turf on his bare rafters and 5 of ridge (`FRAME`, `lacks`), about 28 wood and 25 fibre. The
  next piece comes to hand by itself (`onward` in `src/main.js`). Until he has a bench of his own, boards and thatch go nowhere else, and the finished roof is Arnor's to keep. An older save
  gets the pieces for the stretches it had. The numbers and the kinds are mine.
- **Painted ground** (`src/paint.js`; Robin: "i liked the painting to make path feauture"): trodden earth, gravel, moss, and grass to take it back, drawn with
  the button held, the wheel for a wider brush; the grass goes, its edge is trampled, pebbles lie in it. Free. Kept in `island3d.ground`.
- **The light** (Robin: "Make sure the lighting looks amazing in 3D"; `src/light.js`, `src/shade.js`): a room gets its daylight through its doors and windows, square by square,
  stopped by the walls; warm light thrown back up from sunlit ground; the sun through leaves and along the edges of people and beasts; sun shafts;
  soft shade where things meet. The four hours' colours are `HOURS` in `src/main.js`.
- **The fight** (Robin: "It should feel smooth and snappy in 3D"; `src/fight.js`, `src/edge.js`, `src/beasts.js`): a blow lands 150 ms after the press (it was 200); a
  press made too early is kept 0.32 s and answered; the next blow, the guard or the dash cuts off the end of the last one; he steps in, to 2.7 m and a bit, and bends to what is
  low; the wooden sword goes in a chain of three, the third harder; held, a heavy one. The blade leaves a pale sweep and a mark where it strikes. A guard raised in the last quarter
  second is a parry and opens the boar for 1.9 s (half again the hurt). The boar (58 health) charges from afar, hooks with its tusks up close, then trots off for room.
- **How he moves** (Robin, 2026-12-26: "go through all the hero animations. Make sure it looks right"; `src/hero.js`, `src/fight.js`, the poses mine): the clips play from clean bones
  each frame, and the hands are led on top of them: a fist guard and straight punches, a guard for the sword and one for the shield, the bow upright while he aims, held things carried
  steady at a walk and a run. The axe and the pick bite and are pulled loose. Bushes are picked standing. `tools/anims.js` draws strips of every action as the game plays it
  (`window.ANIM = /run|bow/` for some of them): look through them after any change to a clip or a pose.
- **How fast building answers** (Robin: "Make sure the building feels snappy"; `tools/test_snap.js`): the first press of B 1 ms (it was 107), the frame a first piece is laid in at most 9 ms
  (it was 47), beside 180 pieces 7 ms a frame (it was 18). The board and every shape are made ahead a little at a time (`warm`); grass and plants are cleared a few frames after a piece
  is laid, one job a frame (`GROUND`); a press made just before the ghost finds its place is kept 0.22 s (`bd.keep`); a press where nothing can stand shakes the ghost.
- **Chapter 0 played badly:** `tools/test_wrong.js` after `tools/bot.js` (`window.PART` 1 to 3): he falls at every step, with the mallet up, carrying, talking, swimming; a full bag; no
  materials; everything in the wrong order; a night without sleep. `tools/test_save.js` (`FILES=1`): the game closed and opened at six points, an older save and a damaged one among them.
  `tools/test_roof.js` lays Arnor's roof by looking and clicking (25 of 25), `tools/test_corners.js` an L-shaped house with hips and valleys (`window.LOW`, `window.TURF`).
- **Tests of the feel:** `node tools/shot.js <folder> "bl=at=-24,42&hud=1&run=@tools/test_build.js"` builds a house by looking and clicking (22 of 22 pieces right at the first
  look); `test_build2.js` rows, fences, undo, copy, paint; `test_fight.js` times and reach; `test_fight2.js` parry, block, dash, bow; `test_fight3.js` six whole fights.

- **The kraken** (Robin: "do the big kraken in 3D and show me what that would look like"; `src/kraken.js`, `tools/sculpt/kraken.py` to `data/kraken`, `ship.py` to `data/ship`):
  "Out to the kraken" in the Esc menu takes him to a longship out at open sea and home again (`#kraken` in the address opens there). After Colin, AD's kraken and Robin's words
  of 2026-10-21: arms spread round the sea with the ship between them, then a big round uneven head with hollow eyes. Mine: the storm (an hour
  of its own, not among N's), the swell (one sum of waves made alike for the water's shader and for the ship that rides it), nine arms of 34 to
  49 m on 36 bones each, the head 29 m across, and when things come: arms from 2 s, the crown at about 12, the eyes and the whole head by 22,
  the maw at 27 and every 27 s after; two arms beat the sea and rock the ship. **The eyes** (Robin: "more powerful, haunting, glowing, dead, mystical", then of eyes with an iris: "too lively ... more hollow ... It should be terrifying"; `EYE`, `EYEF`): no eye
  at all, two black pits under heavy lids. They come up empty; at 22.8 s one small cold light comes to at the bottom of the one, a breath later in the other, on the line from him
  through the pit and slow to follow. They never blink; they flare in the maw. It is only seen: no hurt, no fight, no steering of the ship, no
  sound of its own (a sound needs a reference Robin likes).
- **Arnor's bench** by the wall of the house he mends, so that his hammer strikes something.

### The physics (Robin, 2026-12-26: "Make sure all the physics feel good"; every number mine)

- **The water** (`src/waves.js`): one sum of waves for the picture and for the game, so what he sees is what he and the boat lie in: four swells that die in the
  shallows, and shore waves every 4.6 s that break, run up the sand and drain; the sand is wet where they reach. He wades, swims with the waves and goes under when he
  falls in from a height. Footprints in the sand are washed out.
- **The boat** (`src/boat.js`): floats on four points (heaves, pitches, rolls), has weight (1 m/s after 0.4 s, glides 7.5 m with the oars up), runs up on the sand and backs
  off it. Rowing only: chapter 0 has no sail.
- **Trees** (`src/gather.js`): fall as a weight on a hinge (about 2.4 s), shake what they brush, shove him aside without hurting him, hurt beasts; the trunk lies as three
  lengths where it fell. Lengths roll, knock together, can be stood on, float and are washed ashore. On a hill steeper than 1 in 3 they may roll far.
- **The fight**: a boar's charge takes him off his feet, and he drops what he carries; a boar that charges a tree shakes it and bounces back; beasts rock under a blow and slide
  when they die. An arrow is stopped by trunks and walls all the way from his chest, shivers where it sticks, and splashes in water.
- **Building**: a piece with nothing under it tips, falls, strikes, breaks, and its materials come back to him.
- **Measured:** `tools/test_phys.js` (trees, trunks), `tools/test_water.js` (shore, swimmer, boat).

## How it draws fast enough
Every model has a near and a far mesh; only what is in view is drawn (`sort` in `src/things.js`), the shadows by the far ones. about 7.5 ms a frame (132 a second) at
3440 by 1440 on Robin's machine, measured without a window. The data is packed with gzip into the page.

## Not here
The big island, seasons, runes, wind and rain (weather only in the kraken's storm), Thorgunna's graves as more than a line of Arnor's.
**Not tried by anybody yet:** the mouse as the browser grabs it (a headless Chrome refuses it), the sounds by ear, how it feels in the hand.

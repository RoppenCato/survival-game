# Home water in 3D: chapters 0 and 1 (a trial, branch `3d-island`)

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
roast, the night in his straw bed, his boat by morning, and the row east. There chapter 1 begins.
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

## Chapter 1, playable from the landing to the sail out (Robin, 2026-12-26: "Now work through all of chapter 1 as well, including updating all the models and whats needed")
**Chapter 1** on the start card begins at the big island's shore with what a player has by then; a game from chapter 0 goes on into it by itself. All eleven
islands of home water stand where the 2D game has them, with their villages, houses to walk into, people with a day of their own, and Old Aslak, Hallveig, Gamli and Jorunn.
The parts are the 2D game's as Robin decided them: the cave with Hogni and the adze, the village's blót and the first rune (then autumn), flint, elm and old pines,
flax and the loom, swaps at Saltvik, fishing, wolves by night kept off by a torch, the claim stone and a home, Arnor coming over, the Old Man in the flax,
the karve on her slip in three stages, and the sail out past the last island, where it ends with a card and he may go home again.
- `ch1.js` the parts and who says what, `village.js` and `houses.js` the places, `folk.js` the people's days, `lands.js` the other islands, `cave.js`, `ship.js`, `fish.js`,
  `foes.js` how men and wolves fight, `goods.js` things and recipes.
- **Mine, all the numbers:** the Old Man 400 health, a night pack that trails him at a trot and goes for him at 24 m (9 if he sneaks), a karve that makes 8.8 m/s with
  the wind and 2.8 against it, the waves of a fish's fight, where the slip lies, how long a season's light lasts.
- **The cave (rebuilt 2026-12-27, Robin: "a massive overhaul", then "make sure the lighting looks good in the cave. Immersive"):** `npm run cave` (`tools/bake_cave.js`) carves it as one solid,
  works out the daylight in it (five bounces) and writes `data/cave.*`; `src/cave.js` draws it. The way in, a hall under a hole in the roof, a squeeze, the pool with the old bed off it, the deep with its
  fall and a bridge of living rock, and the oak's hall where Hogni sits. Walking into the mouth goes in, walking out goes out, E at the oak climbs out. The light: real sun only through the holes,
  dappled, with beams in the air; the baked day, blue far in and warm near the holes; the torch with shadows that dance and a glow; ripples of light over the pool; wet rock; the eye takes three seconds
  to get used to the dark. The layout, the wolves' places and all numbers are mine. Hogni's scratched letters are mine too (`LORE?`).
- **The villages (gone over 2026-12-27, Robin: "Make sure that the villagea look good in 3D. That it makes sense with pathing, whats in them etc."):** `tools/ways.js` works out in the bake where people
  walk (from every door, fire, well, plot, gate and the jetty, by the cheapest ground, joining each other) and the ground is worn there, most where most walk; the villagers keep to these ways. Fences follow
  the land in bends. Ploughed fields lie in ridges with ripe and green barley or fallow, behind a fence with one gate. By the walls stand flowerbeds, benches, barrels, woodpiles, bee skeps, troughs. The smithy has a fire in its forge.
- **Fences and walls (Robin, the same day: "normal fences should be jumpable, while big stone wqlls should be too high"):** fences, wattle, one course of stone and the half wall are jumped over; two courses of stone,
  board walls and house walls are not. A new piece to build, **High stone wall**, 2.8 m for 9 stone (mine). A wolf or deer that runs leaps a low fence too (mine): a fence alone does not keep wolves out.
- **Inside the houses (2026-12-27, Robin: "I saw the inside of the houses look a bit "plain and empty" ... you get q bit of the square and empty feeling"; everything in it mine):** `src/indoors.js` gives each house a plan of its own
  from its shape, its door and what the game's data already puts there. Screens and a curtain part a chamber off at the far end; over it lies a loft with hay and stores and a ladder he can climb. Benches with furs run along the walls,
  one woven band round the house over them, with shields and tools between. Stores stand in the corners, rushes, skins and planks lie on the floor, food, herbs and lamps hang from beams on bent knees. Daylight falls in over each fire
  and its smoke goes out there. `tools/sculpt/home.py` models the things. `run.js indoors` walks every house from its door and climbs five of the ladders.
- **Tested by scripts:** `PAGE=<page> node tools/play1/run.js <folder> [village cave blot home ship isles old gather night arena fences folkday trolls indoors]`, two at a time. They place him at each part and
  play it there with keys and mouse; nobody has walked the whole chapter from end to end in one go.

## The trolls (Robin, 2026-12-27: "Also update the trolls in 3D so i can check those out")
In the combat arena only; there are none in chapter 1. Its board has a **Trolls** row to fight: the brute (3.4 m), the jutul (3.4 m, throws stones), the crawler (on all fours) and the rime-thurs (7.2 m, a pine
for a club; stand close in under the pine, jump the stamp). **Look at the trolls** sets all eight round the ring at peace: also the father, the mother, the old one and Harung, the young one. A fallen troll turns to stone from the feet up.
The kinds and looks follow Colin, AD's board of the troll race (2026-11-25, "Go with your choices"); the shapes, the blows and all numbers here are mine.
`tools/sculpt/trolls.py` models them, `troll_clips.py` moves them, `src/trolls.js` runs them, `src/foes.js` holds their numbers. Pictures: `docs/pictures/3d-trolls/`.

## The combat arena (Robin, 2026-12-26: "a 3D combat arena where I can try combat in 3D vs different opponents")
**The combat arena** on the start card, or in the menu. A roped ring with people looking on. Tab opens its board: ten opponents (wolf, boar, bear, farmer, axeman, spearman,
swordsman, archer, berserker, captain), eight ready parties, how they fight (stand still, mild, as in the game, fierce), how many strike at once, what he carries and
wears, and "You cannot fall". **Round after round** sends harder ones each time. Enter fights again. Nothing in it touches the save. `src/arena.js`, the foes' numbers in `src/foes.js` (mine).

## What is mine, to judge
- **Every model** (`tools/sculpt/`, Blender in the background, distance fields into meshes with painted colour): the hero in his rags, Arnor after
  his portrait, the deer, the boar, the trees, stones, plants, gear and house parts. Each was reviewed by an agent and reworked (Robin's order).
  Build: `blender -b --factory-startup -P tools/sculpt/<x>.py -- <out>`; look: `node tools/look.js`. `each=1` in its options gives every piece a picture of its own size;
  `TRY=<folder> node tools/bake.js` packs trials over the made set. `tools/sculpt/logs.py`: bark of each tree, stumps, riven and burnt wood, stone laid dry (`ashlar`, `rubble`).
- Every height: the game is flat. Hills to about seven metres, a level shelf for the steading, a lookout knoll in the north-west.
- The trees at twice their drawn size (10 to 13 m): at 5 to 6 m they are a hedge at eye height.
- **The houses' scale** (Robin: "The houses will need to have a better scale", then "Doesnt the house look to small to be in? Normally walls are much
  taller than the person?"): the walls are 2.9 m, the hero 1.8, the doors and the pieces he builds after them (`src/land.js`, `src/houses.js`).
- The undergrowth, the shore's stones, the light of the hours, the ink line at a distance of up to 95 m.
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
- **The ground up close** (Robin, 2026-12-27: "Do 1 and 6"; the looks and numbers mine): seven sheets are painted by code as the page loads (`src/detail.js`, `SHEET`: grass, earth, gravel, sand,
  wood floor, rock, wrack; 1024 square; r the light, g which of two accent colours, b and a the lean) and laid by the ground's shader within 55 m of the eye (`LAYS`, `NEAR` in `src/shade.js`), turned and
  shifted from place to place so no tile shows. `groundCol` says how much of each kind lies at a spot; the wood's floor lies only under trees (`uA.b`, made in `src/lands.js`).
  Rocks, boulders, cairns and cliffs wear `toon({ rock: true })` (`ROCKY` in `src/things.js`): cracks and lichen, moss on top, the ground's own colour at the foot. Ploughed strips wear `soil: true`.
  Small things are instanced round the eye (`scatter`, `small` in `src/world.js`: flowers, leaves, twigs, cones, with the pebbles and the grass); `seen` skips the ones out of view.
  Cliff pieces with ledges stand on steep slopes (`cliffs` in `src/things.js`), kept 17 m from a cave's mouth; grass keeps off them.
  Make the cliffs again: `blender -b --factory-startup -P tools/sculpt/cliffs.py -- data/cliffs`, then build. Look at it all: `tools/ground.js` has twenty places and is run through `tools/shot.js`.
- **The sun, the moon and the weather** (Robin, 2026-12-27: "work on the different weathers and the sun going up and down"; `src/sky.js`, every number mine unless said): the sun rises in the
  east at 5.6, just before he wakes, stands highest in the south a little after one and sets in the west at 21, moving every minute; shadows swing and stretch with it. `DAY` has the looks from first light to
  night; the sky glows on the sun's side and is blue across from it, the sun grows and reddens as it sinks, a way of glints runs over the sea to it. The light fades out before the moon's fades in, so shadows
  never swing over. The moon keeps the hours of her shape over eight days: full, she rises as the sun goes down; the waning half comes up at one and stands pale in the forenoon; the thin new one goes down soon after the sun. The lamp of shadows moves in steps of a fifth of a degree, or edges crawl.
  **The weathers** are the 2D game's eight (`../src/weather.js`: Robin's yes of 2026-10-23, with each season's shares and lengths): shower, rain, storm, mist, overcast, snow, heavy snow, blizzard. The first day is always
  fair; summer until the blót's autumn. They change nothing for him. Rain wets the ground and things, fills puddles in the paths, rings the water and never falls under a roof
  (the blue channel of `src/light.js`'s map); storms raise the swell (`sea` in `src/waves.js`), bend the grass and flash far off, thunder after; mist lies low from where he stands; snow lies on what faces up;
  leaves blow in an autumn wind. Folk go in to the hearths from hard rain, all but Old Aslak and Hallveig. The sounds are Derek, SD's (`assets/sfx/weather`), duller under a roof.
  **To look at them:** Escape has chips for the hour, the weather and the season's weather, and "Let the day run past" (an hour in two and a half seconds). `node tools/play1/run.js <out> weather` checks it.
- **The sky** (Robin, 2026-12-27, on the list in `docs/sky-review-3d.md`: "Then fix the skybox"; `src/clouds.js`, `src/skylife.js`, `src/sky.js`, the dome in `src/world.js`; all of it mine): **the clouds are painted
  once, at load**, twelve shapes with rounded tops and flat bases (`CELLS`), and stand in the sky as cards lit in three tones by the sun of the hour (`HUE`); they go with the wind the grass bends to and cross the
  view in about two minutes. Banks lie along the horizon, dabs or long strokes high up (`strokes`). **Each day has its own sky**, seven of them in turn (`DAYS`); the first has the great clouds.
  **Weather comes out of the west** (`front` in `src/sky.js`): the dark bank stands there well over a minute (`LEAD`, 84 s) before the first drop, its edge goes over him, and it clears from the same side; each closed
  sky has its own cover, rolls, gap at the horizon and rain curtains (`LOOK`). `Sky.set` brings a weather at once, `Sky.now.kind` lets it come. **The evening goes in order**: smoke dims first, then the low clouds,
  the high ones last; fire near the sun, rose beside, cool blue across from it. **The stars** are the real ones, some eighty of the brightest in their figures, with a north star where the sky turns (their names are Alistair, LD's to
  give, `LORE?`). The sea has the clouds' colours in it, and is darker under a closed sky. **Life** (`src/skylife.js`): geese by spring and autumn, crows home at sunset, now and then an eagle, a rainbow when a
  shower goes off with the sun low, a falling star. No calls yet. The kraken's storm keeps its own old cover (`oldSky`). Not built, for Robin to say: northern lights, a slower sunset.
- **The light** (Robin: "Make sure the lighting looks amazing in 3D"; `src/light.js`, `src/shade.js`): a room gets its daylight through its doors and windows, square by square,
  stopped by the walls; warm light thrown back up from sunlit ground; the sun through leaves and along the edges of people and beasts; sun shafts;
  soft shade where things meet. The hours' colours are `DAY` in `src/sky.js`.
- **The fight** (Robin: "It should feel smooth and snappy in 3D"; `src/fight.js`, `src/edge.js`, `src/beasts.js`): a blow lands 150 ms after the press (it was 200); a
  press made too early is kept 0.32 s and answered; the next blow, the guard or the dash cuts off the end of the last one; he steps in, to 2.7 m and a bit, and bends to what is
  low; the wooden sword goes in a chain of three, the third harder; held, a heavy one. The blade leaves a pale sweep and a mark where it strikes. A guard raised in the last quarter
  second is a parry and opens the boar for 1.9 s (half again the hurt). The boar (58 health) charges from afar, hooks with its tusks up close, then trots off for room.
- **The hero's model** (Robin, 2026-12-27: all the review's points fixed; the colours and shapes mine; `tools/sculpt/hero.py`, `man.py` with `NEW` on, `wardrobe.py`): parts `face`, `body`, `armL/R` (hands open), `looseL/R`, `fistL/R`, `bare`, `legs`, `feet`, `shirt`, `shorts`, `tunic`, `trousers`, `shoes`, `wrap`, `baldric`, `loop`; face morphs `lids`, `brow`, `grit` (`hero.face({...})`); hands `hero.grasp('R', 'open' | 'loose' | 'fist')`; places to carry `arm`, `back`, `shieldBack`, `hip`, `quiverHip` (`hero.give(where, name)`, the strap and the loop show by themselves, over a cape they stand further out); a cape hangs on three chains `capeL1..3`, `capeM1..3`, `capeR1..3` under `Spine2` that no clip moves. `wardrobe.py -- rig` first, with a `PEOPLE_CACHE` of its own (`people.py` has no cape bones). `hand.py` and `ch1gear.py` build the boats a little differently each time: put only the pieces changed into `data/`.
- **How he moves** (Robin, 2026-12-27: "Fix all the hero things"; the list is `docs/hero-review-3d.md`, the poses and numbers mine): the clips play from clean bones each frame, and
  `src/body.js` lays a pose over them. A pose is 41 numbers in metres and degrees in his own measure (+x his left, y up, z the way he faces): hips, chest, head, where each hand is and how the thing in it
  points, the feet. Every number goes to its new value on a spring, so nothing is swapped in one frame. The chest and the hands stand by where he **aims**, the legs by where he **walks**; standing, his feet
  are planted, step when he turns or is shoved, and tilt with the slope. `src/strokes.js` holds the poses (`POSE`: wall, blade, fists, spear, ready) and the strokes as keys in time (`TRACK`: the three cuts, the
  heavy one, club, chop, mine, knock, eat, draw, pick, pull, flinch); `fight.js` says when, `hero.js` picks one a frame (`clips`). A new stroke is a new line of keys. He looks at a foe within 14 m and at
  Arnor within 4; what he puts away hangs on him (`wear` in `play.js`); a cape hangs on three chains of bones (`cloak`); he blinks and frowns (`look1`). Walk, jog and run share one clock of steps (`gait`).
  `tools/anims.js` draws strips of every action as the game plays it (`window.ANIM = /run|bow/` for some of them): look through them after any change to a clip or a pose. `tools/turn.js` shows
  the model from all round in each outfit, `tools/played.js` plays him with the real keys from the player's camera, `tools/skies.js` shows the sky at every hour, in every weather, on each of the seven days, with rain coming and going, and what flies in it.
  Two things keep him from jumping between poses: a hand starts from where it was last frame (`lp`, `lq` in `body.js`) and a stroke's first frames may move it 18 cm and turn the blade 35 degrees at most (`cap`). `haft` in a pose lays the left hand on the shaft so far before the right one.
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

### The others: how they move and how they fall (Robin, 2026-12-27: "move as well as the hero"; "good physics/animation when people/animals die also. So it doesnt look stiff"; every number mine)

- **Men** (`src/man.js`): the hero's layers over the clips: feet that stay where they are set, a lean into the pace, eyes and shoulders on the one they fight, a body that gives under a blow, drawn-back blows. Villagers (`src/folk.js`) by the same.
- **Beasts** (`src/paws.js`): each paw stands where it is put and steps after when it is left behind; the back follows the slope, the head follows what it watches.
- **The fall** (`src/fall.js`): no two alike. The body is joints with weight, held together by their bones: for half a second the muscles still pull toward the clip of dying, then let go. The blow and the pace decide where it goes; it lies on the slope, against a tree or a stone, and what a man held falls out of his hands. Beasts lie down on the side the blow drives them to. The grass under a fallen body lies flat, and rises about six seconds after it is gone (`press` in `src/beasts.js`). Trolls turn to stone, as before.
- **To look at them:** `tools/moves.js`, `tools/folkmoves.js` (contact sheets).

### The walk through the wood and along the shore (Robin, 2026-12-27: "walking around in the forest/on the beach should feel immersive and beautiful"; what there is of it and every number mine)

- **`src/wild.js`**: finches and tits that come down from the crowns to feed and go up when he is near; oystercatchers and dunlins that run along the wash and fly on along the shore; butterflies over the meadow, midges in the evening, a leaf now and then from a real crown (more in autumn), dust in the light against the sun. At most two flocks at once.
- Bushes, ferns and low branches give way where he walks. A leaf right before the eye is there or it is not, each by itself, so the hero is always seen.
- **To hear and judge:** the wings use the game's own flap; nobody has heard it. A bush brushed past and the waders' call have no sound yet.

## How it draws fast enough
**Measured 2026-12-27 at 3440 by 1440, waiting for the graphics card to finish each frame** (`gl.readPixels` after it; without that the numbers come out far too low): wood 14.5 ms, shore 7.7, village 9.9, the mountain's foot 9.7; before the ground, the small life and the new movement 14.6, 7.2, 9.4, 9.3. A `flat` value in a shader is dear in Chrome on Windows unless the first corner is made the one that counts (`WEBGL_provoking_vertex`, `src/main.js`). Every model has a near and a far mesh; only what is in view is drawn (`sort` in `src/things.js`), the shadows by the far ones. about 7.5 ms a frame (132 a second) at
3440 by 1440 on Robin's machine, measured without a window. The data is packed with gzip into the page.

## Not here
Winter and spring as seasons of the game (their weather can be looked at from the menu), later runes than the first and the Old Man's, anything past home water.
**Not tried by anybody yet:** the mouse as the browser grabs it (a headless Chrome refuses it), the sounds by ear, how it feels in the hand.

## When the game hardly moves

A browser can lose the graphics card and draw with the processor instead (Robin, 2026-12-27: his Chrome, open for 16 days, drew with Windows' own Basic Render Driver: a picture every few seconds). The start screen then says so (`#nocard`, by the name WebGL gives the card in `src/main.js`). The cure is to close every window of the browser, or `chrome://restart`; `chrome://gpu` tells what it uses. To see it here: Chrome with `--use-angle=d3d11-warp`. In a plain window at 3440 by 1305 on the RTX 5070 Ti Chrome gives 113 to 141 pictures a second and Edge 101 to 116 from the wreck's shore.

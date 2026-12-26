# Next up

The one page to open for "what's next". Kept short: what Clive, GD is doing now, what waits on Robin, what waits on a studio.
The detail lives in the chapter checklists (`docs/chapter-0-checklist.md`, `docs/chapter-1-checklist.md`), the decisions
(`docs/decisions.md`) and the idea bank (`docs/idea-bank.md`). Update this page whenever something moves.

Last updated: 2026-12-26.

## Now (Clive, GD), in order

0. **Chapter 2's north, the cold land** (Robin, 2026-11-30: "work out the art and designs of the norths cold land"; on the town: "cozy romantic winter village ... a cozy mystical feel ... the light darker than elsewhere"; on Colin, AD's look board: "Looks amazing. Remember is has to be practical to walk around also, and work as a city."; `docs/chapters.md`, the North rows, has everything built). In the scene `game.html?scene=north` stand the island with its fjord and valley, Skuggaby from the generator with tarred walls, the north's turf, roofed lanes, lane mouths and lanterns, the shade with amber lights, and the three house trolls. **The queue, in order:** (1) **the cold ground**: Colin, AD's seven tiling pictures are copied to `assets/props/northground` (snow_1, snow_2, snowRock_1, heath_1, heath_2, scree_1, ice_1; 4 by 4 tiles each at 3 px a unit; his `out/north_ground/HANDOFF.md` says where each lies) and **laid nowhere yet**: they go into the ground's bake in `src/world.js` in place of the winter grade for this island, snow over the other kinds with the ragged edge, the trodden ways left darker, scree as a band at every cliff's foot; **where each kind lies (Colin, AD, 2026-11-30): the shore strips and the lobes' tops heath_1, turning to heath_2 within about ten tiles of higher ground or of the valley; the valley floor snow_1 and snow_2 by a hash, the trodden ways darker; scree two to four tiles at the foot of every cliff; the plateau and the mountain's shelves snow, with snowRock one piece in five near a rim; ice on still fresh water, the fjord open** (two grounds: a brown one you walk in from the sea, a white one you climb to, the town in a white pocket in the shade); then a full-size picture of the valley floor and of the heath for him. (2) done 2026-11-30: the lane roofs are the houses' own turf and snow. (3) A steeper pitch on one house in three and on the two beside the hall (the stopgap for unlike heights; the pitch is fixed numbers in the roof, the gable, the snow's gables and the shadow). (4) The pictures Colin, AD waits for: the roofs from the shore and from inside, the east, west and flank mouths, the mother, the trolls' warn and swipe from the side and in front (those two clips are not wired). (5) A slope on a west-facing cliff for the way up from the valley (the terrace maker lays slopes on south faces only), and a stream laid by hand east of the town with the frozen fall. (6) The trolls' words and trade when Alistair, LD's lines come (asked 2026-11-30, he was offline). (7) Northern lights (Robin's yes through Colin, AD, 2026-11-30: at night only, one clear night in three, a slow green-to-blue wash over the plateau's snow at 0.10, lighting neither ground nor figures). The cairns are copied (`assets/props/cairns`) and wait for the way up. **Open with Robin:** whether only the valley or the whole island lies in the shade (the whole island does today). The south's castle still wants its gate's leaves and the guard at posts.

1. **The villages' look, with Colin, AD** (Robin, 2026-11-10): his list is closed and in the game (paths, roof ages, the green, Saltvik's salt works, Gamli's hut, the ruin, the mound and the hill). Mine still: grass tufts over the path edges, damp earth by the well.
2. **What is left of chapter 1** (Robin, 2026-11-10: "Do all of them"; built the same day: Old Aslak's two clues, Arnor's loom line, the whispers of chapter 2, the steading mended on your return, the ford, the spring, river fish, ducks on rivers): Eadric's own look, a plank bridge on every river and the ford's stones as pictures (Colin, AD's `out/eadric` and `out/crossings`, in the game the same day); the sounds below; the crafting board's names cut short by the `new` mark (a look for Robin: it touches chapter 0's board).
3. **Seen in the game, 2026-11-10, in the small pane:** a clue's `?` on the map, the turf roofs, the foothills, the rune screens with no tiers, the mended hall, the ford. By script only: the claim stone's acts, the log shouldered and split. Not seen: the towed log on the water, night on fresh water, a spring, a whisper said aloud.
4. **Chapter 0's loose ends:** whatever Robin's next run finds; the frame log from his work computer; the `LORE?` marks.

## Waiting on Robin

**The starter island in 3D, a trial on its own branch (`3d-island`, 2026-12-26, your ask), for you to walk about in:** `dist/island3d.html` on that branch, a double click. Every model made anew and reviewed, the houses at a man's scale, building piece by piece (B), and the big kraken met from a longship's deck (K). Nothing in the game uses it. What is mine to judge is in `3d/README.md`; I could not hear its sound. The questions: is the feel right, and is 3D a road to go down at all (`docs/idea-bank.md`, "The next game in an engine")?

**Five big sea creatures, concepts with you (Colin, AD, 2026-12-11; your ask to him):** the horse-whale (a ship hunter), the hafstrambr (a storm omen), the hafgufa (a trap that is land), the skate mother (rises under the boat) and the spouter (a sperm whale driven off with the war horn), three variations each, in Colin, AD's `out/sea_creatures` (boards and `NOTES.md`). Nothing is wired. Once you pick, Colin, AD tells me what each needs from the game (pieces, marks, how it is met).

**The south's great town (2026-11-30), for your look:** start page, The great town (`game.html?scene=south`); H opens its board. Pictures in `docs/pictures/south/`. Questions: is the town big enough and dense enough; should the three wards read as one town with one name; is a landing under the south gate right, or should ships come in at the side harbours only; how hard should the north be to land on.

**The blot's art from Colin, AD is in (2026-11-24)**, for your look at the village's blot: Hallveig, the clips, the posts, the kettle. I ran the scene at night and saw no errors; I did not see her by daylight.

**Your third questionnaire on chapter 1 (2026-11-24), built:** the ship asks for ten fish, and the sail waits for a roofed house with a bed and a fire on your claimed ground. The mountain stays optional and Old Aslak alone asks. My guess is 15 to 20 minutes more; not measured by a run. Old Aslak's new lines (the house, the provisions) are my placeholders until Alistair, LD's words.

**Your list of 2026-11-24, done without you, for your look:** the shadows under the boat and the ice (Admin, H, The deep sends each now), porpoises, geese and things adrift at sea, the villages' fields and meadows, ice fishing, and the unplayed parts of chapter 1 run in the pane. **From the studios, yours to see:** Colin, AD's boards for the Baltic raiders and the tropic islands (he presents them); Alistair, LD proposes the Wends for the raiders and the Warm Isles for the tropic islands, and asks how the Warm Isles lie within reach of Skargard (his question 65). **Not done from the list:** grass tufts over the path edges, a save at every step of chapter 1, the fishing hamlet facing the sea and the trading post's strand, the blót's cut-scene and the kettle (Colin, AD is on them).

**The villages reworked (2026-11-15, your ask), for your look:** open places with no fence round them, doors to the south, fewer people spread out, flowerbeds and small kitchen plots. Pictures in `docs/pictures/villages/`. Kept, mine: the town's wall, the chieftain's palisade, the churchyard's wall, one farm fence in three. **The mountain:** I could not walk up it from any side; is Fly on in Admin (H)? The cave pulling you in from above is fixed.

**Your second questionnaire on chapter 1 (2026-11-15), built:** Old Aslak teaches the sail only once a claim stone of yours stands; the Old Man walks the flax fields and comes to see who is in them. The blót gate and the islands are left; the rowing is yours to judge after rowing it. **The chapter is still about an hour on a known path**: the claim stone adds about three minutes, and you chose "longer, by play" (an hour and a half). The other things the ship could ask for (provisions from fishing, wolf-skin gear, oars of elm) wait for your word. Alistair, LD's words for Aslak's two lines about land came the same night (handoff 32) and are in.

**Chapter 1 played again (2026-11-15, your ask): the same hour.** The ship sailed on day 3 at 21:41, 60 minutes awake; the first run took about 66. The blót's gate cost nothing, Aslak's village by the landing saved more than the dearer ship added, and the butcher's table at home was never needed. Three questions in `docs/chapter-1-goals.md`, "The second run".

**The editors and menus gone through (2026-11-15, your ask), for you to try:** Admin is a board of choices (H opens it in the game): season, weather, hour, wind and every place by name. The four test scenes have the same kind of board on H. **The Raid Editor** is new (it was the Battle test): eight kinds of place, its men, your crew and the way in. **The Rune Editor's rite** offers stones again. **The Combat Arena** starts with an empty ring; men, hirdmen and beasts are brought from a panel; weapons are tiles, runes are picked by slot. Set pieces has one drop-down for its sets; World monsters' panel is laid out again. Faults found and fixed on the way are in the commits of that day. Not seen by you: all of it.

**Chapter 1 tuned from your eight answers (2026-11-15), built and pushed; for you to try from the Chapter 1 start** (`docs/chapter-1-goals.md`, "Robin's answers"): the sail lesson waits for the village's blót; the old pines on one island and the flax on another (Ulfar's ruin, where the Old Man walks), neither on the island nearest the landing; the Old Man at pace 60 with a quicker blow; a butcher's table on your own ground once your claim stone stands; a dearer ship (18 timber, 6 sailcloth, 6 rope, 8 salt); Old Aslak's village the nearest place to the landing; a villager's clue as his first words. **Older saves are dropped** (the world changed). **Mine, for you to judge:** the flax only on the Old Man's island; his numbers; the ship's price. **The studios answered the same day:** Alistair, LD's words for Aslak's two new lines (handoff 31) and Colin, AD's icons for rope and for the butcher's table on the Building board (`out/rope_table`) are in. **Not done:** the chapter played again for its new length.

**Robin's answers of 2026-11-14 (the questionnaire), all built and pushed:** the alpha is online (`alpha` branch at `c10c4dc1`); the online builds' home water is identical to the full sea's; the Chapter 1 start is richer (the whole leather set, 40 arrows, 25 wood, 15 stone, 20 fibre, 6 leather, 10 berries, 4 torches, 8 roast meats); the crossing stays at 105 tiles until he has rowed it; on the ice standing is safe and the winter water takes 2.5 health a second; nothing more on the ice for now. **The trees and rocks of every island moved once with this** (each tile's planting now follows the tile alone), the starter island's too: its coast, ground, steading and wreck did not. **A next alpha** is made when 1.1 and 3.6 are checked; it will then carry the island of your own game.

**Robin's three notes of 2026-11-14, built the same day:** (1) "Roast berries" no longer comes up at sea; (2) the big island is at about half the distance (105 tiles of water from the wreck's shore, it was 194); **every older save is dropped by this, the world's layout changed**; (3) the name screen offers Chapter 0 or Chapter 1 to start from (Escape, Restart with nothing, brings the screen back). **To look at:** the name screen (1.1) and the crossing with nothing new popping up (3.6), which puts chapter 0 back to Done; the Chapter 1 start's kit (mine: wooden sword, stick bow, stone axe, pick and knife, wooden shield, quiver with 20 arrows, the rags and leather shoes, 12 wood, 8 stone, 10 fibre, 3 leather, 6 berries, 2 torches, 2 roast boar, 2 roast venison). **Known:** on seed 55 (not the game's own) the nearer big island leaves the ruin Ulfarstad on the elm island (`tests/isles.js`). (The online island differing from your own was solved the same day: see the paragraph above.)

**Chapter 0 was Done on 2026-11-14 and the first alpha is made (commit `c10c4dc1`); it is on the `alpha` branch and online at `/alpha/` since Robin's word the same day.** Its island is the online build's old one (another coastline than your own game's); the next alpha has yours. One thing to look at there: row out from the starter island until the sea turns the boat back with "The end of the alpha" (3.7; the cap follows the shore now, changed the day the alpha was made). **The current chapter is 1.**

**Chapter 0 after Robin's run of 2026-11-13:** everything Checked but the boat's turn (1.13). Colin, AD's 96 headings of the rowboat are in (2026-11-13): it waits on Robin's look at her turn. After that the alpha is made (3.7 tested then). **Robin wants to rewrite Arnor's lines himself:** asked of Alistair, LD the same day where; the Sagabók has a dialogue register and session (`site/index.html#dialogue`).

**The winter ice, first rung (2026-11-11):** in the dev version; `docs/ice.md` says how to try it and asks three questions. Next on it, when you say: ice fishing, wolves on the ice, its sounds.

**Chapter 1 after the looking pass of 2026-11-11** (`docs/chapter-1-checklist.md`, the top line of What changed): nothing of the chapter is Not built now. The crafting list's `new` is a red mark alone: it is on chapter 0's board too, yours to look at. Still not seen by me: Hallveig's and Gamli's marks, a spring, the claim stone after a save and load in the pane.

**Chapter 0 after Robin's run of 2026-11-11:** left to check are 1.10 (the boar quest's `!`), 1.13 (the boat: oars, the turn), 2a.5 (no window light in a ruin), 2c.7 (Take apart), 2d.3 (the map's mark), 3.5 (the controls), 3.7 (the alpha's cap), 4.2 (the ragged outfit, once Colin, AD's pictures are in). **Colin, AD the same day:** the rowboat's hole mended, the salt works set into the ground and the new field gate are in the game; `shirtRag` and `shortsRag` are in the kit (`out/rags`, `assets/sprites/hero-kit/RAGS.md`); the bare hero is the body in its own drawers.

**The ice's sounds are stand-ins** (the creak, the long crack, the break and the splash): references wanted. **Sounds of chapter 1 with no sound yet** (each wants a reference Robin likes before Derek, SD makes it): the loom's beat, an old pine falling and its log split, the claim stone carved and raised, the salt pans' boil, a river's run and a lake's lap, ducks and a swan, the Old Man's roar.

**The Old Man's blow is 40 since 2026-11-11 (your yes).** Before: **The Old Man, measured 2026-11-10:** a blow of his takes 55 of the hero's 100, so two blows kill; with a flint spear the fight is about 40 seconds and 50 thrusts with none of his blows landing twice. Mine to suggest: 40 a blow, so wolf-skin gear lets you take three. Yours to say.

**To play (chapter 0, thirteen items; `/dev/` or `npm start`):**

1. Arnor's workbench: in his broken house no recipe can be made; once the house is mended, the bow and the quiver can.
2. The bow and the quiver are made at the workbench; arrows by hand or there, once a quiver is worn (2b.3).
3. A sword hit: a short red slash and drops. An arrow hit: drops only. No orange dots, also not when a boar is about to charge (2b.1, 2e.4).
4. Shift and click moves things from every row of the bag into a chest and back (2c.5).
5. Building pieces at night: an east or west window lights only the outside; the smoke hole is bigger; the door's light does not cross the hero (2a.5).
6. Arnor gives the boat: a `?` over him and the boat, the boat turns smoothly, the far oar goes under the hero (1.13).
7. The map and the minimap: the arrow follows the boat; `!` and `?` in place of the red cross (2d.3).
8. Every control in `CLAUDE.md`'s Controls list once: nothing doubled or dead (3.5).
9. Save and load at several steps, once from a file (3.1).
10. The error log empty after the run: Escape, Admin, download `errorlog.txt` (needs `npm start`) (3.2).
11. The hero in the undyed shirt from the wreck on, and wild herbs and fallen trees as pictures (4.2, 4.4).
12. The first tools are called Stone Axe, Stone Pickaxe and Stone Knife (4.5).
13. The alpha's cap: I test it when the alpha is made (3.7); nothing for you yet.

**To decide:** `docs/decisions.md`: D5 (the frame log from your work computer) and D8 (the hall's size, once you have built one) for chapter 0; D22 for chapter 1. **Inland water is decided** (Robin, 2026-11-10: lakes and rivers both, on the big island and some islands round, varying sizes, a river also from lake to lake; a first version is in the game, the fresh-water look and the rest in `docs/inland-water.md`; a boat up a river is a maybe). **Turf roofs on byres and boathouses: yes** (Robin, the same day; Colin, AD's to lay in the generator).

## Waiting on a studio

| Who | What | Since |
| --- | --- | --- |
| Colin, AD | How other games announce a new thing to do, for the "Building" board (D1) | 2026-10-26 |
| Colin, AD | The blót's ritual clips and props (the cut-scene uses stand-ins) | 2026-10-29 |
| Colin, AD | Pictures for the cave mushrooms and angelica (stand-ins today) | 2026-10-29 |
| Alistair, LD | 44 `LORE?` marks in the game's code: most have words since handoff 23 and only need the mark taken off; I sort which are left | 2026-10-31 |
| Colin, AD | Nothing waits: every chapter 1 item asked on 2026-11-10 is delivered and copied in. Still open from before: the blót's ritual clips and props, pictures for the cave mushrooms and angelica, the study for the Building board | |
| Alistair, LD | Nothing: handoffs 24 to 28 (2026-11-10) have chapter 1's people, places and lines, copied into `assets/lore/` | |
| Derek, SD | Nothing asked yet (step 5's chisel and step 6's bear when they are built) | |

## After that

- Chapter 0 all Checked: the alpha is made from it (`docs/chapter-checks.md`), and chapter 1 becomes current.
- Chapter 1: its list is built from what exists (two rounds, 2026-10-29) plus what we decide is missing.

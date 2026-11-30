# Chapters: the stages of progression

**Rewritten 2026-10-26** from Robin's new structure (his words marked **(Robin)**; the rest is mine until he says yes). This is the
file to read first when choosing what to do next. `CLAUDE.md` says how things stand; this file says what the player meets where,
what is left, and where each piece of work belongs. The version of 2026-10-20 (chapters 1 to 5, the six-area status tables) is in
the git history.

## What a chapter is (Robin, 2026-10-26)

- **A chapter is a stage of progression, a word for us only.** In the game it is one open world: **no chapter is ever announced**,
  no board, no title. We say "fishing is learnt in chapter 1".
- **A chapter is also a band of islands round the starter island**, each band further out: chapter 0 the starter island, chapter 1
  the islands round it with the big island and its first village, chapter 2 the next band round that.
- **Under every chapter we list** what the player sees, the things he can make and hold, the systems he starts, what the game
  teaches him, anything special that happens, and **glimpses**: part of a later system shown lightly, a hint of what is coming.
- **This is how we make sure the progression stays interesting** without gaps or floods: a system belongs to the chapter where it is
  first met, and a system no chapter has yet goes on the list at the end until it gets one.

## How we work

- **One chapter at a time.** **Chapter 0, the starter island, was Done on 2026-11-14 and is in the alpha (two items changed that evening wait for Robin's look again); the current chapter is 1.** A chapter can be started from on the name screen (Robin, 2026-11-14).
- **A chapter is finished when Robin is happy with it**, in its content and in six areas, each perfected for what the chapter shows
  (Robin, 2026-10-20): models and art; combat and gathering; menus and crafting; the interface; music, sound and effects; the day and
  night. A system is perfected in the chapter where the player first meets it.
- **What belongs to another chapter is moved there** and not worked on now.
- **Foundations** (saves, memory, the generator) are done when a chapter needs them.
- The studios work to the same chapter: Colin, AD on its art, Derek, SD on its sounds, Alistair, LD on its people and words.

## Rules for the whole game, as they now stand

- **No announcing boards** (Robin, 2026-10-26: "I dont like the look of the board at all"): the big-step boards go ("Building",
  "The raft", "A boat", "You have left the island"). Something is announced in a more discreet, immersive way: **the big turns in the map's lettering** (Robin's pick F, built
  2026-10-26: a season, an island, a water, a village fading in by name); for a new thing to do the way is still open (Colin, AD is
  looking at how other games do it), and until then "Building" keeps its board.
- **Quests** (Robin, 2026-10-26): a basic quest system that can point the player in directions through the world. **Never a big
  checklist.** A quest lives in the book: what was said in the talk, summed up, and what needs doing, **in words, not counts**. Robin's
  example: "X has said the rite is at the end of the season, and they think a wolf would be a greater offering. Wolves are mostly out
  at night, but I'm sure they find places to hide during daytime." Never "kill 10 wolves". (This widens the old rule "no journal, no
  checklists": the book holds what was asked of you, nothing more.)
- **Big animals are butchered, not looted** (Robin, 2026-10-26): a big animal killed in the field gives nothing until it is carried
  to a butcher's table and butchered there, which gives much more meat and leather than a kill gave before. No fire needed by it.
  Adders stay as they are for now.
- **Weapons come one at a time** (Robin): each chapter adds a few, the first ones wood and stone.
- **Arrows are a thing you make and use up** (Robin, 2026-10-26): simple wooden arrows first (a new model; the current arrow saved
  for later).
- **The altar is introduced at the village's first blót** (Robin, 2026-10-27: "I want the Altar to be introduced to the player at the village, then the player does the second one once he has built his base himself on another island"): the stone altar is on the Building board only after it (key `villageBlot`).
- **The blót is the rite at the altar, and nothing else** (Robin, 2026-10-26: "Blot and rite is the same thing. We can call it Blot from now on"): no blót at a fire. A season is turned only by a blót at an altar.
- **Runes are placed, not scattered** (Robin, 2026-10-26): **the Bash and the Dash are base abilities**, not runes; **runes from deeds stop** (the first boar, wolf, night, graves and blow); **the runes sit in buckets by tier, by how strong and how wild they are**, and a blót offers from the bucket its place in the game allows; **the first pick is scripted**: two non-combat runes, one passive and one active (gathering and the like), and the player chooses one: **the Stone-biter** (active, the swing: a held pick blow leaves the rock's weak spot) **or the Strong back** (passive, the heart: a heavy thing on your back slows you less) (Robin's pick, 2026-10-26). **Three buckets plus the legendary few**: gentle, strong, wild (Robin); after the first blót **the animal offered decides the bucket, capped by the chapter reached** (Robin).
- **Arrows are carried in a quiver slot** in the gear panel, outside the bag, and the bow shoots from it (Robin, 2026-10-26).
- **Quests go in the book's own half**, a Quests tab on the right with Runes, Hird, Beasts and Home (Robin, 2026-10-26).
- The older rules hold: big events, not a boss ladder; harder never means punishment; no gates, keys or locked doors; the compass
  means something, the details are generated; reward, never punish; real Viking-age things first; editor first, numbers in data.

---

# Chapter 0: The starter island (current)

**Summary.** You wake at the wreck with nothing. You learn to make tools and simple clothes, hunt and butcher, mend Arnor's house
and sleep in it, keep a fire, and earn Arnor's boat by helping him, and you leave.

**Status (2026-11-14): Done; its checklist is `docs/chapter-0-checklist.md`, and the alpha `alpha 0.1` is made from it.** Before that, **(2026-10-27): built** but for the glimpses (proposed in `docs/glimpses-chapter0.md`, waiting for Robin); the "Cooking" tag built 2026-10-27; played through by script on 2026-10-27 (`docs/playtest-2026-10-27.md`) (`CLAUDE.md`, "Chapter 0 as rebuilt"):
the wooden sword (the strong stick renamed, a sword not a blunt weapon, very weak: Robin, 2026-10-26), leather shoes, the bow, wooden arrows and the quiver, butchering at Arnor's table in Colin, AD's pieces, his two
quests in the book's Quests page, his house mended with the Building board (a plank wall only in its marked gaps, 2026-10-27), the straw bed and waking by it, berries raw with their wait, no
wolves, altar, cooking or free building, his boat mended overnight and given; the steading tidied of what a farm would not have.
Robin has not played it through yet.

| Heading | What (Robin, 2026-10-26, unless marked mine) |
| --- | --- |
| **Sees** | The wreck, the island, the burnt steading and Arnor, boars and deer. **No wolves on the starter island.** No altar. |
| **Makes and holds** | Basic tools and weapons. **The Wooden Sword** in place of the club (first the "strong stick": "it makes more sense to be hitting with a stick than to create a club"; renamed on 2026-10-26: a sword's traits, very weak, not blunt). **A basic outfit: chest, trousers and leather shoes only** (fewer things made at the start). **A bow and simple wooden arrows**, to hunt deer. |
| **Starts** | **Crafting** basic tools and weapons. **Butchering**: a big animal carried back and butchered on **the butcher's table at Arnor's** (the first place it can be done; it also brings in carrying before the altar). **Basic building, by fixing Arnor's house**, which teaches comfort and its needs. **The fire**: comfort, and health back over time close to it. **Quests**: the first ones Arnor's. |
| **Food** | **Roast meat at any fire from the start** (Robin, 2026-10-28: meat you could do nothing with felt awkward; it was "no cooked food on the starter island"): on the starter island a fire cooks roast meat only; the better dishes (stew, the fish dishes) are the village's in chapter 1. Berries eaten raw for a little health, with a 2-minute wait between. What is only for cooking carries a **"Cooking"** tag. |
| **Home** | **Arnor's house**; the player sleeps on the spare **straw bed on the floor**: the place he wakes until he builds his own village. |
| **Teaches** | Gathering and making, hunting with the bow, carrying and butchering, comfort, the fire, quests in the book. |
| **Special** | **Arnor's boat.** The first boat is simple, no colours to choose: **Arnor mends his broken boat and gives it to you for helping**, mending the house, a boar for the bow's sinew, then **a meal of deer cooked for him** (Robin, 2026-10-28 and 2026-10-30: the bow's string is a boar's sinew; the deer shot with the bow, roasted at a fire and handed over; each quest moves only when you talk to him; the meal runs the day to night, the boat is ready by the morning). The book guides it: a first quest at the wreck ("look around the shore"), and after the boat the quest East. Leaving is the end of the chapter. |
| **Glimpses** | Mine to propose: the altar-like butcher's table before the altar; Ormr's raid in the ruin and its graves; the big island on the horizon. |
| **Decided since** (Robin, 2026-10-26) | **The flint sword goes** from the steading's chest. |
| **Building in chapter 0** (Robin, 2026-10-28: "half" building felt awkward, and Valheim does not explain base building, so be more open; it was "no free building" on 2026-10-26) | **The workbench opens building, as in Valheim**: before it the board holds the workbench, the campfire and the comfort pieces, and while Arnor's house quest is open the plank wall for its marked gaps; **once a workbench is built, every wood-tier piece is open everywhere** (walls, floors, roofs, doors, bed, chest, fences), and the rest by what is found. Arnor's house stays the first quest, its gaps marked as a hint, nothing restricted. |
| **Open** | Whether the steading's other houses stay as ruin. |

---

# Chapter 1: Home water

**Summary.** The big island, with the first village, and the islands round the starter island. Wolves at night, the village's rite at
the season's end, and the wolf you bring to it: the chapter's main goal. The village's shipwright then gives you the way further out.

| Heading | What (Robin, 2026-10-26, unless marked mine) |
| --- | --- |
| **Sees** | The big island and the islands round it, **varying small unguarded villages** on them. **No trolls**: the cave is **an abandoned cave overtaken by wolves**, with **traces of trolls having lived there**. The player **hears stories of trolls**: they have mostly gone north, for the cold and the long nights. **No copper or better tools.** |
| **Makes and holds** | **One new weapon, still wood and stone: the Spear** (mine to propose, Robin: "just call it spear"), good against wolves. **The knock-out cudgel**, usable only on a wolf with low health, so it is a challenge and teaches switching weapons. |
| **Starts** | **The better cooking** (stew, the fish dishes), learnt in the village; roast meat is known from chapter 0 (2026-10-28). **The first blót and the runes**: the player joins the village's blót when summer ends and learns the rune system there (the scripted first pick). **Fishing**, taught by a fisherman on one of the islands round. **Free building** is open from chapter 0 (the workbench, 2026-10-28); was "Free building, with Arnor, in the summer, before the first blót" (Robin, 2026-10-26: "Arnor comes to the island before the first Blot so you can start with your base building in the summer"). |
| **Threats** | **Wolves are a threat to the village, out only at night.** |
| **Main goal** | **To join the blót, bring a wolf to the table.** The quest in the book in words (Robin's example above). |
| **The seasons** (Robin, 2026-10-26) | **The game starts in summer**, and **the first summer is shorter** than the others (about 4 days in place of 6; later seasons keep 6). The first blót, the village's, ends summer: **it is held at the next dusk once summer is due and the player has brought a wolf** (early, "a few nights yet"; late, at once; nothing missed). **The next, the autumn blót, is held at the player's own altar at the first base he built; how to raise the altar is taught after the first blót** by whoever leads it. Winter waits until the basics are down. |
| **Quests** | **Find Old Aslak's brother**: "He should be somewhere on this island"; he lies in the depths of the cave. (**The old story of the arm ring goes**: Robin, "We no longer have the armring".) |
| **The way out** | **The village's shipwright** (mine, Robin's yes): once you are taken in at the blót, he builds you a small sail boat from wood and a sail the village weaves, and the sail is what carries you past the swell at home water's edge. |
| **Reasons to go round** (mine, Robin's yes) | The fisherman; a small village trading what the big island lacks; an island with yew for a better bow; rumours. **The islands must be interesting and of value**, and **varied places to want to build a base on** (Robin). |
| **Glimpses** (mine, Robin's yes) | A southern trader at the village with copper goods; a raided village's ruins; **troll traces in the wolves' cave** and old bones or tracks pointing north. |
| **Decided since** (Robin, 2026-10-26) | **Arnor does not join as the first hirdman.** **The moose and the bear are saved for later** (on the list below). |
| **Your own home: Arnor resettles** (Robin, 2026-10-26, "Arnor can become your first villager then"; changed 2026-10-28) | Later in chapter 1, **Arnor comes over to the home the player has built** (on a trader's or the fishermen's boat): he cannot stay at Thorgunna's among the graves and wants to start again. He becomes **the first villager of the player's home and its smith**, works about the place, and brings in copper and the blacksmith (the glimpse of chapter 2). **He no longer teaches building**: the player builds from chapter 0 (2026-10-28). |
| **Robin's notes of 2026-10-29** | **Wolves hunt in packs of three or four at night, which is why the player goes to the cave: there they are met one or two at a time.** **Recipes are learnt by E at a pot in a village** ("you already know how to cook X" or "learnt how to cook X"). **A meat for each beast**, for different dishes, berries too; **mushrooms in caves, an edible flower outside the starter island** (angelica, mine). **The shipwright's craft from Old Aslak**, Hogni's brother, both shipbuilders: once Hogni is found he opens a shop where materials are traded to learn the shipwright's craft and the ship's looks, a little of many things, not much work. **Customizing a built ship** (asked; built: Refit at your shipyard). **Wolves fear fire and keep their distance from a torch held up.** **A torch goes in the shield slot**, and the shield bash becomes "set fire". **Built in round one and round two** (`docs/state/game.md`): round two the village's blót with the wolf (Hallveig, ár the first rune), the fisherman Gamli, Arnor resettling; **the blót's cut-scene waits for Colin, AD's cut-scene tool** (Robin, 2026-10-29). |
| **Robin's decisions of 2026-11-10** (a questionnaire; `docs/chapter-1-checklist.md` is the list) | **Three islands with a reason**: the fisherman's, a trading hamlet, a yew island; the rest are places to build a home, each with one good thing. **The chapter ends when you are able to leave**: no farewell moment. **Your home: the first claim stone raised, and Arnor its only villager**; more people in chapter 2. **Seasons are independent of chapters** ("It doesnt matter"): no season is tied to the chapter's start or end. **A lone bear** (brought forward from "saved for later"): on the yew island, a beast to avoid at first, then a hard, optional hunt; its pelt the chapter's best. **New gear: flint gear** (flint tools: axe and pick; flint weapons: sword and knife beside the spear; flint arrows) **and stronger leather gear with wolf skin added**. **Flint lies on the beaches of every island round, never on the big island**, so the gear is a reason to sail. **Trade is barter**, things for things, as Old Aslak's lessons. **The mountain**: the wolves' cave, **a lookout** that shows the islands round, and **something rare to gather** only up there (what it is: mine to propose). **No practice ground for building. Nobody joins as a hirdman.** **Glimpses of chapter 2**: a southern trader with copper goods, a raided ruin, the troll traces, and rumours from villagers. |
| **Robin's decisions of 2026-11-10, second round** | **The rare thing on the mountain is a healing herb** (mine: roseroot on the high rock, a healing drink, the only one in the chapter). **Wolf-skin gear: a cloak, a hood and a lined tunic**, a little more armor than leather each, and wolves notice you from less far. **The trading hamlet takes things you gather** (flint, wolf pelts, deer leather) **and gives salt and what you need for a loom**: not linen itself. **The loom is a new bench at your home** where sailcloth "and other stuff" is woven **from wild flax gathered** on the islands round. **The aim: the new ship can be built once you have done most of what the big island and the islands near it hold**, "in a balanced way". **A new tree that needs at least a flint axe**, giving **single, bigger logs**: for masts, a sitting log, and new thicker, "more loggy" walls and floors; the sail ship needs its log and flint tools. **The bear is very hard** (six times a wolf's health, two blows fell you unarmoured); **its pelt is big enough for a rug and a cloak**; it stays optional. **The home islands should feel a little different, so you find places interesting to build at**: land features, a resource and an old ruin, mixed. **Flint arrows**: five for a flint, a wood and a fibre, a quarter more damage. **The claim stone is made of stone and a wolf's blood, not tied to a blót** ("that makes it confusing"); **laid flat on the ground, carved with E, filled with blood with E, raised with E** (Robin asked whether that is monotonous: D29). |
| **Robin's yes of 2026-11-10 to two of mine** | **the claim stone's three acts** (Robin's yes, 2026-11-10): carve is E held about four seconds, the chisel ringing and chips flying; fill is one press, the wolf's blood poured and running red along the carving; raise is E held as he heaves it upright, then the place's name in the map's lettering. **the big logs come from old pines** (Robin's yes, 2026-11-10): tall and thick, a stand on two of the islands round and a few at the mountain's foot; a log is a heavy thing, carried, and towed behind the boat. |
| **Robin on the bear, 2026-11-10** | **The bear needs no island of its own** (Robin, 2026-11-10, later the same day): it lives on one of the islands round, the generator's pick. **It is a named bear, an old one of its kind: a miniboss, old and weakened** ("meeting bears after this will be even more dangerous"), so the locals can speak of him (the lore's "the Old Man"). **Killing it gives a craftable cape, the best of chapter 1, and a rune** (the rune: noted, Robin comes back to it, D46). **No yew is used at all** (Robin, 2026-11-10, later still): the third island's reason is **elm**, for the better bow, **and elm gives new building options too, a floor, walls and more** (mine: finer, paler boards beside the old pine's thick logs; the island's name is the lore's, Barlindey goes). Where the rows above say yew, read elm. |
| **Robin on steering, 2026-11-10** | **Clues steer you to the islands, subtly** (Robin, 2026-11-10): what people say leaves **a question mark on the map where the island is** ("Theres an old bear walking around the woods at X island, i'd be careful around that area", "I heard greater weapons can be created from flint"); nothing is stated as a goal. |
| **Robin, 2026-11-10, in the evening** | **The chapter ends when the player has built the new boat and sailed out into the deeper waters.** **The Old Man's rune is "bear strength"**: one of carrying two animals at once or carrying animals without being slowed, mine to choose (built: what you carry does not slow you, its first tier; two beasts at once is its third, not built). **No jarl in chapter 1.** |
| **Robin's answers of 2026-11-15** (after the played run, `docs/chapter-1-goals.md`; built) | **The blót gates the ship**: Old Aslak teaches the sail only once you have stood at the village's blót. **Three islands for the ship**: flint on every beach, the old pines on one island, the flax on another, neither on the island nearest the landing (mine: the flax at Ulfar's ruin where the Old Man walks, the pines on a home island, two pines at the mountain's foot). **The Old Man harder**: pace 60 and a blow that is harder to block. **A butcher's table of your own** once the claim stone stands. **The chapter about double its length**: those, and a dearer ship (18 timber, 6 sailcloth, rope, salt). **Old Aslak's village is the nearest place to the landing.** **A villager's clue is his first words.** The night is decided later, with the wolf-skin gear and winter. |
| **Robin's second answers of 2026-11-15** (after the second played run, which came to the same hour; built) | **Chapter 1 should be longer by play**, about an hour and a half on a known path. **Old Aslak teaches the sail only to a man with land**: a claim stone of yours must stand (about three minutes more; the rest of the half hour is not chosen yet). **The Old Man walks the flax fields** and is met when you gather. The blót gate is left as it is. The rowing is judged once Robin has rowed it. |
| **Open** | Nothing waits on Robin; the numbers are first settings. The mountain's copper veins go (no copper). |

---

# Chapter 2: The first band out

**Summary.** The next band of islands round chapter 1. South and north are decided; east and west are saved (Robin: "I need to work
out more ideas").

| Heading | What (Robin, 2026-10-26, unless marked mine) |
| --- | --- |
| **South** | Islands more developed, with bigger towns. **At least one especially big island with roads and big towns**; the islands round it smaller towns and villages, **the ones the player first tries raiding, with guards**. **Copper by looting and pillaging.** **The big town has a high seat with a powerful Jarl**, who has a reason not to care that the player raids the villages round him, so the player can learn and practise (mine, Robin's yes: they are rivals who stopped paying him tribute, and he is glad to see them humbled; Alistair, LD's to tell). **The big town has a purpose to visit: the first merchants to buy from**, for example the equipment to set up a blacksmith. |
| **South, built as a test scene** | **Robin, 2026-11-30:** the massive town is built from the bottom of its island to the top, uphill, with the jarl's castle at the very top; it is entered from the south; villages are spread round and down under it like an anchor on the map, with roads all over and harbour villages on the sides. **Built** (`game.html?scene=south`, mine in every number): an anchor-shaped island, the town in three walled wards up two terraces (lower town, upper town with the church, the castle), a landing with a trading post under the south gate, two villages, two harbour hamlets in the bays, places out along both arms, four small islands round with the first raids, roads between. `docs/state/world.md`. **Not yet:** in the real sea's south water, the jarl and the merchants, names, a true castle. |
| **North** | Colder and drier. **Many caves and trolls. The Trollvinir family town.** Copper from the caves. |
| **North, started as a test scene** | **Robin, 2026-11-30:** "I want things that require a lot of new art and design", then "work out the art and designs of the norths cold land". **The plan (mine but where marked):** one long cold island, a mountain spine along its north, a fjord cut into its south; **Skuggaby at the fjord's head, built round the troll cave's mouth, every lane roofed over so its trolls can walk in it by day** (Robin's canon of 2026-10-21, `place.skuggaby`; from the fjord the town reads as one mound of turf roofs under snow with smoke coming out); cold heath below, snow above the tree line all year, the plateau the rime-thurs's ground; copper in the caves; the cave goes down by stairs and the first three are chapter 2's (Alistair, LD: the Trollvinir never go below the third stair). **The trolls:** the tussar household in the cave's first hall, friendly, met as people, paying what they owe in copper; trolls in the town only under a roof or in the mountain's shadow; **the rime-thurs (7.2 m) walks in the dark and in falling snow and by day lies as a long white hill in a snowfield** (Colin, AD's troll page; to-stone is his end only). **The town's mood (Robin, 2026-11-30):** "cozy romantic winter village", almost magic Christmas with nothing of Christmas in it, a cozy mystical feel, the air cold and the light darker than elsewhere. **Built for it:** the scene is drawn in a long blue dusk by day (`SHADE`, in the drawing only: the clock, sleep and the people's day go by the real hour; its colour `SHADE_RGB` is set so the lying snow lands near Colin, AD's `#6174ab`, measured `#6577a5` in `docs/pictures/north/mood-3-amber-full.jpg`; **in the shade every light is amber** (Colin, AD: "blue everywhere, warm only where a flame is"): the shade's colour is drawn over toward `AMBER` by the light's strength, never added to (that gave a whitish lavender that read as moonlight), an open fire at the night's full strength with a tight pool, windows and lanterns at 0.6 of it, a lit window's light on the ground a soft half-ellipse at the wall's foot reaching about a metre and a half (`poolShape` in `src/build.js`, every lit window in the game: the trapeze read as a lamp's beam; `docs/pictures/north/mood-4-soft-pools.jpg`); **in the shade a figure is lit a little more than the ground** (Colin, AD: "actors must stand off the ground in value alone"; `SHADE_FIG` 0.14 in `figLit`, the warm lift a fire's near side lays on a figure, about his (132,142,179) against the ground's (101,122,179); the hero, people, beasts and trolls, no set piece or building; `docs/pictures/north/tussar-2-figures-lifted.jpg`), and the hero's torch there is amber as the other flames; **a house's lantern by its south door is Colin, AD's horn lantern on its bracket** (`assets/props/lanterns`, lit and unlit, in every village: `lanternLit`; hung to fit a 40-unit wall, on a higher wall drawn higher by the difference), with a small halo on its flame and the dark cleared at the flame so its amber panes show (`docs/pictures/north/mood-5-lantern.jpg`); his post and hanging lanterns are in the folder and placed nowhere yet; measured under a window `#8e7a77`, by the fire `#896c55`), snow falls (`WTH.force`), and a stand-in village named Skuggaby (an ordinary village, `northPlan`) stands under the cave's mouth by the fjord's head, its windows lit and its roofs under snow: `docs/pictures/north/mood-1-dusk-village.png`. **Built:** `game.html?scene=north`, two rungs: its own island (`World.NORTH` in `src/world.js`: a mountain spine with foothills and a plateau, two unequal lobes of heath, a long winding fjord between them, the cave's mouth at the low ground's edge by the fjord's head, `caveLow` and `caveNear`), all in the cold climate (`spec.climate`) and in winter; the chart is `docs/pictures/north/chart.png` (`node tools/visual/south.js 25 north`). A stand-in to walk on: the look is the winter grade over the summer ground until Colin, AD's cold ground comes, and the shape is mine until Colin, AD draws the fjord (the west lobe longer than the east, four knuckles that make the fjord wind, three skerries, the terraces in overlapping steps). **Asked of the studios the same day:** Colin, AD a look board for Robin, the cold ground as tiling pictures (snow, crust, bare rock, frozen heath), the cold land's set pieces, Skuggaby's kit (tarred log walls as a Build material, the lane roof's surfaces, the cave mouth as the town's gate), the tussar family with my clip list, the rime-thurs under 60 MB of sheets; Alistair, LD the names, Skuggaby's people, how the tussar speak and what they want, the rumours. **Robin's word on the look board (2026-11-30, typed to Colin, AD): "Looks amazing. Remember is has to be practical to walk around also, and work as a city."** The look stands; the town is planned for walking and use first (lanes three tiles wide and the main one four, loops and no dead ends, every door on a lane, a roofed square before the hall big enough to trade and to fight in, a well, the smith and the copper works, stores, boathouses and the jetty, a place to trade with the trolls, the roofs' fade wide enough to see the way ahead). No answer on northern lights. **Skuggaby is a template of the settlement generator, not laid by hand** (the design's rule: nothing handcrafted): Colin, AD writes the archetype in `src/village.js` and runs the audit, I build the game's side (the lane roofs and their fade, the lanterns, the town's place at the cave's mouth, the fjord's head to his measurements). **Colin, AD's look board (2026-11-30, `out/north_look/NOTES.md` in the Art Director's folder):** the valley lies in the mountain's shadow, which is the town's name, with the low sun warm on the peaks and the plateau only; every light has a source (a lantern post where each path comes in, one inside every lane mouth, the smoke holes lit from below); smoke straight up, big soft flakes, breath on every figure; every lane troll-high (the eave at least 3.3 m, three tiles wide, the main lane four); the town a circle about 25 tiles in radius, its middle 15 tiles south of the cave's mouth; the fjord's head 22 tiles across with 42 tiles of low ground up to the cave. His suggestion, not decided: for an hour at midday a band of sun crosses the town, which is what the roofs are for. **Skuggaby is laid** (2026-11-30: Colin, AD's archetype `skuggaby` in `src/village.js`, `growShade`, audited by him: 20 of 20 doors reached, 4 loops; the hall against the cliff with its door south onto a square, two rows of houses bowed round it on east-west lanes with every door south, a flank lane each side and a main lane four tiles wide up the middle, a well, a smithy, two boathouses; `V.lanes`, `V.square`, `V.lanterns`, `V.trolls`, `V.laneEave` for the game). `northPlan` sets its site's top middle at the cave's mouth, and the valley and the fjord's head are shaped to hold it (`World.NORTH`: 76 tiles by 54 of low ground between steep walls, the water's head at its south edge). Seen from above in the game with its lit doors and windows: `docs/pictures/north/skuggaby-1-laid.png`. **The house trolls stand in its square** (a first rung: `docs/beasts.md`, the troll race). **Not built:** the lanes' roofs and their fade, the lanterns on posts and in the lane mouths, tarred walls, a way up from the valley to the heath (the one slope the generator gave is at the island's south end), roofed lanes, any troll kind, the snow line. |
| **East and west** | Saved for now (Robin). |
| **Open** | Silver and buying (merchants mean a currency); how the raid's systems are taught one by one on the small towns; whether home water can be raided after the first raid (the old canon: raiding home opens in the second circle). |

---

# Systems that need a chapter

Everything the game has, or has decided, that no chapter has yet taken (Robin, 2026-10-26: "a category of 'systems that needs
placement in chapter' ... so we have a list"). A system leaves this list when a chapter takes it. **B** built in the game, **P** partly,
**N** not built.

| System | What exists | State |
| --- | --- | --- |
| **Pets** | `docs/pet.md`, a family close with animals (Robin) | N |
| **Your own village** | The claim stone and its reach, places (the sleeping place built; the hall, hearth, storehouse, smithy, weaving, woodwork and grove places waiting), mending | P |
| **The hird** | Recruiting, jobs at workplaces, eating from chests, the muster, following; **the hird's own building** (Robin, 2026-10-25); **Arnor is not the first hirdman** (Robin, 2026-10-26): who is, is open | P |
| **Your own ships** | The naust and its panel (sizes, colours, fittings: Raider, Cargo, Voyager), the karve, the longship, the fleet | B |
| **Your own altar and blót** | The stone altar you build, the storm's offer, binding at the altar; the blót at your own fire to turn the season | B |
| **Winter and the ice** (Robin, 2026-11-10) | In winter you cannot sail, but **the sea freezes and carries you, with danger**: ice thick and white near shore, thinner and darker further out, so only islands close by (the same zone) can be walked to; on thin ice it creaks and cracks spread, and standing or running on it puts you through (cold water, a swim back, a little health; walking calmly and carrying nothing heavy keeps you safe longer); **ice fishing**; **shadows of fish under the ice**. A season turns only at a blót at an altar, so winter always starts at a village or at home. **A first rung is built** (2026-11-11, `docs/ice.md`): the ice carries the hero, thin ice creaks, cracks and gives way, fish shadows; ice fishing is not. | P |
| **The year in play** | Seasons and weather drawn; what a season gives (winter takes berries and grass); not built: the ice shutting the sea, bolder wolves, the events after winter | P |
| **The rune kinds beyond the body** | Gathering, sailing, raiding and cooking runes (45 in all, 41 built) and which come where | B |
| **Metals and their stations** | Copper (chapter 2), the furnace and bars, charcoal and the clamp, iron and bog iron, the bloomery, the mason's bench and stone walls, timber frame. **Arnor, the old smith, brings in the blacksmith once the player has found copper ore or a bar** (Robin, 2026-10-26) | B |
| **Armour and shields** | The wooden shield and the bash, the leather cap and coat, mail, the nine helms; the painted shield | B |
| **Weapons after the spear** | The flint sword, the axe as a weapon, the seax, the Dane axe, the maul, the sling, the javelin, the throwing axe | B |
| **The fight's depth** | The parry and its chain, the finishing blow, the perfect dodge, the shield bash, fighting two or three, the shield wall: where each is first needed | B |
| **Sneaking** | C, half pace, seen from half as far | B |
| **Traps** | The trapper's bench, the Tripper and the Poison (the Trapper rune) | B |
| **The raid's parts** | Doors and locks, the ram, fire and the bucket brigade, theft seen, bodies found and dragged, thralls freed, your lost men won back, the yield, the feast, crypts and catacombs with the priest's keys, cellars, word spreading, the six defence plans | B |
| **Destruction and mending** | Breaking walls and furniture, roofs falling, burning, mending | B |
| **Livestock** | Hens, goats, sheep and cows in the villages; killing them is theft; not built: eggs, the dog | P |
| **Trading and currency** | Merchants (chapter 2's south), silver | N |
| **Reputation** | Counted in places (coffins opened, raids), not used | N |
| **Rumours** | The lore's rumours (whisper, lead, truth) in the data; how they surface | N |
| **The map's claims** | Renaming a place once claimed (renaming built, claiming not) | P |
| **The mountain's places** | The lookout, the waterfall, the rock shelter | B |
| **Big beasts** | The moose (Robin, 2026-10-26: saved for later; **the bear is chapter 1's**, Robin 2026-11-10) | B |
| **Trolls and väsen** | The trolls and Hårungen (chapter 2's north), the draugr, the huldra, Näcken, the bysen, the forest troll, the Gape, the three-headed troll, Trollmor | P |
| **World monsters** | The kraken (the World monsters editor) | P |
| **Bees and honey** | Bee skeps, honey as a key | P |
| **Cooking beyond the first** | Fish dishes, the drying rack, the feast | B |
| **Rest and comfort buffs** | Rested under a roof for comfort × 2 minutes, the heal by a fire and in a room | B |

Met everywhere from the start, no chapter needed: walking, wading and swimming, the map and its marks, the Lore Book, talk, the day
and night, the weather.

---

# Foundations (no chapter: what every chapter stands on)

| Work | When | Status |
| --- | --- | --- |
| Saves that fit (the painted ground as a diff) | done | Built (2026-10-20) |
| Sheets loaded when used and let go | done | Built |
| The per-frame packer | done | Built (2026-10-21) |
| The world as waters (the generator) | done | Built (2026-10-20) |
| **The bands of chapters in the generator** (the islands of chapter 1 interesting and of value, places to build; chapter 2's south with its big island, roads and towns, its north with caves) | chapter 1 | Not started |
| Performance: the frame log's SPIKE lines | always | Watched |

## The checklist for finishing a chapter

**Since 2026-10-30 each chapter has its own list of items, each Built, Checked by Robin, To fix or Open** (`docs/chapter-checks.md`,
Robin's rules: a change moves an item back to Built; a Done chapter that changes goes back to Not done; only checked chapters reach the
alpha). Chapter 0's is `docs/chapter-0-checklist.md`. Before a chapter's list is written:

- [ ] Its table above answered; questions for Robin asked
- [ ] Built in a test scene first where it helps, then in the game
- [ ] A headless test for every rule that can be checked without a screen (`npm test`)
- [ ] Played through by script
- [ ] Its checklist written; then Robin checks it item by item, and what he finds is fixed and checked again
- [ ] Every item Checked: the chapter is **Done**, the alpha is made from it (`docs/chapter-checks.md`), the next one becomes current

**Asked of the studios for chapter 2 and onwards (Robin, 2026-11-24; concepts, not yet placed in a chapter's table):** Slavic/Baltic pirates (no Caribbean look: no tricorns, flintlocks, cannons or Jolly Rogers), with characters, their village and the threats round their waters; and tropic islands with threats, an ancient civilisation with spiritual lore, temples and thick jungle in place of villages, humid and warm. Colin, AD presents the boards to Robin; Alistair, LD's proposals are the Wends and the Warm Isles.

**Trolls by chapter (Robin, 2026-11-24):** chapter 2's north has the troll race in its kinds and some huge ones wandering the cold land; the biggest (the ones walking in the depths beside the cave paths, and the boss in the deepest cave fought by its hands) are chapter 3's. `docs/beasts.md`, "The troll race".

**The three boards decided (Robin, 2026-11-25, through Colin, AD: "Go with your choices"; the picks are Colin, AD's, in `C:\dev\SG\Art Director\out\<board>\DECISIONS.md`; nothing is built before its chapter):**
- **Trolls** (`troll_race`): chapter 2's north gets the friendly tussar family first, then the rime-thurs (7.2 m) in the open snow, the brute in the cave, the jutul and the crawler; the three-headed troll waits for a remake; chapter 3 has the deep walkers and the mountain king fought by his hands. Detail in `docs/beasts.md`.
- **The Wends** (`concept_baltic`; chapter 2 and onwards): the spearman and the war-chief first, then the priest; the red god's roof on the chalk cliff; one white horse for the omen rite, riders only if the game wants them; the raider with no shields on her rail; the drowned one man-sized; a pen of captives on the beach as a quiet set piece. **Open, mine and Alistair, LD's:** whether the captives can be freed and what that does; the false fire on the spit in fog as a sailing threat.
- **The Warm Isles** (`concept_tropics`; a later chapter): black basalt, the face in the roots seen first on landing, heliconia red as the hot accent, a lighter haze with afternoon rain; temple doors to the north (the one place the south-door rule of villages does not hold); the crocodile, the leopard and the cassowary; stone guardians that wake, the shut eyes opening as the tell. **Open, mine and Alistair, LD's:** the guardians' fight and what wakes them; how the isles lie within reach (question 65).

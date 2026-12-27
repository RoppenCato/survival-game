# The 3D hero, reviewed (2026-12-27)

**Status: built, 2026-12-27** (Robin: "Fix all the hero things"), in `3d/` on `3d-island`; how it works is in `3d/README.md`, "How he moves" and "The hero's model". The outfit has the colours the
reviewers picked. The camera easing aside in a fight is a switch in the menu, off until Robin has tried it. The combat animator then looked at the rebuilt movement a second time: most old findings
cured, twelve new ones, fixed the same day (both hands on the spear, the shield clear of the sword and the arm, no jump in a stroke's first frame, the dash's end, a light blow that shows, breath in the
drawn bow, the sprint's flight, the jump's shapes, a glance that is not a twist). **Left:** the tunic's hem zigzags when he bends to pick something up; the grey trousers go a little blue in shade. How it
feels in the hand nobody has judged. The rest of this page is the list as it was written.

Robin's ask: "Have three other agents, acting as expert art directors and animators try the hero character. Then they
discuss among each other what can be improved". Three reviewers (character art, movement animation, combat animation) played him by script, measured him, wrote 20 findings each
without seeing each other's, and then argued it through in two rounds. All three agree on the list below, except where it says so.
The full reviews, with every number and the proposed values: `docs/reviews-3d/hero-A-1.md` to `hero-C-3.md` (their picture names point to a scratch folder that is not kept).
**Not judged by anyone:** how it feels in the hand, and sound. Codes like B1 name the finding in the full reviews. Work: S small, M middle, L large.

## The first ten, in order
Nos. 1 to 5 need no new animation clips.

| | What | Why | Work |
| --- | --- | --- | --- |
| 1 | **The chest keeps the aim while the legs walk** (B1 B3 C1) | Walking with the bow drawn he aims 90 to 170 degrees off; going left he aims at the camera. On guard, a step to the side turns the shield 90 degrees away from the enemy | M |
| 2 | **Hands and shield always led, and moved, never swapped** (C2 C7 A3 B14 B9) | The guard goes up in a single frame. The arm goes through the shield on the run and in every cut. The guard's hands hang nailed in the air | S-M |
| 3 | **The blow he takes** (B2 C9) | His hips fly 2.2 m back and are pulled 1.1 m home like a rubber band, and he shows no pain until it is over. A light blow gets its own small motion | S |
| 4 | **Colours in three steps** (A2 C18) | From behind he is one brown shape as bright as the grass. Tried: a pale undyed tunic, dark yoke and belt, grey trousers | S |
| 5 | **Three plain faults** (B, C10, C15) | He runs on the spot against walls. A cut pressed while the guard is up does nothing but costs stamina. The star of a hit is drawn over his own back | S |
| 6 | **Two ways of standing, and a head that looks** (A6 B15 C12) | At rest he sways 22 cm and looks tired. In a fight he stands like a man at peace between cuts. His head never looks at anything | S, then M |
| 7 | **The joins between movements** (B12 B16 B20 B7) | Dash into run, walk into run and stopping in the sneak are out of step or freeze him on one leg | S |
| 8 | **The three cuts, the block and the parry** (C3 C4 C5 C8 C6) | The first cut passes over a wolf, the others stop beside the target, the third has no weight. A block moves nothing but his feet | M |
| 9 | **A true sprint, then the dash back and to the side** (A4 B4, B6 C13) | Sprint is the run played faster. The two dashes are one frozen crouch in the air | M |
| 10 | **Clean clothes, and two hands on the axe** (A5 A15 B19 C20, C11) | Skin shows through the sleeves, holes in the trouser legs. The axe stops 30 cm short of the bark | S, M |

## Everything, by category

### Standing
- Sway cut to a third, one leg straight, chest up, breath seen in the chest; every 8 to 15 seconds he looks about or shifts his weight (A6 B15). S-M
- A ready stand only with an enemy near, eyes on the enemy (C12). M
- The drawn bow and the guard breathe a little; now nothing moves (B9). S
- A held crouch for the sneak (B7 A17). S-M

### Walking, running, stopping, turning
- A sprint of its own: longer stride, 20 to 22 degrees of lean, elbows high behind (A4 B4). M
- One step clock for walk, jog and run (B16); a start that pushes off (B20); the dash passes straight into the run (B12). S
- Standing still when a wall stops him (B, new). S
- Leaning into turns, 10 to 12 degrees at a run (B13). M
- Feet that stand on slopes and are planted when he stops (B5 B10). M. Below the ten: grass and the camera hide most of it.
- The sword carried forward and low on the run (A12). S
- Carrying a beast looks light; picking up is a stiff toe-touch (B17 A16). M

### Jumping, dashing, swimming, climbing
- A jump with a rise, a top and a reach for the ground; a landing that gives (A9 B11). M
- Dash back and to the side in three poses: push, reach, land (B6 C13). M
- Swimming: his mouth is under water nearly always (A18). S
- Ladders: he walks up them with swinging arms (B, new). M

### Fighting
- The aim, the hands, the blow taken, the cuts, block and parry: nos. 1, 2, 3 and 8 above.
- Every cut settles and eases home, where it now freezes and snaps back (C8). S-M
- A heavy cut with a pose of its own; it looks like the third cut now (C17). M
- The spear held in a closed hand, elbow down (C16). S-M
- Drawing and putting away the sword is a movement; it blinks in and out now (C19). S-M
- The death: he sits on a chair that is not there, then lies stiff above the ground (C9 A10). S-M

### Work
- The axe in two hands, biting into the bark (C11). M
- The pick strikes the stone, where it now stops in the air (C14). S-M
- Eating has no movement at all (B, new). S-M

### The model
- Colours in three steps, a yoke, a hem band, a belt with things on it (A2 C18). S-M
- Sleeves that taper and bend with an elbow (A14); skin and holes in the clothes (A5 A15). M, S
- Face: a blink, brows that work in a fight, cheekbones, an ear (A7); a drawn beard edge (A8). M, S
- Hair: no bare skin between the strands at the nape (A20). S
- A thinner pale rim light, which looks like paint on leather (A13). S

### Gear
- Capes: first aid keeps the elbows under the pelt (S); then the cape gets bones and moves like the braid (A1 B8). L
- Gear that is put away hangs on him: shield on the back, sword at the hip, quiver at the hip under a shield. Now it vanishes, and he swims with the shield in his hand (A, C, new). M
- The quiver sits on his back with a strap (A11). S-M
- Wolf hood: lower, laid-back ears; pointed fur (A19). M

## Keep
The answer to every key on the next frame; the believable body; the red hair and the swinging braid; the ink line; the rags' colours; the bow standing still; the bare fists; cutting while
running; the forward dash's pose; the parry's star and the pale ribbon; the short pauses with no screen shake.

## For Robin
1. **The outfit's colours:** `docs/pictures/3d-reviews/hero-1-colours.jpg`, four ways at noon, evening and night. The reviewers pick the third (pale tunic, grey trousers). It then reads as wool with a leather yoke, though the item is a leather tunic.
2. **The camera in a fight:** his back hides a wolf at sword's length. The art director wants the camera to ease half a metre aside; the combat animator says never during a fight, as it moves the aim. A slider to try would settle it.

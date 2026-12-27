# Reviewer A, round 2

One run of my own: `A/q_shield.png` (crop `A/c_shieldout.png`), `A/q_value.png`, and one blow by the game's own `struck()`. The rest is judged from your pictures, the player's-camera rows first. Still nothing judged by hand or ear.

## 1. The others' findings

**B**
- **Agree as written:** B4, B7 (better than my A17: he freezes in whatever pose he had), B9, B11, B12, B15, B17, B19, B16 and B20 (on the measurements; I cannot see B16 in a still).
- **B1, B3 agree, the worst faults he has:** he aims at the player (`x_cam0.png`, `s3_aim.png`).
- **B2 agree, tested.** Real blow: his place moves 1.03 m, but his hips reach **2.18 m** by frame 30 and are back at 1.36 by frame 36. The jump home shows in `g1_hurt.png` row 3, f33 to f40.
- **B5 agree, middle to high.** From behind most of the slide runs along the line of sight; `x_stop.png` bottom row hardly shows it. The settle will be seen, the pinned feet less.
- **B6 agree:** `x_dashBack.png` bottom row is the goofiest picture of all.
- **B8 agree, no slits at the shoulders:** they would show from behind. Elbows held in first.
- **B10 agree, middle:** the buried shoe shows, but less than anything the arms do.
- **B13 in part, middle:** bank and head first, yes; the planted frames in the pose only.
- **B14 agree, but 5 to 7 cm is too little** (part 2).
- **B18 change, low:** from behind it reads as a good low walk. Only the idle arms; leave his speed.

**C**
- **Agree as written:** C1, C2, C5, C7, C12, C13, C14, C17, C19, C20, C6 (`g1_blockShield.png` row 3 is a man on whom nothing happened), C10 (on your measurement), C15 (it looks as if he is hit in the back).
- **C3 agree, and I withdraw my praise:** the ribbon is a flag at head height. But a level blade at f8 is hidden by his own back, so the path must come out past his left side.
- **C4 lower to middle:** from the player's camera the gap lies along the line of sight and his body covers it. Do it inside C3 and C5.
- **C8 middle:** while the player keeps pressing, the next cut hides it. Start with the last stroke.
- **C9 agree:** your 1.03 m and B's 1.17 m are two movements that add up (B2).
- **C11 agree, high:** head thrown sideways, arm flung out (`hands_big.png`, last cell).
- **C16 low to middle:** his body hides the claw from behind; the flying elbow is what shows.
- **C18 agree on the fault, not on "tunic warmer"**, nor on my own colour (part 4).

## 2. The same fault, one wording

| Fault | Findings | Fix |
|---|---|---|
| Legs steer the chest, so bow and shield point away from the aim | B1 B3 C1 | Chest keeps the aim, hips turn at most 45 degrees, legs play backward for the rest |
| The shield is not held by anyone | A3 B14 C7 C20 | Hand led in **every** state, from the chest; board out along its own axis; bar in a closed fist. **Tested on the run: today the sleeve cuts through the face, at 6 cm slivers remain, at 10 cm it is clean.** So C's 10, not B's 5 to 7 or my 6, and the hand led out with it or he holds air |
| Hand poses swapped, then nailed | C2 B9 | Ease the target, hang it from the chest |
| Struck: late, then a rubber band | B2 C9 | Hips' travel out of the clip, `shove` alone moves him, in the pain pose before the pause |
| One brown shape | A2 C18 | Part 4 |
| Tired standing, no ready stance | A6 B15 C12 | Sway to a third, one straight leg, `idle_look`; a ready stance near a foe |
| Dash back and side: a floating squat; forward: stands up and glides | B6 B12 C13 | Three poses; leave the clip early into the run |
| One run, two speeds | A4 B4 | A sprint clip |
| One pose in the air | A9 B11 | Three poses by vertical speed |
| Arm through the cape | A1 B8 | Elbows held in now, chains later |
| Skin and holes in the clothes | A5 A15 B19 C20 | Hide the arm under the cloth, thicken the shin |

## 3. What all three missed

- **Everyone else is better dressed.** In C's ring the onlookers wear green, blue, ochre, trimmed hems and painted shields; the hero is the plainest man on the field (`C/u1.png`). Leather is his first real reward: a woven band at neck and hem and one painted field on the shield would do much.
- **Put away means gone.** `wear()` in `play.js` gives his back only the quiver (read in the code). Sword at the hip, axe in the belt, shield and bow on the back would fill the empty back of A2 and give C19 somewhere to reach.
- **He hides what he fights.** At blade distance the wolf is almost wholly behind his back (`f1_foe_wolf.png` rows 2 and 4). No pose cures that. Try the camera 0.4 to 0.6 m to the side while a foe is within 3 m, eased, never shaken. Robin must feel it.
- **At a tree the branches cover him** (`t1_tree.png` row 3): the most repeated work is hardly seen. Let foliage between him and the camera fade fully, not to dots.
- **The guarding sword is a thread from behind**, its edge to the camera (`q_value.png` "guard"). Roll the blade 30 to 40 degrees.

## 4. My own, withdrawn or changed

- **A2, my colour was wrong.** I tried a lighter, warmer tunic with grey trousers in the page. The grey legs work at once. The tunic parts from hair and hands less, not more: he turns orange (tunic luminance 96 to 120, hue still 29; hair hue 20). New recipe: trousers grey as tried; **tunic a dull, pale undyed tone** (about #9a8a6c), dark yoke and belt, pale wraps and sword. Hair stays the only red. This recipe is not tried yet.
- **"Keep: the first two cuts"**: the first withdrawn (C3), the second stands.
- **A9 "hardly any give on landing"**: wrong for a jump on the spot (B measured 13 cm). True at a run.
- **A12**: the blade across the face cannot be seen in play: low. The carry on the run: middle.
- **A3**: 6 cm becomes 10. **A17**: replaced by B7. **A7, A8, A19** stay, but after all movement work.

## 5. Ten to do first

1. **Chest keeps the aim** (B1 B3 C1). Wrong all through every duel and hunt. Middle.
2. **Shield, eased hands, elbows** (A3 B14 C7 C2 B9, first aid for A1 B8): one job in `arms()`. Small to middle.
3. **Struck** (B2 C9), with the star (C15) and the swallowed cut (C10). Small.
4. **Leather colours** (A2 C18), tried on the player's camera first. Small, on screen all the time, and it lets every pose below be read.
5. **Standing**: sway cut and `idle_look` today, then the ready stance (A6 B15 C12). Small, then middle.
6. **Dash**: leave the forward one early (B12, small), then three poses back and to the side (B6 C13).
7. **First cut and finisher** (C3 C5, with C4 and C8 inside). After 5, since the stance is where they start. Middle.
8. **Sprint clip**, closed fists, starts on the push off, one step clock (A4 B4 B20 B16). Middle.
9. **Clean cloth**: skin, shin holes, rim blotches (A5 A15 A13 B19 C20). Small.
10. **Chopping with two hands into the bark** (C11, then C14). Middle.

Next: block and parry (C6), jump (A9 B11), stop with leg IK (B5 B10), sneak stand (B7), cape chains, sheathed gear, face.

I put colour before the strokes, unlike C, and stops below ten, unlike B: at 26 percent of the screen's height, from behind, a readable shape and the arms come before the feet.

## 6. Questions

**To B**
1. Bow drawn, walking left: hips at most 45 and chest side on to the aim. Can three spine bones carry that without wringing the tunic, or must the legs walk backward or sideways there?
2. Can you show B5 from the player's own camera, running away from it? If it does not show, will you accept it below the ten?
3. Are B12, B16 and B20 one change (a shared step clock and a chosen entry foot)?

**To C**
1. Where should the first cut's blade be at f8 and f12 **as seen from behind**, so that his own back does not hide it?
2. If the guard rises in 4 frames but blocks from the first, does a parry in frame 1 look like a blow stopped by a lowered shield? Would 2 frames up do?
3. After B2's fix the push alone is 1.03 m. Is that still what you want for a heavy blow, with 0.3 m for a light one?

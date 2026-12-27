# Reviewer B (locomotion and body mechanics), round 1

How I tried him: my own scripts in `B/` (`strip.js` with lists `s1..s5.js`: eight moments, from the side, front and back; `meas*.js`: bone positions at 60 frames a second; `meas3.js`: the player's own camera). Pictures are `B/x_*.png`; frame numbers are written in them. All in the built page, on the flat at -24,42 unless said. I cannot hold the controls or hear: how the inputs feel needs a person. The steady gaits are good; the faults are in **what happens when he aims, guards, stops, is hit or stands still**.

## Findings, strongest first

**1. Aiming the bow while walking: the bow points the wrong way.**
- What: standing, he aims where you look. The moment a move key goes down, his whole upper body swings a quarter turn or more. Key W: he aims out to his left. Key A: he turns round and **aims the bow at the player's own camera**. The arrow still flies to the crosshair, out of a bow that points elsewhere.
- Proof: `B/x_cam0.png`, the four "bow held" pictures; `B/x_bowWalkA.png`, bottom row. Bow arm against the look direction: standing -5 degrees, W 91, A 171, S 85, D 1 (D is right only by luck).
- Cause (read in the code): `bow_draw` stands side on, with that quarter turn in its hips. `clips()` in `src/hero.js` takes the hips from the walk, so the turn is lost; then the whole figure is turned by `off` as well.
- Fix: while aiming, keep the figure at `yaw`. Turn the pelvis about 45 degrees and give the rest to the three spine bones, so the shoulder line always lies 90 degrees off the aim; the legs walk under that. Test: the arm within 5 degrees of the look for all eight directions.
- Matters: **high**. Work: middle.

**2. Struck while standing, his body flies 1.2 m back and is pulled home again.**
- What: the reaction carries his hips far away from where he is, then he shoots back in a quarter of a second, feet dragging. The push of the blow comes on top of it, so it looks like a rubber band and hides where he really stands.
- Proof: hips behind his own place, every 3 frames: 4, 13, 32, 57, 78, 93, 105, 114, **117**, 77, 41, 23, 13 cm. `B/x_hit.png`, top row: he leaves the picture. (Played with `struck()`'s own numbers, without its push.)
- Fix: take the sideways and backward travel out of the Hips track of `hit` when it is loaded (`tidy()`), keeping height and turn; let `shove` do the moving. Keep one step back with the rear foot, chest and head whipping first, about 0.35 s.
- Matters: **high**. Work: small.

**3. On guard he turns his side to the enemy when he steps sideways.**
- What: key A or D with the guard up turns shield, chest, head and legs a full 90 degrees, and he walks an ordinary walk that way. The shield faces the empty field while the code still blocks from the front. This is the most used movement in a duel.
- Proof: `B/x_cam0.png` "shield held, key A", `B/x_cam1.png` "key D"; `B/x_guardA.png`. Chest against the look: standing -11, W 7, A 84, D -84 degrees.
- Fix: the figure stays at `yaw`, only the legs take the direction. Right answer: a sidestep clip each way (lead foot steps, rear foot closes, never crossing, knees bent, stride about 0.7 m at 2.5 m/s) and a back step. Stopgap: pelvis turned at most 50 degrees, chest and head turned back by the spine. The dash to the side needs the same (finding 6).
- Matters: **high**. Work: middle (stopgap small).

**4. Sprint is the run played faster.**
- What: same knee lift, same stride, same arms, only quicker legs and 3 degrees more bend. From behind at the normal distance I cannot tell run from sprint in a still picture.
- Proof: `B/x_run.png` against `B/x_sprint.png`; `B/x_cam2.png` "run" and "sprint". Toe reach -67 to 61 cm and 42 cm lift in both; stride 3.77 m in both; lean 11.0 against 13.8 degrees; 195 against 272 steps a minute.
- Fix: a sprint clip of its own: stride 4.4 to 4.6 m (about 225 steps a minute), torso 20 to 24 degrees forward, thigh near level in front, rear leg fully straight at push off, elbows driven high behind (the part seen from behind). Then calm the run a little: lean 6 to 8 degrees, lower heel kick.
- Matters: **high**. Work: middle.

**5. Every stop is a slide: his feet are pulled together under a body that already stands.**
- What: he halts at once, which is right, but the legs then glide from mid stride to the stand with both soles on the ground and no weight thrown forward. He looks like a figure on a stick, not a man of 85 kg.
- Proof: `B/x_stop.png` frames 0 to 12. After the key is let go, a foot near the ground slides **28 to 50 cm** from a run (three moments tried), 19 to 44 from a sprint, 20 to 40 from a walk, over 10 to 25 frames.
- Fix: keep the instant stop of the position. In the pose: (a) pin the lower foot where it is, lift and set the other in one short step (8 to 10 frames) with leg IK; (b) a settle: hips sink 5 cm and chest goes 6 degrees on forward for 5 frames, back past upright and still by frame 18; deeper from a sprint.
- Matters: **high** (hundreds of times an hour). Work: middle; the settle alone is small.

**6. The hop back and the sidestep dash are one frozen crouch gliding through the air.**
- What: he snaps into a half squat with elbows out and hands dangling from the wrists, holds it for the whole dash, hovers about 15 cm up and slides. No push off, no legs reaching, no landing. It reads as goofy, the one thing Robin does not want.
- Proof: `B/x_dashBack.png`, frames 3 to 21 are the same picture; `B/x_dashSide.png` the same with a shield.
- Fix: three poses inside the same 0.34 s: frames 0 to 3 front leg straight and pushing, chest over it; 4 to 12 trailing leg reaching out behind (or to the side), hands up on guard; 13 to 20 lands on that foot, knee bends, other foot closes. Do not use `sneak` for it.
- Matters: **high** (fighting). Work: middle.

**7. Stopping in the sneak freezes him in the middle of a step.**
- What: the sneaking walk is simply halted, so he stands as a statue in whatever pose he had, often on one leg with the other foot in the air, for as long as you hide.
- Proof: `B/x_sneakStops.png`, seven stops, seven poses: foot off the ground in 2, 3, 4 and 7. Measured: raised ankle at 16 cm against 10, hips moving 0.0 cm in four seconds.
- Fix: a crouched stand: feet apart one in front of the other, both soles down, weight on the rear leg, one hand near the ground or knee, slow breath (chest 1 to 2 cm), a look to each side every 4 to 6 s. On stopping, finish the step into it in about 0.2 s.
- Matters: **high** when sneaking. Work: small to middle.

**8. The arm runs through the cape, and the cape is a board.**
- What: from behind, which is how he is always seen, the elbow and forearm come out **through the middle of the fur** on every stride. The cape swings a little with the hips but has no wave, no lag, no lift at speed, and is still in a jump.
- Proof: `B/x_capeRun.png`, bottom row, frames 0, 5, 9, 19, 23, 28; `B/x_capeJump.png`, frames 7 to 42.
- Fix: three to five short bone chains down the cape on the spring already written for the braid (`hang()`), pushed out by two capsules for the upper arms and one for the back; at a run the hem lifts 25 to 35 degrees and lags on starts, stops, jumps and turns. Until then slit or part it at the shoulders and hold the elbows in when a cape is worn. The wolf cloak needs the same chains.
- Matters: **high** (it is the chapter's best reward). Work: big; the arm fix alone middle.

**9. The held poses are dead.**
- What: with the bow drawn nothing in him moves at all. On guard the hands and shield are nailed to a point in the air while the body sways behind them, so the elbows flex instead of the shield living.
- Proof: over four seconds: bow drawn, every bone I followed 0.0 cm; on guard, both hands 0.0 while hips go 6.0 and head 9.4 cm.
- Fix: hang the hand targets of `GUARD`, `WALL` and `FIST` from the chest instead of the figure's root, add a breath (0.8 cm, 0.35 Hz) and a slow shift of weight between the feet. Bow: breath in the chest, and after about 1.5 s of full draw a small growing tremble in the drawing arm (2 to 4 mm).
- Matters: middle to high. Work: small.

**10. His feet ignore the ground.**
- What: on a slope one shoe hangs over the grass and the other is buried; facing downhill both float. No foot tilts with the ground.
- Proof: on 27 degrees, toe joint above the ground (about 1 to 2 cm when he stands on the flat): across the slope left **+9.2**, right **-8.1**; downhill +5.7 and +8.2; uphill -2.2 and -3.1 cm. `B/x_slopeSide.png` and `B/x_slopeUp.png` (shoes gone into the hill). Grass hides some of it; rock, sand, floors and stairs do not.
- Fix: leg IK after the clips: ground height under each foot, pelvis lowered by the lower one (at most 25 cm), foot turned to the slope (at most 30 degrees), full in stance and faded out in swing. The two bone solver in `arms()` does for legs too. It also gives findings 5 and 13 their pinned feet. On steep ground lean 5 to 8 degrees into it going up, back going down.
- Matters: middle to high. Work: middle.

**11. One jump pose for everything.**
- What: a jump on the spot shows a running leap: left leg forward, right leg back, one arm out. It is reached by frame 7 and held almost still to frame 35, 1.3 m up. Coming down there is nothing reaching for the ground, and landing at a run has hardly any give, so the height weighs nothing.
- Proof: `B/x_jump.png` and `B/x_jumpRun.png`, same pose in both; `B/x_landRun.png` frames 3 to 15. In the air 0.77 s. The landing on the spot does dip (hips 0.97 to 0.84 m): good, but it is the only one.
- Fix: keep the instant take off. On the spot: legs together and pushing, arms up to chest, knees drawn 20 cm at the top, legs straight down again from 70 percent. Running: this leap, with the lead leg chosen by the stride he jumped from. A fall past 1 s: arms wide, legs apart. Running landing: hips down 8 to 10 cm for 6 frames, chest forward, straight on into the stride.
- Matters: middle to high. Work: middle.

**12. After the forward dash he stands upright while gliding on at full run.**
- What: the dash pose is the best single pose he has, but it comes back to a stand with arms hanging and feet together before the run fades in. For about a fifth of a second he skates at 6 m/s like a man on a conveyor.
- Proof: `B/x_dashEnd.png`, frames 3, 6, 9 (18 to 24 after the press), W held all the time.
- Fix: if a key is still held, leave `dodge` at 60 to 65 percent of the clip, set the run clip to the phase where the rear leg comes through, blend in 5 to 6 frames. Only play its end when he truly stops.
- Matters: middle to high. Work: small.

**13. Turning has no body in it.**
- What: running and pressed the other way, he revolves on his axis upright like a chess piece with the legs running on. On long curves he hardly banks. On guard, turning with the mouse skates both feet round.
- Proof: `B/x_about.png` frames 0 to 9 (180 degrees, half of it in 3 frames, back straight throughout). Lean in a steady turn of 170 degrees a second at a run: at most 3.9 degrees. Guard, 120 degrees of mouse: the left toe slid **0.82 m** along the ground.
- Fix: speed of answer unchanged. Head turns first (3 to 4 frames), shoulders, then hips. Bank up to 10 to 12 degrees at a run, 15 in a sprint (limit now 0.13 rad, factor 0.035). Reversal: 4 frames of outside foot planted and hips dropped 8 cm. On guard and with the bow: feet pinned, chest turns first, a quick step when the difference passes 40 degrees.
- Matters: middle to high. Work: middle.

**14. The shield is not on his arm.**
- What: at a run the forearm and elbow come through the face of the shield; in the sidestep a brown lump of elbow sits beside the boss and the sword goes through the boards. When hit it flips flat like a tray in front of his face.
- Proof: `B/crops.jpg` bottom row, from `B/x_runShield.png` frames 0, 5, 9, 28, 32 and `B/x_dashSide.png` frames 3 to 21; `B/x_hit.png` frames 7 and 11.
- Fix: put it where it is worn, outside the forearm (5 to 7 cm further out along the shield's own axis), and led by the hand in every action: today only its turning is led (`SIDE`, `SIDERUN` have no place `p`), and in a blow or a hit not even that. While he runs the shield arm swings a third as much as the free arm and the shield stays in front of the shoulder.
- Matters: middle to high. Work: small to middle.

**15. The idle sways too much and never does anything else.**
- What: hips travel sideways all the time, as on a deck, in one loop of 3.8 s. He never looks about, shifts his feet or scratches his beard. In profile both knees are bent and the hands hang in front of the thighs: tired, not a hero at rest. With sword and shield he stands exactly the same.
- Proof: over a loop the head moves **22 cm** sideways and the hips 15.7; `B/x_idle.png`, `B/x_idleSword.png`. The file already holds `idle_look` (6.4 s), which only the villagers use.
- Fix: cut the sway to about a third (head 6 to 8 cm), one leg straight and bearing, chest up, breath seen in chest and shoulders. Every 8 to 15 s one of three: `idle_look`, a change of standing leg, rolling the shoulders or gripping the sword anew. Head follows the camera up to 60 degrees while he stands. Within sight of an enemy: a ready stand.
- Matters: middle to high (seen most when zoomed in). Work: small for the sway and `idle_look`, middle for the rest.

**16. Gaits change out of step.**
- What: walk, jog and run each keep their own clock, so going from one to another can blend a left step with a right step: legs scissor or shuffle for about 10 frames. Same when the guard goes up on the run.
- Proof: run to walk at eight moments: out of step by 0.01, **0.45**, 0.14, 0.23, **0.42**, 0.11, 0.16, **0.41** of a cycle (0.5 is the wrong leg). `B/x_runToWalk.png` is a lucky one and looks fine, which shows what it could always be.
- Fix: one shared step phase for walk, jog, run and `sneak_walk`; on a change set the new clip's time from it. The left foot is foremost at 0.98 (walk), 0.95 (jog), 0.94 (run) of the clips, so they nearly agree already.
- Matters: middle. Work: small.

**17. Carrying a boar he bounds along like a light jogger.**
- What: an animal of his own weight over the shoulders and his feet still leave the ground; the open hands stand beside it and hold nothing. When still he stands as straight as without it.
- Proof: `B/x_cam1.png` "carry boar" and "carry running" (a hand sticks up behind the back of the beast); `B/x_carry.png`. Both feet off the ground 42 percent of the cycle at 3.3 m/s.
- Fix: legs from the walk, not the jog, at about 2.4 to 2.8 m/s; torso 12 degrees forward, knees bent 15 degrees more, feet 5 cm wider, hips never rising; hands closed round fore and hind legs, load 2 frames behind the hips. (The speed is Robin's to say; the pose works at 3.3 with shorter, quicker steps.)
- Matters: middle. Work: middle.

**18. The sneaking walk is a lunge.**
- What: he strides deep with a metre between the feet, arms hanging and nearly idle, hands brushing through the knees. Low, but not careful.
- Proof: `B/x_creep.png` frames 0 to 49; feet from -49 to +49 cm at 1.85 m/s, steps of 0.86 m, 128 a minute; hand over knee in frames 21 and 49.
- Fix: shorter steps (0.65 to 0.7 m, about 165 a minute at this speed, or let him sneak slower), toe down first then the heel, a small hold with the foot over the ground, forearms up in front of the ribs, head level and turning slowly.
- Matters: middle. Work: middle.

**19. Skin comes through the clothes at the elbows.**
- What: patches of forearm lie on top of the leather sleeves on both arms, and skin over the wrist wrapping; seen when zoomed in.
- Proof: `B/crops.jpg` top left and middle, from `turn/t_near1.png` "chest". Lengthy rips in both trouser shins (same picture, right) look like holes in the mesh, not wear: worth a look by A.
- Fix: hide the arm under the sleeve (the arm mesh cut 4 cm inside the cuff for each tunic) or push the sleeve out 1 cm at the bent elbow; weight the last sleeve ring to the forearm.
- Matters: low at distance, middle near. Work: small.

**20. The start has no push.**
- What: the first frames of a run show him upright, feet together, already going 6 m/s; the lean arrives when he has gone over a metre.
- Proof: `B/x_start.png` frames 3 and 6; run clip at 90 percent after 11 frames, 1.12 m along.
- Fix: start the run clip at the push off phase (rear leg straight) instead of where its clock happened to stand, blend in 6 frames, and give 8 degrees of extra lean that dies out over 0.3 s. Speed of answer unchanged.
- Matters: middle. Work: small.

## Order I would do it in
2, 12, 16, 9, 20 (small, felt at once), then 1 and 3 together (one change: legs and chest get separate headings), then leg IK (10) which carries 5 and 13, then the new clips 6, 7, 4, 11, 18, then cape (8).

## Good, keep it
- **He answers at once**: full speed, dead stop, take off in the first frame. Everything above must be laid on the pose, never on the position.
- **Feet and speed fit in steady walk, run and creep**: average drift of a planted toe 0.02 to 0.08 m/s in walk and creep, 0.2 to 0.3 at a run. The "slid" numbers in `played.js` are misleading.
- **The run itself**: clear contact, flight and passing poses, shoulders turning (29 degrees) against the hips (18), head level.
- **Braid and loose hair**: lag, swing and settle well; the best secondary motion he has, and the tool for the cape.
- **The forward dash's main pose** (`B/x_dash.png` frames 6 to 12): a strong, readable line.
- **The dip on landing on the spot**, the breast stroke and treading water, the wound up side cut on the run with legs that keep running.
- **The sword and torch carried, not waved**, at a run; the sword low when he stands.
- **Proportions and silhouette**: a grown, heavy man, readable from behind by hair and shoulders.

## Not judged
How the camera and keys feel under a hand; anything heard; two things at once in a real fight (beasts were kept away). Swimming seen from the side is cut by the water's surface in my pictures, so I judged only its form.

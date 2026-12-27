# Reviewer C: combat animation, first round

Tried in the real page with real key and mouse events, at a fixed 60 frames a second ("f12" = twelfth frame after the press; 1 frame = 17 ms). Pictures are in `hero/C/`. Opponents: standing foes at a set distance (a man, a wolf) for the measurements, and living ones (a swordsman, wolves) for the fights. "Left" and "right" are his own.
**Not judged:** how it feels in the hand, and sound. Those need Robin.
In `c1_*.png` the third row is a copy of the front view (my fault), so take the player's view from `r1_*` and `d1_*`.

**In one line:** the presses are answered fast and the rhythm is right, but the body does not aim where he fights, the weapon does not visibly touch what it hits, and poses are swapped in one frame instead of moved between. Findings 1 to 10 are mostly timing and hand-target work, not new model work.

## Findings

### 1. Walking with the guard up or the bow drawn turns his whole body away from the foe
- **Where:** guard walk and aimed walk, all directions with the bow, sideways with the guard.
- **What is wrong:** going left or right, the whole man is turned to face the way he walks, chest, shield and weapon with him, so the shield guards the empty side. With the bow it is worse: walking forward or back he aims at right angles to the left of the target, and walking left he aims back at the camera.
- **Proof:** `s3_aim.png`, every cell seen from straight behind the aim. Bow, line from the string hand to the bow hand against the aim: still 9 deg, going right 6 to 17, **forward 96 to 104, back 89 to 106, left 162 to 173 the wrong way**. Shield guard, chest against the aim: still 16, forward and back under 8, **left 75 to 96, right 83 to 95**. A cut while going left has the chest 165 deg off as it lands.
- **The fix:** the root is turned by the walking direction (`off` in `hero.js`) and nothing turns the upper body back. Give the upper body its own heading: turn Spine, Spine1 and Spine2 back by what the hips turned, a third each. Limit the hips to 45 deg and play the walk backward for the rest; add a true side step clip later. For the bow, hold the chest at the standing draw's heading (93 deg side on) whatever the legs do, head on the target.
- **Matters:** high. **Work:** middle.

### 2. Guard, run and stop swap hand poses in a single frame
- **Where:** guard up and down, start and stop of a run with sword or shield, jump, end of a blow taken.
- **What is wrong:** shield and sword teleport. No arm raises the shield; it is just there.
- **Proof:** measured per frame. Guard up: shield 50 to 54 cm and 105 to 113 deg, sword tip 120 cm, all in one frame; down: tip 155 cm (`g1_guardUp.png`, f0 is already the full guard, the drop is between f22 and f24). Run start and stop: tip 67 to 69 cm, shield 56 deg.
- **The fix:** in `arms()` the weight is eased but the target is replaced at once while the weight is already near 1. Ease the target too: keep the last hand position and rotation and move them to the new one. Guard up 4 frames (it still blocks from the first frame), guard down 8, run and stop 8, with a 5 cm overshoot of the shield on the way up.
- **Matters:** high. **Work:** small. The best return of anything on this list.

### 3. The first cut never passes through the target
- **Where:** first sword cut (the picture seen most in the game).
- **What is wrong:** the blade stands nearly upright and sweeps past like a windscreen wiper. Over a wolf it passes above the back; on a man it is at head height. Hardly any draw back, so the cut has no start.
- **Proof:** at contact (f8 to f9) the hand is 1.11 m up and the tip 1.90 m; the tip is never under 1.72 m while in front. On a 0.85 m tall wolf the blade's nearest point is 1.12 m up (`f1_foe_wolf.png`, f8 and f10). The draw back is about 10 cm for 4 frames (`c1_cut1.png`, f0 to f4).
- **The fix:** lead the hand and the blade through a slanting line, right shoulder to left hip. f0 to f4 hand up and back beside the right ear, chest turned 35 deg right; f8 blade level, pointing at the target, hand out at 1.15 m; f12 hand by the left hip, tip at knee height. Aim the middle of the blade at the foe's own middle (`K.tall * 0.55`), so a wolf gets a lower cut. Contact stays at f8.
- **Matters:** high. **Work:** middle.

### 4. The hit pause freezes a gap
- **Where:** second and third stroke, contact frame.
- **What is wrong:** the pause, the star and the sound come while the blade is clear of the body. The pause is exactly when the eye looks.
- **Proof:** nearest blade point to the middle of the foe: second cut 0.45 m from a man whose radius is 0.34, 0.69 m from a wolf; third 0.55 and 0.75 m (`f1_foe_man.png`, `f1_foe_wolf.png`, contact frames).
- **The fix:** two parts. Put `hit` on the frame where the blade is closest (one to two frames earlier or later, by measuring each stroke). Then step in to a set distance, so the last third of the blade is inside the body's outline when the pause begins. Hold the pause with the blade 10 cm in, not beside it.
- **Matters:** high. **Work:** small to middle.

### 5. The third stroke has no weight and jumps in
- **Where:** the finisher, sword overhead.
- **What is wrong:** he snaps into the raised pose, lowers the blade to belly height, then the blade rises again and freezes upright before his own face. Feet nearly together, no step, back straight. It is the weakest of the three and should be the strongest.
- **Proof:** on its first frame the tip moves 1.88 m, the right hand 62 cm, both feet 21 to 23 cm. Raised 4 to 5 frames, falls in 2, tip 1.08 m up at contact, frozen f54 to f65 (`c1_cut3.png`, f12 to f24 and the last cells). Chest turns only 15 to -8 deg.
- **The fix:** blend in over 4 frames. Raise 6 frames with the back arched 12 deg and weight on the rear foot; a 45 cm step onto the left foot as the blade falls; at contact the chest 30 deg forward and the hips 12 cm lower; follow through until the tip is 20 cm from the ground outside the left foot; stay there 6 frames, then come up. Left hand on the pommel if no shield is worn.
- **Matters:** high. **Work:** middle.

### 6. A block or a parry moves nothing but his feet
- **Where:** taking a blow on the shield or the sword.
- **What is wrong:** the shield does not give. He straightens out of his stance and glides back with his feet together, as if he had stopped defending. A plain block has no mark at all where it struck.
- **Proof:** `g1_blockShield.png` f2 to f27: shield and sword unmoved, feet together f11 to f27, slid 0.50 m, stance back at f33 to f40. Parry the same with 0.15 m (`g1_parry.png`).
- **The fix:** block: shield 14 cm toward him and tipped 15 deg over 3 frames, elbow folding, knees 8 cm down, head behind the rim, back in 10 frames; keep the guard legs while he is pushed (the shove is read as walking, so leave it out of the speed that picks the clip); a small pale spark and wood dust at the rim. Parry: the opposite, the shield driven 25 cm out and to the left in 3 frames, held 5, so it is seen as his act and opens the foe.
- **Matters:** high. **Work:** small to middle.

### 7. The shield is forgotten during every stroke
- **Where:** all sword strokes with a shield, also in the run and in the air.
- **What is wrong:** it follows the loose left arm. It lies flat like a tray in the third stroke, swings round behind him in the first and hides his whole back and the cut from the player. The forearm comes through its face.
- **Proof:** `s1_jumpCut.png` bottom row f20 to f36 and `d1_runCut.png` f9 to f12 (over his back); `c1_cutSh.png` f34 and f52 (tray), f46 (elbow through the wood). Up to 142 to 152 deg of turn in one frame. Dashes too: arm through the shield in `d1_dashSide.png` f2 to f19.
- **The fix:** always lead the left hand while a shield is worn. In a stroke: fist 30 cm before the left ribs, 1.15 m up, face forward and 25 deg out, moving 10 cm back as the right arm goes forward. It guards, balances the cut and leaves the view free.
- **Matters:** high. **Work:** small.

### 8. Strokes stop dead, stand, then snap home
- **Where:** end of all three strokes.
- **What is wrong:** the motion ends on a frozen picture and goes back at full speed. It reads as a clip that ended.
- **Proof:** first cut: tip under 4 m/s f14 to f25, then 30 m/s on the way home. Second held f12 to f20, third f54 to f65. In the first cut the chest turns 137 deg and the blade ends behind his own neck (`c1_cut1.png`, last cells).
- **The fix:** replace the freeze with a slow settle, 5 to 8 cm more in the same direction over 6 frames, chest past the hips by at most 60 deg. Then 8 frames of eased return to a fighting stance, hand first, blade last. The next press may still break in from f13 as now.
- **Matters:** high. **Work:** small to middle.

### 9. He does not react when hit until it is over
- **Where:** being hurt; being felled.
- **What is wrong:** the pause freezes his untouched standing pose, then he slides away and only then staggers. The same stagger for a wolf's nip and a heavy blow, from any side. Felled, he slowly sits down on a chair that is not there.
- **Proof:** `g1_hurt.png` f2 to f6 the idle pose, first bend at f7 to f8, slid 1.03 m; at the end the hand jumps 30 cm and a foot 34 cm. `s1_death.png` f28 to f52: seated in the air for 24 frames, shield flat (played by me with the game's own clip).
- **The fix:** put him 3 to 4 frames into the hit pose before the pause starts, so the freeze shows the pain. Turn the chest and head 20 deg away from the side it came from. Two strengths: light, upper body only and 0.3 m; heavy, the full stagger. Fall: run the sitting part twice as fast, let the shield drop from his hand.
- **Matters:** high. **Work:** small (the fall: middle for a better clip).

### 10. A cut pressed while the guard is held is swallowed, and paid for
- **Where:** left button with the right one held.
- **What is wrong:** nothing happens and it costs stamina. Block, then hit back, is the most natural thing in a shield fight, and it feels like a dead key.
- **Proof:** measured: no stroke, stamina 100 to 95. In the code the held guard clears the stroke in its first 0.05 s.
- **The fix:** let the press open the guard: stroke at once, guard back by itself after contact if the button is still held. A shield shove is the other good answer (Robin's to choose).
- **Matters:** high. **Work:** small.

### 11. The axe misses the tree
- **Where:** chopping, the most repeated act in the first hours.
- **What is wrong:** one hand on the axe, left arm flung out, head and body thrown sideways 30 to 40 deg, more a dance than work. The bite stops in the air beside the trunk.
- **Proof:** `t1_tree.png` contact cells: on a pine with a 0.36 m trunk the head is 0.47 m from its middle at the hit and is held at 0.66 m, about 0.30 m short of the bark and to his right. `b1_chop.png` f16 to f30, `hands_big.png` last cell.
- **The fix:** two hands: left hand led to the end of the shaft, right hand sliding down it during the swing. Feet 50 cm apart, side on. Swing level and slightly down, chest turning 60 deg, head up and eyes on the cut. Lead the axe head to a point on the bark at 0.9 m, hold it stuck 4 frames, then a short tug free. Contact at f19 is fine for a tool.
- **Matters:** high. **Work:** middle.

### 12. No fighting stance
- **Where:** standing with a drawn weapon and foes near.
- **What is wrong:** between strokes he goes back to a relaxed villager, arms down, weight on straight legs, while a wolf circles. So every stroke must start from nothing (that is the 25 cm foot jump on the first frame), and a fight looks like separate gestures.
- **Proof:** clip read out with the sword in hand: `idle` alone. `r1_fight_swordsman.png` and `r1_fight_wolves.png`, cells between strokes; first cell of `g1_hurt.png`.
- **The fix:** a ready pose while a foe is within about 8 m or for 4 s after a blow: left foot 35 cm ahead, knees soft (hips 6 cm down), chest 20 deg to the right, blade at hip height pointing at the foe, shield half up, slow weight shift from foot to foot every 1.2 s. Ease in over 0.25 s. It makes 5 and 8 easier.
- **Matters:** high. **Work:** middle.

### 13. The dashes are one frozen pose
- **Where:** dash forward, back, side.
- **What is wrong:** back and side share a crouch that floats, with no push off, no lean and no landing. Forward starts well but the blade goes through the ground, and at the end he stands upright and glides with his feet together before the run begins.
- **Proof:** `d1_dashBack.png` and `d1_dashSide.png`, all middle cells the same pose 15 cm up. `d1_dashRun.png` f7 to f13 (blade in the ground), f16 to f19 (upright at 5.6 to 4.5 m/s).
- **The fix:** three poses each over the same 20 frames: push (f1 to f3, rear leg straight, body leaning 25 deg the way he goes), flight, landing (f15 to f20, lead foot out, hips 10 cm down). Hand led so the blade trails level behind him. Enter the run on the passing foot. Keep the answer in one frame and the distances.
- **Matters:** middle to high. **Work:** middle.

### 14. The pick strikes the air above low stones
- **Where:** mining.
- **What is wrong:** he does not bend to what he works on; one hand again.
- **Proof:** `t1_rock.png` f20 to f30: on a rock of 0.5 m radius the pick stops 0.96 m up, 0.6 m to the left, about 0.7 m from its middle.
- **The fix:** use the bend already made for low beasts for the rock too, aim the point at the stone's surface toward him, both hands on the shaft, hips down 15 cm at contact. Two frames of recoil up from the stone, not a stop.
- **Matters:** middle. **Work:** small for the aim, middle with both hands.

### 15. The star of a hit is drawn on his own back
- **Where:** hit effect, seen from the player's camera.
- **What is wrong:** with the foe close before him, the star shows through his body and reads as him being hit.
- **Proof:** `r1_fight_wolves.png` f144 and f276; `f1_foe_wolf.png` rows 2 and 4. The star is drawn without a depth test (`edge.js`).
- **The fix:** test it against the hero only (or turn the depth test on and draw it 15 cm toward the camera from the foe's surface), and move its middle sideways to the edge of his outline, on the side the blade came from.
- **Matters:** middle. **Work:** small.

### 16. The spear is not held, and the elbow flies up
- **Where:** spear thrust and spear idle.
- **What is wrong:** the left hand is an open claw floating over the shaft. Drawing back folds the right elbow up beside his ear.
- **Proof:** `hands_big.png` row 3, first two; `b1_spear.png` f3 to f6, f24, f42. The first frame moves the tip about 1 m, the last (f71) 97 cm and the hand 55 cm.
- **The fix:** close the left hand and set the grip on the shaft's own line, 45 cm ahead of the right. Elbow aim down and back, drawn hand at the ribs (1.05 m), not the shoulder. Ease in 4 frames, out 8. Without a shield keep both hands on it when idle too.
- **Matters:** middle. **Work:** small to middle.

### 17. The heavy cut looks like the third stroke
- **Where:** holding the button.
- **What is wrong:** from rest he first makes a normal cut, then raises with a flip of the blade, then does the same overhead. A charge that is not seen is not worth waiting for.
- **Proof:** measured: first cut, raising from f26, raised about f38, full about f46; tip jumps 158 cm in one frame at f31 to f33. Same clip in the code as the finisher.
- **The fix:** go from the drawn back pose of the first cut straight into the charge if still held at f6. A pose of its own: blade back over the right shoulder, point behind him, knees bent, chest turned 50 deg right, sinking 4 cm more as it fills, a glint along the blade at full. Release as a wide level sweep. Keep the 6 frames from release to hit.
- **Matters:** middle. **Work:** middle.

### 18. From behind he is one brown shape
- **Where:** leather or undyed clothes, wooden sword, wooden shield, at playing distance.
- **What is wrong:** tunic, trousers, shoes, arms, sword and shield share one hue and nearly one value. The arm and the weapon vanish against the body, so the poses above cannot be read even when they are right. Only the hair stands out.
- **Proof:** `r1_fight_swordsman.png`, strokes one and two are readable only by the pale ribbon; `turn/t_turn4.png`, `turn/t_near1.png` "back".
- **The fix:** three value steps: trousers and shoes darkest, tunic middle and warmer, forearm wraps and hands lightest, so the hands carry the action. Wooden sword and spear shaft a pale ash (about 25 % lighter than the tunic). Shield face with a painted colour field or a pale rawhide rim. A dark belt and a pale hem line to cut the back in two.
- **Matters:** middle to high. **Work:** small.

### 19. Drawing and putting away the sword is a blink
- **Where:** X, and changing what is in the hand.
- **What is wrong:** the sword vanishes and appears, the arm does not move. Among people a drawn blade is a threat, so it must be seen.
- **Proof:** measured: hands move 0 to 1 cm.
- **The fix:** right hand to the left hip in 6 frames, blade appears there, out in 8; back the same way. Upper body only, can be broken by a cut at once. The same reach over the shoulder for bow and quiver.
- **Matters:** middle. **Work:** small to middle.

### 20. Hands and sleeves seen close
- **Where:** free left hand, shield grip, both sleeves.
- **What is wrong:** the free hand is a limp claw in every sword pose, even in the sword guard. The shield fist sits beside the bar, not on it. Bare arm comes through the cloth above the wrist wrap and as a patch on the left sleeve, even when he stands still.
- **Proof:** `x2.png` (from `turn/t_near1.png` "chest"): skin over the right wrap and on the left sleeve. `hands_big.png` row 2 first (claw), top row third (shield fist about 10 cm beside the bar), top row second (lump through the wrap).
- **The fix:** two more hand shapes, a loose fist for fighting and a fist for gripping, closed over 4 frames. Move the shield so the bar lies in the palm (about 10 cm). Hide the arm's faces under the sleeve and the wrap, or push them 1 cm in.
- **Matters:** low at playing distance, middle zoomed in. **Work:** small.

## Order I would do them in
2, 7, 10, 15 first (small, all in the hand targets and flags). Then 1. Then 12 with 8, then the strokes 3, 4, 5, then 6 and 9. Tools (11, 14) can go beside it.

## Good, keep it
- **Speed of answer:** every press shows on the next frame; presses are kept 0.32 s; a stroke every 15 to 18 frames. None of the fixes may slow this: contact stays at f8 to f9.
- **The step in, and cutting on the run** with the legs still running (`d1_runCut.png`).
- **The bow standing still:** draw, anchor at the chin, elbow, string and arrow following the hand, release (`b1_bow.png`).
- **Bare fists:** clear jab and cross, the other hand at the chin (`b1_fists.png`). The best fighting set he has.
- **The spear's straight line** and its reach.
- **The parry's star, the pale ribbon, the short pauses,** and no screen shake.
- **The sword fist:** closes round the grip and does not slip (`hands_big.png`).
- **The forward dash's lunge** (f4 to f13) and the stagger's own pose once it comes.
- **Head, beard, braids and their swing;** the bear cape's outline from behind (`turn/t_turn4.png`).

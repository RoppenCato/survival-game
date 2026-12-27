# Reviewer A (character art direction), round 1

Pictures named without a folder lie in `hero/A/`. Script-driven only: nothing here is judged by hand on the controls. Panels are counted from the left, top row first.

## Findings, strongest first

1. **Capes: his arm goes straight through the cape on every stride.**
   - Wrong: in wolf cloak and bear cape the backward arm comes out through the middle of the fur, a bare forearm hanging in the pelt. Seen from the player's own camera, once per arm per stride.
   - Proof: `c_capes.png` 1 and 2; `n2_cape.png` 1 and 2. In code the cape is skinned to spine, hips and thighs only (`people_kit.py caped()`), so it knows nothing of the arms and has no movement of its own.
   - Fix: first aid, small: while a cloak is worn, lead both elbows on the run (elbow at most 10 cm behind the back's plane, hand forward of the hip) with the arm IK that exists. Proper: 3 chains of 3 bones in the cape on the spring that already swings the braid (`Hero.hang`), pushed out by a capsule on each upper arm, forearm and thigh.
   - Matters: high (the chapter's prize gear). Work: small for the first aid, big for the chains.

2. **Leather outfit seen from behind: one brown shape, same value as the grass.**
   - Wrong: this is what Robin looks at most of the time. Tunic, skirt, trousers and shoes are one hue; the back is an empty sheet; only the hair reads.
   - Proof: `r_run.png` (3440x1440) and `c_run.png`. Measured there: tunic luminance 98, ground beside him 95; tunic hue 28, trousers 28, shoes 32; the only step is trousers 72.
   - Fix: three value steps and two hues. Trousers in undyed grey wool or woad blue-grey (about #5b6470); tunic a lighter, warmer tan (#a87345) with a dark yoke across the shoulders and a hem band; belt darker. Give the back something to look at: yoke seam, centre-back stitch, belt with pouch and knife at the back hip.
   - Matters: high. Work: small for colour, middle with the yoke and the belt kit (`hero.py` tunic and trousers blocks).

3. **Shield: not held, and the arm goes through it on the run.**
   - Wrong: at rest the left hand is an open ring beside the wooden bar, holding nothing, the shield hovering outside the arm. Running, elbow and forearm lie in front of the painted face.
   - Proof: `c_shield.png` (three moments of one run); `turn/t_near2.png` panel 8 (hand beside bar), `turn/t_turn2.png` panel 1.
   - Fix: `SIDE` and `SIDERUN` in `fight.js` only turn the fist, they give no place `p`. Lead the hand as `WALL` does: rest about [0.34, 0.92, 0.10], run about [0.30, 1.10, 0.24], board 6 cm outside the knuckles, elbow never past the board. Grip point on the bar behind the boss, closed fist.
   - Matters: high. Work: small to middle.

4. **Run and sprint are one pose at two speeds.**
   - Wrong: sprint is the same clip leaned a little more. Same knee lift, same arms: no gear change to see. The run's hands are half open, the front one held palm-up before the chest, so he looks as if he carries a cup.
   - Proof: `m1_s1.png` rows 1 and 3; lean 12.7 degrees running, 17.2 sprinting; hip bounce 8.7 and 8.6 cm. `n1_hands.png` 3 and 4.
   - Fix: a sprint clip of its own: lean 22 to 25, front thigh near level, elbows 90 degrees driving from hip to chin, head held up. In both, loose fists (the fist mesh exists) with thumbs up.
   - Matters: high. Work: middle.

5. **Skin breaks through the leather sleeves.**
   - Wrong: flesh patches lie on top of both cuffs, right in the front view, standing still.
   - Proof: `c_near.png` 1 (both cuffs) and 3 at the real near zoom; `n1_hands.png` 3 (a torn edge of skin above the wrap).
   - Fix: hide the forearm under the sleeve as is done for the legs (cut or shrink the arm mesh above |x| about .56 while a tunic is worn), or 8 mm more room in the cuff.
   - Matters: middle, high when zoomed in. Work: small.

6. **Idle: a slack stance, not a hero's.**
   - Wrong: in profile both knees are bent, the hips pushed forward and the chest hollow; toes and arms hang alike. He looks tired. The one loop is short and sways sideways.
   - Proof: `m1_s0.png` row 1; `turn/t_turn0.png` 3 and 7. Loop 3.77 s; hips travel 15.7 cm sideways, 2 cm up; chest only follows the sway.
   - Fix: weight on one leg with that knee straight, chest lifted 5 to 8 degrees, shoulder blades back, one foot turned out 20; sway cut to 5 cm; breath seen in chest and shoulders. Every 8 to 15 s a small act: look about (`idle_look` is in the file, used only by villagers), roll a shoulder, rub hands.
   - Matters: high. Work: middle.

7. **Face: a mask. It never moves, and its planes are flat.**
   - Wrong: no blink, no change in effort, pain or death. From the side, temple, cheek and forehead are one flat board with a ruler-straight vertical hair edge, no ear, no cheekbone.
   - Proof: `turn/t_near1.png` panel 3; `n2_face.png` (eight lights, the same stare). Measured: his meshes have no morph targets, and there are no face bones.
   - Fix: carve cheekbone, temple hollow and brow ridge in `man.py head()`; break the hair edge with short strands and let the ear lobe show; two morphs (lids closed, brows down with teeth), blink every 3 to 6 s, brows on strikes and hits, lids closed in death and sleep.
   - Matters: middle at the playing distance, high zoomed in and in talk. Work: middle.

8. **Beard edge and cheek: an airbrushed stain.**
   - Wrong: a soft dark red-brown smudge fades over the cheek ahead of the beard; it reads as dirt or a bruise, against the drawn look. The dirty shading on the forehead does the same.
   - Proof: `n2_face.png` 3 and 4; `turn/t_near0.png` 2 and 3.
   - Fix: `man.py` lines 37 and 38: tighten the ramp to about a quarter of its width and lay 10 to 14 short strands over the edge, so the beard ends in a drawn shape.
   - Matters: middle. Work: small.

9. **The jump has no jump in it.**
   - Wrong: standing or running he takes one stepping pose and holds it through the air, then stands. No push, no tuck, no reach for the ground, hardly any give on landing.
   - Proof: `m1_s4.png` rows 3 and 4 (moments 1 to 8 nearly alike), `m1_s5.png` rows 1 and 2.
   - Fix: keep the instant take-off. Three poses blended by vertical speed: rising (back leg long, arms up), top (knees drawn up, arms out), falling (legs reaching, arms high); landing 8 to 10 frames with hips 15 cm down, legs only if he runs on.
   - Matters: high. Work: middle.

10. **Dead body: does not lie on the ground.**
    - Wrong: on a mild slope he stays level, so arms and torso hang in the air with a clear shadow gap, only the braid touching. Stiff star shape, eyes open.
    - Proof: `c_death.png` top row, `c_dead.png` from the player's camera. Lowest vertex over the ground at the end: hanging braid 2 cm, tunic 4, trousers 6.5, right arm 13, left arm 19. Rising again, the right arm goes 9 to 18 cm into the ground for the first 1.3 s.
    - Fix: tilt the root to the ground's normal as he falls (ease over the last 30 per cent), then set hips and hands down by a ray each; bend one knee and one arm.
    - Matters: middle. Work: small for the tilt, middle with the rest.

11. **Quiver floats off his back and hangs on nothing.**
    - Wrong: a clear strip of light between quiver and back when he turns side on, and no strap at all.
    - Proof: `n1_deform2.png` 3 and 4; with the bear cape `n2_cape.png` 7, where it hovers outside the pelt.
    - Fix: `grip.back` in `hero.js` from z -0.200 to about -0.155, tipped to follow the back; a baldric mesh over the right shoulder worn with it; its own offset over a cloak.
    - Matters: middle, always in view with the bow. Work: small, the strap middle.

12. **Sword carried on the run like a stick held out.**
    - Wrong: the blade points forward and up beside his face from a stiff wrist, and swings with the arm. No weight. On guard, the thin edge crosses the middle of his face and the free hand hangs like a paw.
    - Proof: `m1_s3.png` rows 3 and 4; `n1_hands.png` 5; `n1_deform2.png` 7.
    - Fix: run: point low and back past the right hip, wrist 10 cm outside it, arm swing cut to a third. Guard: hilt at the right hip, point at an enemy's throat, clear of the face; left hand a loose fist by the ribs.
    - Matters: middle to high. Work: small (`HIGH`, `LOW` and the guard's reach in `fight.js`).

13. **Pale blue rim light looks like paint on the clothes.**
    - Wrong: brown leather gets grey-white blotches on shoulders, seams and shins, broad and hard-edged; on the wolf tunic the shoulder looks dusted with snow, on the dead man's shin like metal bands.
    - Proof: `turn/t_near3.png` panel 3; `c_death.png` bottom row; `n1_hands.png` 4.
    - Fix: `shade.js`, the `o.fig` rim (smoothstep .52 to .74): start at .72, multiply it by the cloth's own colour instead of adding plain sky, half the strength on leather.
    - Matters: middle. Work: small.

14. **Arms and sleeves: sausages.**
    - Wrong: the sleeve is as thick at the elbow as at the shoulder and ends in a balloon; bent, it folds like a hose with no elbow point. Against slim forearms it makes him look inflated, and wider at the elbows than at the shoulders from behind.
    - Proof: `c_near.png` 2; `n1_deform.png` 1, 2 and 5; `n1_deform2.png` 4.
    - Fix: taper the sleeve about 25 per cent from deltoid to cuff, end at the wrist or roll it plainly; carve deltoid, a gather inside the elbow, a point outside; sharper elbow weights.
    - Matters: middle to high (the silhouette from behind). Work: middle.

15. **Trousers: holes in the shins.**
    - Wrong: neat slits and square windows above the shoes on both legs, some with light in them. In new leather they read as broken mesh, in every outfit with trousers.
    - Proof: `c_shin.png` (3 to 4 a leg); the same in `turn/t_near2..4.png` panel 7; dots at `turn/t_turn2.png` 1.
    - Fix: the cloth shell and the cut inside it meet there: 5 mm more thickness below the knee, or fill the shell and drop the inner surface.
    - Matters: low to middle. Work: small.

16. **Picking up: a stiff toe-touch that does not reach the ground.**
    - Wrong: he bends flat-backed with nearly straight legs, the free arm sticks out behind like a wing, and the same clip lifts a deer.
    - Proof: `n1_deform2.png` 1 and 2; `m3_s2.png` rows 3 and 4; lowest wrist 17 cm over the ground; `lift` in `m3_s3.png` is the same motion slower.
    - Fix: one foot back, both knees to about 90 degrees, back at 40, free hand on the front knee, eyes on the thing. For weight: a squat with both hands under it and the drive from the legs.
    - Matters: middle, done hundreds of times. Work: middle.

17. **Sneak starts from a chair.**
    - Wrong: standing still in the crouch he sits on nothing, feet close, hands between the thighs, frozen but for a tiny nod. The creeping walk itself is good.
    - Proof: `m3_s0.png` rows 1 and 2, ten moments all but alike. In code it is one frame of the walk at rate .0001.
    - Fix: a held crouch of its own: feet a step apart, back knee low, hands loose before him, slow breath and a turn of the head.
    - Matters: middle. Work: small to middle.

18. **Swimming: his face is under water most of the time.**
    - Wrong: only the crown of the hair shows for 7 of 10 moments.
    - Proof: `m3_s7.png` rows 1 and 2.
    - Fix: breaststroke with the head up: neck back 35 degrees, sink .24 to about .14, shoulders breaking the surface at each pull.
    - Matters: middle. Work: small.

19. **Wolf hood and fur: cat ears and roof shingles.**
    - Wrong: two thin upright triangles far apart on a tall smooth dome read as a costume cat, near to goofy. The fur tufts are cut square and lie scattered on a pale ground, like shingles.
    - Proof: `turn/t_near3.png` 1, 3 and 8.
    - Fix: ears lower, thicker, laid back 40 degrees, one bent; a brow and snout edge over his forehead; dome 3 cm lower. Tufts pointed and 1.5 times longer, ground colour close to the darkest tuft, a dark stripe along the spine.
    - Matters: middle. Work: middle.

20. **Hair at the nape: bare skin between the strands.**
    - Wrong: strands end in separate points with bright skin between them beside the braid, so from behind it reads as a wig of strips.
    - Proof: `c_run.png` (the pale streaks beside the braid, at playing distance); `turn/t_near1.png` 4.
    - Fix: a dark under-layer (#5a2410) behind the strands down to the collar, and the ends in 4 to 5 clumps.
    - Matters: middle. Work: small.

## If only five things are done
2 (colour and back of the outfit), 1 and 3 (arms through cape and shield), 4 with 12 (sprint, hands and the sword on the run), 6 (idle stance), 5 with 15 (skin through sleeves, holes in trousers).

## Good, and must be kept
- The answer to the keys: full speed at once, full stop at once (6.1 m/s at frame 9, 0 at frame 72 in `p_startRunStop.png`). No fix here may add delay.
- Believable body: about 1.8 m, natural head size, hip joint near half his height. Do not make him cartoonish.
- Red hair and braid: the best mark he has at a distance, and the braid's swing gives life to every move.
- The ink line and the painted folds; the hand-made feel of wrap, lacing, belt ring and ankle ties.
- The rags: value and colour already read better than the leather (`n2_game.png` 1). Use them as the measure.
- The bear cape's big silhouette when he stands, and the bear's head on the shoulder.
- Bow stance and full draw: the strongest pose he has. The first two sword cuts: the whole trunk turns. The creeping walk, the dash pose.
- Shield guard from the front: covers him properly, only the head shows.

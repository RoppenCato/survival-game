# Sky, reviewer C: how it moves and lives

Pictures are in `sky/C/` (`m1` to `m4`) and `sky/pics/` (`k_`). "Seen" means in a picture, "read" means in the code only. "Boat" is a free camera 2.6 m over the sea, no boat in it. The costs are estimates, nothing was timed. Whether the pace feels right is for Robin to say.

## Findings, the strongest first

**1. The band he looks at is empty.** *Seen:* `m1_play.png` (his own camera, four ways), `m4_boat.png` (the south column is bare at 11, 19.9 and 23.5 h), `m2_shade.png` lower row. At his normal camera most of the sky on screen is the lowest 15 degrees, and there the clouds are a few shreds or nothing; they are faded out toward the horizon (`smoothstep(.012,.13,v.y)`).
*Fix:* a layer of its own for the far sky: drawn cloud banks standing on the horizon, 2 to 14 degrees high, two depths, the farther one paler and nearer the haze colour. Flat bottoms, heaped tops, wide gaps, uneven round the compass, so each way looks different and he can steer by them. They drift about a tenth as fast as the near clouds.
*Matters:* most of all. *Work:* middle. *Cost:* small, one strip texture read twice, only in the low sky.

**2. Clouds have no form.** *Seen:* `k_full_day.png`, `m4_boat.png` 11 h east, `k_full_sunset.png`. Torn scraps with frayed pixel edges, no flat base, no round top; at sunset flat orange cut-outs. Beside inked trees they look like another hand.
*Fix:* build them of heaps, not of a threshold on noise: a flat base, round tops of three sizes, three clear tones (lit top, body, cool belly) divided from the sun's side, a soft brushed edge at the base and a crisp one at the top. A thin darker line on the shadow side only. Wisps only at the ends.
*Matters:* high. *Work:* large with 1, since both can share one painted set. *Cost:* less than today's noise if baked to a texture.

**3. The clouds blow against the wind, their own shadows and the high cloud.** *Measured* (`m4`, 3 s at noon): the shadows on the land move 12.6 m east and 5.2 m south, with the wind; the low clouds move west and north. *Seen* in `m1_move.png`: they sink away west. *Read:* the shadows also come from another pattern than the clouds, so no shadow belongs to any cloud.
*Fix:* turn one sign in `world.js` (`puff(... + uCs*.00030)`). Then let `cloudSh` read the same field at the same scale (.00030 a metre, moved along the sun's ray), so the shade that crosses the meadow is the cloud he sees before the sun.
*Matters:* high, it is simply wrong. *Work:* the sign is minutes, the shared field small. *Cost:* nothing if the field is one baked texture; more than today if the noise is worked out for every pixel of ground.

**4. Weather comes everywhere at once.** *Seen:* `m2_storm.png`, the game's own ramp: at 5 to 10 s rain falls out of a blue sky with white clouds, at 25 s all is grey; going, it rains at 0.8 under a sunny sky. No warning, no direction, no front.
*Fix:* the cover gets a direction. Upwind (west) goes first: a dark bank on the horizon 60 to 90 s before the first drop, with slanting rain curtains under it; its edge passes over his head in 30 to 40 s; rain begins only when cover over him is above 0.8. It leaves the same way: a bright rim in the west, then low sun under the dark, the bank seen going away east. No sign or word needed; he learns to read the sky.
*Matters:* high. This is what makes weather a sight and not a switch, and it gives preparation for free. *Work:* middle. *Cost:* next to nothing (cover as a function of direction).

**5. Closed weather is not closed, and all of it is the same.** *Seen:* `k_far1.png`: rain, overcast, snow and blizzard show the same cloud with the same blue holes in the same places; the sun's glitter lies on the sea under a closed sky. `k_full_storm.png` is an even grey with nothing in it.
*Fix:* overcast: a soft closed ceiling in broad rolls, no blue, no glitter. Rain: lower, with ragged scud running under it at twice the speed. Storm: a dark heaped wall with a lighter gap at the horizon, scud, the flash lighting the cloud from inside. Snow: pale and shapeless, yellowish. Shower: one big dark cloud with its own curtain, blue sky beside it.
*Matters:* high. *Work:* middle. *Cost:* small.

**6. Nothing happens up there.** *Seen* in every picture; *read:* the only birds are nine gulls circling two fixed spots. Suggested, each rare and never announced: geese in a skein (spring north, autumn south, heard first); an eagle or two ravens turning over the high ground; swallows low before rain; gulls over any boat and any fish catch; a rainbow opposite a low sun when a shower leaves; a patch of sun wandering over the sea; one shooting star or so a clear night.
*Matters:* high for a walk's pleasure. *Work:* small each, the birds first. *Cost:* very small.
**Question for Robin:** faint northern lights, winter in the north only? "No glowing weird lights" speaks against it, the place speaks for it.

**7. Clouds neither grow nor die.** *Seen:* `m1_move.png`, 165 s: each keeps its shape, or all shrink together, because cover is one number for the whole sky.
*Fix:* each cloud its own life of 4 to 8 minutes, by a slow second field that shifts the threshold from place to place. More heaps toward afternoon, few at dawn, low streaks at evening.
*Matters:* middle. *Work:* small with 2. *Cost:* one more texture read.

**8. The high cloud boils.** *Seen:* `m1_move.png`: thin wisps swell into a marbled swirl in under three minutes; `m4_boat.png` 11 h west shows an eye like oil on water. *Read:* its two layers slide at different speeds.
*Fix:* one speed for both, the pattern drawn out 5 to 1 along the wind, no swirl; combed strokes with a hook at one end.
*Matters:* middle. *Work:* small. *Cost:* less than today.

**9. The night's band and stars.** *Seen:* `k_full_stars.png`, `m4_boat.png` 23.5 h: the Milky Way looks like brown-grey cloud with holes, stars shine through the real clouds, clouds are bright violet wherever the moon stands, and the stars are evenly strewn.
*Fix:* the band soft and paler, with no edges, made of very fine stars plus a dust lane. Clouds cover stars fully. Clouds dark by night with a lit rim on the moon's side only. Three sizes of star, a few pairs and figures he can know again (the Plough, a pole star that stands still in the north).
*Matters:* middle. *Work:* small to middle. *Cost:* none.

**10. The sea does not know the sky.** *Seen:* `m4_boat.png`: at 19.9 h the water is one even dusty pink under orange clouds and a purple sky; *read:* it mirrors only a two-colour gradient.
*Fix:* add a stretched, blurred trace of the cloud field to the mirrored colour, stronger in calm. Close the glitter with the cover.
*Matters:* middle, high in a boat. *Work:* small once the field is a texture. *Cost:* one read a pixel of water.

**11. The evening's best minute is short.** *Seen:* `m3_set.png`: from yellow (19.3) through orange (19.9) to rose (21.1) and night (22). *Read:* an hour is 95 s, so orange to rose is about two minutes, and night begins at once at double speed. Every fair evening is the same evening.
*Fix:* let time run at half speed from 19.6 to 21.6, taken back at midday (Robin's call, it touches the length of the day). Three evenings by cover: clear and yellow, broken and red, closed with one glowing slit. Last light lingers on the high cloud after the low has gone blue.
*Matters:* middle. *Work:* small. *Cost:* none.

**12. Every start has the same sky.** *Read:* the drift begins at 0 on each load and the first day is always fair. *Fix:* start the drift from the world's seed and the day, and save it. *Matters:* low. *Work:* minutes.

## If only three are done
3 (the sign) today, then 1 and 2 as one job on a baked cloud texture, then 4 with 5. Finding 6's geese and gulls can go in beside them at any time.

## Keep
- The sunset and dawn colours, the violet opposite the sun, the light through the trees at 19.3 h (`m3_set.png`): the best thing in the sky.
- The far islands sinking into the haze, right in every picture.
- The moon rising as the sun sets, and its path on the water. The grain, and the noon gradient.
- The clouds' speed: right for a fair day. Only the direction is wrong.
- The night bright enough to walk in, with the fire as the one warm spot.
- Storm light on the land: darker, still green, never grim.

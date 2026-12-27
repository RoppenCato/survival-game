# The sky, reviewer B: ways, timing, and how sky, sea and land sit together

Pictures `k_*.png` are in `sky/B/`; `pics/` are the ready ones. All set by script; I judged steps of time, not a whole evening in real time. An hour of the day takes 95 s, of the deep night 45 s, so a sunset's colour (19.6 to 21.8) lasts about three and a half minutes. Costs are my estimates.

## Findings, strongest first

**1. The sky jumps in one frame, every evening and every morning.**
- What: at about 21.19 h the whole eastern sky, sea and land go from clear violet to a washed pink; at 5.41 h back again. The most watched moments of the day have a flicker in them.
- Proof: `k_jump.png`, 21.17 against 21.20 and 5.40 against 5.43. Mean of the sky away from the sun 130,99,140 to 166,113,142; at dawn 178,136,158 to 144,127,162. Toward the sun it drops at the same instant. Row 3, the light shafts off: no jump.
- Cause: the shafts (`ink.rays`) follow `U.sunDir`, which switches from sun to moon at sun height -0.03, while they are still strong and still sunset coloured. The clouds' light side flips at the same moment (`uSun` in `sky()`).
- Fix: in `hourTick` multiply `ink.rays` by the light's own fade (the two `ss()` in `Sky.at`, both near 0 at the switch); let the clouds take `uSunP` until 21.8 and then blend. Moon shafts in the moon's colour.
- Matters: **high**. Work: small. Cost: none.

**2. The sea does not know the weather.**
- What: under a storm the water stays bright teal, brighter than on a clear day, below a dark sky; and at noon the sun's road still glitters under overcast, snow and blizzard, with no sun up there. It splits the picture in two halves. Far islands stay leaf green under grey.
- Proof: `k_sea.png`. Near sea, clear 100,135,147; storm **111,138,147**; blizzard 107,135,145. Sky over the horizon: clear 186,210,224; storm 177,185,192.
- Fix: in `WATER`, scale the body colour by the closed sky (times 0.72 overcast, 0.5 storm) and pull it a third toward grey blue (#3a5560); multiply the glint by `1 - smoothstep(.55,.9,uCov)`; wave tops the same. In `shade.js` take a quarter of the colour out of far land under a closed sky.
- Matters: **high** at sea. Work: small. Cost: none.

**3. The band he looks at is empty.**
- What: from the shore and the boat the sky is a third of the screen, nearly all of it low over the horizon, and there is nothing in it: a plain gradient. Clouds begin only higher up.
- Proof: `k_play.png`, shore and boat, 9 and 20.6 h: sky 36 and 33 percent of the picture (3440x1440), hardly a cloud; `pics/k_round0..2.png`, the whole south column. In the shader the low cloud fades in only up to 7 degrees, the high one up to 17.
- Fix: one more layer drawn by bearing and height, not by the flat cloud plane: far banks of heaped cloud seen from the side, 1 to 7 degrees high, flat bases, 20 to 60 degrees wide with gaps, two values and a lit rim, crawling; more of them over land. They should also cross behind the far islands. Then let the present cloud plane end above them.
- Matters: **high**, the best single gain for what he sees all day. Work: middle. Cost: about 0.05 to 0.1 ms.

**4. The evening turns all at once.**
- What: smoke by the ground, low clouds, high thin cloud, east and west all take the same orange together and lose it together. Real evenings go in order, and that is what one stands and watches.
- Proof: `k_set2.png`, 20.2 to 21.6; `k_village.png`, 21.3 h: the sun is down, the land dark, and the smoke columns still glow salmon beside the roofs.
- Fix: read the cloud colour at a shifted hour: smoke 0.6 h ahead (grey by 20.8), low cloud in the east 0.25 h ahead, in the west as now, the high thin cloud 0.45 h behind, so it burns alone in a blue sky at 21.6 to 22. Mirror it at dawn: the high cloud lights first.
- Matters: **high** for beauty. Work: small to middle. Cost: none to speak of.

**5. The sunset dyes everything.**
- What: from 20.4 to 21.2 the sky, haze, sea and sand are one mauve pink, also 90 degrees from the sun and beyond. With no cool part left the warm one does not burn.
- Proof: `k_play.png` "shore, 20.6 h", looking south; `pics/k_round1.png` bottom row; `pics/k_full_sunset.png`.
- Fix: leave `gl` as it is; cool `hor` and `fog` (20.4: `#dba392` to about `#c2a9ac`, 21.1: `#a87c98` to about `#7d82a6`) and narrow the rose from `pow(a,2.6)` to `pow(a,4.)`. Aim: fire within 40 degrees of the sun, rose to 80, blue grey beyond, the belt opposite as now. To be tried and looked at.
- Matters: middle to high. Work: small. Cost: none.

**6. The moon keeps the wrong hours.**
- What: she rises at 20 every night and sets at 6 whatever her shape. So a half moon, even a sickle, stands straight across from the setting sun, where only a full moon can. The new moon is a grey disc with a halo, up all night. The half moon's edge is a ruled upright line.
- Proof: `k_moon.png`: days 2 to 4 at 20.9 h; day 5 at 1.5 and 4.2 h; days 3 and 7.
- Fix: rise three hours later each day of the eight (full: 20; waning half: 2; new: with the sun; waxing half: 14, highest at dusk), up for 12 hours; light her from the real direction to the sun, which also tilts the edge; at new moon no disc and no halo. Keep a floor of night light when she is down, so no night gets hard to play in.
- Matters: middle. Work: small to middle. Cost: none.

**7. The stars are dots laid on top.**
- What: they shine through the clouds, are spread evenly like salt, and form no pictures. The Milky Way is a torn grey cloth with a hard edge, easily taken for cloud. The moon puts none of them out.
- Proof: `pics/k_full_stars.png` (stars in front of both clouds and band), `pics/k_full_night.png`, `pics/k_up.png` 23.5 h.
- Fix: stars times `1 - k` at full strength behind clouds; three sizes with few big ones; 40 to 60 placed by hand as real pictures: the Wagon (Karlavagnen), the leading star (leiðarstjarna) at the turning point in the north, the three in a row that Swedish folk call Frigg's distaff (Friggerocken). The names are Alistair, LD's to confirm. **The leading star lets one steer by night at sea.** Milky Way: soft edges, half as strong, made of fine star dust; faint stars gone within 25 degrees of a full moon.
- Matters: middle to high at night. Work: middle. Cost: under 0.05 ms, only at night.

**8. The sun's road goes out before the sun.**
- What: when half the disc still stands on the sea there is no light on the water under it. The disc itself is a flat pale plate, the same tone to the last.
- Proof: `k_set2.png`, 20.7 against 21.0 h.
- Fix: in `WATER`, `smoothstep(-.03,.03,uSun.y)` to `(-.05,-.01)` and keep `uGlint` up until the disc is gone; narrow and redden the road at the end. Disc: flatten to 0.85 at the horizon, pale gold at the top to deep orange at the foot.
- Matters: middle, it is the last thing one watches. Work: small. Cost: none.

**9. Nothing happens up there.**
- What: an evening has no event in it beyond colour. (Gulls and smoke are there and good.)
- Fix, rare and small, in this order: a **rainbow** opposite the sun as a shower passes (pale, 42 degrees from the point across from the sun, never glowing); a shower seen from afar as a grey slanting curtain under one cloud; a skein of geese high up in spring and autumn; crows going home at dusk over the villages; a falling star now and then. Northern lights only if Robin says so: he has not answered that, and he wants no glowing lights.
- Matters: middle to high for wanting to walk about. Work: middle, one at a time. Cost: next to nothing.

**10. Sun and moon turn into eggs at the edge of his wide screen.**
- Proof: `k_village.png`, 21.3 h, top right: the moon near the corner of 3440x1440 is a long oval.
- Fix: pass the camera's forward way to the sky and squeeze the disc along the line from the middle of the screen by the cosine of the angle.
- Matters: low to middle. Work: small. Cost: none.

## Must be kept
- **The land's light through dusk and dawn is without a step** (ground measured every tenth of an hour, 4 to 6.6 and 19.8 to 22.8: never more than 3 of 255 apart), and the night is dark blue but playable.
- **The road of the moon and of the low sun on the sea**, broken into real flakes: the best thing in the whole picture.
- Morning in the village, 6.2 h (`k_village.png`): the low sun, long shadows, the haze lit from behind.
- The belt opposite the sun, and the moon rising into it on a full moon night.
- The far islands: they stand in the same haze as the sky, mountain behind island, with no seam at the horizon on a clear day. The mist is lovely.
- The sun's way: up in the east, high in the south, down north of west, with shadows that follow. The turning of the stars about the north is right too.

## Order
1, 2 and 8 first (small, plain faults), then 3, 4 and 5 (the beauty), 6 and 7 together as "the night", 9 one at a time, 10 when passing.

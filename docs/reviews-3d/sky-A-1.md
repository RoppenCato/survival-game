# The sky, reviewer A (colour, shape, brushwork)

Pictures: `pics/` (the ready ones) and my own `A/s1_player.png` (the player's own camera, fewest and most clouds), `A/s1_drift.png` (0 to 1,900 s of drift, by moving the cloud offset, not by waiting), `A/s1_evening.png` (18 to 23 h in twelve steps), `A/crops.png` (2x crops: day, grain, stars, dusk). Code named is `sky()` in `3d/src/world.js` and `3d/src/sky.js`. Costs in ms are estimates, nothing measured. Not looked at: the sky from a village and from a moving boat, live movement.

**In one line:** the colours of the day are already good; the clouds are noise, not drawn things, and they stand where the player seldom looks.

## Findings, strongest first

**1. The clouds have no body. They are torn paper.**
Proof: `k_full_day` right, `crops` upper left and lower right, `s1_player` north and west. Ragged specks all round the edge, no rounded top, no flat base, no big and small. Beside them stands a birch where every leaf is cut clean. This is what most says "another hand".
Fix: stop cutting the low layer from noise. Paint 8 to 10 cloud shapes in code once at load, into one picture (1024 by 1024): three to seven overlapping domes on a nearly flat base, two large, the rest small, edges in brush-cut scallops, 2 or 3 loose dabs beside. Keep in the channels: cover, height in the cloud, and which way the surface turns. The shader sets them out in cells, each with its own shape, size (1 : 2.5) and mirror. Noise only to roughen the edge by 2 to 3 % of the width.
Matters: most of all. Work: large. Cost: about 0.1 to 0.3 ms, partly paid by the noise reads it replaces.

**2. The band over the horizon is empty, and that is the sky the player sees.**
Proof: `s1_player`, south and shore south: nothing but haze, on the day with the fewest clouds (cover 0.03) and the most (0.50). In `round0` the south is bare at every hour. In code the low clouds fade out below about 7 degrees (`smoothstep(.012,.13,v.y)`) and the haze takes the rest to 5.
Fix: a ring of far cloud banks, bases at 1.5 to 3 degrees, tops at 5 to 11, from the shapes in 1, a third of the round left open so it has a rhythm, a new layout each day. Colour: 45 to 60 % towards the horizon colour, lit tops kept. Drift a fifth of the low layer's. The present fade to begin at 1 degree for this ring only.
Matters: very much; best gain for the work once 1 exists. Work: small to medium. Cost: about 0.05 to 0.1 ms, only low pixels.

**3. Light and shade in the clouds are two flat colours in the wrong places.**
Proof: `k_full_day`: near white all over. `k_full_dusk`: one flat salmon `#d1717e`. `s1_evening` 20.3 to 21.4 h: shade lies as patches in the middle, not under.
Fix: three steps with a soft brushed border, by which way the surface turns to the sun: lit, body, underside. Noon: `#fffaf0`, `#e3eaf1`, `#a9bed6`. Sunset: rim `#ffd08a` on the sun's side only, body `#d98a80`, underside `#75689a`. Undersides darkest at the base. No black line: a broken blue-grey line (`#8ea4bf`, about 1.5 px) along the base and shaded side only, as the far trees lose theirs.
Matters: very much; do with 1. Work: medium. Cost: nearly none.

**4. The high clouds are smoke.**
Proof: `k_up` 13 h, `k_full_day` left (loops and hooks), `crops` upper left (blurred ribbon beside hard scraps). Two sharpnesses in one sky.
Fix: take away the swirl (the `.9` warp down to about `.15`), draw them as long brush strokes along the wind: 12 to 1, tapering, in groups of 4 to 7, a dry-brush break at one end, strength .46 down to .30. On one clear day in three, a mackerel sky of small dabs instead.
Matters: much. Work: small; the first half is one number, try it first. Cost: none.

**5. Closed skies at dawn and dusk turn terracotta.**
Proof: `k_far0` and `k_far2`: rain, storm, overcast and snow at 6.5 and 20.3 h are one salmon-brown wall, and the snow lies blue against it.
Fix: the grey is mixed out of the horizon's colour, so it inherits the sunset. Mix it from a slate of its own (`#8b98a8` by day, `#5b6880` at dawn and dusk) and let at most 15 % of the hour's colour in. Keep one hot thing: a narrow slit of `#f0a878` at 1 to 4 degrees on the sun's side for rain and overcast, none in storm or snow.
Matters: much. Work: small. Cost: none.

**6. Stars shine through clouds, and the Milky Way is a grey cloud.**
Proof: `crops` lower left and right; `k_full_stars`: stars on the clouds, nearly all of a size, spread like salt; the band is torn grey-brown patches.
Fix: multiply the stars by (1 - cover) squared for both layers. Three sizes, about 40 large, 300 middle, the rest dust; a few real figures (the pole star, the Wain, Orion). The band made of dust stars and a smooth pale blue veil (`#2a3c66`, soft edges, one dark cleft), no patches. Begin at 21.6 h, not 20.9.
Matters: much. Work: the first part tiny, the rest medium. Cost: none.

**7. The weathers have cover, but no shape.**
Proof: `k_far1` shower: rain out of a nearly clear blue sky. `k_full_storm`: `#9da4ae`, a mild even grey with nothing towering.
Fix: shower: one dark-based cloud (`#6f7f94`) over the player, slanting rain curtains under one or two far banks, and a pale rainbow opposite the sun as it passes. Storm: a wall of cloud on the wind's side, 25 to 30 degrees high, underside `#4c5868`, a pale strip under it. Rain: long low rolls with `#7d8996` bellies. Dramatic in the sky, never dim on the ground.
Matters: much. Work: medium, after 1 and 2. Cost: about 0.1 ms.

**8. The peak of the sunset is all one colour.**
Proof: `s1_evening` 20.6 to 21.4 h: sky, clouds and sea salmon to magenta; `round2` shows red clouds in the north and east too. 19 to 20 h, with gold against grey-blue, is the better picture.
Fix: hold the hot colour to 60 degrees round the sun. Opposite and overhead: clouds dull rose `#a98a9c` to blue-violet. Take 20 % of the saturation from 20.6 to 21.4 h, move `cl` from `#dc7a80` towards `#c98d88`, and let a clear green-blue (`#8fb5ae`) show between the orange and the blue. One hot accent, as in Bauer.
Matters: fairly much. Work: small, numbers. Cost: none.

**9. Every day has the same sky.**
Proof: `s1_player` rows 1 and 2: the fewest and most cloudy days differ by a little fringe (same cloud offset in both). The clouds slide well (`s1_drift`).
Fix: give each clear day one of five skies: small fair-weather clouds; few and great; long brush strokes; banks round the horizon only; a clean blue. Clouds small in the morning, tallest at 15 h, flattening at evening.
Matters: fairly much. Work: small after 1. Cost: none.

**10. The sky is lifeless.**
Proof: I could make out no bird against the sky in any of the pictures I looked at.
Fix: small inked shapes, seldom: a skein of geese (spring, autumn), an eagle circling over the hill, swallows before rain, crows to the wood at dusk. A shooting star about once a night. Northern lights are Robin's to decide.
Matters: fairly. Work: small each. Cost: nearly none.

**11. Late afternoon goes beige.**
Proof: `s1_evening` 18 h, `round1` 17 h: a wide grey-cream wash where the blue should still hold.
Fix: keep the top at `#5b95c0` until 18.5 h, narrow the glow by a third, turn the horizon from grey-cream to `#ecdcb8`.
Matters: some. Work: tiny. Cost: none.

**12. The grain sits on the glass, not in the paint.**
Proof: `crops` upper right (contrast x4): an even fine speckle. It is laid by screen position (read in code), so it should stay put while the sky turns; I have not seen it in movement.
Fix: for the sky, lay the grain by direction, with wide flat brush strokes (4 to 8 degrees, 1.5 % light and dark) along the horizon low down and freer above.
Matters: some. Work: small. Cost: under 0.05 ms.

## Order
4 (first half), 5, 6 (first part), 8 and 11 are numbers, seen at once. Then 1 with 3, then 2, then 7 and 9, then 10 and 12.

## Keep
- The colour story of the day: lilac to peach at 6.2 h, gold at 19 to 20 h with the sun behind the trees, the blue-violet at 21.8 h.
- The clean noon blue and the way the sea takes the sky's colour; the moon's road on the water.
- Haze, sea and sky meeting without a seam; no banding seen, also at contrast x4 (one noon crop).
- The moon with her seas and phase; mist; the noon overcast with its blue holes (the best closed sky).
- The clouds' pace (a cloud crosses the view in about two minutes): do not make it faster.

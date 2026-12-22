# Effects

Meshy does not make effects. Draw every one with a Pillow script, frame by frame, with your own shapes.

The pixelfx project shows how good small effects can be. Learn the lesson, not the picture: strong first frame, few colours, shapes that break apart, a clear end. Then design your own.

## Recipe
1. Say the story in three beats: **start** (one or two bright frames), **peak** (the biggest clear shape), **end** (breaks into pieces that shrink, change to a darker tone, and vanish).
2. Build it from simple moving shapes with a fixed random seed, so it can be drawn again: rings, wedges, sparks with a tail, puffs, leaves.
3. 3 to 5 colours from one ramp. Hottest or brightest in the middle, darkest at the edge and at the end.
4. Never fade with see-through pixels. To fade, shrink the shape, break it up, and step down the ramp.
5. 33 ms a frame for quick hits, 60 to 90 ms for smoke, water and magic loops.
6. A loop must end where it began.
7. Leave the middle clear in the frames where the enemy or the player must be seen. An effect never hides an attack warning.

Save the same two files as other assets: one row, with `pivot` at the point that sits on the ground or on the target. Effects have no outline. Check with `check_sheet.py --preview`.

## List

| Group | Effect | Frames | Plays | Our own idea |
|---|---|---|---|---|
| Weapons | Sword slash | 10-24 | once | crescent that tears into three ribbons |
| | Thrust | 10-24 | once | thin leaf shape with two side sparks |
| | Heavy cut | 20-40 | once | wide wedge, then chips fall |
| | Dagger flurry | 16-30 | once | three short crossing nicks |
| | Spear sweep | 20-40 | once | long low arc close to the ground |
| | Scythe reap | 24-40 | once | hook shape pulling inwards |
| | Hammer smash | 24-40 | once | flat star, dust ring, pebbles |
| | Whip crack | 12-24 | once | curling line with a bright tip |
| | Axe on wood | 8-12 | once | bark chips and one leaf |
| Shots | Arrow | 4-8 | loop | shaft with a two-step tail |
| | Disc | 8-15 | loop | broken ring that spins |
| | Magic bolt | 8-12 | loop | seed shape with trailing dots |
| | Stone from a sling | 4 | loop | pebble with a dotted path |
| Hits | Hit spark | 8-16 | once | four uneven points around a small ring |
| | Shield block | 12-24 | once | half ring on the side of the shield |
| | Strong hit | 14-28 | once | double star, held one frame longer |
| | Ground slam | 30-60 | once | cracks run out, dust rolls |
| Fire | Torch, campfire, brazier | 12-30 | loop | tongues built from teardrops, sparks rise at random |
| | Ring of fire | 40-80 | once | flames light up one after another |
| | Pillar of fire | 40-90 | once | warning glow, column, embers |
| | Spirit flame | 12-30 | loop | cool teal, slow, with a hollow heart |
| Conditions | Burning, poisoned, frozen, asleep, slowed, rooted | 12-30 | loop | small and near the feet or above the head |
| Nature | Root snare, spore burst, healing bloom, earth spike | 30-60 | once | grows out of the ground, then dries |
| | Poison cloud | 30-60 | loop | three puffs that swap places |
| Water | Ripples, whirlpool, drip | 16-30 | loop | broken ovals, never full rings |
| | Splash | 16-30 | once | crown, then drops |
| Air | Footstep dust, dodge dust, landing dust | 6-10 | once | two or three puffs, colour of the ground |
| | Chimney smoke | 16-24 | loop | chunky puffs that lean with the wind |
| | Falling leaves | 24-60 | loop | few, slow, each turning in its own time |
| | Fireflies | 30-60 | loop | blink out of step |
| | Rain, snow, sand, mist, drifting spores | 12-30 | loop | few pixels, tileable |
| Rewards | Key glint | 16-30 | loop | one star that travels along the edge |
| | Collect burst | 14-24 | once | small ring that flies to the bag |
| | Chest open | 24-60 | once | lid, light, then three motes |
| | Quest done, level up | 24-60 | once | leaf wreath that closes; rising ribbons |
| Magic by kind | Fire, frost, storm, root, poison, shadow, light, water | 20-50 | once | each needs a different shape, not just a colour |
| Boss | Warning line, wedge, circle, ring | 8-12 | loop | solid edge, striped inside, readable without colour |
| | Phase change, defeat | 24-60 | once | broken outline, then pieces drift up |

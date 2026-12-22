# The 36 creatures

Make these clips for each one: **idle** 4 frames, **walk** (or fly, swim, crawl) 8 frames at 80 ms, **both attacks** 7 frames, **hurt** 3 frames at 80 ms, **defeat** 5 frames at 80/100/120/140/180 ms (it curls up and fades into bits, no gore).


## How to read a card
- **Road** is in `SKILL.md`: B two legs, Q four legs, H hand rig in Blender, S squash and float.
- Every attack has **7 frames**: 0 warning, 1 held warning, 2 strike, 3 follow through, 4 recoil, 5 open and weak, 6 back to rest. The seven numbers are the milliseconds for each frame, ready for `--ms`.
- The strike is frame 2. It must land exactly at the written time, because the game hurts the player then.
- The warning pose must be readable without colour and without effects: lean back, rise up, open the mouth, lift the horn.
- Frame 5 shows the weak spot, so the player learns when to hit back.


## Movement by body type
- **Four legs:** legs move in diagonal pairs, the head dips once per step, the tail follows late.
- **Many legs:** move them in two groups of three, never all together.
- **Wings:** 4 to 6 frames, body goes up when the wings go down. The game draws the shadow on the ground.
- **Slime:** flat, tall, flat. It keeps the same volume.
- **Ghosts:** body bobs 1 or 2 pixels, cloth or ribbons trail one frame late.
- **Snakes and fish:** a wave travels from head to tail.
- **Machines:** move, stop, move. Small jolt at each stop.


## Everywhere

### E01 Pebble Slime
Road S · accent `#788A63` · body up to 28 px

**Look:** Habitat worldwide, especially damp ground. Flat oval body with a small central eye and irregular lobes. Draw a dark rim and a single reflected highlight.

**Behaviour:** Patrols slowly. It compresses for 0.7 seconds, hops toward the player, then rests for 1.2 seconds. A landing ring marks the target. Contact deals 7 damage.

- **Gel Hop**, round landing, `350/350/100/100/300/600/300`, hits at 700 ms
- **Skim**, straight lane, `350/350/100/100/300/600/300`, hits at 700 ms

### E02 Lantern Midge
Road H · accent `#788A63` · body up to 28 px

**Look:** Worldwide at dusk near light. Three tiny wing lobes around a bright dot, drawn as separate specks at minimum size.

**Behaviour:** Circles lamps, dives after a 0.8-second glow pulse, and retreats. Deals 5 damage. Turning off an unneeded lamp redirects its attention.

- **Lamp Dive**, round landing, `400/400/100/100/275/550/275`, hits at 800 ms
- **Orbit Feint**, wide wedge, `400/400/100/100/275/550/275`, hits at 800 ms

### E03 Scraphound
Road Q · accent `#788A63` · body up to 28 px

**Look:** Worldwide near abandoned camps. Long angular body, broad shoulder plates and two pointed ears. Use diagonal graphite hatch on the plates.

**Behaviour:** Tracks noise, circles to a flank and lunges after a 0.9-second crouch. Deals 12 damage. A missed lunge leaves a 1.4-second opening.

- **Scrap Pounce**, straight lane, `450/450/100/100/350/700/350`, hits at 900 ms
- **Shoulder Clip**, wide wedge, `450/450/100/100/350/700/350`, hits at 900 ms

### E04 Wandering Husk
Road B · accent `#788A63` · body up to 28 px

**Look:** Worldwide on old roads after dusk. Narrow torso, separated shoulder and head ovals, ragged hem drawn as uneven triangles.

**Behaviour:** Shuffles toward the player, stops for a 0.8-second swipe and recovers for 1 second. Deals 9 damage. Slow enough to disengage.

- **Husk Swipe**, wide wedge, `400/400/100/100/250/500/250`, hits at 800 ms
- **Stumble**, straight lane, `400/400/100/100/250/500/250`, hits at 800 ms

### E05 Echo Wisp
Road S · accent `#788A63` · body up to 28 px

**Look:** Worldwide near ruins or dungeon entrances. Floating ring with a broken edge and a center dot. Draw concentric pencil arcs.

**Behaviour:** Drifts around cover, draws a thin warning line for 1 second and releases a slow pulse. Deals 10 damage. Its orbit shifts after a hit.

- **Echo Pulse**, straight lane, `500/500/100/100/325/650/325`, hits at 1000 ms
- **Ring Drift**, ring around it, `500/500/100/100/325/650/325`, hits at 1000 ms

### E06 Stoneback Beetle
Road H · accent `#788A63` · body up to 28 px

**Look:** Worldwide on rocky ground. Broad oval shell divided into three panels and six tiny legs.

**Behaviour:** Faces the player and guards its front for 1.3 seconds. After a warning, rolls forward for 13 damage, then exposes its side for 1.5 seconds.

- **Shell Roll**, straight lane, `650/650/100/100/375/750/375`, hits at 1300 ms
- **Shell Bump**, wide wedge, `650/650/100/100/375/750/375`, hits at 1300 ms


## Greenwake Forest

### E07 Meadow Goat
Road Q · accent `#788A63` · body up to 36 px

**Look:** Rocky forest clearings. White oval back, small head circle, two short horns and four narrow legs. Sketch a distinct white center with light gray edge hatching.

**Behaviour:** Grazes and flees when approached. On defeat, roll a 15% transformation chance once. A violet ground ring grows over 1.5 seconds before E08 emerges. Players can retreat during the warning.

- No attack. It runs away: 8 frames, 60 ms.

### E08 Crownhorn Goat
Road Q · accent `#788A63` · body up to 36 px

**Look:** Appears through E07 transformation or rare forest shrine events. Enlarge the goat silhouette, add a prominent third forehead horn and a violet outline.

**Behaviour:** Faces the player, scrapes the ground for 1.1 seconds, then charges along a marked lane for 18 damage. A timed guard or sidestep avoids the hit. It turns slowly and rests 1.8 seconds after a miss.

- **Crown Charge**, straight lane, `550/550/100/100/450/900/450`, hits at 1100 ms
- **Horn Sweep**, wide wedge, `550/550/100/100/450/900/450`, hits at 1100 ms

### E09 Moss Boar
Road Q · accent `#788A63` · body up to 36 px

**Look:** Forest undergrowth. Barrel-shaped back with two curved tusk marks and a shaggy moss hatch.

**Behaviour:** Snorts for 0.9 seconds, charges 5 tiles, then grazes for 1.5 seconds. Deals 15 damage. Thick vegetation shortens its charge.

- **Moss Rush**, straight lane, `450/450/100/100/375/750/375`, hits at 900 ms
- **Tusk Hook**, wide wedge, `450/450/100/100/375/750/375`, hits at 900 ms

### E10 Root Skitter
Road H · accent `#788A63` · body up to 36 px

**Look:** Forest root beds. Star-shaped body with six bent root legs, small amber core.

**Behaviour:** Buries briefly, marks two tiles with moving roots, then emerges for 11 damage. The disturbed ground is visible for 1 second.

- **Root Pop**, round landing, `500/500/100/100/325/650/325`, hits at 1000 ms
- **Root Sweep**, wide wedge, `500/500/100/100/325/650/325`, hits at 1000 ms

### E11 Creek Glassfin
Road H · accent `#788A63` · body up to 36 px

**Look:** Forest streams only. Tapered spindle with a fork tail and two fin triangles.

**Behaviour:** Swims between marked pools, pauses at the surface and leaps along a visible ripple arc. Deals 10 damage. Vulnerable on landing.

- **Glass Leap**, round landing, `450/450/100/100/375/750/375`, hits at 900 ms
- **Fin Slice**, straight lane, `450/450/100/100/375/750/375`, hits at 900 ms

### E12 Canopy Owl
Road H · accent `#788A63` · body up to 36 px

**Look:** Forest canopy at dusk. Broad wing silhouette with two ear tufts and circular face disk.

**Behaviour:** Shadows the player, hoots and draws a dive shadow for 1.2 seconds. Lands for 12 damage, then flies away.

- **Owl Dive**, round landing, `600/600/100/100/400/800/400`, hits at 1200 ms
- **Wing Gust**, wide wedge, `600/600/100/100/400/800/400`, hits at 1200 ms

### E13 Honey Drifter
Road H · accent `#788A63` · body up to 36 px

**Look:** Forest flowering patches. Three rounded segments with striped abdomen and small paired wings.

**Behaviour:** Patrols a flower circuit. A warning buzz lasts 0.8 seconds before a short dart for 6 damage. Retreats toward the flower patch.

- **Flower Dart**, straight lane, `400/400/100/100/300/600/300`, hits at 800 ms
- **Wing Flick**, wide wedge, `400/400/100/100/300/600/300`, hits at 800 ms


## Nightbloom Forest

### E14 Spore Toad
Road Q · accent `#A58AC4` · body up to 36 px

**Look:** Damp violet ground. Squat broad head, four stubby legs and dotted back.

**Behaviour:** Inflates for 1 second, then releases a stationary spore ring. Crossing it builds poison. The ring fades after 4 seconds.

- **Spore Ring**, ring around it, `500/500/100/100/400/800/400`, hits at 1000 ms
- **Toad Hop**, round landing, `500/500/100/100/400/800/400`, hits at 1000 ms

### E15 Veil Moth
Road H · accent `#A58AC4` · body up to 36 px

**Look:** Dark canopy near lamps. Diamond wings with two pale eye spots and thin antennae.

**Behaviour:** Orbits a light, extinguishes its own glow for a beat, then dives. Warning lasts 1.1 seconds. Deals 9 damage.

- **Veil Dive**, straight lane, `550/550/100/100/375/750/375`, hits at 1100 ms
- **Dust Flick**, wide wedge, `550/550/100/100/375/750/375`, hits at 1100 ms

### E16 Root Stalker
Road Q · accent `#A58AC4` · body up to 36 px

**Look:** Nightbloom root tunnels. Long bent body, four root-like legs, forked crown.

**Behaviour:** Moves between visible root patches. Marks its exit with twitching roots, then sweeps after 0.9 seconds for 14 damage.

- **Root Lunge**, straight lane, `450/450/100/100/400/800/400`, hits at 900 ms
- **Branch Sweep**, wide wedge, `450/450/100/100/400/800/400`, hits at 900 ms

### E17 Mirror Slug
Road S · accent `#A58AC4` · body up to 36 px

**Look:** Nightbloom pools. Crescent body with a reflective stripe and short feelers.

**Behaviour:** Leaves a slowing trail, then rears for a short 8-damage lunge. The trail lasts 5 seconds and has an outlined edge.

- **Slug Lunge**, straight lane, `500/500/100/100/350/700/350`, hits at 1000 ms
- **Slime Trail**, straight lane, `500/500/100/100/350/700/350`, hits at 1000 ms

### E18 Choir Briar
Road H · accent `#A58AC4` · body up to 36 px

**Look:** Nightbloom thorn circles. Three radial flower heads around a knotted center.

**Behaviour:** Sways to a two-note warning, then pulses in a narrow wedge for 12 damage. Moves between planted roots after each pulse.

- **Choir Pulse**, wide wedge, `550/550/100/100/375/750/375`, hits at 1100 ms
- **Briar Ring**, ring around it, `550/550/100/100/375/750/375`, hits at 1100 ms

### E19 Dream Fox
Road Q · accent `#A58AC4` · body up to 36 px

**Look:** Nightbloom orchard edges. Slender quadruped with a large curled tail and pointed ears.

**Behaviour:** Produces one translucent decoy after a 1-second shimmer. The real fox leaves pawprints and makes a single 10-damage swipe.

- **Fox Swipe**, wide wedge, `500/500/100/100/350/700/350`, hits at 1000 ms
- **Decoy Dash**, straight lane, `500/500/100/100/350/700/350`, hits at 1000 ms


## Ossuary Townlands

### E20 Bone Runner
Road B · accent `#A58AC4` · body up to 36 px

**Look:** Townlands grave roads. Slim angular frame with a large skull oval and narrow joint circles.

**Behaviour:** Dashes in short zigzags, pauses 0.8 seconds before a 12-damage strike, then recovers.

- **Bone Strike**, wide wedge, `400/400/100/100/350/700/350`, hits at 800 ms
- **Zigzag Dash**, straight lane, `400/400/100/100/350/700/350`, hits at 800 ms

### E21 Rib Beetle
Road H · accent `#B7A089` · body up to 36 px

**Look:** Townlands rubble. Ribbed oval shell with two forward pincers represented as curved brackets.

**Behaviour:** Guards while moving sideways. A 1-second shell rattle signals a sideways rush for 15 damage. Its rear is exposed afterward.

- **Side Roll**, straight lane, `500/500/100/100/425/850/425`, hits at 1000 ms
- **Pincer Snap**, wide wedge, `500/500/100/100/425/850/425`, hits at 1000 ms

### E22 Mask Drifter
Road S · accent `#B7A089` · body up to 36 px

**Look:** Townlands plazas at night. Floating mask oval with two asymmetric eye cuts and trailing ribbons.

**Behaviour:** Circles, changes mask expression and projects a slow pulse after 1.2 seconds. Deals 11 damage.

- **Mask Pulse**, wide wedge, `600/600/100/100/375/750/375`, hits at 1200 ms
- **Mask Circle**, ring around it, `600/600/100/100/375/750/375`, hits at 1200 ms

### E23 Caravan Wraith
Road S · accent `#B7A089` · body up to 36 px

**Look:** Townlands abandoned routes. Cloaked diamond with two floating side wisps.

**Behaviour:** Moves behind cover and reappears at marked road stones. A 1.3-second outline precedes a sweeping 16-damage pass.

- **Wraith Pass**, straight lane, `650/650/100/100/450/900/450`, hits at 1300 ms
- **Thread Sweep**, wide wedge, `650/650/100/100/450/900/450`, hits at 1300 ms

### E24 Tomb Hound
Road Q · accent `#B7A089` · body up to 36 px

**Look:** Townlands bone arches. Compact hound with oversized shoulders and angular skull.

**Behaviour:** Tracks in pairs, growls before a short bite animation and backs away. Deals 13 damage. Only one hound attacks at a time.

- **Hound Bite**, wide wedge, `450/450/100/100/350/700/350`, hits at 900 ms
- **Pack Pounce**, round landing, `450/450/100/100/350/700/350`, hits at 900 ms

### E25 Grave Bell
Road H · accent `#B7A089` · body up to 36 px

**Look:** Townlands ruins. Bell-shaped shell with four root feet and a central clapper dot.

**Behaviour:** Walks toward a marked spot and rings after a 1.2-second shake. A circular pulse deals 14 damage. It then pauses for 2 seconds.

- **Grave Toll**, round landing, `600/600/100/100/500/1000/500`, hits at 1200 ms
- **Bell Sweep**, wide wedge, `600/600/100/100/500/1000/500`, hits at 1200 ms


## Sunscar Sands

### E26 Sand Coil
Road H · accent `#B7A089` · body up to 36 px

**Look:** Sunscar sand, future jungle tag only. Draw a loose S curve, wedge head and a narrow dotted trail. Never spawn in Aurelian city tiles.

**Behaviour:** Slithers between shade patches. A raised head and marked short line warn of a 12-damage lunge for 0.9 seconds.

- **Coil Lunge**, straight lane, `450/450/100/100/375/750/375`, hits at 900 ms
- **Sand Coil**, ring around it, `450/450/100/100/375/750/375`, hits at 900 ms

### E27 Glass Scorpion
Road H · accent `#B7A089` · body up to 36 px

**Look:** Sunscar dunes. Flat teardrop body, paired claws and a segmented curled tail.

**Behaviour:** Steps sideways, raises tail for 1.2 seconds and strikes a marked tile for 17 damage plus poison buildup. The tail lowers during recovery.

- **Glass Sting**, round landing, `600/600/100/100/450/900/450`, hits at 1200 ms
- **Claw Sweep**, wide wedge, `600/600/100/100/450/900/450`, hits at 1200 ms

### E28 Dune Hopper
Road H · accent `#D7AC62` · body up to 36 px

**Look:** Sunscar oases. Large rear legs and a small round body, sketched with long angular folds.

**Behaviour:** Marks a landing circle for 1 second then jumps for 10 damage. It cannot redirect midair.

- **Dune Hop**, round landing, `500/500/100/100/350/700/350`, hits at 1000 ms
- **Oasis Kick**, wide wedge, `500/500/100/100/350/700/350`, hits at 1000 ms

### E29 Salt Phantom
Road S · accent `#D7AC62` · body up to 36 px

**Look:** Sunscar salt flats. Pale triangular cloak with a double outline and offset echo.

**Behaviour:** Creates two moving reflections for 2 seconds. The real body casts a small shadow and delivers a 13-damage dash after a visible pause.

- **Mirage Dash**, straight lane, `550/550/100/100/400/800/400`, hits at 1100 ms
- **Salt Pulse**, ring around it, `550/550/100/100/400/800/400`, hits at 1100 ms

### E30 Copper Burrower
Road H · accent `#D7AC62` · body up to 36 px

**Look:** Sunscar copper seams. Armored oval with two broad forelimbs and a short wedge tail.

**Behaviour:** Leaves a moving mound trail, surfaces after a 1-second warning and slams for 16 damage. Its exposed belly is vulnerable briefly.

- **Copper Slam**, round landing, `500/500/100/100/450/900/450`, hits at 1000 ms
- **Burrow Rush**, straight lane, `500/500/100/100/450/900/450`, hits at 1000 ms


## Aurelian Ruins

### E31 Tile Sentinel
Road H · accent `#D7AC62` · body up to 36 px

**Look:** Ancient paved rooms only. Square body with beveled corners, four jointed legs and a central blue square.

**Behaviour:** Patrols grid lines, turns toward the player and draws a rectangular warning for 1 second. Steps forward for 15 damage, then resets.

- **Tile Step**, straight lane, `500/500/100/100/425/850/425`, hits at 1000 ms
- **Square Sweep**, wide wedge, `500/500/100/100/425/850/425`, hits at 1000 ms

### E32 Archive Moth
Road H · accent `#D7AC62` · body up to 36 px

**Look:** Ancient archive rooms. Broad paper-like wings with folded corners and dark line patterns.

**Behaviour:** Flies between shelves, marks a narrow flight lane and dives for 10 damage. It rests on a shelf edge afterward.

- **Paper Dive**, straight lane, `500/500/100/100/375/750/375`, hits at 1000 ms
- **Wing Ring**, ring around it, `500/500/100/100/375/750/375`, hits at 1000 ms

### E33 Canal Walker
Road Q · accent `#D7AC62` · body up to 36 px

**Look:** Ancient canal edges. Long rectangular torso, four paddle feet and a cyan central ring.

**Behaviour:** Advances through shallow water. A 1.2-second pressure glow warns of a wave along connected water tiles for 15 damage.

- **Canal Wave**, straight lane, `600/600/100/100/450/900/450`, hits at 1200 ms
- **Paddle Slam**, round landing, `600/600/100/100/450/900/450`, hits at 1200 ms

### E34 Prism Scout
Road H · accent `#D7AC62` · body up to 36 px

**Look:** Ancient courtyards. Diamond shell with three facets and small foot tabs.

**Behaviour:** Rotates toward a target, draws a patterned beam line for 1.2 seconds, then sweeps a short arc while stepping sideways. Deals 13 damage.

- **Prism Sweep**, wide wedge, `600/600/100/100/450/900/450`, hits at 1200 ms
- **Facet Step**, straight lane, `600/600/100/100/450/900/450`, hits at 1200 ms

### E35 Clockwork Ram
Road Q · accent `#86A9B6` · body up to 36 px

**Look:** Ancient terraces. Broad wedge head and circular shoulder gears over a narrow body.

**Behaviour:** Scrapes feet for 1 second, charges a marked lane for 19 damage, then turns slowly and vents steam during recovery.

- **Clock Charge**, straight lane, `500/500/100/100/500/1000/500`, hits at 1000 ms
- **Gear Sweep**, wide wedge, `500/500/100/100/500/1000/500`, hits at 1000 ms

### E36 Veil Custodian
Road S · accent `#86A9B6` · body up to 36 px

**Look:** Ancient phase rooms. Two overlapping offset oval silhouettes with a diamond core.

**Behaviour:** Walks between phase seams. A 1.3-second paired outline warns which phase it will strike for 16 damage. The safe phase has a distinct patterned floor.

- **Phase Strike**, wide wedge, `650/650/100/100/450/900/450`, hits at 1300 ms
- **Seam Dash**, straight lane, `650/650/100/100/450/900/450`, hits at 1300 ms

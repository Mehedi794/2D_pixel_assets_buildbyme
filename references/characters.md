# The player, villagers and weapons

Road **B** (two legs). Make each person without a cloak over the legs, without a weapon and without a bag, so the skeleton works. Add the short cloak, bag and weapon as separate small models tied to a bone in Blender, or draw them in at the clean-up step.

## P01, the Wayfarer (the player)
Dark messy curls, warm brown skin, **amber scarf** with a tail over the left shoulder (this is how the eye finds the hero), short split teal cloak, belt with a bag on the left hip, tall brown boots. Young, curious, sturdy. The right hand holds the weapon, the left hand the lamp.

Ramps: `skin,hair,teal,amber,leather`. Body about 28 pixels tall. Four real views: when the picture turns, the scarf tail, bag and light must stay on their proper sides, so do not simply mirror.

| Clip | Frames | Milliseconds each | Plays | What happens |
|---|---|---|---|---|
| idle | 4 | 450/150/450/150 | loop | shoulders and scarf rise 1 pixel; blink now and then |
| walk | 8 | 62 | loop | clear heel contact in frames 0 and 4, bag and scarf follow late |
| run | 8 | 50 | loop | leans forward |
| dodge | 7 | 70/50/50/50/80/70/50 | once | crouch, shoulder first, curl, land, skid |
| slash 1, 2, 3 | 7 | 105/105/40/80/120/120/97 | once | wind up, cut, follow through; each cut from another side |
| heavy strike | 7 | 200/200/60/60/200/300/230 | once | overhead, body drops with the weight |
| thrust | 7 | 135/135/40/80/140/160/143 | once | long line forward |
| bow: draw, hold, loose | 6 | 100/100/200/70/80/75 | once | arm back, still, release |
| cast | 6 | 120/120/120/100/140/140 | once | staff or hand up, release |
| guard | 3 | 80/80/hold | once | elbow out, shield forward |
| guard hit | 2 | 60/100 | once | pushed back, feet stay |
| hurt | 3 | 50/90/100 | once | tilts away, curls, returns |
| axe chop | 5 | 200/80/40/140/140 | once | bites wood exactly at 320 ms, then rebounds |
| trim branches | 4 | 80/100/70/100 | once | bend, line up, cut at 180 ms, shake |
| mine | 5 | 200/80/40/140/140 | once | as the axe, but straight down |
| carry a log | 8 | walk times | loop | both hands hold it, slower shoulders |
| hoe, plant, harvest | 4 | 120/120/140/120 | once | bend from the knees |
| water plants | 4 | 120/120/240/120 | once | pour during the third frame |
| interact, pick up | 3 | 90/110/120 | once | look, touch at 90 ms, take |
| hold up a found item | 3 | 150/150/hold | once | |
| eat, drink | 4 | 150 | once | |
| push, climb, swim | 4 to 6 | 110 | loop | |
| sit, sleep | 4 | 160/180/220/hold | once | |
| lamp on | 2 | 90 | once | left hand up |
| defeat | 5 | 80/100/120/140/180 | once | sinks to the knees, then lies down. No blood |
| cheer | 6 | 100 | once | for level up |

Order of work: idle, walk, slash, dodge, hurt first. Show those before making the rest.

## Villagers
Body as the player. None of them wears the amber scarf. Clips: idle 4 (400/200/400/200), walk 8 (80), talk 3 (120/240/160), refuse 3 (100/180/140), work 4, sit or sleep 4. Also a 48 x 48 face picture with four moods: neutral, pleased, concerned, firm (road D).

| Person | Look | Work animation |
|---|---|---|
| N01 Mara, carpenter, Willowcross | square shoulders, dark tied hair, pencil above the right ear, tan apron, green tunic, heavy boots | measures, lines up, taps with a hammer (180/140/120/160) |
| N02 Ivo, mushroom expert, Lantern Hollow | pear-shaped violet coat, wide mushroom-brim hood with three pale stitches, sample box with labels on the hip | lifts a cap, looks, writes a label |
| N03 Sera, appraiser, Skullmarket | upright narrow plum coat, triangular cream shawl, short silver hair, eyeglass on a dark chain | holds a relic to the light, turns it, notes it |
| N04 Nadi, glassworker, Dunehollow | short and broad, blue head wrap, goggles on top, split apron, one big right glove | turns a glass rod, blows, sets it down |
| N05 Oren, engineer, Gatewatch | tall rectangular grey-blue coat, collar with one raised corner, folded ruler on the leg | turns a bolt, listens, taps |

More for a lively village: innkeeper, trader, farmer, guard, child, elder, fisher. Give each a different shoulder shape and one tool.

## Weapons
Road **M**, or **D** for the small ones. For each: one picture for the bag (24 x 24), one held in the hand (up to 24 x 24, up to 40 long for spears and staffs, handle marked), and which slash or shot effect it uses. The shape must tell two weapons apart without colour.

| Weapon | Level | Hands | Shape that sets it apart |
|---|---|---|---|
| W01 Ashwood Sword | Common | 1 | ash grip, chipped tip |
| W02 Flint Spear | Common | 2 | split flint, red sinew |
| W03 Birch Bow | Common | 2 | pale limbs, black nocks |
| W04 Stone Club | Common | 1 | angular basalt, rope loop |
| W05 Rust Knife | Common | 1 | crooked tip, green wrap |
| W06 Copper Axe | Common | 2 | copper beard, pale notch |
| W07 Slingstone | Common | 1 | looped twine, white pebble |
| W08 Reed Staff | Common | 2 | reed fan, blue seed |
| W09 Buckler Bash | Common | 1 | round rim, stud triangle |
| W10 Thorn Whip | Common | 1 | hooked thorn, lime knots |
| W11 Mossblade | Rare | 1 | moss spine, dew notch |
| W12 Ember Pike | Rare | 1 | coal barb, red socket |
| W13 Brook Bow | Rare | 2 | willow curve, cyan cord |
| W14 Copper Maul | Rare | 2 | square head, hollow circle |
| W15 Night Daggers | Rare | 1 | paired prongs on one grip |
| W16 Frost Halberd | Ultra Rare | 2 | ice hook, split butt |
| W17 Storm Sling | Ultra Rare | 1 | forked sling, white coil |
| W18 Root Glaive | Ultra Rare | 2 | leaf wedge, wrapped shaft |
| W19 Hollow Tome | Ultra Rare | 1 | black pages, lilac seal |
| W20 Glass Chakram | Ultra Rare | 1 | broken glass rim, three ticks |
| W21 Sunforged Saber | Epic | 1 | hooked gold, sun hole |
| W22 Venom Scythe | Epic | 2 | acid hook, drip motif |
| W23 Glacier Bow | Epic | 2 | forked ice nocks |
| W24 Thunder Fist | Epic | 1 | knuckle coil, three studs |
| W25 Mirage Staff | Epic | 1 | mirrored wedge, long tassel |
| W26 Crownfire Blade | Legendary | 1 | flared fuller, crown guard |
| W27 Winter Oath | Legendary | 2 | icicle edge, faceted collar |
| W28 Skybreaker | Legendary | 2 | stepped hammer, cloud slot |
| W29 Sunkeeper Orb | Legendary | 1 | ivory sphere, sun cage |
| W30 Eclipse Reaper | Legendary | 2 | black crescent, red eye |
| W31 Sovereign of Cinders | Super Legendary | 1 | gold fork, ember channel |
| W32 Auric Winter | Super Legendary | 2 | gilt spear, snow ribs |
| W33 Crown of Tempests | Super Legendary | 2 | storm limbs, gold string |
| W34 Dawnroot Scepter | Super Legendary | 2 | gilt root hoop, jade bud |
| W35 Veil Sovereign | Super Legendary | 1 | amethyst cutout, gold hook |
| W36 Ancient Tidewheel | Super Legendary | 1 | gold spokes, cyan gap |

Also: shield x3, arrows, axe, pickaxe, hoe, watering can, lamp x3 levels.

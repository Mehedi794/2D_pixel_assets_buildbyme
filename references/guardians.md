# The 70 bosses

Make these clips for each one: **idle** 4, **walk** 8 at 100 ms, **arrival** 6 at 120 ms, **main attack** 7, **second attack or call** from its notes, **phase change** 6 at 150 ms, **hurt** 3, **defeat** 8 at 120 ms. Body up to 60 pixels, cell 96 x 96.


## How to read a card
- **Road** is in `SKILL.md`: B two legs, Q four legs, H hand rig in Blender, S squash and float.
- Every attack has **7 frames**: 0 warning, 1 held warning, 2 strike, 3 follow through, 4 recoil, 5 open and weak, 6 back to rest. The seven numbers are the milliseconds for each frame, ready for `--ms`.
- The strike is frame 2. It must land exactly at the written time, because the game hurts the player then.
- The warning pose must be readable without colour and without effects: lean back, rise up, open the mouth, lift the horn.
- Frame 5 shows the weak spot, so the player learns when to hit back.

- Bosses made of two or three earlier ones (B14, B28, B56) reuse those models. Do not pay for them again.
- Make a boss only when its region is being built.

### B01 Root Warden
Road B · phase change at 50% health

A broad walking stump with root feet. Circles the cellar, then raises a striped lane before slamming it. Below half health, alternate two lanes. Sidestep into the unmarked lane and strike the exposed root knot during recovery.

- **Root Lane**, straight lane, `600/600/100/100/550/1100/550`, hits at 1200 ms

### B02 Glassfin
Road H · phase change at 50% health

A translucent finned beast swims between pools, leaving a ripple before leaping. Its second phase chains two jumps. Stand away from landing rings; attack the stranded flank after the second landing.

- **Pool Landing**, round landing, `550/550/100/100/500/1000/500`, hits at 1100 ms

### B03 Thorn Hart
Road Q · phase change at 50% health

A large antlered deer trots around the maze and lowers its head before a straight charge. Charges break marked hedges. Bait it toward a hedge, step sideways and punish its briefly trapped antlers.

- **Antler Rush**, straight lane, `650/650/100/100/625/1250/625`, hits at 1300 ms

### B04 Queen Amber
Road H · phase change at 50% health

A round winged insect crawls between hive ledges. She pauses to call two drones, then sweeps the floor with her tail. Interrupt the glowing call or clear drones during recovery. At low health she changes ledges more frequently.

- **Honey Tail**, wide wedge, `600/600/100/100/500/1000/500`, hits at 1200 ms

### B05 Bellkeeper
Road B · phase change at 50% health

A moss-covered humanoid walks to the next bell and swings on a visible beat. Concentric floor rings pulse before impact. Dodge between beats, then hit while the keeper kneels after the third swing.

- **Bell Beat**, ring around it, `550/550/100/100/500/1000/500`, hits at 1100 ms

### B06 Canopy Ape
Road B · phase change at 50% health

A heavy ape climbs supports and leaps to a marked landing circle. At half health it shakes a bridge before descending. Move to stable platforms and strike its hands after a landing.

- **Bridge Drop**, round landing, `700/700/100/100/575/1150/575`, hits at 1400 ms

### B07 Burrow King
Road Q · phase change at 50% health

A broad rabbit with soil-plated ears tunnels beneath the arena. Dust trails show a real path and a shorter feint. Wait for the emergence circle, dodge the pop and punish the exposed back.

- **Burrow Rise**, round landing, `550/550/100/100/500/1000/500`, hits at 1100 ms

### B08 Ash Gardener
Road B · phase change at 50% health

A walking scarecrow carries a watering vessel. It paints alternating burning rows with sweeping motions. Open a water channel during a recovery to extinguish a row and expose the vessel core.

- **Ember Rows**, straight lane, `700/700/100/100/500/1000/500`, hits at 1400 ms

### B09 Ferry Wisp
Road H · phase change at 50% health

A small floating lantern spirit follows moving platforms. It dims two platforms before a sweep, leaving the third marked. Follow the visible safe marker; attack when it settles to relight the ferry.

- **Ferry Sweep**, wide wedge, `650/650/100/100/500/1000/500`, hits at 1300 ms

### B10 Stump Golem
Road B · phase change at 50% health

A squat walking wooden giant rotates bark plates as it stomps. The plate gap shifts after each stomp. Circle toward the uncovered side and punish the stationary recovery.

- **Bark Stomp**, round landing, `650/650/100/100/625/1250/625`, hits at 1300 ms

### B11 Antler Sentinel
Road Q · phase change at 65%, 30% health

A slender deer guardian mirrors player movement across a sanctuary line. It marks a copied dash direction before committing. Reverse direction after the mark, then strike while its stance resets.

- **Mirror Dash**, straight lane, `600/600/100/100/500/1000/500`, hits at 1200 ms

### B12 Rainseed Slime
Road H · phase change at 65%, 30% health

A glossy bouncing slime hops toward wet tiles. Hits in water create small droplets up to a cap of two. Drain a terrace to make a dry fighting zone, then attack the flattened core after a hop.

- **Water Hop**, round landing, `550/550/100/100/500/1000/500`, hits at 1100 ms

### B13 Forge Elk
Road Q · phase change at 65%, 30% health

An armored elk charges between cooling vents. Its antlers glow before each charge. At half health it makes two passes. Lead it past an open vent and strike the cooling flank.

- **Forge Charge**, straight lane, `650/650/100/100/625/1250/625`, hits at 1300 ms

### B14 Root Warden and Glassfin
reuse B01 and B02 · phase change at 65%, 30% health

The Warden walks around the heart while Glassfin waits in a pool. They alternate active phases at 65% and 30% health. Use the familiar lane and landing cues. Only the active guardian attacks, with a safe transition between them.

- **Heart Slam**, straight lane, `650/650/100/100/575/1150/575`, hits at 1300 ms

### B15 Chapel Mycologist
Road B · phase change at 65%, 30% health

A hooded witch walks between three ritual circles. She channels for 1.8 seconds to raise two skeletons, then retreats behind them. Defeat the skeletons to break her ward and approach. She fights with a sweeping staff and short sidesteps. Interrupt a later marked channel or defeat the next pair to reopen her ward. Limit her to three summons per phase and give a six-second cooldown.

- **Staff Sweep**, wide wedge, `600/600/100/100/500/1000/500`, hits at 1200 ms

### B16 Mire Toad
Road Q · phase change at 65%, 30% health

A broad hopping toad tugs rafts toward its pool with a visible tongue line. At half health it alternates tongue pulls and landing circles. Move across a raft before the pull resolves and strike the exposed tongue after a miss.

- **Tongue Pull**, straight lane, `650/650/100/100/500/1000/500`, hits at 1300 ms

### B17 Mooncap Hydra
Road H · phase change at 65%, 30% health

Three mushroom-capped necks rise from a crawling body. Each cap glows before a different timed spore ring. Attack the active cap during its cooldown. At low health two caps alternate, with a gap between pulses.

- **Cap Burst**, ring around it, `650/650/100/100/500/1000/500`, hits at 1300 ms

### B18 Page Moth
Road H · phase change at 65%, 30% health

A large moth flutters between library lamps and dives toward the brightest one. Move a lamp to a low pedestal to lure it down. It crawls briefly after impact, then retreats to another shelf.

- **Lamp Dive**, straight lane, `700/700/100/100/575/1150/575`, hits at 1400 ms

### B19 Clock Wisp
Road H · phase change at 65%, 30% health

A floating clock face traces a rotating hazard hand across the floor. Reversals are signaled by a double flash and arrow. Follow the hand from a safe sector and strike when the wisp pauses at the center.

- **Clock Hand**, wide wedge, `600/600/100/100/500/1000/500`, hits at 1200 ms

### B20 Choir of Briars
Road B · phase change at 65%, 30% health

Three root-bodied singers shuffle between acoustic plates. Only the marked singer emits a cone pulse. Step out of the cone and attack that singer. The active singer changes after each pulse.

- **Choir Pulse**, wide wedge, `650/650/100/100/500/1000/500`, hits at 1300 ms

### B21 Lantern Moth
Road H · phase change at 65%, 30% health

A winged hunter circles light sources and marks a dive path. Place a decoy lamp to redirect it. After a missed dive its wings fold for a short ground recovery.

- **Lantern Dive**, straight lane, `650/650/100/100/500/1000/500`, hits at 1300 ms

### B22 Loom Widow
Road H · phase change at 65%, 30% health

A long-legged spider walks along a web lattice. She cuts a strand before a toxin strip activates. Move to the newly clear lane and strike when she anchors two legs to spin.

- **Thread Cut**, straight lane, `650/650/100/100/550/1100/550`, hits at 1300 ms

### B23 Moon Eel
Road H · phase change at 65%, 30% health

A long aquatic creature swims between channels with a moving ripple. A raised head signals a straight lunge. Stand on a drained ledge, dodge across the lunge line and hit the head during its retreat.

- **Eel Lunge**, straight lane, `600/600/100/100/550/1100/550`, hits at 1200 ms

### B24 Mirror Stalker
Road B · phase change at 65%, 30% health

A lean masked stalker circles mirrored plates. A translucent echo shows the last player attack direction before it copies the move. Change angle after the echo appears and punish the miss.

- **Copied Slash**, wide wedge, `600/600/100/100/500/1000/500`, hits at 1200 ms

### B25 Dream Gardener
Road B · phase change at 65%, 30% health

A walking gardener plants false fruit along the path. Real fruit casts a solid shadow and the gardener's footsteps remain visible. Follow the real trail; strike during the planting animation.

- **Fruit Burst**, round landing, `700/700/100/100/525/1050/525`, hits at 1400 ms

### B26 Eclipse Owl
Road H · phase change at 65%, 30% health

A large owl glides between perches, then dives along a marked beam. Rotate a lens to illuminate the landing point. Attack its grounded wings before it takes off.

- **Owl Dive**, straight lane, `700/700/100/100/575/1150/575`, hits at 1400 ms

### B27 Hollow Stag
Road Q · phase change at 65%, 30% health

A tall stag tracks the loudest recent sound. Ring a bell to redirect its charge. It paws the ground before committing and exposes its side when it misses. At half health it listens at shorter intervals.

- **Stag Charge**, straight lane, `650/650/100/100/600/1200/600`, hits at 1300 ms

### B28 Hydra and Stag
reuse B17 and B27 · phase change at 65%, 30% health

The crawling Hydra controls the first arena segment. The stag enters after the first health threshold and charges toward bells. Alternate guardians for the final segment, keeping only one attack pattern active at a time.

- **Crown Sweep**, wide wedge, `700/700/100/100/600/1200/600`, hits at 1400 ms

### B29 Toll Keeper
Road B · phase change at 65%, 30% health

A walking armored keeper carries three shield plates. It turns a plate after a shield bash. Circle during the bash recovery and hit the exposed back before the next plate rotates.

- **Shield Bash**, straight lane, `550/550/100/100/500/1000/500`, hits at 1100 ms

### B30 Antler Revenant
Road Q · phase change at 65%, 30% health

A skeletal deer runs along corridor lanes, leaving a dotted charge line. At half health it turns once at a marked junction. Use side alcoves and attack after the second turn.

- **Junction Rush**, straight lane, `650/650/100/100/600/1200/600`, hits at 1300 ms

### B31 Grave Widow
Road B · phase change at 65%, 30% health

A robed ghost moves between grave lamps. She channels at an unlit lamp to summon up to two shades. Light the lamp or interrupt the channel. After losing the ward she uses a short sweeping strike.

- **Grave Sweep**, wide wedge, `600/600/100/100/500/1000/500`, hits at 1200 ms

### B32 Mill Ossian
Road B · phase change at 65%, 30% health

A bulky mill automaton walks beside the belts. Its arm rises before a slam reverses belt direction. Stand on a side platform, then approach the open gear housing during recovery.

- **Belt Slam**, round landing, `650/650/100/100/575/1150/575`, hits at 1300 ms

### B33 Mask Magistrate
Road B · phase change at 65%, 30% health

A masked walker changes masks at three floor stands. Each mask selects a wide arc, a straight thrust or a short leap. Read the mask icon before moving and strike while it changes stands.

- **Mask Strike**, wide wedge, `600/600/100/100/500/1000/500`, hits at 1200 ms

### B34 Vault Basilisk
Road Q · phase change at 65%, 30% health

A low crawling lizard turns its head toward the player before a gaze cone. Move behind a pillar during the gaze. Its neck plates open briefly after the sweep.

- **Gaze Sweep**, wide wedge, `700/700/100/100/575/1150/575`, hits at 1400 ms

### B35 Parade Captain
Road B · phase change at 65%, 30% health

A bone-armored captain walks behind moving statue formations. A raised banner marks the gap it will attack through. Rotate around cover and strike when the captain crosses between formations.

- **Banner Strike**, straight lane, `650/650/100/100/550/1100/550`, hits at 1300 ms

### B36 Tribunal Trio
Road B · phase change at 65%, 30% health

Three walking judges alternate marked vulnerabilities after a short bow. One lunges, one sweeps and one guards. Focus the exposed judge while the others reposition. Defeating one removes its attack from the rotation.

- **Judge Sweep**, wide wedge, `600/600/100/100/500/1000/500`, hits at 1200 ms

### B37 Chimera
Road Q · phase change at 65%, 30% health

A four-legged beast shifts between claw, wing and tail stances. Each stance has a distinct silhouette and wind-up. Move outside the marked arc, then hit the exposed opposite flank. At low health it links two clearly separated stances.

- **Chimera Claw**, wide wedge, `650/650/100/100/575/1150/575`, hits at 1300 ms

### B38 Rib Serpent
Road H · phase change at 65%, 30% health

A long serpent coils around bridge supports and slithers across marked tiles. Retreat to an alcove before the crossing. Its head pauses at the next support for a recovery window.

- **Bridge Crossing**, straight lane, `700/700/100/100/600/1200/600`, hits at 1400 ms

### B39 Auctioneer
Road B · phase change at 65%, 30% health

A mobile masked host raises a numbered bid paddle before changing one arena hazard. Follow the matching floor symbol to safety. Attack during the host's walk back to the auction stand.

- **Bid Hazard**, round landing, `750/750/100/100/550/1100/550`, hits at 1500 ms

### B40 Gear Revenant
Road B · phase change at 65%, 30% health

A jointed armored walker winds its arm around a clock dial before a sweep. Dodge through the marked arc or step into the inner gap. Strike the exposed spring after the arm stops.

- **Gear Arc**, wide wedge, `650/650/100/100/600/1200/600`, hits at 1300 ms

### B41 Caravan Wraith
Road B · phase change at 65%, 30% health

A floating wraith blocks the cart, then separates into two translucent echoes. The real wraith leaves a solid shadow. Approach the shadowed figure after dodging its marked lunge.

- **Echo Lunge**, straight lane, `650/650/100/100/550/1100/550`, hits at 1300 ms

### B42 Bone Monarch
Road B · phase change at 65%, 30% health

A crowned walker raises two echo guards and retreats behind a ward. Defeat guards to open the ward, then dodge its sweeping scepter strike. At 40% health it can summon one further pair after a long channel.

- **Scepter Sweep**, wide wedge, `650/650/100/100/600/1200/600`, hits at 1300 ms

### B43 Glass Scorpion
Road H · phase change at 65%, 30% health

A low armored scorpion walks sideways and raises its reflective tail. A marked tail sweep follows. Approach from the side after the sweep; projectiles reflected by the tail are visibly signaled.

- **Reflect Sweep**, wide wedge, `700/700/100/100/575/1150/575`, hits at 1400 ms

### B44 Oasis Leviathan
Road H · phase change at 65%, 30% health

A long water beast swims beneath moving ripples. A widening ring marks its surfacing attack. Move onto a dry shelf and hit the exposed fin before it submerges.

- **Surface Ring**, round landing, `750/750/100/100/600/1200/600`, hits at 1500 ms

### B45 Copper Djinn
Road B · phase change at 65%, 30% health

A floating copper figure walks between circuit plates. It charges a marked circuit after raising both hands. Step off the linked tiles and strike while the Djinn grounds its hands.

- **Circuit Surge**, straight lane, `700/700/100/100/575/1150/575`, hits at 1400 ms

### B46 Sundial Priest
Road B · phase change at 65%, 30% health

A robed walker rotates beam emitters along the arena edge. A shadow preview shows the next sweep. Follow the safe wedge, then approach the priest during the emitter reset.

- **Sun Beam**, straight lane, `700/700/100/100/575/1150/575`, hits at 1400 ms

### B47 Sand Whale
Road H · phase change at 65%, 30% health

A huge creature swims under the sand, marked by moving ridges. It breaches along a long striped track. Move perpendicular to the track and attack the stranded fin before it burrows.

- **Whale Breach**, straight lane, `800/800/100/100/650/1300/650`, hits at 1600 ms

### B48 Salt Phantom
Road B · phase change at 65%, 30% health

A drifting figure creates two mirror decoys while moving between salt mirrors. The real figure's reflection matches its facing direction. Break line of sight to the decoys and punish the real lunge's recovery.

- **Salt Lunge**, straight lane, `650/650/100/100/525/1050/525`, hits at 1300 ms

### B49 Crucible Crab
Road H · phase change at 65%, 30% health

A wide crab walks between heat vents, heating nearby tiles before a claw slam. Move onto a cool tile and strike the shell hinge while steam vents after impact.

- **Crucible Slam**, round landing, `650/650/100/100/600/1200/600`, hits at 1300 ms

### B50 Twin Scorpions
Road H · phase change at 65%, 30% health

Two mobile scorpions circle separate wells. One raises its tail while the other moves to flank. Crossing sweeps have distinct lane markers. Keep both in view and punish the stationary tail after each sweep.

- **Twin Tail**, wide wedge, `700/700/100/100/600/1200/600`, hits at 1400 ms

### B51 Well Djinn
Road B · phase change at 65%, 30% health

A floating figure circles a shaft and creates echo silhouettes. The real figure emits a rhythmic pulse with a matching visual ring. Follow the ring to the real landing point and attack during its pause.

- **Echo Ring**, ring around it, `650/650/100/100/550/1100/550`, hits at 1300 ms

### B52 Aqueduct Golem
Road B · phase change at 65%, 30% health

A large stone walker stomps beside channels and raises a slab before a slam. Filling a channel strips an armor segment. Move around the slam circle and strike the glowing exposed joint.

- **Slab Slam**, round landing, `750/750/100/100/625/1250/625`, hits at 1500 ms

### B53 Sunfire Manticore
Road Q · phase change at 65%, 30% health

A winged beast circles, marks a beam and dives to a ground landing ring. Move out of the beam and landing ring. Its tail rests after the dive, opening a short attack window.

- **Sunfire Dive**, straight lane, `750/750/100/100/625/1250/625`, hits at 1500 ms

### B54 Pilgrim Spirit
Road B · phase change at 65%, 30% health

A floating traveler walks between slow moving walls. A raised staff predicts which wall will advance. Use gaps in the wall and approach the spirit after it lowers the staff.

- **Pilgrim Wall**, straight lane, `700/700/100/100/575/1150/575`, hits at 1400 ms

### B55 Raider Mirage
Road B · phase change at 65%, 30% health

A mobile mirage runner crosses supply lanes, marking one real supply target. Intercept it before its short strike. At half health two false signals appear, with dotted outlines distinguishing them.

- **Supply Strike**, straight lane, `650/650/100/100/550/1100/550`, hits at 1300 ms

### B56 Sand Whale and Sunfire Manticore
reuse B47 and B53 · phase change at 65%, 30% health

The whale breaches in the first linked arena. A transition opens the manticore arena for aerial dives and beams. Final phase repeats one familiar pattern from each with a clear rest interval.

- **Crown Breach**, straight lane, `800/800/100/100/675/1350/675`, hits at 1600 ms

### B57 Archivist Construct
Road B · phase change at 65%, 30% health

A tall mechanical walker slides shelves using a moving arm. A highlighted shelf locks before moving. Follow the gap and strike its arm joint after it locks a shelf.

- **Shelf Slide**, straight lane, `700/700/100/100/600/1200/600`, hits at 1400 ms

### B58 Canal Engine
Road H · phase change at 65%, 30% health

A mobile tracked machine crawls along the canal edge. It pumps a marked wave through one channel. Stand on a raised bank and hit the exposed pump during cooldown.

- **Canal Surge**, straight lane, `750/750/100/100/625/1250/625`, hits at 1500 ms

### B59 Bronze Champion
Road B · phase change at 65%, 30% health

A walking bronze duelist changes stance after observing repeated attack types. A visible shield icon indicates resistance to that type. Mix attack directions or heavy and light actions, then punish a missed lunge.

- **Duel Lunge**, straight lane, `600/600/100/100/550/1100/550`, hits at 1200 ms

### B60 Prism Seraph
Road H · phase change at 65%, 30% health

A hovering three-part guardian moves between prism nodes. Beam lines appear before firing. At half health the nodes separate and activate one at a time. Cross between safe wedges and attack the active node during cooldown.

- **Prism Beam**, straight lane, `700/700/100/100/600/1200/600`, hits at 1400 ms

### B61 Foundry Colossus
Road B · phase change at 65%, 30% health

A massive walking furnace golem lifts a foot before a stomp. Cooling channels expose armor seams after each stomp. Move outside the landing circle and strike the open vent from the side.

- **Furnace Stomp**, round landing, `750/750/100/100/675/1350/675`, hits at 1500 ms

### B62 Ward Keeper
Road B · phase change at 65%, 30% health

A masked walker rewinds its last position whenever a switch activates. A ghost outline marks the return point. Avoid that point, then approach as the rewind ends.

- **Rewind Strike**, round landing, `700/700/100/100/575/1150/575`, hits at 1400 ms

### B63 Underground Tram Wyrm
Road H · phase change at 65%, 30% health

A segmented wyrm travels along rails with a visible headlight. It lunges across a junction after a warning bell. Change platforms before the crossing and strike the tail at a stop.

- **Tram Crossing**, straight lane, `750/750/100/100/650/1300/650`, hits at 1500 ms

### B64 Reservoir Nymph
Road B · phase change at 65%, 30% health

A water spirit glides between frozen bridges. A frost circle marks the next thaw, followed by spikes on a line. Retreat to solid banks and hit the spirit after it lands.

- **Frost Spikes**, straight lane, `700/700/100/100/600/1200/600`, hits at 1400 ms

### B65 Storm Crane
Road H · phase change at 65%, 30% health

A long-winged bird rides marked wind lanes, then drops to a landing platform. Stay outside the gust arrow and landing circle. Strike its legs during recovery.

- **Gust Dive**, straight lane, `750/750/100/100/625/1250/625`, hits at 1500 ms

### B66 Archive Treant
Road B · phase change at 65%, 30% health

A walking tree with mechanical arms guards a root core. It raises one arm for a sweep and the other for a shield. Bait the sweep and attack the opposite exposed root.

- **Root Sweep**, wide wedge, `700/700/100/100/625/1250/625`, hits at 1400 ms

### B67 Veil Twins
Road B · phase change at 65%, 30% health

Two walkers occupy opposite room phases and share health. A seam icon shows which twin is active. Shift at a gate to follow the active twin, then punish its missed mirrored slash.

- **Veil Slash**, wide wedge, `650/650/100/100/600/1200/600`, hits at 1300 ms

### B68 Frost Regent
Road B · phase change at 65%, 30% health

A robed ice guardian moves between statues. A branching line previews frozen lanes. Rotate a statue to redirect cold, then strike while the regent channels the next pattern.

- **Frozen Branch**, straight lane, `750/750/100/100/625/1250/625`, hits at 1500 ms

### B69 Assembly Trio
Road B · phase change at 65%, 30% health

Three mobile constructs carry bridge pieces and alternate stomp, beam and sweep patterns. Each announces its turn with a distinct icon. Focus the active construct during its recovery and avoid overlapping hazard activations.

- **Assembly Stomp**, round landing, `750/750/100/100/650/1300/650`, hits at 1500 ms

### B70 Gate Sovereign
Road B · phase change at 65%, 30% health

A walking armored sovereign changes its silhouette through forest, night, bone, sand and city phases. Each phase uses one previously taught mechanic with a clear transition. Optional seals shorten a corresponding phase. After the fifth recovery the gate opens and the encounter ends.

- **Gate Sweep**, wide wedge, `750/750/100/100/675/1350/675`, hits at 1500 ms

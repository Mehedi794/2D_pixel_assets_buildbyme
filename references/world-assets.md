# World assets

Road codes: **M** model in Meshy, then pixels · **W** also needs a wind gust · **D** draw it directly · **A** needs its own animation. "x2" means two different shapes.

The owner already has a first set for Greenwake (see `assets/style/`). Improve or add to it. Do not replace it without a yes.

## Trees
| Asset | Road | Notes |
|---|---|---|
| Oak x3 | M W | round cushions of leaves, forked trunk |
| Spruce x3 | M W | stacked skirts, slightly crooked top |
| Birch x3 | M W | pale trunk with dark notches, light airy crown |
| Willow x2 | M W | long hanging curtains |
| Apple or fruit tree x2 | M W | bare, in flower, with fruit |
| Young tree x3 | M W | sapling, half grown, nearly grown |
| Dead tree x2 | M | bare, one broken arm |
| Marked harvest tree | M W | pale axe cut and an amber ribbon, so the player knows it can be cut |
| Landmark forked oak | M W | amber resin notch on the east side |
| Tree being cut | A | shake 4 frames, crack 2, fall 10 (to the left and to the right), dust, then stump and logs stay |

## Logs, stumps and wood
Fallen trunk with moss x2 · short log x3 (lying, end on, stacked) · log pile small, medium, large · split firewood · stump x3 (fresh, old with moss, hollow) · branch x3 · root arch · planks · hollow log you can walk behind · log carried on the shoulder. Road M, small ones D. Nothing here moves in the wind.

## Bushes and plants
Round bush x2 W · berry bush full and empty W · bramble x3 W · fern x2 W · tall grass x4 W · reeds x2 W · clover, moss patch D · white, blue, yellow, red flowers D W · mushrooms red, tan, cluster D · lily pads D · ivy and hanging vines D W · herbs to pick, ready and picked D

## Stones
Boulder x3, with and without moss M · medium rock x3 M · small stones x4 D · pebbles x3 D · cliff edges and corners M or D · ore rocks: stone, copper, iron, salt, crystal, each whole, cracked and empty M · standing stone M · ruined wall pieces M

## Ground (all D, 16 x 16, must tile without a visible seam)
Grass x6 · flower grass x2 · bare earth x4 · path with edges and corners · forest floor with leaves x4 · tilled soil dry and wet · sand · stone paving · snow, ash, salt · water x4 frames, 200 ms · shore edges and corners · bridge planks · cave floor · cracked floor. Set `grass` next to `earth` with a broken, leafy edge, not a straight line.

## Willowcross: houses and buildings (Greenwake)
Timber frame, cream plaster, red-brown shingle roofs, amber windows. Each building: outside with the door closed, door open 4 frames, windows dark and lit. Roof kept as a separate layer so it can fade.

| Asset | Road | Notes |
|---|---|---|
| Inn | M | largest roof, hanging lantern, amber window |
| Small home x3 | M | different roof shape and door colour |
| The player's house | M | three stages: ruin, repaired, grown |
| Workshop | M | open front, bench, tools on the wall |
| Market stall | M A | striped awning that moves in a gust |
| Barn, shed, watermill, chapel | M A | the wheel turns, 8 frames |
| Well | M A | bucket goes down and up |
| Fence, gate, wall, stairs, bridge | M | straight, corner, end, broken; gate opens |
| Chimney with smoke | D A | see effects |

## Props
Crate, barrel, sack, basket, bucket, chest (closed, opening, open) · bench, table, chair, bed, shelf, rug, lamp, candle · signpost, notice board, cart, wheelbarrow, ladder, rope · campfire, cooking pot, oven, forge, anvil, workbench, storage chest · hoe, axe, watering can, basket for the harvest · street lamp, lantern (off, on, flicker 4 frames) · save stone (asleep, awake loop) · gate arch between regions · grave, statue, altar · trap: spikes, vent, falling stone, each with a warning and a strike · lever, plate, lock, breakable root door, breakable pot (4 frames)

## Crops
Road D W, or M for the ripe plant. Each one has 4 stages: seed, sprout, growing, ripe. Add withered.
Lettuce · Carrot · Watermelon · Chili · Ginger · Potato · Tomato · Moonberry · Pumpkin · Silver Onion · Frost Pea · Sun Corn · Ghost Mushroom · Glow Herb · Desert Aloe

## The other regions
Make for each: 3 trees or tall plants with wind, 3 small plants, 3 rocks, ground tiles, 4 resource nodes, the village set (inn, stall, workshop, well, home), the landmark, a region gate.

| Region | Ramp | Village and houses | Plants and shapes | Resources | Landmark |
|---|---|---|---|---|---|
| Nightbloom Forest | `violet`, region nightbloom | Lantern Hollow: violet canopies, reed mats, moth screens, round cap roofs | giant mushrooms, spore bells, curled roots, glowing caps | mooncaps, resin, shadow fibre | spore bell with a lilac shelf and a missing crescent |
| Ossuary Townlands | `bone`, `stone`, region ossuary | Skullmarket: ivory beams, charcoal cloth, rust rivets | dead trees, dry grass, thorn hedges | limestone, iron scrap, relic pieces | broken arch, ivory jaw stones over rusted struts |
| Sunscar Sands | `earth`, `amber`, region sunscar | Dunehollow: sandstone, copper frames, turquoise cloth awnings | palms, aloe, dry shrubs, tumbleweed | sandstone, copper, salt, aloe | shade sail with a patched turquoise triangle and a glazed pot |
| Aurelian Ruins | `slate`, `gold`, region aurelian | Gatewatch: pale stone, tarnished gold, blue inlay | ivy, clipped trees grown wild, water plants | etched stone, old alloy, charged shards | split turbine, bronze flywheel missing one spoke |

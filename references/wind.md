# Wind

The owner's wish: trees move, sometimes the wind blows, but it must not move all the time, and it must feel random.

## Two states
1. **Still.** Frame 0. This is what you see most of the time.
2. **Gust.** One pass of 12 frames, about 1.1 seconds: lean away from the wind, flutter, spring back a little too far, settle.

There is no endless sway loop.

## Make the gust
```
python scripts/sway.py oak_1.png emberwild-assets/trees/oak_1 --bend 4 --fixed 0.35 --ms 90
```

| Thing | `--bend` | `--fixed` | `--ms` |
|---|---|---|---|
| Oak, birch | 3 to 4 | 0.35 | 90 |
| Spruce, pine | 2 | 0.2 | 100 |
| Willow, palm, hanging vines | 5 | 0.35 | 100 |
| Big landmark tree | 4 | 0.45 | 120 |
| Bush, bramble | 2 | 0.1 | 80 |
| Tall grass, reeds, crops, flowers | 2 to 3 | 0 | 70 |
| Flag, awning, washing | 3 | see below | 80 |
| Logs, stumps, stones, buildings | do not move | | |

`sway.py` holds the bottom still. A flag or a hanging cloth is held at the side or the top, so draw those frames yourself.

Whole rows of pixels move, so no new colours appear. For the hero trees near the village, improve the gust by hand: let the left leaf clump start one frame before the right one, turn 6 to 10 leaf pixels to a lighter tone at the strongest moment, and let 1 to 3 loose leaves go as a separate effect.

## How the game should play it
Write these values beside the assets, and give them to whoever adds the assets to the game.

- A gust starts at a random moment, 6 to 20 seconds after the last one. Never on a fixed beat.
- It crosses the screen from west to east, 60 to 120 milliseconds later for each tile, so you see it travel.
- Each plant adds its own random delay of 0 to 250 milliseconds. About one plant in five skips a gust.
- One gust in four is strong: play it twice, with loose leaves and a little dust.
- Between gusts, now and then one single plant near the player may rustle alone.
- Plants off screen do nothing.
- Rain and storms shorten the gap to 3 to 8 seconds.
- With "reduced motion" on, nothing sways.

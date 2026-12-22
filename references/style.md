# The Emberwild look

Look at `assets/style/*.png` first. Those pictures are the owner's own art and they win over any words here.

## In one line
Cosy storybook wilderness, seen from above at an angle, chunky readable pixel shapes, warm light from the upper left, deep teal-green shade.

## Fixed rules
- Pixel art at real size. Never draw big and shrink with smoothing.
- Every pixel is solid or empty. No soft edges, no glow blur, no gradients.
- 1 pixel dark outline, `#1b2027`, around objects. Inside lines use a darker tone of the same colour.
- 3 to 5 tones per material. Light on the upper left, shade on the lower right and underneath.
- Shade shifts towards blue-green, light shifts towards yellow. Never just add black or white.
- Shapes are clusters of pixels, not noise. No single stray pixels, no checkerboard shading.
- Colours come only from `palette.json`. `region` adds the four colours of the place it belongs to.
- No ground, no shadow and no text inside a sprite. The game draws shadows.
- No blood or gore. No symbols, logos or lettering.

## Camera and sizes
The game shows 384 x 216 pixels, enlarged. One tile is 16 x 16. The camera looks down at an angle, so you see the front and the top of things. `render_sprites.py` uses 40 degrees.

| Thing | Size in pixels |
|---|---|
| Player and villagers | body about 28 tall, in a 24 x 32 design; use a 40 x 48 cell so swings fit |
| Everywhere creatures | body up to 28; cell 48 x 48 |
| Region creatures | body up to 36; cell 56 x 56 |
| Bosses | body up to 60; cell 96 x 96 |
| Tree | 48 to 72 wide, 56 to 80 tall |
| Landmark tree | up to 120 tall |
| Bush, stump, log, rock | 12 to 40 wide |
| House, inn, workshop | 80 to 120 wide, 90 to 120 tall |
| Prop such as crate, barrel, sign | 12 to 40 |
| Door | 16 wide, 24 tall, so the player looks right beside it |

Make a bigger cell if an attack is cut off. Do not shrink the body.

## Colour ramps by material
Leaves `leaf` `pine` `birch` `willow` · ground `grass` `earth` · `wood` `bark` · `stone` `moss` `slate` `bone` `metal` · houses `plaster` `roof` `slate` `wood` · people `skin` `hair` `leather` `teal` `amber` · water `water` · accents `red` `blue` `white` `gold` `violet` `slime`

## Prompt pattern for idea pictures
> A single [OBJECT] for a cosy fantasy game, [2 or 3 SHAPE DETAILS], [MATERIALS AND COLOURS IN WORDS], chunky hand-made storybook shapes, big simple forms, exaggerated proportions, clear silhouette, matte surfaces, soft even light, seen from the front and slightly above, whole object in frame, plain light grey background, no ground, no shadow, no text

For anything to be rigged add:
> full body, A-pose, arms away from the body, legs apart, empty hands, no cloak over the legs, facing the viewer

For four legs add:
> standing on four straight separate legs, head forward, side view, tail away from the body

Do not write "pixel art" for a picture that goes into Meshy. Pixels in the picture become bumps on the model. The pixels come at the end.

**Example, oak:** A single old oak tree for a cosy fantasy game, thick forked trunk with one low branch, five big rounded leaf clumps like cushions, warm brown bark, fresh green leaves with deep teal shade, chunky hand-made storybook shapes, ...

**Example, Moss Boar:** A single stout forest boar for a cosy fantasy game, barrel-shaped back overgrown with shaggy green moss, two curved ivory tusks, small eyes, dark brown hide, chunky hand-made storybook shapes, ..., standing on four straight separate legs, ...

## Making a set look like one family
- Decide the shape idea once (for example: leaves are round cushions) and repeat it in every prompt.
- Same scale: put each new sprite beside the player and one tree before you approve it.
- Two or three versions of each common thing. Change the shape, not just the colour.
- Give each thing one memorable detail, and only one.

## Small things that make it feel finished
- The biggest contrast is on the face or on the weapon.
- Dark gaps of 2 pixels between body and arm, or between two leaf clumps.
- Roofs, tree tops and rocks catch the most light on their upper left edge.
- Feet and trunks are slightly darker at the ground, so they sit in the grass.

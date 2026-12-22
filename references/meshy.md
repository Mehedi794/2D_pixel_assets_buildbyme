# Meshy: connection, tools, prices, limits

Checked on 22 December 2026 against docs.meshy.ai. Prices and models change, so confirm with `get_account` and https://docs.meshy.ai/api/pricing before a big batch.

## Connect
- **ChatGPT:** install the **Meshy 3D** plugin by Meshy LLC from https://chatgpt.com/plugins, then Connect. The owner signs in.
- **Codex:** `codex mcp add meshy --url https://mcp.meshy.ai/mcp`. If no sign-in opens: `codex mcp login meshy`.
- Test: `get_balance`. It costs nothing.

Never ask for, print or store the owner's Meshy password or API key.

## Tools
These are the names on Meshy's server. The ChatGPT plugin has its own tools, so use the closest match and read each tool's own description for its settings.

| Job | Tool |
|---|---|
| Credits and downloads left | `get_balance`, `get_account` |
| Picture from words, or from a picture | `text_to_image`, `image_to_image` |
| Send a local file | `create_upload` |
| Model from one picture | `image_to_3d` |
| Model from 2 to 4 views of the same object | `multi_image_to_3d` |
| New surface on a model | `texture_model` |
| Can it be rigged? | `check_rigging` |
| Add a skeleton, with walk and run | `rig_model` |
| Find and apply animations | `list_animations`, `animate_model` |
| Motion from words (two legs only) | `text_to_motion` |
| Wait for a task | `get_task` with `wait_seconds` up to 45 |
| Get the file | `download_model` |

- Send a new `request_id` for each new asset, and the **same** one when you repeat a call that timed out. That way a retry is not charged twice.
- Download links expire. Download at once.
- `rig_model` takes only models made through this connection or the API, not ones made on the Meshy website.
- Downloads per month depend on the plan. Check before a large batch.

## Which model
At 24 to 64 pixels tall, fine detail is thrown away. Use the cheaper models.
- Characters and creatures: `meshy-t2.5` with a face limit of about 8,000, and texture model `meshy-n1`
- Props, trees, buildings: the same. Use the newest standard model only when a shape comes out wrong
- Leave out extra-high geometry and 8K textures. They cost more and change nothing here

## Cost in credits

| Step | Credits |
|---|---|
| Idea picture in Meshy | 3 to 9 (0 if you draw it with your own image tool) |
| Picture to textured model, `meshy-t2.5` | 15 |
| Picture to textured model, newest standard | 30 |
| Rigging check | 1 |
| Rigging, with walk and run | 5 |
| Each library animation | 3 |
| Motion from words, quick / best, plus 3 to apply it | 3 / 10 |

Typical totals with the cheaper model, when nothing has to be made again:

| Asset | Credits |
|---|---|
| Tree, house or prop | about 15 |
| Four-legged enemy: walk, idle, 2 attacks, hurt, defeat | about 36 |
| Two-legged enemy, with 2 attacks made from words | about 42 to 56 |
| The player with about 12 library animations | about 57 |
| Insect, bird, ghost or slime, moved in Blender | about 15 |
| Ground, small plants, effects | 0 |

Plan for a third more, because some models must be made twice.

## Limits to respect
- Only two-legged and four-legged bodies can be rigged. The arms, legs and head must be clearly apart. No long cloak over the legs, nothing in the hands.
- The model must have a texture, and must face forward (+Z).
- Motion from words works on two legs only. The best mode is not available in the EU, the UK or South Korea; use the quick mode there.
- A toad, a crab or a six-legged beetle will often fail the check. That is what the hand-rig road is for.

## Who owns the result
- On a **free** plan the results carry a CC BY 4.0 licence, so Meshy must be credited.
- On a **paid** plan the owner has private ownership, as long as the pictures sent in do not break someone else's rights and the model is not published to the Meshy community. Make game assets on a paid plan.
- Sources: https://help.meshy.ai/en/articles/9992001-can-i-use-my-generated-assets-for-commercial-projects and https://help.meshy.ai/en/articles/10137554-what-is-the-ownership-of-the-generated-models
- Shops such as Steam may ask whether a game contains AI-made content. Keep `LIST.md` complete, so the owner can answer.
- This is not legal advice.

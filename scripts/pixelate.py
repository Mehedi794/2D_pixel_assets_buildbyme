"""Turn the big frames of render_sprites.py into one Emberwild pixel-art sheet and its JSON.

python pixelate.py frames out/hero --ramps skin,hair,teal,amber,leather --ms walk=62,idle=450/150/450/150
                   [--region greenwake] [--no-outline] [--once attack,hurt]

--ramps takes names from references/palette.json and single colours such as "#788A63".
One row per clip and direction, one column per frame. Needs Pillow.
"""
import argparse, json
from collections import Counter
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parents[1]
PALETTE = json.loads((HERE / "references/palette.json").read_text())


def rgb(colour):
    return tuple(int(colour[i:i + 2], 16) for i in (1, 3, 5))


def nearest(colour, palette, memory={}):
    key = (colour, id(palette))
    if key not in memory:
        r, g, b = colour
        # Weighted by how strongly the eye sees each channel.
        memory[key] = min(palette, key=lambda p: 3 * (p[0] - r) ** 2 + 6 * (p[1] - g) ** 2 + (p[2] - b) ** 2)
    return memory[key]


def shrink(image, cell, big, palette):
    """Each block becomes the colour most of it has, so edges stay hard and nothing is blurred."""
    image = image.convert("RGBA")
    out = Image.new("RGBA", cell, (0, 0, 0, 0))
    source, target = image.load(), out.load()
    for y in range(cell[1]):
        for x in range(cell[0]):
            votes = Counter()
            for v in range(0, big, 2):
                for u in range(0, big, 2):
                    pixel = source[x * big + u, y * big + v]
                    if pixel[3] > 127:
                        votes[nearest(pixel[:3], palette)] += 1
            if sum(votes.values()) * 2 >= (big // 2) ** 2:
                target[x, y] = votes.most_common(1)[0][0] + (255,)
    return out


def tidy(image):
    """Remove single stray pixels: no neighbour of the same colour, but most neighbours agree."""
    source, out = image.load(), image.copy()
    target = out.load()
    for y in range(1, image.height - 1):
        for x in range(1, image.width - 1):
            around = Counter(source[x + u, y + v] for u, v in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            colour, count = around.most_common(1)[0]
            if source[x, y] not in around and count >= 3:
                target[x, y] = colour
    return out


def outline(image, ink):
    source, out = image.load(), image.copy()
    target = out.load()
    for y in range(image.height):
        for x in range(image.width):
            if source[x, y][3] == 0 and any(
                    0 <= x + u < image.width and 0 <= y + v < image.height and source[x + u, y + v][3]
                    for u, v in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                target[x, y] = ink + (255,)
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("frames"), p.add_argument("out")
    p.add_argument("--ramps", required=True)
    p.add_argument("--region", default="")
    p.add_argument("--ms", default="")
    p.add_argument("--once", default="")
    p.add_argument("--no-outline", action="store_true")
    o = p.parse_args()
    folder = Path(o.frames)
    info = json.loads((folder / "frames.json").read_text())
    ramps = {**PALETTE["ramps"], **PALETTE["regions"].get(o.region, {})}
    palette = [rgb(c) for name in o.ramps.split(",") for c in ([name] if name[0] == "#" else ramps[name])]
    ink = rgb(PALETTE["ink"])
    times = dict(part.split("=") for part in filter(None, o.ms.split(",")))
    width, height = cell = tuple(info["cell"])
    rows = [(clip, count, d) for clip, count in info["clips"] for d in info["directions"]]
    sheet = Image.new("RGBA", (width * max(c for _, c in info["clips"]), height * len(rows)), (0, 0, 0, 0))
    clips = {}
    for row, (clip, count, direction) in enumerate(rows):
        for index in range(count):
            frame = tidy(shrink(Image.open(folder / f"{clip}_{direction}_{index:02d}.png"), cell, info["big"], palette))
            if not o.no_outline:
                frame = outline(frame, ink)
            sheet.paste(frame, (index * width, row * height))
        ms = [int(n) for n in times.get(clip, "100").split("/")]
        assert len(ms) in (1, count), f"{clip}: give 1 or {count} times"
        entry = clips.setdefault(clip, {"frames": count, "ms": ms if len(ms) == count else ms * count,
                                        "loop": clip not in o.once.split(","), "rows": {}})
        entry["rows"][direction] = row
    out = Path(o.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out.with_suffix(".png"))
    out.with_suffix(".json").write_text(json.dumps(
        {"image": out.name + ".png", "cell": info["cell"], "pivot": info["pivot"], "clips": clips}, indent=1))
    print("SHEET", out.with_suffix(".png"), sheet.size)


if __name__ == "__main__":
    main()

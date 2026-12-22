"""Give a finished still tree, bush, flag or grass picture a gust of wind.

python sway.py oak_1.png out/oak_1 [--frames 12] [--bend 3] [--fixed 0.35] [--ms 90]

Frame 0 is the untouched picture and is what the game shows most of the time. The other frames are one
gust: lean, flutter, spring back, settle. --fixed is the share of the height, from the ground up, that
never moves (the trunk). Only whole pixels move, so no new colours appear. Needs Pillow.
"""
import argparse, json, math
from pathlib import Path
from PIL import Image


def gust(t):
    """Lean from 0 to 1, spring past the middle, then rest. t runs 0..1."""
    return math.sin(math.pi * min(t / 0.6, 1)) ** 1.5 if t < 0.6 else -0.35 * math.sin(math.pi * (t - 0.6) / 0.4)


def bend(image, t, strength, fixed):
    """Every row slides by whole pixels: more near the top, with a small ripple running up the leaves."""
    ground = image.height
    out = Image.new("RGBA", image.size, (0, 0, 0, 0))
    for y in range(image.height):
        up = (ground - 1 - y) / max(1, ground - 1)
        free = max(0.0, (up - fixed) / (1 - fixed))
        ripple = 0.35 * math.sin(math.tau * (t * 2 - up * 1.5)) * math.sin(math.pi * t)
        shift = round(strength * free ** 0.8 * (gust(t) + ripple))
        out.paste(image.crop((0, y, image.width, y + 1)), (shift, y))
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("picture"), p.add_argument("out")
    p.add_argument("--frames", type=int, default=12)
    p.add_argument("--bend", type=float, default=3)
    p.add_argument("--fixed", type=float, default=0.35)
    p.add_argument("--ms", type=int, default=90)
    o = p.parse_args()
    still = Image.open(o.picture).convert("RGBA")
    room = math.ceil(o.bend * 1.4)
    wide = Image.new("RGBA", (still.width + room * 2, still.height + 1), (0, 0, 0, 0))
    wide.paste(still, (room, 1))
    frames = [wide] + [bend(wide, i / o.frames, o.bend, o.fixed) for i in range(1, o.frames)]
    sheet = Image.new("RGBA", (wide.width * o.frames, wide.height), (0, 0, 0, 0))
    for i, frame in enumerate(frames):
        sheet.paste(frame, (i * wide.width, 0))
    out = Path(o.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out.with_suffix(".png"))
    out.with_suffix(".json").write_text(json.dumps({
        "image": out.name + ".png", "cell": list(wide.size), "pivot": [wide.width // 2, wide.height],
        "clips": {"gust": {"frames": o.frames, "ms": [o.ms] * o.frames, "loop": False, "rows": {"S": 0}}}}, indent=1))
    print("SHEET", out.with_suffix(".png"), sheet.size)


if __name__ == "__main__":
    main()

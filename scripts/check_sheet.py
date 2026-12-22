"""Check finished sheets, and make a big preview and a moving GIF of each clip to look at.

python check_sheet.py out/hero.json [more.json ...] [--preview]

Fails on soft edges, art touching the cell edge, empty frames, feet that slide or float, too many
colours, and sheets that do not fit their JSON. Needs Pillow.
"""
import json, sys
from pathlib import Path
from PIL import Image


def check(path, preview):
    info = json.loads(path.read_text())
    sheet = Image.open(path.with_name(info["image"])).convert("RGBA")
    width, height = info["cell"]
    faults = []
    rows = sum(len(c["rows"]) for c in info["clips"].values())
    if sheet.size != (width * max(c["frames"] for c in info["clips"].values()), height * rows):
        faults.append(f"sheet is {sheet.size}, which does not fit its cells")
    every = [c for _, c in sheet.getcolors(sheet.width * sheet.height)]
    if any(c[3] not in (0, 255) for c in every):
        faults.append("soft edges: every pixel must be solid or empty")
    colours = {c[:3] for c in every if c[3]}
    if len(colours) > 32:
        faults.append(f"{len(colours)} colours (32 at most)")
    for name, clip in info["clips"].items():
        if len(clip["ms"]) != clip["frames"]:
            faults.append(f"{name}: {len(clip['ms'])} times for {clip['frames']} frames")
        for direction, row in clip["rows"].items():
            feet = []
            for index in range(clip["frames"]):
                box = sheet.crop((index * width, row * height, (index + 1) * width, (row + 1) * height)).getbbox()
                if box is None:
                    faults.append(f"{name} {direction} {index}: empty")
                    continue
                if box[0] == 0 or box[1] == 0 or box[2] == width:
                    faults.append(f"{name} {direction} {index}: touches the cell edge, so it may be cut off")
                if box[3] == height and info["pivot"][1] < height:
                    faults.append(f"{name} {direction} {index}: cut off at the bottom; use a bigger cell or feet margin")
                feet.append(box[3])
            if feet and clip["loop"] and max(feet) - min(feet) > 3:
                faults.append(f"{name} {direction}: feet move {max(feet) - min(feet)} px up and down")
    if preview:
        ground = Image.new("RGBA", sheet.size, "#669a56")
        ground.alpha_composite(sheet)
        big = ground.resize((sheet.width * 4, sheet.height * 4), Image.NEAREST)
        big.save(path.with_name(path.stem + "-preview.png"))
        for name, clip in info["clips"].items():  # every direction side by side, moving
            films = []
            for index in range(clip["frames"]):
                film = Image.new("RGB", (width * 4 * len(clip["rows"]), height * 4))
                for place, row in enumerate(clip["rows"].values()):
                    box = (index * width * 4, row * height * 4, (index + 1) * width * 4, (row + 1) * height * 4)
                    film.paste(big.crop(box).convert("RGB"), (place * width * 4, 0))
                films.append(film)
            films[0].save(path.with_name(f"{path.stem}-{name}.gif"), save_all=True, append_images=films[1:],
                          duration=clip["ms"], loop=0, disposal=1)
    print("OK  " if not faults else "FAIL", path, "" if not faults else "\n     " + "\n     ".join(faults))
    return not faults


paths = [Path(a) for a in sys.argv[1:] if not a.startswith("--")]
sys.exit(0 if paths and all([check(p, "--preview" in sys.argv) for p in paths]) else 1)

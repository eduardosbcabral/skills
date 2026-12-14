import argparse
from pathlib import Path

from PIL import Image, ImageChops


def main():
    parser = argparse.ArgumentParser(description="Compare two equal-sized PNGs at native scale.")
    parser.add_argument("reference", type=Path)
    parser.add_argument("actual", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--region", nargs=4, type=int, metavar=("X", "Y", "W", "H"))
    args = parser.parse_args()
    images = []
    for path in (args.reference, args.actual):
        with Image.open(path, formats=["PNG"]) as image:
            if image.is_animated:
                parser.error("Use a static PNG.")
            images.append(image.convert("RGBA"))
    if images[0].size != images[1].size:
        parser.error(f"Different sizes: {images[0].size} and {images[1].size}")
    width, height = images[0].size
    x, y, w, h = args.region or (0, 0, width, height)
    if min(x, y) < 0 or min(w, h) <= 0 or x + w > width or y + h > height:
        parser.error("Region outside image.")
    reference, actual = [im.crop((x, y, x + w, y + h)) for im in images]
    r, g, b, a = ImageChops.difference(reference, actual).split()
    delta = ImageChops.lighter(ImageChops.lighter(r, g), ImageChops.lighter(b, a))
    mask = delta.point(lambda value: 255 if value else 0)
    count = mask.histogram()[255]
    summary = f"Region ({x}, {y}) {w}x{h} | Changed pixels {count} / {w*h} | Local bounds {mask.getbbox()}"
    args.output.mkdir(parents=True, exist_ok=False)
    html = f'<!doctype html><meta charset="utf-8"><title>PNG comparison</title><p>{summary}</p><main style="display:flex">'
    for name, image in (("Reference", reference), ("Actual", actual), ("Difference", mask)):
        image.save(args.output / f"{name}.png")
        html += f'<figure><figcaption>{name}</figcaption><img alt="{name}" src="{name}.png"></figure>'
    (args.output / "index.html").write_text(html + "</main>", encoding="utf-8")
    print(summary)
    return int(count > 0)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except OSError as error:
        print(error)
        raise SystemExit(2)

#!/usr/bin/env python3
"""Turn an animation (PNG/JPG sequence or GIF) into frames for a holographic stereogram.

Modes
    slit   Exposure frames for a two-step slit-master (H1) printer, plus manifest.csv
           with the slit position for every exposure. See docs/animated-holograms.md, option B.
    hogel  Per-hogel direction images for a one-step horizontal-parallax printer
           (view-to-hogel transposition). Option C.
    quilt  A grid of views (Looking Glass "quilt" layout, also a handy contact sheet)
           for previewing depth and motion before printing.

Examples
    python3 tools/stereogram_frames.py slit renders/ out/slit --count 120 --pitch-mm 2 \
        --lcd 1620x2560 --gamma 1.8 --mirror
    python3 tools/stereogram_frames.py slit loop.gif out/slit --count 60 --pingpong
    python3 tools/stereogram_frames.py hogel renders/ out/hogel --views 23 --hogels 127
    python3 tools/stereogram_frames.py quilt renders/ out/quilt.png --cols 8 --rows 6

Needs Pillow (pip install pillow). For video input, extract frames first:
    ffmpeg -i turntable.mp4 frames/%04d.png
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

from PIL import Image, ImageOps, ImageSequence

IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp", ".webp"}


def load_frames(source: Path) -> list[Image.Image]:
    """Load a folder of images (sorted by name) or every frame of a GIF / animated image."""
    if source.is_dir():
        paths = sorted(p for p in source.iterdir() if p.suffix.lower() in IMAGE_SUFFIXES)
        if not paths:
            sys.exit(f"No images found in {source}")
        return [Image.open(p).convert("RGB") for p in paths]
    with Image.open(source) as image:
        return [frame.convert("RGB") for frame in ImageSequence.Iterator(image)]


def resample(frames: list[Image.Image], count: int, pingpong: bool) -> list[Image.Image]:
    """Pick `count` frames evenly from the sequence (nearest frame, no blending).

    With pingpong the sequence plays forward then back, so a viewer walking either way
    sees a loop instead of a jump.
    """
    sequence = frames + frames[-2:0:-1] if pingpong and len(frames) > 2 else frames
    if count <= 1:
        return [sequence[0]]
    last = len(sequence) - 1
    return [sequence[round(i * last / (count - 1))] for i in range(count)]


def to_exposure(image: Image.Image, gamma: float, mirror: bool) -> Image.Image:
    """Grayscale, apply exposure gamma, optional left-right mirror."""
    gray = ImageOps.grayscale(image)
    if gamma != 1.0:
        lut = [round(255 * (v / 255) ** gamma) for v in range(256)]
        gray = gray.point(lut)
    return ImageOps.mirror(gray) if mirror else gray


def fit_to_lcd(image: Image.Image, size: tuple[int, int]) -> Image.Image:
    """Letterbox onto a black canvas at the LCD's native resolution (black = no exposure)."""
    fitted = ImageOps.contain(image, size, Image.Resampling.LANCZOS)
    canvas = Image.new("L", size, 0)
    canvas.paste(fitted, ((size[0] - fitted.width) // 2, (size[1] - fitted.height) // 2))
    return canvas


def parse_size(text: str) -> tuple[int, int]:
    width, height = text.lower().split("x")
    return int(width), int(height)


def run_slit(args: argparse.Namespace) -> None:
    frames = resample(load_frames(args.source), args.count, args.pingpong)
    out: Path = args.out
    out.mkdir(parents=True, exist_ok=True)
    lcd = parse_size(args.lcd) if args.lcd else None
    # Slit centre positions, measured from the left edge of the strip region.
    with open(out / "manifest.csv", "w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["index", "file", "slit_center_mm", "exposure_ms"])
        for index, frame in enumerate(frames):
            image = to_exposure(frame, args.gamma, args.mirror)
            if lcd:
                image = fit_to_lcd(image, lcd)
            name = f"exposure_{index:04d}.png"
            image.save(out / name)
            center = (index + 0.5) * args.pitch_mm
            writer.writerow([index, name, f"{center:.3f}", args.exposure_ms])
    width = args.count * args.pitch_mm
    print(f"{len(frames)} exposures, strip region {width:.1f} mm wide -> {out}")


def run_hogel(args: argparse.Namespace) -> None:
    """Transpose views into per-hogel images for horizontal-parallax strip hogels.

    Input: V views (left-most camera first), each resampled to H columns (one per hogel).
    Output: H images, each V columns wide; column k of hogel j = column j of view k.
    Rows pass through unchanged. Orientation of both axes depends on your optics: make one
    test print and use --flip-views / --flip-hogels to correct it.
    """
    views = resample(load_frames(args.source), args.views, False)
    height = args.height or views[0].height
    columns = [ImageOps.grayscale(v).resize((args.hogels, height), Image.Resampling.LANCZOS) for v in views]
    if args.flip_views:
        columns.reverse()
    out: Path = args.out
    out.mkdir(parents=True, exist_ok=True)
    order = range(args.hogels - 1, -1, -1) if args.flip_hogels else range(args.hogels)
    for index, j in enumerate(order):
        hogel = Image.new("L", (args.views, height), 0)
        for k, view in enumerate(columns):
            hogel.paste(view.crop((j, 0, j + 1, height)), (k, 0))
        hogel.save(out / f"hogel_{index:04d}.png")
    print(f"{args.hogels} hogel images of {args.views}x{height} -> {out}")


def run_quilt(args: argparse.Namespace) -> None:
    """Grid of views, bottom-left = left-most view, filling rows left to right then upward
    (the Looking Glass quilt order)."""
    total = args.cols * args.rows
    views = resample(load_frames(args.source), total, args.pingpong)
    tile_w = args.tile_width or views[0].width
    tile_h = round(tile_w * views[0].height / views[0].width)
    quilt = Image.new("RGB", (tile_w * args.cols, tile_h * args.rows), (0, 0, 0))
    for index, view in enumerate(views):
        col = index % args.cols
        row = args.rows - 1 - index // args.cols
        quilt.paste(view.resize((tile_w, tile_h), Image.Resampling.LANCZOS), (col * tile_w, row * tile_h))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    quilt.save(args.out)
    print(f"Quilt {args.cols}x{args.rows} ({quilt.width}x{quilt.height}) -> {args.out}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="mode", required=True)

    slit = sub.add_parser("slit", help="exposure frames for a slit-master (H1) printer")
    slit.add_argument("source", type=Path, help="folder of frames, or a GIF")
    slit.add_argument("out", type=Path)
    slit.add_argument("--count", type=int, required=True, help="number of exposures (slit positions)")
    slit.add_argument("--pitch-mm", type=float, default=2.0, help="slit step = slit width, mm")
    slit.add_argument("--lcd", help="LCD resolution, e.g. 1620x2560 (letterboxed on black)")
    slit.add_argument("--gamma", type=float, default=1.0, help="exposure gamma (calibrate with a grey ramp)")
    slit.add_argument("--exposure-ms", type=int, default=1000, help="written to the manifest")
    slit.add_argument("--mirror", action="store_true", help="flip left-right (the LCD is seen from behind)")
    slit.add_argument("--pingpong", action="store_true", help="play forward then back")
    slit.set_defaults(func=run_slit)

    hogel = sub.add_parser("hogel", help="per-hogel images for a one-step HPO printer")
    hogel.add_argument("source", type=Path)
    hogel.add_argument("out", type=Path)
    hogel.add_argument("--views", type=int, required=True, help="views per hogel")
    hogel.add_argument("--hogels", type=int, required=True, help="hogel columns across the plate")
    hogel.add_argument("--height", type=int, help="rows per hogel image (default: source height)")
    hogel.add_argument("--flip-views", action="store_true")
    hogel.add_argument("--flip-hogels", action="store_true")
    hogel.set_defaults(func=run_hogel)

    quilt = sub.add_parser("quilt", help="Looking Glass quilt / contact sheet preview")
    quilt.add_argument("source", type=Path)
    quilt.add_argument("out", type=Path, help="output image, e.g. quilt.png")
    quilt.add_argument("--cols", type=int, default=8)
    quilt.add_argument("--rows", type=int, default=6)
    quilt.add_argument("--tile-width", type=int, help="width of each view in pixels")
    quilt.add_argument("--pingpong", action="store_true")
    quilt.set_defaults(func=run_quilt)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()

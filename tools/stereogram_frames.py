#!/usr/bin/env python3
"""Turn an animation (PNG/JPG sequence or GIF) into frames for a holographic stereogram.

Modes
    hogel  Per-hogel direction images for the one-step reflection printer
           (docs/animated-reflection-printer.md), fitted to the LCD, plus manifest.csv with
           the stage position of every hogel. This is the main mode.
    quilt  A grid of views (Looking Glass "quilt" layout, also a handy contact sheet)
           for previewing depth and motion before printing.
    slit   Exposure frames for a two-step slit-master (H1) printer, plus manifest.csv
           with the slit position for every exposure (archived two-step method).

Colour: render in colour and print one pass per channel with --channel r, g or b
(docs/color.md). The default, luma, is for single-colour prints.

Examples
    python3 tools/stereogram_frames.py hogel renders/ out/g --views 120 --hogels 125 \
        --lcd 1440x2560 --pitch-mm 0.4 --channel g --gamma 1.8 --pingpong
    python3 tools/stereogram_frames.py quilt renders/ out/quilt.png --cols 8 --rows 6
    python3 tools/stereogram_frames.py slit renders/ out/slit --count 120 --pitch-mm 2 \
        --lcd 1620x2560 --gamma 1.8 --mirror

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


CHANNELS = ("luma", "r", "g", "b")


def channel(image: Image.Image, name: str) -> Image.Image:
    """One exposure channel: luminance for single-colour prints, or the R, G or B plane."""
    if name == "luma":
        return ImageOps.grayscale(image)
    return image.getchannel(name.upper())


def apply_gamma(gray: Image.Image, gamma: float) -> Image.Image:
    if gamma == 1.0:
        return gray
    lut = [round(255 * (v / 255) ** gamma) for v in range(256)]
    return gray.point(lut)


def to_exposure(image: Image.Image, gamma: float, mirror: bool, name: str = "luma") -> Image.Image:
    """Pick the channel, apply exposure gamma, optional left-right mirror."""
    gray = apply_gamma(channel(image, name), gamma)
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
            image = to_exposure(frame, args.gamma, args.mirror, args.channel)
            if lcd:
                image = fit_to_lcd(image, lcd)
            name = f"exposure_{index:04d}.png"
            image.save(out / name)
            center = (index + 0.5) * args.pitch_mm
            writer.writerow([index, name, f"{center:.3f}", args.exposure_ms])
    width = args.count * args.pitch_mm
    print(f"{len(frames)} exposures, strip region {width:.1f} mm wide -> {out}")


def run_hogel(args: argparse.Namespace) -> None:
    """Transpose views into per-hogel direction images for horizontal-parallax line hogels.

    Input: V views (left-most camera first), each resampled to H columns (one per hogel).
    Hogel j's image is V columns wide: column k = column j of view k. Rows (height on the
    plate) pass through. With --lcd, each image is stretched to fill the LCD exactly, using
    nearest-neighbour sampling across the view axis so every view stays a clean band of
    columns. The orientation of all three axes depends on your optics: make one test print
    and correct it with --flip-views, --flip-hogels and --flip-rows.
    """
    views = resample(load_frames(args.source), args.views, args.pingpong)
    lcd = parse_size(args.lcd) if args.lcd else None
    height = args.height or (lcd[1] if lcd else views[0].height)
    planes = [
        channel(v, args.channel).resize((args.hogels, height), Image.Resampling.LANCZOS)
        for v in views
    ]
    if args.flip_views:
        planes.reverse()
    out: Path = args.out
    out.mkdir(parents=True, exist_ok=True)
    order = range(args.hogels - 1, -1, -1) if args.flip_hogels else range(args.hogels)
    with open(out / "manifest.csv", "w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["index", "file", "position_mm", "exposure_ms", "channel"])
        for index, j in enumerate(order):
            hogel = Image.new("L", (args.views, height), 0)
            for k, plane in enumerate(planes):
                hogel.paste(plane.crop((j, 0, j + 1, height)), (k, 0))
            if args.flip_rows:
                hogel = ImageOps.flip(hogel)
            if lcd:
                hogel = hogel.resize(lcd, Image.Resampling.NEAREST)
            hogel = apply_gamma(hogel, args.gamma)
            name = f"hogel_{index:04d}.png"
            hogel.save(out / name)
            position = (index + 0.5) * args.pitch_mm
            writer.writerow([index, name, f"{position:.3f}", args.exposure_ms, args.channel])
    size = f"{lcd[0]}x{lcd[1]}" if lcd else f"{args.views}x{height}"
    width = args.hogels * args.pitch_mm
    print(f"{args.hogels} hogel images ({size}, channel {args.channel}), plate {width:.1f} mm wide -> {out}")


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
    slit.add_argument("--channel", choices=CHANNELS, default="luma", help="colour channel to expose")
    slit.set_defaults(func=run_slit)

    hogel = sub.add_parser("hogel", help="per-hogel images for the one-step reflection printer")
    hogel.add_argument("source", type=Path, help="folder of frames, or a GIF")
    hogel.add_argument("out", type=Path)
    hogel.add_argument("--views", type=int, required=True, help="views per hogel (= animation frames)")
    hogel.add_argument("--hogels", type=int, required=True, help="hogel columns across the plate")
    hogel.add_argument("--pitch-mm", type=float, default=0.4, help="hogel pitch = stage step, mm")
    hogel.add_argument("--lcd", help="LCD resolution, e.g. 1440x2560; each hogel image fills it")
    hogel.add_argument("--height", type=int, help="rows per hogel before fitting (default: LCD or source height)")
    hogel.add_argument("--channel", choices=CHANNELS, default="luma", help="colour channel to expose")
    hogel.add_argument("--gamma", type=float, default=1.0, help="exposure gamma for this channel")
    hogel.add_argument("--exposure-ms", type=int, default=100, help="written to the manifest")
    hogel.add_argument("--pingpong", action="store_true", help="play forward then back")
    hogel.add_argument("--flip-views", action="store_true")
    hogel.add_argument("--flip-hogels", action="store_true")
    hogel.add_argument("--flip-rows", action="store_true", help="for optics that invert the image vertically")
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

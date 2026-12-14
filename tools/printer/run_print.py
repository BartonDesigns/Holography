#!/usr/bin/env python3
"""Run a print: show each image on the LCD and drive the stage and shutter.

Reads the manifest.csv written by `tools/stereogram_frames.py hogel` (or `slit`), then for
each row: show the image full-screen on the LCD -> MOVE stage -> WAIT settle -> EXPOSE.
In the reflection printer the stage carries the plate and each row is one hogel.

    python3 tools/printer/run_print.py out/g --port /dev/ttyUSB0 --display 1 \
        --offset-mm 20 --settle-ms 2000
    python3 tools/printer/run_print.py out/g --dry-run     # no hardware, prints the plan

Needs pygame and pyserial for a real run (pip install pygame pyserial).
Start with the shutter closed and the laser warmed up. Leave the room once it starts.
"""

from __future__ import annotations

import argparse
import csv
import time
from pathlib import Path


class DryRun:
    """Stands in for the Arduino and the LCD so the sequence can be checked without hardware."""

    def command(self, line: str) -> str:
        print(f"  -> {line}")
        return "OK"

    def show(self, path: Path) -> None:
        print(f"  show {path.name}")

    def close(self) -> None:
        pass


class Hardware:
    def __init__(self, port: str, display: int) -> None:
        import pygame
        import serial

        self.pygame = pygame
        self.link = serial.Serial(port, 115200, timeout=120)
        banner = self.link.readline().decode().strip()  # the board resets on connect and prints READY
        if banner != "READY":
            raise RuntimeError(f"Controller did not say READY (got {banner!r})")
        pygame.display.init()
        sizes = pygame.display.get_desktop_sizes()
        if display >= len(sizes):
            raise RuntimeError(f"Display {display} not found; {len(sizes)} connected")
        self.screen = pygame.display.set_mode(sizes[display], pygame.FULLSCREEN | pygame.NOFRAME, display=display)
        pygame.mouse.set_visible(False)

    def command(self, line: str) -> str:
        self.link.write((line + "\n").encode())
        reply = self.link.readline().decode().strip()
        if not reply.startswith("OK"):
            raise RuntimeError(f"{line!r} failed: {reply!r}")
        return reply

    def show(self, path: Path) -> None:
        pygame = self.pygame
        image = pygame.image.load(str(path))
        self.screen.fill((0, 0, 0))
        rect = image.get_rect(center=self.screen.get_rect().center)
        self.screen.blit(image, rect)
        pygame.display.flip()
        pygame.event.pump()  # keeps the window responsive

    def close(self) -> None:
        self.screen.fill((0, 0, 0))
        self.pygame.display.flip()
        self.pygame.quit()
        self.link.close()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder", type=Path, help="folder with manifest.csv and exposure PNGs")
    parser.add_argument("--port", help="Arduino serial port, e.g. /dev/ttyUSB0 or COM3")
    parser.add_argument("--display", type=int, default=1, help="index of the LCD display")
    parser.add_argument("--offset-mm", type=float, default=0.0, help="stage position of the plate's first hogel edge")
    parser.add_argument("--settle-ms", type=int, default=2000, help="wait after each move")
    parser.add_argument("--exposure-ms", type=int, help="override the manifest exposure")
    parser.add_argument("--start", type=int, default=0, help="resume from this index")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    with open(args.folder / "manifest.csv", newline="") as handle:
        rows = [row for row in csv.DictReader(handle) if int(row["index"]) >= args.start]

    if args.dry_run:
        rig = DryRun()
    else:
        if not args.port:
            parser.error("--port is required unless --dry-run")
        rig = Hardware(args.port, args.display)

    started = time.monotonic()
    index = args.start
    try:
        rig.show(args.folder / rows[0]["file"])  # put a frame up before homing so the LCD is ready
        rig.command("HOME")  # always: the board resets when the port opens, so position is unknown
        for row in rows:
            index = int(row["index"])
            exposure = args.exposure_ms or int(row["exposure_ms"])
            position = args.offset_mm + float(row.get("position_mm") or row["slit_center_mm"])
            print(f"[{index + 1}/{int(rows[-1]['index']) + 1}] {row['file']} at {position:.2f} mm")
            rig.show(args.folder / row["file"])
            rig.command(f"MOVE {position:.3f}")
            rig.command(f"WAIT {args.settle_ms}")
            rig.command(f"EXPOSE {exposure}")
    except KeyboardInterrupt:
        print(f"Stopped. Resume with --start {index}")
    finally:
        rig.close()
    print(f"Done in {(time.monotonic() - started) / 60:.1f} min")


if __name__ == "__main__":
    main()

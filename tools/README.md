# Tools

Starter software for the animated-hologram builds in [docs/animated-holograms.md](../docs/animated-holograms.md).

| File | What it does | Status |
|---|---|---|
| [stereogram_frames.py](stereogram_frames.py) | Frames or a GIF → slit-printer exposures + `manifest.csv`, one-step hogel images, or a Looking Glass quilt preview | Tested on synthetic frames |
| [blender_stereogram_camera.py](blender_stereogram_camera.py) | Adds a track (parallel + lens shift) or orbit camera keyed to the timeline | Syntax-checked; not yet run in Blender |
| [printer/printer_controller](printer/printer_controller/printer_controller.ino) | Arduino sketch: slit stepper, limit switch, servo shutter, serial commands | Untested on hardware |
| [printer/run_print.py](printer/run_print.py) | Shows each exposure on the LCD and drives the Arduino; `--dry-run` prints the plan | Dry run tested |

```
pip install pillow                      # frames tool
pip install pygame pyserial             # printer host

python3 tools/stereogram_frames.py quilt renders/ preview.png --cols 8 --rows 6
python3 tools/stereogram_frames.py slit renders/ out/slit --count 120 --pitch-mm 2 --lcd 1620x2560 --mirror
python3 tools/printer/run_print.py out/slit --dry-run
```

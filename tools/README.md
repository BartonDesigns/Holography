# Tools

Software for the animated reflection printer in
[docs/animated-reflection-printer.md](../docs/animated-reflection-printer.md).

| File | What it does | Status |
|---|---|---|
| [stereogram_frames.py](stereogram_frames.py) | Frames or a GIF → per-hogel direction images fitted to the LCD + `manifest.csv` (`hogel`), a Looking Glass quilt / contact sheet (`quilt`), or archived slit-master frames (`slit`). `--channel r/g/b` splits colour passes | Tested on synthetic frames |
| [blender_stereogram_camera.py](blender_stereogram_camera.py) | Adds a track (parallel + lens shift) or orbit camera keyed to the timeline | Syntax-checked; not yet run in Blender |
| [printer/printer_controller](printer/printer_controller/printer_controller.ino) | Arduino sketch: plate stage stepper with backlash take-up, limit switch, servo or fast (solenoid / voice-coil) shutter, serial commands | Untested on hardware |
| [printer/run_print.py](printer/run_print.py) | Shows each hogel image on the LCD and drives the Arduino; `--dry-run` prints the plan; `--start` resumes | Dry run tested |

```
pip install pillow                      # frames tool
pip install pygame pyserial             # printer host

# preview depth and motion
python3 tools/stereogram_frames.py quilt renders/ preview.png --cols 8 --rows 6

# one pass per colour channel (here green; repeat with --channel r for the red pass)
python3 tools/stereogram_frames.py hogel renders/ out/g --views 120 --hogels 125 \
    --lcd 1440x2560 --pitch-mm 0.4 --channel g --gamma 1.8 --pingpong
python3 tools/printer/run_print.py out/g --dry-run
python3 tools/printer/run_print.py out/g --port /dev/ttyUSB0 --display 1 --settle-ms 2000
```

Make one test print first and fix the orientation with `--flip-views`, `--flip-hogels` and
`--flip-rows` (the 1:1 vertical imaging in the starting design inverts the image).

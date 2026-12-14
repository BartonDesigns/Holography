# Animated reflection hologram printer

This is the main build: a **one-step (direct-write) reflection hologram printer** that turns an
animation into a white-light, multi-colour hologram the size and quality of the reference. You
tilt the finished piece and the animation plays in 3D.

Diagram: [diagrams/reflection-hogel-printer.svg](../diagrams/reflection-hogel-printer.svg)

## How it works

The plate is built up from narrow vertical strips called **hogels** (holographic pixels),
0.3-0.5 mm wide. Each hogel is a tiny reflection hologram that sends a different image in every
horizontal direction. The printer exposes one hogel at a time:

1. The LCD shows that hogel's **direction image**. Its horizontal axis is viewing angle; its
   vertical axis is height on the plate.
2. A lens focuses the LCD horizontally to a thin line on the plate, so each LCD column leaves the
   hogel at its own angle. Vertically, the lens images the LCD's rows onto the plate's height.
3. A reference beam hits the same strip from the **other side** of the plate, as in a Denisyuk.
   That makes it a reflection hologram: white-light viewable straight off the printer, with no
   H1/H2 transfer.
4. The stage moves the plate one hogel pitch sideways and the next image goes up.

When you look at the finished plate, each eye picks up, from every hogel, the column that points
at it. Together those columns rebuild the view from where that eye is. Move sideways and you see
the next views. **If the views are frames of an animation, moving sideways plays it.** This is
horizontal-parallax-only (HPO), like the reference: the image changes as you tilt left-right.

Commercial printers (Geola, DNP, the LitiHolo 3DHP) work on this principle. This build uses CW
lasers and a single-axis stage, which keeps it affordable: a 50x75 mm print is ~125 hogels, a few
minutes per colour.

## Optical layout (starting design)

Side and top views are in the diagram. In order:

**Laser and split.** Laser(s) → shutter → half-wave plate → polarizing beam splitter (PBS). Turning
the half-wave plate sets the object/reference ratio with no lost light. A second half-wave plate
after the PBS brings both arms back to the same polarization.

**Object arm.**
- Spatial filter + collimating lens: a clean collimated beam a bit larger than the LCD's used area.
- **LCD**: a 5.5-6" 2K monochrome panel from a resin printer (~47 µm pixels, no colour filter, so
  it passes far more laser light), with its backlight removed. Match the laser polarization to
  its rear polarizer.
- **Line diffuser** right after the LCD (a 1D/elliptical holographic diffuser, about 0.5-1° x 30°,
  spreading horizontally). It fills the lens horizontally and stops the zero-order hot spot.
- **Crossed cylindrical lenses** halfway between LCD and plate:
  - Horizontal power, focal length *f*ₕ, with the LCD at its front focal plane and the plate at
    its back focal plane. This is the Fourier lens: LCD column → viewing angle.
    Viewing angle = 2·atan(*w* / 2*f*ₕ), where *w* is the LCD width used.
    Example: *w* = 68 mm, *f*ₕ = 75 mm → **49°**.
  - Vertical power, *f*ᵥ = *f*ₕ / 2, imaging the LCD rows 1:1 (inverted) onto the plate.
  - So: LCD - 75 mm - lenses - 75 mm - plate, for *f*ₕ = 75 mm.
- **Hogel slit**: a black razor-blade slit, the hogel width (0.3-0.5 mm), 0.5-1 mm in front of the
  plate, never touching it. It sets the hogel's edge cleanly.

**Reference arm.** Mirrors route it round to the back of the plate. A cylindrical lens shapes it
into a strip a little wider than the hogel and as tall as the image, so the power goes where it
is used. It arrives collimated, at ~45° from above (in the vertical plane), which is the angle
the display lamp will come from.

**Plate stage.** A single horizontal linear stage (ball-screw or lead-screw module on a linear
rail, stepper-driven) carries a **kinematic plate holder** (three balls in a cone, a groove and a
flat), so the plate can come out for TEA soaks and go back within ~20 µm. Always approach each
position from the same direction to cancel backlash.

> **This is a first-order design.** Before buying film, check it with a camera: put a bare camera
> sensor or a ground-glass screen at the plate position, display test patterns (a single column, a
> grid), and confirm the line focus width, the 1:1 vertical image and the angle per column. Lens
> aberrations at large angles are the most likely thing to need a better (achromatic or multi-element) lens.

## Numbers for a reference-size print

| Quantity | Value | How |
|---|---|---|
| Plate | 50 x 75 mm (W x H) | Reference size |
| Hogel pitch | 0.4 mm | Below what the eye picks out at hand-held distance |
| Hogels | 125 | 50 / 0.4 |
| Viewing angle | ~49° | LCD 68 mm wide, *f*ₕ 75 mm |
| Views | 120 (up to ~1,400) | Rendered; the tool resamples to the LCD columns |
| Angle per view | ~0.4° | 49 / 120 |
| Views between your eyes at 30 cm | ~30 | 2·atan(32.5/300) ≈ 12.4° |
| Exposure per hogel | ~50-200 ms | 0.3 cm² strip, ~2 mJ/cm², 5-15 mW at the plate |
| Settle after each move | 1.5-3 s | Measure: shortest wait with no loss of brightness |
| Print time per colour | ~5-8 min | 125 x (settle + exposure + move) |

Larger: a 4x5" (102 x 127 mm) plate at 0.4 mm is 255 hogels, ~15 minutes per colour, and needs a
taller LCD image (or 1.3x vertical magnification).

## Colour in the printer

Print one pass per colour channel ([color.md](color.md)):
- **One laser + TEA:** soak for colour A, print channel A, wash, soak for colour B, print channel
  B. The kinematic holder brings the plate back to the same hogel positions.
- **Two plates (red + green):** print the green channel on a green plate with 532 nm, the red
  channel on a red plate with the red laser, laminate them.
- **RGB on a panchromatic plate:** combine the lasers with dichroics. For each hogel show R, G, B
  in turn with only that laser's shutter open. No plate handling between colours.

Render in full colour; the tool splits channels with `--channel r|g|b`.

## Hardware (on top of the lasers and table)

Prices are estimates for Dec 2026; confirm before ordering.

| Part | Spec | Price |
|---|---|---|
| Monochrome LCD + HDMI board | 5.5-6" 2K mono (resin-printer spare), backlight removed | ~$40-120 |
| Line diffuser | 1D/elliptical holographic diffuser, ~1° x 30° | ~$40-120 |
| Cylindrical lenses | *f* 75 mm (H) and 37.5 mm (V), ≥ 80 mm long | ~$60-250 |
| Half-wave plates (x2) + PBS cube | At each laser wavelength used | ~$150-400 (new); surplus cheaper |
| Spatial filters (x2) + collimating lens | 10-20x objective, 15-25 µm pinhole | ~$150-400 |
| Hogel slit | Razor blades on a carrier, 0.3-0.5 mm gap | ~$10 |
| Linear stage | Ball-screw 1605 module + rail, 100-200 mm, NEMA 17 | ~$80-180 |
| Kinematic plate holder | 3 balls, cone/groove/flat, magnets to preload | ~$30 |
| Controller | Arduino + TMC2209 + servo or solenoid shutter (one per laser for RGB) | ~$30-60 |
| **Printer total** | | **~$600-1,500** |

## Software pipeline

```
Blender / Cinema 4D / AE 3D camera
  │  camera on a straight track: parallel, with lens shift, keyed to the animation
  │  N views = N frames, black background, colour
  ▼
tools/stereogram_frames.py quilt  → contact sheet / Looking Glass preview of depth + motion
  ▼
tools/stereogram_frames.py hogel  renders/ out/g --views 120 --hogels 125 \
        --lcd 1440x2560 --pitch-mm 0.4 --channel g --gamma 1.8
  │  transposes views into per-hogel direction images, fits them to the LCD,
  │  writes manifest.csv with the stage position of every hogel
  ▼
tools/printer/run_print.py out/g --port /dev/ttyUSB0 --settle-ms 2000
     shows each hogel image, moves the stage, settles, exposes
```

[`tools/blender_stereogram_camera.py`](../tools/blender_stereogram_camera.py) sets up the camera
track and lens from the printer's viewing angle (49° above) and the plate width. Get the angle
wrong and depth comes out squashed or stretched. Set the render resolution to the plate's aspect
(2:3 for 50 x 75 mm); the tool resamples width to the hogel count and height to the LCD.

## Designing the animation

1. **Viewing angle is time.** Frame *i* is the view from angle *i*. Key the animation and the
   camera on the same timeline.
2. **Each eye sees a different moment.** The eyes are ~30 views apart at 30 cm. Anything that
   moves a lot in 30 frames looks doubled. Over any 30-frame window, a moving part should move
   less than its own thickness. Use slow, eased moves with holds between them.
3. **The loop is one tilt.** 120 views is one sweep across ~49°. Plan beats of ~30 frames: hold,
   move, hold, move. Ping-pong loops (`--pingpong`) feel natural because viewers tilt back.
4. **Keep it shallow.** ±10-20 mm of depth around the surface, the hero motion at the surface.
   That is what keeps the reference sharp.
5. **Render for exposure.** Black backgrounds (no exposure saves the emulsion for the subject),
   no depth of field, no vignette, no lens distortion. Motion blur is fine.
6. **Design colour for the channels you have.** With red + green, design in reds, oranges, golds,
   olives and greens, as the reference does. Pure blues and whites need stage 3.
7. **Turntable footage works too.** Film a real object on a slow turntable with a locked-off
   camera: N frames over the turn = N views.

## Later

- **Full parallax:** square hogels (spherical lens instead of crossed cylinders) and an X-Y stage.
  The image then changes when you tilt up and down too. At 0.4 mm that is ~23,000 hogels for the
  reference size, so CW printing takes hours. Commercial printers use pulsed lasers for this.
- **Larger formats:** a longer stage and a 4x5" kinematic holder; tile larger pieces.
- **Live holographic video:** a phase SLM recomputing the hologram 60 times a second. Real, but
  today it is ~1-2 cm with a few degrees of viewing angle, far below the reference. It stays an
  R&D note, not part of this build.

## Sources (checked Dec 2026)

- Direct-write digital holography printer design and research: [arXiv 0902.0551](https://arxiv.org/pdf/0902.0551)
- Compact full-colour holographic printer (400 µm hogels, green prototype at 0.23 cm²/s): [SPIE Newsroom](https://amp.spie.org/news/4746-toward-a-compact-full-color-holographic-printer)
- LitiHolo 3DHP desktop one-step printer (23 views/hogel, 1 mm hogels, $5,449.99 Full Pro Pack): [litiholo.com](https://litiholo.com/3d-hologram-printer.html)
- TEA pseudo-colour: [HoloWiki](https://holowiki.org/wiki/Triethanolimining)

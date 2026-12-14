# Animated holograms: getting motion, loops, and video out of the rig

This picks up where [roadmap-h2-reflection-video.md](roadmap-h2-reflection-video.md) stopped. That
doc chose the **holographic stereogram** as the video path. This one turns it into a build plan,
adds two cheaper and faster ways to get motion, adds the live-video research track, and gives an
animation pipeline from Blender / After Effects to frames the printer can expose.

Everything here reuses the Phase 2 table, laser, shutter, and chemistry from the H1 build. Nothing
replaces it.

## The one idea to hold on to

A finished hologram is a still object. It shows motion in one of three ways:

1. **Viewing position becomes time.** Different strips of the hologram hold different frames.
   Walking past (or turning the plate, or spinning a cylinder) plays them. This is the stereogram
   family, and it is how almost every "moving hologram" you have seen works.
2. **Light switching becomes time.** Several holograms are stacked in the same emulsion, each
   recorded with the reference beam at a different angle. Switching which light is on swaps the
   frame, with the viewer standing still. This is a real holographic GIF, but only a few frames long.
3. **The hologram is recomputed every frame.** A phase spatial light modulator (SLM) is a tiny
   screen that bends laser light into a computed wavefront, 60 times a second. That is true
   holographic video, but small and expensive.

For an animator, the important part is #1: **in a stereogram, the camera track and the timeline
are the same axis.** Frame 40 is both "40% of the way through the animation" and "the view from
40% of the way along the hologram." You design for that, the same way you design for a zoetrope.

## Options at a glance

| # | Method | What you get | True hologram? | Frames | Extra cost on top of Phase 2 | Difficulty | Time to first result |
|---|---|---|---|---|---|---|---|
| A | **Angle-multiplexed "holo-GIF"** | A real object (the gearbox) that changes pose as lights switch, looping | Yes | 2-5 | ~$60-200 | Low | 1-3 weekends |
| B | **Two-step HPO stereogram printer** (flat, H1 → rainbow or reflection H2) | Walk past a white-light hologram and a 3D animation plays | Yes | 60-300 | ~$200-500 | Medium | 1-3 months |
| C | **One-step hogel printer** (direct reflection, no H2) | Same as B, white-light, in one step | Yes | 20-50 views per hogel | DIY ~$400-900, or buy LitiHolo 3DHP | High DIY / low bought | 2-6 months DIY |
| D | **Cylindrical multiplex ("Cross" / integral)** | 360° moving hologram wrapped round a clear bulb | Yes | ~360-1,080 | ~$300-800 | Medium-high | After B works |
| E | **SLM computer-generated holography** | Live holographic video, ~1-2 cm image, narrow view | Yes | Real-time | ~$1,500 (hacked/used) to $10,000+ | High (R&D) | Months |
| F | Light-field preview (Looking Glass) | Glasses-free 3D video for previewing your frame sets | No | Live | $199-299 (Go), $3,000 (16") | Low | Same day |
| G | Pepper's ghost / LED fan / phone pyramid | 2D video that looks like it floats | No | Live | $30-300 | Low | Same day |

**Recommendation:** do A first (it is a weekend on the table you already planned, and the first
motion you get is a real hologram of a real object), then build B. Treat C, D, and E as later
tracks. Use F as a preview screen for B's frame sets, since it takes the same renders.

---

## A. Angle-multiplexed holo-GIF (do this first)

### How it works
Silver halide and photopolymer emulsions are thick enough to be **Bragg selective**: a hologram
recorded with the reference at one angle mostly goes dark when lit from a noticeably different
angle. So you can record several holograms on one plate, one per reference angle, and pick which
one plays by choosing where the replay light comes from.

### Recording (on the H1 table)
1. Set up the normal H1 transmission layout ([procedure-h1-transmission.md](procedure-h1-transmission.md)).
2. Put the **reference mirror on a rotation mount** with hard stops (a lazy-susan bearing with
   two pins works) so you can move it to 2-5 repeatable positions. Keep at least **10-15°**
   between positions to keep frames from bleeding into each other.
3. Exposure *n*: pose the object (turn a gear, open a hinge, move a part 2-5 mm), move the
   reference mirror to position *n*, wait for the table to settle (same settle time as a single
   H1, 2+ minutes), expose.
4. **Exposure dose:** start each frame at about `1/N` of your single-exposure dose (N = number
   of frames), then tune. Later frames often need slightly more because the first exposures have
   used up some of the emulsion's range. Shoot a test strip per frame count.
5. Develop and bleach as normal. Expect each frame to be dimmer than a single H1, roughly in
   proportion to `1/N²`. That is why 3-4 frames is the practical limit for a bright result.

### Replay as a GIF
- One cheap **520 nm laser diode module per frame** (~$10-30 each), each with a small negative
  lens to spread the beam over the plate, mounted at the recorded reference angles.
- Replay light does **not** need long coherence. Multi-mode diodes are fine here. A 520 vs 532 nm
  mismatch shifts the image slightly; fine for a display piece. For a perfect match, use the
  recording laser with a servo-flipped mirror per angle.
- An Arduino turns the diodes on in sequence: 4-12 fps reads as a loop; 1-2 fps reads as a
  slideshow. Ease in and out by fading with PWM between frames.
- Keep the replay diodes below eye height and terminated. They are Class 3R/3B before the lens.

### What to animate
Small, mechanical, readable motion: a gear tooth advancing, a lid opening in 3 steps, a part
exploding outward a few mm per frame. The object must be **perfectly still during each
exposure**, so anything posed should be clamped or glued. Clay and soft materials creep.

### Variant: viewing-angle zones (no extra lights)
Instead of moving the reference, mask the plate so frame 1 is exposed through the left third,
frame 2 through the middle, frame 3 through the right. Tilting or walking past then plays it.
This is a three-strip stereogram and a cheap rehearsal for option B.

---

## B. Two-step horizontal-parallax stereogram printer (the main build)

### How it works
1. **Frames.** Render N views of an animated scene with the camera stepping along a straight track
   (or record a turntable video). Frame *i* = camera position *i* = moment *i* in time.
2. **H1 master ("slit master").** Each frame is shown on an LCD lit by the laser through a
   ground-glass diffuser. The LCD image is the "object". A narrow vertical slit in front of the H1
   plate lets that frame expose only strip *i*. Step the slit, show the next frame, expose again.
   After N exposures the H1 is a row of N thin holograms side by side.
3. **H2 transfer.** Light the H1 with the conjugate reference so it projects all the frames back
   into space at once, and record a rainbow (Benton) or reflection H2 there
   ([roadmap-h2-reflection-video.md](roadmap-h2-reflection-video.md)). The row of slits on the H1
   becomes a row of viewing windows in front of the H2.
4. **Viewing.** Each eye looks through a different window, so it sees a different frame. The two
   eyes see two views a little apart, which is stereo depth. Moving sideways scrolls through the
   frames, which is the animation.

Diagram: [stereogram printer layout](../diagrams/stereogram-printer-layout.svg).

### Hardware (on top of the Phase 2 kit)

| Part | Spec | Price | Note |
|---|---|---|---|
| Frame display | 5.5-6" 2K **monochrome** LCD + HDMI driver board (sold for DIY resin printers), or any small HDMI LCD with backlight removed | ~$40-120 | Mono panels have no colour filter, so they pass several times more laser light. Rotate the laser polarization to match the LCD's rear polarizer |
| Diffuser | Ground glass or 1500-grit sanded glass, right behind the LCD | ~$10-30 | Turns the LCD into a diffuse object, so every point of the frame reaches the whole slit |
| Object-beam expander | Plano-concave lens, or the spare spatial filter | ~$20-60 | Fill the LCD evenly |
| Slit mask | Two razor blades or black-anodised shim on a carrier, 1-3 mm gap | ~$5 | Must sit ~1-3 mm in front of the plate and **must not touch it** |
| Linear stage | NEMA 17 stepper + T8 lead screw + rail (3D-printer parts), 300 mm travel | ~$40-80 | Mount it on its own heavy post in the sand, not on the plate holder |
| Controller | Arduino Nano/Uno + A4988 or TMC2209 driver + the existing servo shutter | ~$20-30 | Sketch in [tools/printer](../tools/printer/) |
| Laptop | Shows frame *i* full-screen on the LCD and talks to the Arduino over USB | have | Host script in [tools/printer](../tools/printer/) |
| Plate | VRP-M 180x240 mm (strip region 240 mm) or Bayfol HX for the H1 | see [bom.md](bom.md) | |
| **Total extra** | | **~$150-350** + film | Add ~$100-200 for a longer H2 table and collimating mirror or lens |

### Printing cycle (automated)
```
for i in 0..N-1:
    show frame i on the LCD
    move slit to strip i                 # stepper
    wait settle time (5-15 s)            # sandbox stops ringing
    open shutter for t_exposure          # servo
```
The stepper moves only the light slit mask, never the plate, so settle times stay short. With
120 frames at ~10 s per cycle a print takes ~20-30 minutes. Keep the room still and the laser
warmed up (30-60 minutes) for the whole run, or the late strips will come out dimmer.

### Geometry you have to match
Use the same viewing angle on the camera side and on the printer side, or the depth comes out
squashed or stretched:

```
camera track length / camera distance to the zero-parallax plane
    = slit travel on the H1 / distance from LCD-diffuser to H1
```

Worked example: H1 strip region 240 mm, slit pitch 2 mm, H1 300 mm from the diffuser.
- Frames: 240 / 2 = **120 frames**.
- Viewing angle: 2 · atan(120 / 300) ≈ **44°**.
- Blender: camera 3.0 m from the zero-parallax plane, track 2.4 m long, 120 frames. (Any pair with
  the same ratio works; it's the angle that has to match.)
- The LCD image of the zero-parallax plane should be the size you want the hologram image to be,
  so frame the render to that physical width.

### Depth budget
Rainbow and reflection H2s blur with distance from the plate in white light. Keep the subject
within about **±3-5 cm of the zero-parallax plane** for a 4x5 / 8x10 piece. Put the hero motion
at the plane; it will be sharpest there.

### Starter build order
1. Static test, no animation: 30 frames of a still turntable object. Proves geometry and exposure.
2. Same set, 120 frames: checks stepper repeatability and settle time.
3. First animation: 120 frames of a short loop (see "Designing animation for a stereogram").
4. Transfer to a rainbow H2; then try a reflection H2 when the table is longer.

---

## C. One-step hogel printer (direct white-light reflection)

Instead of an H1 and an H2, every small square ("hogel", ~0.5-1 mm) of the final plate is exposed
directly, from the opposite side to the reference, so it is a white-light reflection hologram
straight off the printer. Each hogel's LCD image is focused to a point on the plate by a lens and
holds the **directions** of light leaving that point, not a picture of the scene. That means the
renders need re-slicing: column *k* of hogel *j*'s image comes from pixel column *j* of view *k*.
[`tools/stereogram_frames.py hogel`](../tools/stereogram_frames.py) does that transposition for
horizontal-parallax strip hogels.

- **Pros:** no H2 transfer, white-light result in one step, the print size isn't limited by a
  transfer lens or mirror.
- **Cons:** a 2D X-Y stage instead of 1D, thousands of exposures (100 x 127 hogels on a 4x5 at
  1 mm is ~12,700), a short-focus lens that has to stay aligned, and much more sensitivity to
  table settle time. Pulsed lasers are what commercial printers use for this reason.
- **Buy instead:** the LitiHolo 3DHP desktop printer does exactly this on self-developing film:
  4"x5", 23 views per hogel, 1 mm hogels (0.5 mm with upgrade), 45° field of view, red laser.
  The Full Pro Pack is listed at $5,449.99 (Dec 2026, reservations for batch 3). Its input is
  camera pan-around footage or 3D renders, so the pipeline below feeds it too.
- **Recommendation:** build B first. Build C only after B works and you want white-light prints
  without the H2 step.

---

## D. Cylindrical multiplex (Cross-type, 360°)

Lloyd Cross's integral holograms (1970s) are the classic "moving hologram": a curved film strip
that you walk around, or that spins, lit by a single clear bulb below it, showing a few seconds
of motion. Each movie frame is squeezed by a long cylindrical lens into a ~1 mm vertical strip
with the reference coming from above. The source was film of a subject on a turntable, roughly
3 frames per degree, so about 1,080 frames for a full turn.

- **Build:** the printer from B, plus a cylindrical lens (or acrylic rod) the height of the strip
  and a film transport that advances a roll of film one strip per frame. The H1/H2 split goes away:
  it is a one-step, white-light, rainbow-type print.
- **Viewing:** curl the film round a clear filament bulb directly below the centre. The vertical
  filament acts as the slit, which is why it works in white light.
- **Why later:** film transport, long exposures (hundreds of strips), and roll film stock are the
  hard parts. Do it after B is reliable. It is the most spectacular result on this list.

---

## E. Live holographic video on a phase SLM (R&D track)

### How it works
A phase-only LCoS SLM shows a computed phase pattern. Laser light reflecting off it forms the
wavefront of a 3D scene. Change the pattern 60 times a second and you have real holographic video.

### Limits, so expectations are right
- **Viewing angle** comes from pixel pitch: about λ / pitch. At 532 nm, an 8 µm pixel gives ~4°
  total and a 3.7 µm pixel ~8°. One eye at a time, or a small image viewed through a lens.
- **Image size** is about the SLM's size, ~1-2 cm, unless you magnify it (which narrows the angle
  further).
- **Compute:** a GPU is needed for anything above simple scenes. Algorithms in order of
  difficulty: Gerchberg-Saxton for 2D images, layer-based CGH from RGB + depth renders, point-cloud
  CGH, then neural CGH (open research code from Stanford and MIT).

### Hardware routes
| Route | Cost | Note |
|---|---|---|
| Hacked LCoS projector | ~$100-300 + time | Gives binary (0/π) phase at best, safety interlocks to defeat, model-specific. Holography Forum users report it works for basic experiments but is unwieldy |
| Used research SLM (Holoeye, Hamamatsu, Meadowlark, Thorlabs Exulus) | ~$1,000-5,000 used | Watch eBay and lab surplus. Check the driver software runs on a current OS |
| New research SLM | ~€10,000-20,000 | Quote only. Holoeye has cut GAEA-2 (4K, 3.74 µm) pricing; ask LASER COMPONENTS for a quote |

Optics: the Phase 2 laser, a spatial filter and collimator, the SLM, a 4f relay with a block at
the Fourier plane to remove the zero order, and a viewing lens. Fits on the sandbox.

### Pipeline
Blender renders an RGB pass and a Z-depth pass per frame → slice into 8-32 depth layers → a
layer-based CGH computes one phase pattern per frame → the laptop plays them full-screen on the
SLM at 60 Hz. Monochrome at 532 nm, unless you build three channels.

### Recommendation
Worth it as a research track once the film work is solid and a used SLM turns up. Not the way to
get a first animation.

---

## F/G. Look-alikes, used honestly

- **Looking Glass (light-field display):** glasses-free 3D with real parallax, not a hologram. The
  Go is listed from $199 (regular $299) and the 16" at $3,000 (sale) in Dec 2026. Its "quilt"
  format is a grid of views, exactly what you render for a stereogram, so it is the best preview
  screen for B: check depth, motion, and the eye-span rule before burning a plate.
  `tools/stereogram_frames.py quilt` builds a quilt from your frames.
- **Pepper's ghost, LED fans, phone pyramids:** 2D video that appears to float. Useful for
  showing the animation next to the real hologram at a show, but call them illusions, not holograms.

---

## Designing animation for a stereogram

These are the rules that decide whether the result reads as clean 3D motion or as mush.

1. **Time and viewpoint are one axis.** Key the animation and the camera track on the same
   timeline, frames 1 to N. Render frame *i* = exposure *i*.
2. **Each eye sees a different moment.** With 65 mm between the eyes and a 2 mm slit pitch, the
   eyes are ~32 frames apart. Anything that moves a lot in 32 frames shows up as a doubled or
   smeared object, because each eye disagrees on where it is. Rule of thumb: over any 30-frame
   window, a moving part should move less than about its own thickness. Slow, eased motion; holds
   between moves.
3. **Your loop length is the plate width.** 120 frames over 240 mm is one walk-past. Plan in
   "beats" of ~30 frames: hold, move, hold, move. Ping-pong loops (forward then backward) look
   natural, because the viewer walks back too.
4. **Use parallel cameras with lens shift, not toe-in.** Toed-in cameras cause keystone
   distortion that turns into vertical disparity. In Blender: camera moves along X, points
   straight ahead, and `shift_x` keeps the zero-parallax plane centred.
   [`tools/blender_stereogram_camera.py`](../tools/blender_stereogram_camera.py) sets this up.
5. **Keep depth shallow.** ±3-5 cm of real depth around the zero-parallax plane (see the depth
   budget above). Put the motion near the plane.
6. **Render for exposure, not for screen.**
   - Monochrome: the colour comes from the H2, not the render. Render luminance.
   - Black background: black on the LCD is no exposure, which saves the emulsion's range for the
     subject. Big bright areas wash out neighbouring detail.
   - No depth of field, no lens distortion, no vignette. Motion blur is fine and smooths fast moves.
   - The LCD's light-to-exposure curve isn't linear. Use the `--gamma` option and calibrate with a
     grey ramp print.
7. **Turntable video works too.** Film a real object on a slowly turning turntable with a locked-off
   camera. One rotation over 120 frames gives a 120-frame stereogram. Move something in the scene
   while it turns and you get motion as well.

## Pipeline: animation tools → printable frames

```
Blender / Cinema 4D / AE 3D camera
  │  camera on a straight track (or orbit), parallel + lens shift, keyed with the animation
  ▼
N frames, PNG, black background            (or: ffmpeg -i turntable.mp4 frames/%04d.png)
  │
  ├─ tools/stereogram_frames.py quilt   → Looking Glass quilt / contact sheet: preview depth + motion
  │
  ├─ tools/stereogram_frames.py slit    → exposure_0000.png… + manifest.csv  (option B, H1 master)
  │       resample to the slit count, grayscale, gamma, fit to LCD, mirror, ping-pong
  │
  └─ tools/stereogram_frames.py hogel   → hogel_0000.png…  (option C, one-step)
          transposes views into per-hogel direction images
  ▼
tools/printer/run_print.py  → shows each exposure on the LCD and drives slit + shutter over USB
```

A GIF works as input directly (`frames/loop.gif`), which is handy for testing with existing
animation. From After Effects, export a PNG sequence from a comp whose 3D camera is on a straight
track (animate position X only, point of interest off, and use an offset/shift effect to keep the
zero-parallax plane centred), or render in Blender for exact lens shift.

## Costs and difficulty summary

| Path | Extra hardware | Film per test | Skill gate | When |
|---|---|---|---|---|
| A. Holo-GIF | $60-200 | 1 plate | A clean single H1 | Right after the first good H1 |
| B. Stereogram printer + rainbow H2 | $150-350 + $100-200 table/H2 optics | 1 H1 + 1-2 H2 | Clean H1 + working H2 | Phase 3 |
| C. One-step hogel printer | $400-900 DIY / $5,450 bought | 1 plate | B working, X-Y stage, lens alignment | Phase 4 |
| D. Cylindrical multiplex | $300-800 | Roll film | B working, film transport | Phase 4 |
| E. SLM live CGH | $1,500-20,000 | none | Optics + GPU code | Parallel R&D |
| F. Looking Glass preview | $199-3,000 | none | none | Any time, useful for B |

## Sources (checked Dec 2026)
- LitiHolo 3D Hologram Printer specs and price: [litiholo.com/3d-hologram-printer.html](https://litiholo.com/3d-hologram-printer.html); review: [Hackaday, 2021](https://hackaday.com/2021/03/12/a-different-kind-of-3d-printer-desktop-holograms/)
- Looking Glass prices: [checkout.lookingglassfactory.com](https://checkout.lookingglassfactory.com/)
- Lloyd Cross and the integral hologram: [Wikipedia](https://en.wikipedia.org/wiki/Lloyd_Cross); strip-multiplex printing patents [US4206965](https://patents.google.com/patent/US4206965), [US4411489](https://patents.google.com/patent/US4411489)
- Hacked projector SLMs vs research SLMs: [Holography Forum thread](https://www.holographyforum.org/forum/viewtopic.php?p=68877)
- Holoeye GAEA-2 price cut: [LASER COMPONENTS](https://lasercomponents.com/us/photonics-portal/news/gaea-price-reduction)
- Light-field rendering for stereograms: [USC ICT, geometry-corrected light field rendering](https://vgl.ict.usc.edu/Research/LightField/)

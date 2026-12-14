# Roadmap: H2, reflection, and video

## Next after the first H1

### H2 transfer (white-light viewable)
The H1 master in the reference image only works under laser light. Professional display holograms
are **H2 copies** made from the H1:
1. Light the H1 with the *conjugate* reference (from the other side), so it projects a real image
   of the part in space.
2. Put a new plate where that real image forms (image-plane), add a fresh reference beam.
3. **Rainbow (Benton) transfer:** mask the H1 down to a horizontal slit. The H2 then replays in
   white light (spotlight or sunlight) with rainbow colours and horizontal parallax.
4. **Reflection transfer:** reference from the opposite side of the H2. Replays in white light from
   the front, in a single colour; looks like a lit object sitting in a frame.

H2 needs a collimated or long-throw reference and roughly 2x the table length, so plan the
sandbox at 120 x 80 cm or larger if H2 is the goal.

### Single-beam Denisyuk reflection (easy win)
Laser expands straight through the plate onto an object right behind it. White-light viewable,
no splitter, very forgiving. A good Phase 1 warm-up and a nice gift-able output.

## Video and motion: what's real

| Path | True hologram? | Moving / video? | DIY feasibility | Fit for this project |
|---|---|---|---|---|
| **Holographic stereogram** (multiplex / "Cross" / HPO stereogram) | Yes, physical hologram | Yes: frames from a recorded video or CG render play as you move your head or walk around it | **High**. Same table + an LCD/projector + slit mask | **Best next step** |
| **Computer-generated holography on an SLM** | Yes, real wavefronts | Yes, real-time | Medium-hard. Phase-only LCOS SLM + laser + GPU; image ~1-2 cm, narrow viewing angle | R&D side project |
| **Digital holography capture** (record fringes on a bare camera sensor, reconstruct in software) | Yes, captured as data | Yes, at sensor frame rate | Medium. Bare CMOS sensor + this laser + FFT code | Great for "capture true 3D" as data |
| Light-field / volumetric display (e.g. lenticular light-field monitors, swept-volume) | No | Yes | Buy, or hard build | Display target for captured 3D data |
| Pepper's ghost / phone pyramid / fan "holograms" | No (2D images) | Yes | Easy | Not true 3D. Avoid calling it a hologram |

### Recommended video path: holographic stereogram printer
The full build plan, a faster first step (angle-multiplexed holo-GIFs), and the animation
pipeline are in [animated-holograms.md](animated-holograms.md).

1. **Source:** a recorded video of a slowly rotating object (turntable + camera), or a 3D
   animation rendered as 60-300 frames from a camera on a track or orbit. This is a natural fit
   for an animation pipeline.
2. **Printer:** each frame is shown on an LCD (or a projector's LCD) lit by the laser. A narrow
   vertical slit in front of the plate exposes one strip per frame. Shift the slit, show the next
   frame, repeat. A stepper-driven slit + Arduino + a laptop showing frames.
3. **Result:** one physical hologram where walking past it plays the animation in 3D. A
   cylindrical version (film around a lamp) gives a 360° "moving" hologram.
4. **Upgrade:** make the stereogram an H1, then transfer to a rainbow or reflection H2 for
   white-light viewing.

### Stretch: live holographic video
A small phase-only SLM (about 1920x1080, 4-8 µm pixels) with the 532 nm laser, a 4f relay, and a
GPU computing holograms from depth video (point-cloud or layer-based CGH). It gives genuine
moving holographic images, but small. Treat it as a research track once the film work is solid.

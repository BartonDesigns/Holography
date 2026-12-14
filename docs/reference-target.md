# The reference target

This is the hologram the whole rig is built to match, and then to animate.

## What the reference shows

The reference is a short phone video of a polished metal lighter with a hologram on its front
face. The hologram shows the top of a beer can: the rim and the lid sit about 1-2 cm *behind* the
metal surface, and the printed label (lettering, stripes, a logo) wraps round the can below them.
This analysis was made from stills taken from the video, so motion and timing were not studied.

What the stills show:

| Observation | What it tells us |
|---|---|
| It replays under one ordinary overhead lamp, with no laser | **White-light reflection hologram** (volume / Lippmann / Denisyuk type), not a laser-lit transmission hologram |
| The can rim moves against the face of the lighter as it tilts, and the rim sits behind the surface | Real parallax and depth: a true hologram, not print, foil or lenticular |
| Body in olive-gold and green, lettering in red, dark stripes stay dark | **Multi-colour.** Two colours (red and green, which mix to gold) explain almost the whole palette. It is not a single-colour rainbow hologram |
| The colours shift slightly, then the image fades out, at steep tilt | Bragg selectivity of a thick reflection hologram. The usable viewing cone is roughly ±20-30° |
| Very little speckle or haze, deep blacks around the image | Fine-grain, low-noise emulsion, a black backing behind it, and a clear protective layer |
| Small: about 35 x 55 mm, shallow depth | Shallow scenes stay sharp in white light. Small pieces are fast to print |

Commercial pieces like this are most likely full-colour photopolymer Lippmann holograms of the
kind Dai Nippon Printing makes ([DNP](https://www.dnp.co.jp/eng/features/vol03/index.html)).
That is an inference from the look, not something confirmed.

## Why it looks so good

Fidelity in a white-light reflection hologram comes from five things. The rig is designed around
each of them.

1. **Shallow depth.** A white lamp is a broad, multi-colour source, so image points blur in
   proportion to their distance from the hologram surface. Everything here lives within ~±15 mm
   of the surface, which is why it stays crisp.
2. **A small, bright light.** One spotlight, LED or sun, ideally 30-45° above the viewer. A broad
   ceiling panel smears the image.
3. **A clean, bright emulsion.** Ultra-fine-grain silver halide or photopolymer, processed for
   high diffraction efficiency and low scatter.
4. **Controlled colour.** Each colour is recorded so that it replays at a chosen wavelength, from
   more than one laser or by swelling the emulsion between exposures.
5. **Finishing.** A black backing (paint or black film), lamination or a clear coat, and a rigid,
   flat mount.

## Fidelity targets for this rig

| Spec | Still piece | Animated piece |
|---|---|---|
| Type | White-light reflection, recorded directly from a real object (Denisyuk) | White-light reflection holographic stereogram, printed one hogel at a time (one step, no H2) |
| Size | 50 x 75 mm first, up to 100 x 125 mm (4x5") | Same |
| Depth | ±15 mm around the surface | ±10-20 mm around the surface |
| Colour | Green, then red + green (gold palette), then full RGB | Same |
| Sharpness | Analog: no pixel structure | Hogel pitch 0.3-0.5 mm, so no visible grid at hand-held distance |
| Viewing cone | ±25° | 40-60° total, 60-120 views across it |
| Motion | none | 1-4 s of animation played by tilting or walking past (HPO), or by turning the piece |
| Lighting | One point source, ~45° above | Same |

## The end goal

**High-fidelity animated holograms:** a piece the size of the reference, in the same colours and
with the same crispness, that plays a short 3D animation as you tilt it. The way commercial
studios make exactly this is a **direct-write (one-step) reflection hologram printer**. The
build is in [animated-reflection-printer.md](animated-reflection-printer.md). The still
Denisyuk piece in [procedure-still-reflection.md](procedure-still-reflection.md) uses the same
lasers, plates, chemistry and finishing, and is how you calibrate colour and exposure before
you print.

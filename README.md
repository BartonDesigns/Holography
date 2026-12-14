# DIY Holography Rig

A self-built rig for **high-fidelity, white-light, colour reflection holograms**, still and
animated. These are true 3D holograms with real depth and parallax, viewed under one ordinary
lamp, no laser needed.

## North-star reference

The target is a small hologram on the polished face of a metal lighter: the top of a beer can
sitting 1-2 cm *behind* the surface, in red, gold, olive and green, crisp and bright under a single
overhead lamp, fading out at steep angles. It is a white-light colour reflection hologram
(Lippmann/Denisyuk type). Full analysis: [docs/reference-target.md](docs/reference-target.md).

**The end goal is that fidelity, animated:** a reference-sized piece that plays a short 3D
animation as you tilt it. That is made with a one-step reflection hologram printer.

| What makes the look | How the rig delivers it | Doc |
|---|---|---|
| Reflection (volume) hologram, white-light viewable | Denisyuk recording for stills; reference beam from the viewer's side in the printer | [procedure-still-reflection.md](docs/procedure-still-reflection.md) |
| Real depth and parallax, kept shallow so it stays crisp | ±15 mm depth budget; fine hogels (0.3-0.5 mm) | [reference-target.md](docs/reference-target.md) |
| Red + green palette (gold, olive, red type) | Two lasers on stacked plates, or one red laser with TEA pseudo-colour; RGB later | [color.md](docs/color.md) |
| Low noise, deep blacks | Ultra-fine-grain plates, spatial filtering, black backing, lamination | [recording-media-and-processing.md](docs/recording-media-and-processing.md) |
| Motion | Each viewing angle is a frame: views from Blender/AE printed hogel by hogel | [animated-reflection-printer.md](docs/animated-reflection-printer.md) |

## Docs

1. [Reference target](docs/reference-target.md): what the reference is and the fidelity specs
2. [Build plan](docs/build-plan.md): stages (green → reference palette → full colour), decisions, milestones
3. [Animated reflection printer](docs/animated-reflection-printer.md): **the main build**
4. [Still reflection procedure](docs/procedure-still-reflection.md): Denisyuk, exposure, processing, finishing
5. [Colour](docs/color.md): TEA pseudo-colour, stacked plates, RGB
6. [Optical setup](docs/optical-setup.md): table, lasers, optics, stability and coherence tests
7. [Recording media and processing](docs/recording-media-and-processing.md)
8. [Bill of materials](docs/bom.md): prices checked Dec 2026
9. [Safety](docs/safety.md)

Diagrams: [Denisyuk layout](diagrams/denisyuk-layout.svg) · [reflection hogel printer](diagrams/reflection-hogel-printer.svg)

Tools: [`tools/`](tools/) turns renders or footage into per-hogel images (one pass per colour
channel), sets up a Blender camera matched to the printer, and drives the stage and shutter.

The earlier transmission-hologram plan is kept in [docs/archive/](docs/archive/) for reference.

## Status

Planning. No hardware purchased yet.

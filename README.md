# DIY Holography Kit

An affordable, high-quality, self-built holography rig that records **true 3D** (real wavefront
reconstruction, full parallax, real depth) on film and glass, and later grows toward showing
**recorded motion / video** in holographic form.

## North-star reference

The first target output is a **green 532 nm H1 laser transmission master**: a large sheet of
holographic film that, when lit by a green laser from the original reference angle, reconstructs
a floating, fully dimensional image of a machined part (in the reference, a worm-gearbox housing
roughly 10-15 cm across, on film around 30 x 40 cm).

What makes that image possible, and therefore what this kit must deliver:

| Requirement | Why | Where it's covered |
|---|---|---|
| A laser with long coherence (single longitudinal mode) | Object depth of ~10 cm needs coherence well beyond that | [optical-setup.md](docs/optical-setup.md) |
| A vibration-isolated table | Fringes are ~0.5 µm apart; motion of 1/4 wavelength ruins the exposure | [optical-setup.md](docs/optical-setup.md) |
| High-resolution emulsion (>3000 lines/mm) | Records the interference pattern | [recording-media-and-processing.md](docs/recording-media-and-processing.md) |
| Transmission geometry (reference and object beams on the same side) | That is what an H1 transmission master is | [procedure-h1-transmission.md](docs/procedure-h1-transmission.md) |
| Develop + bleach chemistry | Turns the latent fringes into a bright phase hologram | [recording-media-and-processing.md](docs/recording-media-and-processing.md) |

## Docs

1. [Build plan and phases](docs/build-plan.md): start here
2. [Optical setup](docs/optical-setup.md): laser, table, optics, layout, coherence test
3. [Recording media and processing](docs/recording-media-and-processing.md): film/plates, chemistry, darkroom
4. [Bill of materials](docs/bom.md): parts, prices (checked Dec 2026), sources
5. [Procedure: H1 transmission master](docs/procedure-h1-transmission.md): step by step
6. [Safety](docs/safety.md): lasers and chemistry
7. [Roadmap: H2, reflection, and video](docs/roadmap-h2-reflection-video.md)
8. [Animated holograms: holo-GIFs, stereogram printer, SLM video](docs/animated-holograms.md)

Diagrams: [H1 transmission table layout](diagrams/h1-transmission-layout.svg) · [stereogram printer layout](diagrams/stereogram-printer-layout.svg)

Tools: [`tools/`](tools/) turns an animation (frames or a GIF) into printable stereogram exposures, sets up a Blender stereogram camera, and drives the slit printer.

## Status

Planning. No hardware purchased yet.

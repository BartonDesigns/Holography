# Build plan

The target is the reference in [reference-target.md](reference-target.md): a small, crisp,
multi-colour **white-light reflection hologram**, and then the same thing **animated**. There are
no warm-up phases in this plan. Every stage produces work at the reference's quality, in one
more colour than the stage before.

## One rig, two outputs

| Output | How it is made | Doc |
|---|---|---|
| **Still** piece of a real object | Single-beam Denisyuk: the laser passes through the plate and lights an object right behind it | [procedure-still-reflection.md](procedure-still-reflection.md) |
| **Animated** piece from renders or footage | One-step reflection hogel printer: each 0.3-0.5 mm strip of the plate is exposed with its own computed image | [animated-reflection-printer.md](animated-reflection-printer.md) |

Both use the same lasers, the same table, the same plates and chemistry, and the same colour
methods ([color.md](color.md)). The still piece is how you dial in exposure, processing and
colour on a single plate. The printer then reuses those numbers hogel by hogel.

## Stages

| Stage | Output | Lasers | Media | Approx. spend |
|---|---|---|---|---|
| **1. Green, still and animated** | 50x75 mm to 4x5" green reflection pieces: a Denisyuk still, then a printed animation | 532 nm single-longitudinal-mode (SLM) DPSS, 50-100 mW | VRP-M plates (silver halide) or Bayfol HX (photopolymer) | ~$2,300-5,500 incl. laser, table, printer |
| **2. The reference palette** | Red + green pieces that replay red, gold, olive and green, like the reference | Add a red single-frequency laser (633-640 nm), **or** one laser plus TEA pseudo-colour | Panchromatic plate, or a red plate laminated over a green plate | +$400-2,000 |
| **3. Full colour and scale** | RGB animated pieces, larger formats, optional full-parallax hogels | Add a 457 nm SLM laser | Panchromatic silver halide or RGB photopolymer | +$2,000-5,000 (quote-driven) |

Red and green mix to gold, so **stage 2 already matches the reference's palette**. Blue is only
needed for whites, skies and cool tones.

## Key decisions

### Laser
- **532 nm SLM DPSS** is the core. Spec: single longitudinal mode, coherence length ≥ 30 cm
  (Denisyuk needs only ~2x the object depth, but the printer's beam paths need slack), linear
  polarization > 100:1, TEM00. Routes: a new CNI MSL-series (quote; budget > $1,300), or a used
  **Coherent Compass 315M** (~$250 bare head to ~$1,500 with supply). Insist on "SLM" in writing.
  A low-noise multi-mode laser (for example CNI MGL) is not good enough.
- **Red for stage 2:** a single-frequency 633-640 nm source. Options are a stabilized HeNe (cheap
  used, but low power: fine for small prints, slow for 4x5"), a volume-grating-stabilized diode
  module, or a CNI single-mode red. Test coherence before buying film.
- **Blue for stage 3:** a 457 nm SLM DPSS (CNI MSL-FN-457 class, quote only). It is the most
  expensive laser in the plan, so it comes last.
- Cheap laser pointers and multi-mode diodes do not work for recording.

### Media
Silver halide gives the brightest, cleanest reflection pieces and is the only media that takes
TEA pseudo-colour. Photopolymer needs no wet chemistry. Supply is tight, so order early and keep
it in the fridge. Full table in [recording-media-and-processing.md](recording-media-and-processing.md).

### Table
A **rigid breadboard on isolators** serves both the Denisyuk setup and the printer, which needs
mounts that come back to the same place every time. A used 60x90 cm steel or aluminium
breadboard on a heavy base, sitting on half-inflated inner tubes, works. A sandbox table can do
the still pieces, but the printer's stage, lens and LCD should sit on one rigid plate. See
[optical-setup.md](optical-setup.md).

### Colour method
Three routes, in order of cost: TEA pseudo-colour with one laser, two lasers on two stacked
plates, and RGB lasers on one panchromatic plate. See [color.md](color.md).

## Milestones and success checks

1. **Rig:** the Michelson fringes on the table hold still for 2x the planned exposure; the 532 nm
   laser passes the coherence test at 30 cm.
2. **Green still:** a 50x75 mm Denisyuk of a shallow, shiny object (coin, badge, can lid, watch
   movement), bright under one LED spot, no haze, black-backed and laminated. Compare it to the
   reference side by side.
3. **Green print:** a 60-view still turntable printed on the hogel printer at 0.5 mm pitch with no
   visible banding.
4. **Green animation:** a 1-2 s loop printed at 0.3-0.5 mm pitch that plays cleanly on tilt.
5. **Reference palette:** a red + green still and then a red + green animation, with red lettering
   and gold-olive body tones like the reference.
6. **Full colour:** an RGB animation at 4x5".

## What "video" means here

A printed hologram plays motion when you tilt it or walk past it: viewing angle becomes time.
That is how every high-fidelity animated hologram is made, and it is the goal of this rig. Live
holographic video (recomputed every frame on a phase SLM) is real but tiny and low-fidelity
today; it stays an R&D note in [animated-reflection-printer.md](animated-reflection-printer.md).
Pepper's ghost, LED fans and phone pyramids are 2D illusions and are out of scope.

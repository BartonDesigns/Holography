# Build plan

## The short version

Build it in three phases, each one producing real holograms, so every dollar buys a skill before
the next dollar is spent.

| Phase | Output | Laser | Media | Approx. spend |
|---|---|---|---|---|
| 0. Learn the physics | 2"x3" holograms, no chemistry | Kit red diode | Self-developing photopolymer (Litiholo) | ~$240 |
| 1. Real H1 on a real table | 4"x5" red transmission H1 of a small part | Red single-mode diode, ~5-50 mW | Red-sensitive silver halide (PFG-01 / Ultimate) | ~$500-900 incl. table + chemistry |
| 2. The reference look | 8"x10" to 12"x16" **green** transmission H1 of a gearbox-sized part | 532 nm single-longitudinal-mode DPSS, 50-100 mW | Green-sensitive silver halide (VRP-M) or Bayfol HX photopolymer | ~$1,000-4,000 incl. laser (used vs new) |

Phase 2 is the reference image. Phases 0-1 are optional if you want to jump, but they are cheap
and they catch the two failure modes that kill most first holograms: vibration and poor coherence.

## Key decisions (and recommendations)

### 1. Laser: the one part not to cheap out on
- **Cheap green laser pointers will not work.** They are multi-longitudinal-mode DPSS, so their
  coherence length is millimetres and unstable. You get black or patchy holograms.
- **Phase 1:** a red single-mode diode module (633-660 nm). Many are coherent to tens of cm when
  run at constant current and steady temperature. ~$40-150. Test it before trusting it
  (see the coherence test in [optical-setup.md](optical-setup.md)).
- **Phase 2 (recommended):** a purpose-built **532 nm SLM DPSS**, e.g. CNI MSL-III-532 /
  MSL-FN-532, 50-100 mW. Get a current quote and insist on *single longitudinal mode* with a
  stated coherence length (>= 1 m is ideal; >= 30 cm is enough for the reference object). For
  scale, one published purchase of CNI's 50 mW *MGL-III* (a low-noise but **not** single-mode
  model, ~0.15 nm linewidth, too short for holography) was ~$1,300 before shipping and import tax,
  so budget more than that for the SLM version. Don't let a seller substitute an MGL for an MSL.
- **Affordable Phase 2 route:** a used **Coherent Compass 315M** (532 nm, single-frequency,
  ~100 mW). Holowiki reports ~$250 for a bare head up to ~$1,500 with a power supply. Test
  coherence before paying full price if you can.
- **Hacker alternative:** an OSRAM PL530 with a 3-loop driver (needs TEC + crystal heater control;
  one builder reports killing four units while tuning it). A good project, but an unreliable schedule.

### 2. Recording media
- Silver halide gives the highest quality and the classic look, but needs a darkroom and
  chemistry. Supply is tight: in Dec 2026 Integraf (US) lists all Slavich stock as out of stock,
  **GEOLA (Lithuania) lists VRP-M plates in stock**, Ultimate Holography (France) U04 film was out of
  stock when checked.
- **Bayfol HX photopolymer** (via GEOLA) needs no wet chemistry, just a UV/white-light cure. It is
  the most convenient route for green, and is worth a test sheet even if you go silver halide.
- Film vs glass: the reference is film, which is cheaper and easier to cut, but must be
  sandwiched flat between glass or held taut, or it moves during exposure.

### 3. Table
A **sandbox table** (box of dry sand on a heavy base, isolated on inner tubes or tennis balls,
optics on PVC pipes pushed into the sand). It costs under $150, works for plates up to 30 x 40 cm,
and is the standard amateur approach. See [optical-setup.md](optical-setup.md).

### 4. Geometry
Split-beam **off-axis transmission**: a reference beam hits the film at ~30-45 degrees, an object
beam lights the part, both from the same side of the film. Single-beam (Denisyuk) reflection
holograms are simpler but are not what the reference shows; they're a good Phase 1 warm-up.

## Milestones and success checks

1. Michelson interferometer on the table shows steady fringes for 60 s after a 2-minute settle.
2. Coherence test passes at the path-length difference you plan to use.
3. Phase 1: a red 4"x5" H1 of a small metal part (coin, watch movement, small gear) that shows
   clear parallax and depth.
4. Phase 2: a green 8"x10" H1 of a gearbox-sized part, viewed with the same laser at the same
   reference angle. Matches the reference in kind.
5. Stretch: a 12"x16" H1, then an H2 transfer (white-light viewable, see the roadmap).

## What "show video" can realistically mean

A single static hologram cannot play video. There are three honest paths, ordered by
feasibility. Details are in [roadmap-h2-reflection-video.md](roadmap-h2-reflection-video.md).

1. **Holographic stereogram (recommended):** print dozens to hundreds of frames from a recorded
   video or CG turntable into one hologram. Moving your head plays the motion. Fits an animator's
   pipeline and uses this same table.
2. **Computer-generated holography on a spatial light modulator:** true holographic video, tiny
   (about 1-2 cm, narrow viewing angle). An R&D side project, not a product.
3. **Light-field / volumetric displays:** they show recorded 3D video with parallax, but they
   are not holograms. Pepper's ghost "holograms" and phone pyramids are flat images.

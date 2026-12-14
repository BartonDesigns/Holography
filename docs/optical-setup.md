# Optical setup

The same table, lasers and beam-conditioning optics serve the still Denisyuk setup and the
animated printer.

## 1. Table: rigid breadboard on isolators

Reflection fringes are about λ/2 apart (~0.27 µm at 532 nm), so anything that moves by ~100 nm
during an exposure washes the hologram out. The printer adds a second need: mounts that return to
the same place every time, for thousands of exposures.

| Layer | Spec | Notes |
|---|---|---|
| Floor | Ground floor or slab | Away from HVAC, fridges, washers, foot traffic |
| Isolators | 4-6 half-inflated wheelbarrow inner tubes, or sorbothane pads | The table should rock slowly (~2-3 Hz) when pushed |
| Mass | A 5 cm paver or concrete slab, or two layers of glued 3/4" plywood | Under the breadboard |
| Breadboard | Steel or aluminium, M6 or 1/4-20 tapped, 60 x 90 cm or larger | Used ones are common (eBay, lab surplus, ~$200-600). Everything bolts down |
| Enclosure | Foam board or cardboard skirt and lid | Stops air currents, which matter as much as floor vibration |

Budget alternative for still pieces only: the classic sandbox (dry sand box on inner tubes, optics
on PVC posts). The printer's LCD, lenses, slit and stage must still share one rigid plate set on
the sand.

### Stability test: Michelson interferometer
1. Split the beam with a glass slide, send each half to a small mirror, recombine, and expand onto
   a white card.
2. Walk away, wait 2-5 minutes, then watch from off the table (phone on a tripod). The fringes
   must stay put for at least 2x the exposure. For the printer, also run the stage one step and
   time how long the fringes take to settle: that is your `--settle-ms`.
3. Fix-list for drift: air currents (close the enclosure, HVAC off), loose mounts, laser not
   warmed up (30-60 min for DPSS), people walking.

## 2. Lasers

| Spec | Green (stage 1) | Red (stage 2) | Blue (stage 3) |
|---|---|---|---|
| Wavelength | 532 nm | 633-640 nm | 457 nm |
| Type | DPSS, single longitudinal mode | Stabilized HeNe, VHG-stabilized diode, or SLM DPSS/diode | DPSS, single longitudinal mode |
| Power | 50-100 mW | 20-50 mW (HeNe: whatever you can get, fine for small prints) | 50-100 mW |
| Coherence | ≥ 30 cm | ≥ 30 cm | ≥ 30 cm |
| Polarization | Linear, > 100:1 | Linear | Linear |
| Beam | TEM00 | TEM00 | TEM00 |

- Insist on "single longitudinal mode" and a stated coherence length in writing. Multi-mode
  "low noise" lasers fail.
- Mount each laser on its own heavy block and let it warm up fully before every session.
- Combine colours with dichroic mirrors (longpass at ~500 nm and ~590 nm) before the shared optics.
  Give each laser its own shutter.

### Coherence test (before buying film)
Use the Michelson. Move one mirror back to create a path difference of ~30 cm. Fringe contrast
must stay high and steady as the laser warms up. If it flickers or collapses, the laser is
mode-hopping: fix temperature and current, or return it.

## 3. Optics

| Part | Spec | Used in |
|---|---|---|
| Shutters | Servo flag for long exposures; solenoid or voice-coil (hard-disk actuator) for the printer's 50-200 ms hogel exposures | Both |
| Half-wave plate + polarizing beam splitter | At each wavelength | Printer: lossless, adjustable object/reference ratio |
| Spatial filters | 10-20x objective + 15-25 µm pinhole on an XY mount | Both: removes speckle and dirt rings |
| Front-surface mirrors | 25-50 mm, λ/4 | Both |
| Collimating lens | Long focal length, achromat if using several colours | Printer reference and object arms |
| Cylindrical lenses | See [animated-reflection-printer.md](animated-reflection-printer.md) | Printer |
| Plate holder | Rigid glass-plate clamp (still); kinematic holder on the stage (printer) | Both |
| Photodiode power meter | Any calibrated hobby meter | Both: exposure maths |
| Black flock / card | Matte black | Both: kill stray light |

## 4. Layouts

- **Still (Denisyuk):** laser → shutter → spatial filter → long throw at ~45° from above →
  plate → object. See [procedure-still-reflection.md](procedure-still-reflection.md) and
  [the diagram](../diagrams/denisyuk-layout.svg).
- **Printer:** see [animated-reflection-printer.md](animated-reflection-printer.md) and
  [the diagram](../diagrams/reflection-hogel-printer.svg).

Both reflection layouts put the reference on the **viewer's side** of the plate and the object
light on the **far side**. The reference angle you record at is the angle the display lamp must
come from, so pick it for how the piece will be shown (~45° from above suits a spotlight).

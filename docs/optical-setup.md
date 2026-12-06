# Optical setup

## 1. Vibration-isolated sandbox table

Interference fringes on the film are about λ / (2 sin(θ/2)) apart: under 1 µm for typical angles.
If anything on the table moves by more than ~1/4 of a wavelength (~130 nm at 532 nm) during the
exposure, the fringes smear and the hologram goes dark. The table's whole job is stillness.

### Build (fits plates up to 30 x 40 cm)

| Layer | Spec | Notes |
|---|---|---|
| Floor | Ground floor or concrete slab | Avoid suspended wooden floors; avoid running HVAC, fridges, washers |
| Isolators | 4-6 half-inflated inner tubes (wheelbarrow / small car), or 12-16 tennis balls | Soft enough that the table rocks slowly (~2-3 Hz) when pushed |
| Base | 2 layers of 3/4" plywood glued and screwed, or a 2"-thick concrete paver slab | Mass is good |
| Sandbox | Plywood box, ~120 x 80 cm inside, 15-20 cm deep, sealed seams | Sized so laser + optics + object + film all fit |
| Sand | Clean dry play sand or silica sand, ~150-250 kg | Must be **dry**; wet sand creeps |
| Optics posts | 1/2"-1" PVC pipe, pushed 10-15 cm into sand | Hot-glue or clamp mounts to the pipe tops |

A 120 x 80 cm box holds the ~1-1.5 m beam paths a 12"x16" H1 needs.

### Stability test: Michelson interferometer
1. On the table, split the beam with a glass slide, send each half to a small mirror on a post,
   recombine on the slide, and expand onto a white card with a short-focus lens.
2. You'll see circular or straight fringes.
3. Walk away, wait 2-5 minutes, then watch from a distance (or a phone camera on a tripod off the
   table). The fringes must stay put for at least 2x your planned exposure time.
4. Tap the table: fringes go wild, then should settle within a minute or two.

Fix-list if they drift: thermal air currents (enclose the table with a cardboard skirt, turn off
HVAC), loose mounts, damp sand, people walking, and laser warm-up (give DPSS lasers 30-60 min).

## 2. Laser

| Spec | Phase 1 (red) | Phase 2 (green, reference look) |
|---|---|---|
| Wavelength | 633-660 nm | 532 nm |
| Power | 5-50 mW | 50-100 mW |
| Longitudinal mode | Single (test it) | **Single (SLM)**, spec'd |
| Coherence length | >= 20 cm measured | >= 30 cm, ideally >= 1 m |
| Polarization | Linear | Linear (> 100:1) |
| Beam | TEM00 | TEM00, M² < 1.2 |

Mount the laser on its own heavy block (sandbag or paver) on the sand, not on a PVC post.

### Coherence test (do this before buying film)
Use the Michelson from the table test. Move one mirror further back to create a path difference.
Fringe contrast should stay high at the path difference you'll use (target: 2x the object's
depth plus slop, so ~25-30 cm for a gearbox part). If contrast collapses or flickers as the laser
warms up, the laser is mode-hopping. Fix the temperature/current, or use a different laser.

A quick alternative from one builder: bounce an expanded beam off a microscope slide and look
at the fringes formed by its front and back surfaces. That only checks a few mm of path
difference, so it's a go/no-go screen, not a pass.

## 3. Optics list (H1 transmission)

| Part | Spec | Purpose | Budget option |
|---|---|---|---|
| Shutter | Card on a hinge, or a solenoid/servo flag | Opens/closes exposure without touching the table | Black card + string, or a hobby servo |
| Beam splitter | Variable (wedge-coated) ideal; else uncoated glass slide (~4-8% reflection) or a 50/50 cube | Split reference and object beams | Glass slide + ND filters to tune ratio |
| Front-surface mirrors | 25-50 mm, λ/4 or better | Steer beams | Surplus first-surface mirrors |
| Beam expanders | Short-focus negative lens or microscope objective (10-20x) | Spread beams to cover film and object | Plano-concave lens, -6 to -12 mm |
| Spatial filter (optional, Phase 2) | 10-20x objective + 15-25 µm pinhole on an XY mount | Removes speckle noise / dirt rings from the reference | Skip in Phase 1 |
| Film holder | Two sheets of clean glass (A3) in a heavy stand, or a vacuum/clip holder | Keeps film flat and still | Two picture-frame glass sheets + binder clips |
| Object mount | Heavy base buried in sand; hot-glue the object down | Object can't move during exposure | Hot glue onto a brick |
| Light meter | Photodiode meter, or a phone lux app as a relative gauge | Set beam ratio and exposure time | Cheap optical power meter |
| Black flocking / card | Matte black | Kill stray reflections | Black foam board |

## 4. H1 transmission layout

See [the layout diagram](../diagrams/h1-transmission-layout.svg).

Beam path, in order:
- **Reference:** laser → shutter → beam splitter (straight through) → M1 → L1 expander / spatial filter → film.
- **Object:** beam splitter (reflected) → M2 → L2 expander → object → scattered light → film.


- The reference beam and object light hit the **same side** of the film (transmission).
- Reference angle: ~35-45 degrees from the film normal. Note it; you must replay at the same angle.
- Object to film distance: ~10-30 cm for an H1 master.
- **Match path lengths**: measure laser → BS → object → film centre and laser → BS → film
  centre with string. Keep the difference well inside your coherence length (aim < 5 cm).
- **Beam ratio** (reference : object, measured at the film plane): 3:1 to 8:1 for an H1 master.
  Too low gives intermodulation noise; too high gives a dim image.
- Polarization: keep both beams polarized the same way (vertical, perpendicular to the table
  plane, is easiest). Mirrors at steep angles can rotate it; check with a polarizer.
- The object should be matte-painted or naturally diffuse. Shiny machined aluminium (like the
  reference part) looks great, but specular highlights can saturate. Use a light grey primer
  or dulling spray if you get hot spots.

# Procedure: still reflection hologram (Denisyuk)

This records a real object directly as a white-light reflection hologram, the same kind as the
reference. It is also the calibration step for the printer: the exposure dose, processing, colour
and finishing you settle on here carry straight over.

Diagram: [diagrams/denisyuk-layout.svg](../diagrams/denisyuk-layout.svg)

## How it works

One expanded laser beam passes through the plate and lights an object sitting just behind it.
Light scattered back by the object meets the incoming beam inside the emulsion, and the two
interfere in layers parallel to the surface. Those layers act as a stack of tuned mirrors, so in
white light the plate reflects only a narrow colour band, and only from the direction the laser
came from. That is why one lamp brings the image back.

## Layout

```
laser → shutter → spatial filter (objective + pinhole) → [ long throw, beam grows ] → plate → object
                                                                ~45° from the plate normal
```

- **Angle:** tilt the beam about 45° from the plate's normal, coming from above. This is the angle
  the display lamp must come from later, so pick the angle you will show it at.
- **Throw:** expand with a spatial filter (10-20x objective, 15-25 µm pinhole) and let the beam
  grow over 0.6-1.2 m until the middle of the spot covers the plate evenly (±20%).
- **Plate:** held vertical in a rigid holder, **emulsion facing the object**. Glass plates are
  preferred: they stay flat.
- **Object:** within 0-15 mm of the plate. Shallow is sharp (see the reference). Glue it to a
  heavy block; nothing may move by more than ~100 nm during the exposure.
- **Object choice:** light-coloured, metallic, or white-primed objects reflect enough light for a
  bright image. Dark or transparent parts come out dark. Coins, badges, embossed metal, can lids,
  watch movements, 3D prints primed in silver or white.
- **Polarization:** vertical (perpendicular to the table) is easiest.

## Exposure

Exposure time = dose ÷ irradiance at the plate.

- Measure the power falling on the plate area with a photodiode meter and divide by the area.
  Example: 6 mW over a 50x75 mm plate (37.5 cm²) is 160 µW/cm².
- Take the dose from the plate's datasheet for **reflection** recording and bracket around it
  (reflection pieces usually need more than the transmission figure). Panchromatic PFG-03C, for
  example, is listed at 2-3 mJ/cm²: at 160 µW/cm² that is 12-19 s.
- First run: one plate cut into strips, exposed at 0.5x, 1x, 2x and 4x.
- Settle: off the table, room still, 2-5 minutes before opening the shutter. The laser must have
  warmed up for 30-60 minutes.

## Processing

Silver halide (VRP-M, PFG-01, PFG-03C): develop, rinse, bleach, rinse, wetting agent, dry on
edge. The details and safety are in
[recording-media-and-processing.md](recording-media-and-processing.md). For reflection pieces the
**colour depends on processing**:
- A shrinking process (JD-2 with dichromate bleach) moves the replay to a shorter wavelength:
  red recordings come back orange-gold, green recordings come back blue-green.
- A non-shrinking process (CWC2-type developer + rehalogenating bleach) keeps the replay near the
  laser colour.
- Pick one and stick with it; the TEA calibration in [color.md](color.md) assumes the same process.

Photopolymer (Bayfol HX): no wet steps. Cure under UV/white light as the datasheet says. Its
colour stays close to the laser wavelength.

## Finishing like the reference

1. Dry completely (several hours, dust-free).
2. Seal the emulsion side with a thin clear acrylic coat or an optically clear laminate.
3. Back it with matte black: black paint over the sealed emulsion, or black vinyl. This is what
   makes the blacks in the reference look deep.
4. Cut to size (film with a blade on glass; plates with a glass cutter before processing).
5. Mount flat on the final object with optically clear adhesive, then a clear protective layer
   over the viewing face.
6. Show it under one small LED spot (≥ 90 CRI, narrow beam) from the recording angle.

## Checklist

**Prep, lights on**
- [ ] Laser on 30-60 minutes. Table settled.
- [ ] Beam at ~45° from above, spatial filter clean, spot even across the plate position (white card).
- [ ] Object glued down, within 15 mm of the plate position.
- [ ] Power at the plate measured; exposure time worked out; bracket planned.
- [ ] Stray reflections blocked. Laser goggles on while aligning.

**Expose, safelight only**
- [ ] Shutter closed, room dark, safelight on (opposite colour to the plate's sensitivity).
- [ ] Plate in the holder, emulsion toward the object.
- [ ] Off the table, still for 2-5 minutes. Expose.

**Process and view**
- [ ] Develop, bleach and dry using the chosen process.
- [ ] View with one point source from the recording angle: image behind the surface, sharp at
      the surface plane, no haze.
- [ ] Seal, black back, mount.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| No image at all | Movement during exposure, or laser not single-mode | Michelson test; settle longer; coherence test |
| Dark bands across the image | Object or plate moved slightly (creep) | Glue harder; let glue cure overnight; wait longer |
| Image dim, plate clear | Under-exposed or over-bleached | Raise dose; check bleach time |
| Image dim, plate milky | Over-exposed or fogged | Lower dose; test the safelight |
| Colour much bluer than expected | Emulsion shrinkage | Non-shrinking process, or calibrate it in with TEA |
| Bright but hazy | Scatter: dirty spatial filter, old developer, dust | Clean pinhole; mix developer fresh |
| Sharp at the surface, blurry deeper | Normal in white light | Keep depth within ±15 mm; use a smaller light |

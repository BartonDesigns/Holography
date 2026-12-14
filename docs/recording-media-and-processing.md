# Recording media and processing

## Media options

Everything here is for **reflection** recording, which needs an ultra-fine-grain emulsion
(> 5000 lines/mm).

| Media | Sensitive to | Role in this build | Exposure | Wet chemistry | Where (Dec 2026) |
|---|---|---|---|---|---|
| Slavich **VRP-M** plates/film | 488-532 nm (green) | Green channel, stage 1 | Bracket from the datasheet | Yes | GEOLA plates in stock (€160-860 + VAT); Integraf film out of stock |
| Slavich **PFG-01** plates/film | 600-680 nm (red) | Red channel (stacked plates), TEA pseudo-colour with a red laser | Bracket from the datasheet | Yes | Integraf out of stock; check GEOLA |
| Slavich **PFG-03C** plates | 457-700 nm (panchromatic) | Full colour on one plate, stage 3 | ~2-3 mJ/cm² (Integraf) | Yes (JD-2 / JD-4) | Integraf: out of stock ($285 for 30 x 2.5", $535 for 25 x 4x5" list). Check GEOLA |
| Ultimate Holography emulsions | Green, red or panchromatic | Very low noise, excellent for colour reflection | See maker | Yes (Ultimate developer) | Some lines out of stock when checked |
| Covestro **Bayfol HX** photopolymer | Green (HX 120/200) | Chemistry-free green channel; colour stays put | Much higher than silver halide | **No**, UV/white-light cure | GEOLA (from €51) |

Notes:
- **Supply is the project's biggest external risk.** Order early, store sealed in a fridge, and
  let packages reach room temperature before opening (condensation).
- Glass plates stay flatter than film. Film is easier to cut and laminate onto objects.
- Find the emulsion side with a damp fingertip on a corner: the emulsion is slightly tacky.

## Exposure maths

Exposure time = required energy density ÷ irradiance at the plate.

- **Still (Denisyuk):** 6 mW over a 50 x 75 mm plate (37.5 cm²) is 160 µW/cm². At 2.5 mJ/cm²
  that is ~16 s.
- **Printer (one hogel):** a 0.4 x 75 mm strip is 0.3 cm². With 8 mW reaching it (reference +
  object), 2.5 mJ/cm² takes ~95 ms. Settle time, not exposure, sets the print speed.

Always **bracket**: 0.5x, 1x, 2x, 4x the calculated dose on test strips (or a test print of short
strips), process, and pick the brightest clean result. Datasheet figures are a starting point,
and aged emulsion is slower.

## Darkroom

- A room you can make fully dark. Tape over LEDs and door gaps.
- **Safelight colour is the opposite of the plate's sensitivity:**
  - Red-sensitive PFG-01: dim **green** safelight, at a distance.
  - Green-sensitive VRP-M: dim deep **red** safelight.
  - Panchromatic PFG-03C: work in total darkness, or a very dim, distant safelight you have tested.
  - Integraf sells an LED safelight ($25); a dim LED with gel works too. Test it: leave a strip
    of film under it for 5 min, process, and check for fog.
- Trays: 3-5 photo trays one size bigger than the film. Distilled water. Nitrile gloves, goggles.

## Processing A: JD-2 (shrinking)

Stock solutions per Integraf's JD-2 article (follow the kit's own label and SDS where they differ):

| Bath | Contents (per 1 L) | Time |
|---|---|---|
| Developer = Part A + Part B mixed just before use | A: catechol 20 g, ascorbic acid 10 g, sodium sulfite 10 g, urea 75 g. B: sodium carbonate 60 g | ~2 min, agitate, until nearly black |
| Rinse | Distilled water | 20 s to 3 min |
| Bleach | **Potassium dichromate 5 g**, sodium bisulfate 80 g | Until completely clear + 10 s (up to ~2 min) |
| Rinse | Distilled water | 20 s to 3 min |
| Wetting agent (optional) | Forma-Flo 600, ~1 ml/L | 20 s, withdraw slowly |

- Steps up to the end of bleaching happen in the dark/safelight. After the bleach you can
  turn on the lights.
- Reflection holograms only show their final colour once fully dry. Dry vertically, dust-free.
- **JD-2 with dichromate bleach shrinks the emulsion**, so reflection pieces replay at a shorter
  wavelength than the laser: red recordings come back orange-gold, green come back blue-green.
  That can be used on purpose (it is a cheap way to get gold from a red laser), but calibrate it.
- Mixed developer lasts only hours. Stock solutions keep for months in full, sealed bottles in a
  fridge.
- **Dichromate is toxic and a carcinogen.** Read [safety.md](safety.md). Collect used bleach for
  hazardous-waste disposal; don't pour it down the drain.
- Photographer's Formulary makes the JD-2 kit (US). A copper-sulfate-bleach kit (JD-4) avoids
  dichromate but was listed as discontinued at Adorama when checked.

## Processing B: non-shrinking (colour-accurate, needed for TEA)

A CWC2-type developer followed by a rehalogenating bleach keeps the emulsion thickness close to
what it was at exposure, so replay stays near the laser colour. This is the process the TEA
pseudo-colour method assumes ([color.md](color.md)). Formulas and variants are collected in
MIT's [holography chemistry notes](https://ocw.mit.edu/courses/mas-450-holographic-imaging-spring-2003/e30908f40fc49f2ee3f4bfa1c1d0b5ed_holochemistry.pdf)
and on [HoloWiki](https://holowiki.org/). Mix from the source you follow and read every SDS.

## Bayfol HX (no chemistry)

Expose (photopolymer needs much more energy than silver halide, so expect longer exposures and
bracket), then cure under UV / bright white light per Covestro's datasheet. No darkroom trays, no
chemical waste, and no shrinkage, so the colour stays near the laser's. It does not take TEA, so
colour comes only from the laser wavelengths (or from stacking plates).

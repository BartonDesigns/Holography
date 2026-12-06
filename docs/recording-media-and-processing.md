# Recording media and processing

## Media options

| Media | Sensitive to | Use for | Sensitivity | Wet chemistry | Where (Dec 2026) |
|---|---|---|---|---|---|
| Slavich **PFG-01** (film/plates) | 600-680 nm (red) | Phase 1 red H1 / Denisyuk | ~80-100 µJ/cm² | Yes (JD-2) | Integraf: out of stock. Try GEOLA |
| Slavich **VRP-M** (film/plates) | 488-532 nm (green) | **Phase 2 green H1, the reference look** | ~75 µJ/cm², 3000 lines/mm, 6-7 µm emulsion | Yes (JD-2) | GEOLA plates in stock (€160-860 + VAT); film €175-1,600 |
| Ultimate **U04 / U08** | Panchromatic (dye options) | Very low noise, great for reflection/colour | See maker | Yes (Ultimate developer, €22) | U04 film out of stock when checked |
| Covestro **Bayfol HX** photopolymer | Green (HX 120/200 variants) | Chemistry-free green holograms | Higher energy than silver halide | **No**, bleach with UV/white light | GEOLA (€51 and up) |
| Litiholo instant film | Red (kit laser) | Phase 0 learning | n/a | No, self-developing | Litiholo kits $240-870 |

Notes:
- **Silver halide supply is the project's biggest external risk.** Order Phase 2 film early and
  store it sealed in a fridge. Let it reach room temperature before opening (condensation).
- Glass plates stay flatter and move less. Film is cheaper and easier at large sizes; sandwich it
  between two sheets of clean glass for exposure, emulsion side toward the object.
- Find the emulsion side by touching a corner with a damp lip or finger: emulsion is slightly tacky.

## Exposure maths

Exposure time = required energy density ÷ irradiance at the film.

Example, Phase 2, VRP-M 8"x10" (~516 cm²), 75 µJ/cm²:
- If ~15 mW of a 100 mW laser reaches the film (after splitter, expanders, mirrors) →
  15,000 µW / 516 cm² ≈ 29 µW/cm² → 75 / 29 ≈ **2.6 s**.
- For 12"x16" (~774 cm²) at the same power → ~3.9 s.

Example, Phase 1, PFG-01 4"x5" (~129 cm²), ~100 µJ/cm², 2 mW at the film → ~6.5 s.

Always **bracket**: cut a test strip, expose at 0.5x, 1x, 2x, 4x the calculated time, process,
and pick the brightest clean result. Datasheet sensitivity is a starting point, and aged film
is slower.

## Darkroom

- A room you can make fully dark. Tape over LEDs and door gaps.
- **Safelight colour is the opposite of the film's sensitivity:**
  - Red-sensitive PFG-01: dim **green** safelight, at a distance.
  - Green-sensitive VRP-M: dim deep **red** safelight.
  - Integraf sells an LED safelight ($25); a dim LED with gel works too. Test it: leave a strip
    of film under it for 5 min, process, and check for fog.
- Trays: 3-5 photo trays one size bigger than the film. Distilled water. Nitrile gloves, goggles.

## Processing: JD-2 (transmission and reflection, PFG-01 / VRP-M)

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
- Transmission holograms can be viewed wet; let them dry fully vertically, dust-free.
- Mixed developer lasts only hours. Stock solutions keep for months in full, sealed bottles in a
  fridge.
- **Dichromate is toxic and a carcinogen.** Read [safety.md](safety.md). Collect used bleach for
  hazardous-waste disposal; don't pour it down the drain.
- Photographer's Formulary makes the JD-2 kit (US). A copper-sulfate-bleach kit (JD-4) avoids
  dichromate but was listed as discontinued at Adorama when checked.

## Bayfol HX (no chemistry)

Expose as above (needs more energy, so expect longer exposures; bracket), then cure under
UV / bright white light per Covestro's datasheet. No darkroom trays, no chemical waste. The
image is permanent after curing. A good first test for the green laser while waiting on
silver-halide stock.

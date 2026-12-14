# Bill of materials

Prices marked ✓ were checked in Dec 2026 (source linked). Items marked ~ are estimates from
typical surplus and hobby pricing: confirm before ordering. Holography supplies are scarce right
now, so check stock first.

## Stage 1: green, still and animated

### Table and safety

| Item | Qty | Price | Note |
|---|---|---|---|
| Optical breadboard, 60 x 90 cm, tapped | 1 | ~$200-600 used | eBay / lab surplus |
| Paver or concrete slab + inner tubes / sorbothane | 1 set | ~$60-120 | Isolation |
| Enclosure (foam board) | lot | ~$40 | Air currents |
| Laser safety glasses, OD5+ at 532 nm (and later 633 / 457 nm) | 2 | ~$60-150 each | Wavelength-specific |
| Photodiode power meter | 1 | ~$50-150 | Exposure maths |

### Laser and beam optics

| Item | Qty | Price | Source / note |
|---|---|---|---|
| 532 nm SLM DPSS, 50-100 mW, coherence ≥ 30 cm | 1 | new: quote, expect > $1,300 · used Coherent Compass 315M: ~$250 head to ~$1,500 with supply | [CNI SLM 532](https://www.cnioptics.com/holography-laser/58304424.html); used via eBay ([holowiki](https://holowiki.org/wiki/Types_of_Lasers)) |
| Spatial filters (objective + pinhole + XY mount) | 2 | ~$100-300 each | Surplus or Thorlabs |
| Half-wave plates 532 nm + PBS cube | 2 + 1 | ~$150-400 | Surplus cheaper |
| Front-surface mirrors 25-50 mm + mounts | 6 | ~$100-250 | |
| Collimating lenses | 2 | ~$40-150 | |
| Shutters: servo flag + solenoid / voice-coil | 1 + 1 | ~$30-60 | Arduino-driven |

### Printer

| Item | Price |
|---|---|
| 5.5-6" 2K mono LCD + HDMI board | ~$40-120 |
| Line diffuser (~1° x 30°) | ~$40-120 |
| Cylindrical lenses (f 75 mm H, f 37.5 mm V) | ~$60-250 |
| Ball-screw linear stage + NEMA 17 | ~$80-180 |
| Kinematic plate holder, hogel slit | ~$40 |
| Arduino + TMC2209 + wiring | ~$30-60 |

### Media and chemistry

| Item | Price | Source |
|---|---|---|
| VRP-M plates (180 x 240 mm x 6; cut down for small pieces) | €160+ + VAT ✓ in stock | [GEOLA VRP-M](https://www.geola.com/product/vrp-m-plates/) |
| Bayfol HX test sheets | from €51 ✓ | GEOLA |
| JD-2 developer kit | $25 ✓ | [Integraf JD kits](https://www.integraf.com/shop/jd-hologram-developer-kits), Photographer's Formulary |
| Non-shrinking developer + rehalogenating bleach chemicals | ~$60-120 | Chemical supplier, per the formula you follow |
| Safelight, trays, distilled water, bottles | ~$80 | |
| Nitrile gloves, splash goggles, apron | ~$30 | |
| Clear laminate, matte black backing, optically clear adhesive | ~$40 | Finishing |

**Stage 1 total: ~$2,300 (used laser, surplus optics) to ~$5,500 (new laser).**

## Stage 2: the reference palette (red + green)

| Item | Price | Note |
|---|---|---|
| Red single-frequency laser, 633-640 nm | ~$150-500 used stabilized HeNe; quote for VHG diode / SLM modules | Coherence-test before paying |
| Half-wave plate 633 nm, dichroic combiner (~590 nm longpass) | ~$100-250 | |
| Second fast shutter | ~$20 | |
| PFG-01 red plates (for stacked plates or TEA with the red laser) | list $65-135 for 4x5", out of stock at Integraf ✓ | [Integraf](https://integraf.com/shop/pfg-01-holographic-film-plates) / [GEOLA](https://www.geola.com/product/pfg-01-plates/) |
| Triethanolamine (TEA), lab grade, 500 ml | ~$25-40 | Pseudo-colour |
| **Stage 2 total** | **~$400-2,000** | |

## Stage 3: full colour

| Item | Price | Note |
|---|---|---|
| 457 nm SLM DPSS, 50-100 mW | quote only | [CNI MSL-FN-457 class](https://findlight.net/lasers/solid-state-lasers/dpss/msl-series-457nm-blue-single-longitdinal-mode-laser) |
| Dichroic (~500 nm longpass), 457 nm waveplate, third shutter | ~$150-300 | |
| Panchromatic plates (PFG-03C or Ultimate) | $285 / 30 x 2.5", $535 / 25 x 4x5" list ✓ (out of stock at Integraf) | [Integraf PFG-03C](https://www.integraf.com/shop/pfg-03c-holographic-film-plates) |

## Before each order

1. Check GEOLA, Integraf, Ultimate Holography, and Slavich's [dealer list](https://www.slavich.com/dealers).
2. For lasers, confirm in writing: single longitudinal mode, coherence length, power,
   polarization ratio, and warm-up time.

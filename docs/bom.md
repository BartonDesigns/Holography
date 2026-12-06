# Bill of materials

Prices checked **6 Dec 2026** where marked ✓ (source linked). Items marked ~ are estimates from
typical hobby/surplus pricing and should be confirmed before ordering. Holography supplies are in
short supply right now, so check stock first.

## Phase 0: learn (optional)

| Item | Price | Source |
|---|---|---|
| Litiholo 20-Pack Hologram Kit (laser, mounts, 20 self-developing 2"x3" plates) | $239.99 ✓ | [litiholo.com](https://litiholo.com/hologram-kits.html) |
| Or: Large-Format Studio Bundle 4x5 Max (adds reflection + 4"x5", 20 mW laser) | $559.99 ✓ | same |

## Phase 1: table + red H1

| Item | Qty | Price | Source / note |
|---|---|---|---|
| Plywood 3/4" for base + box | 2-3 sheets | ~$150 | Hardware store |
| Play / silica sand, dry | 150-250 kg | ~$60-100 | Hardware store |
| Inner tubes (wheelbarrow) or tennis balls | 4-6 / 16 | ~$30-50 | |
| PVC pipe 1/2"-1" + caps, hot glue, clamps | lot | ~$30 | |
| Red single-mode diode laser, 633-660 nm, 5-50 mW, with adjustable collimator | 1 | ~$40-150 | Integraf's $39 650 nm holography laser ✓ is out of stock; Midwest Laser Products is Integraf's suggested alternative |
| Constant-current driver + small heatsink/TEC (if the module isn't stable) | 1 | ~$20-60 | |
| Glass microscope slides (beam splitter + coherence test) | box | ~$10 | |
| Front-surface mirrors, 25-50 mm | 3-4 | ~$40-80 | Surplus Shed, eBay, AliExpress |
| Plano-concave lenses, short focal length | 2-3 | ~$30-60 | |
| Glass sheets for film sandwich | 2 | ~$20 | Picture-frame glass, cleaned |
| PFG-01 film/plates 4"x5" | 6-10 | $65-135 ✓ (list price, out of stock) | [Integraf](https://integraf.com/shop/pfg-01-holographic-film-plates) / [GEOLA](https://www.geola.com/product/pfg-01-plates/) |
| JD-2 developer kit | 1 | $25 ✓ | [Integraf JD kits](https://www.integraf.com/shop/jd-hologram-developer-kits), Photographer's Formulary |
| LED safelight | 1 | $25 ✓ | Integraf |
| Trays, graduates, distilled water, bottles | lot | ~$40 | |
| Nitrile gloves, splash goggles, apron | lot | ~$30 | |
| Laser safety glasses, OD4+ at the laser wavelength | 1-2 | ~$40-100 | Buy wavelength-specific |
| Cheap optical power meter (photodiode) | 1 | ~$50-150 | Optional but saves film |
| **Phase 1 total** | | **~$700-1,100** | |

## Phase 2: green H1, the reference look

| Item | Qty | Price | Source / note |
|---|---|---|---|
| 532 nm SLM DPSS, 50-100 mW, coherence >= 30 cm | 1 | new: get a quote, expect > $1,300 · used Coherent Compass 315M: ~$250 head to ~$1,500 with supply | [CNI SLM 532](https://www.cnioptics.com/holography-laser/58304424.html); used via eBay ([holowiki](https://holowiki.org/wiki/Types_of_Lasers)) |
| 532 nm laser safety glasses, OD4+ (OD5+ for 100 mW) | 2 | ~$60-150 | |
| Spatial filter (10-20x objective + 15-25 µm pinhole + XY mount) | 1 | ~$100-300 | Surplus or Thorlabs |
| Variable beam splitter or 50/50 + ND filter set | 1 | ~$50-150 | |
| Shutter (servo flag + microcontroller timer) | 1 | ~$20 | Arduino/ESP32 + hobby servo |
| VRP-M plates (180x240 mm x6, or 300x406 mm x6) | 1 box | €160-860 + VAT ✓ (in stock) | [GEOLA VRP-M](https://www.geola.com/product/vrp-m-plates/) |
| VRP-M film 8"x10" x10 / 12"x16" x10 | 1 pack | $195 / $440 ✓ (list, out of stock) | [Integraf](https://integraf.com/shop/vrp-m-holographic-film-plates) |
| Bayfol HX photopolymer test sheets | 1 | from €51 ✓ | GEOLA |
| Larger glass sheets (A3/12"x16") for film sandwich | 2 | ~$40 | |
| **Phase 2 total (on top of Phase 1)** | | **~$1,000 (used laser) to ~$3,500+ (new SLM laser)** | |

## Re-checking prices

Prices and stock move fast in this niche. Before each order:
1. Check GEOLA, Integraf, Ultimate Holography, and Slavich's [dealer list](https://www.slavich.com/dealers).
2. For lasers, confirm in writing: single longitudinal mode, coherence length, power,
   polarization ratio, and warm-up time.

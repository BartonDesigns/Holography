# Colour

A reflection hologram replays the colour that matches its fringe spacing. That spacing is set
by the recording wavelength, and then changed by anything that makes the emulsion thicker or
thinner afterwards. The reference's palette (red lettering, gold and olive body, deep greens) is
mostly red + green, so two channels get you most of the way.

There are three ways to control colour. They are listed from cheapest to most capable, and they
work the same for the still Denisyuk and for the hogel printer.

## 1. Pseudo-colour with TEA (one laser, silver halide only)

**How it works.** Triethanolamine (TEA) soaks into the gelatin and swells it. You expose while it
is swollen, then wash the TEA out. The emulsion shrinks back, the fringes get closer together,
and the hologram replays at a **shorter** wavelength than the laser. More TEA gives a bigger
shift. A 10% soak turns a 633 nm red recording into a ~570 nm yellow-green replay
([HoloWiki, Ed Wesly](https://holowiki.org/wiki/Triethanolimining)).

**So with a red laser** you get red (no TEA), orange, gold, yellow-green and green from the same
plate, which is the reference's palette. With a 532 nm laser you can only shift toward cyan and
blue, so pseudo-colour pairs best with a **red** recording laser.

**Two-colour plate, step by step** (adapted from the HoloWiki method; bracket everything):
1. Make a palette of TEA solutions in distilled water, 2.5% to 20% in 2.5% steps.
2. Calibrate: soak test strips in each solution for 2-5 minutes, squeegee evenly, let dry, expose,
   wash, process, and write down the replay colour of each concentration.
3. Soak the plate at the concentration for colour A (the bluer one, for example gold), squeegee,
   dry. Expose the parts that should be colour A at about half the normal dose (the soak raises
   sensitivity by about a stop).
4. Wash out the TEA, dry, soak in the second solution (or plain water with wetting agent for
   pure red), dry, and expose the colour-B parts.
5. Rinse, then develop with a **non-shrinking** process (a CWC2-type developer and a rehalogenating
   bleach). Shrinking processes like JD-2 with dichromate bleach move every colour bluer, which
   you then have to allow for.

**Masking.** Each exposure must reach only its own areas. For a still object, light only the
colour-A part (mask the beam or paint the other parts black for that exposure) or use separate
objects. In the printer, print only colour A's channel in pass A and only colour B's in pass B.
The plate must come out for re-soaking, so the printer needs a **kinematic plate holder** that
puts it back within ~20 µm.

**Watch out for:** streaks from uneven squeegeeing (the most common failure), safelight fog during
the soak, and TEA carried into the developer. TEA is an irritant: gloves and goggles.

## 2. Two lasers, two stacked plates (red + green)

Record the green channel on a green-sensitive plate (VRP-M) with 532 nm and the red channel on a
red-sensitive plate (PFG-01 class) with a 633-640 nm laser. A reflection hologram is almost
transparent to colours it does not reflect, so the two plates are **laminated face to face** and
viewed as one. Where both channels are lit, red + green reads as gold or yellow.

- No re-soaking, and each plate is processed for its own colour.
- Register the plates: print both in the same kinematic holder, or add registration marks to the
  artwork and align them under a loupe before laminating.
- Expect each layer to be slightly less bright than a single-colour piece, because the top layer
  scatters a little.

## 3. Full colour on one panchromatic plate (RGB)

Combine red, green and blue lasers with dichroic mirrors into one beam and expose a
**panchromatic** plate (sensitive across 457-660 nm). For the Denisyuk still, all three expose
at once with the balance set by each laser's power. In the printer, show the R, G and B channel
of each hogel image in turn with only that laser on (three exposures per hogel), which also lets
each colour have its own exposure time.

- Media: Slavich PFG-03C panchromatic (457-700 nm, ~2-3 mJ/cm²; Integraf lists it as out of
  stock in Dec 2026, so check GEOLA), Ultimate Holography's panchromatic emulsions, or RGB-sensitised
  photopolymer if a supplier will sell it in small lots.
- Lasers: 457 + 532 + 633-640 nm, all single frequency. The 457 nm laser is the expensive one.
- White balance comes from the exposure ratio between channels. Calibrate it with a printed
  grey-step and colour-patch target before printing artwork.

## Calibrating colour (all three methods)

1. Print or record a colour target: patches at each channel's 25%, 50%, 75%, 100%, and a grey ramp.
2. View it under the light you'll show it with, one LED spot at ~45°, and photograph it next to a
   colour card with the same camera settings each time.
3. Adjust TEA concentration, exposure ratio, or developer, and repeat until the patches match.
4. Save the result as a profile. [`tools/stereogram_frames.py`](../tools/stereogram_frames.py)
   takes `--channel` and `--gamma`, so each colour pass gets its own exposure curve.

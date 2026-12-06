# Procedure: H1 transmission master

Target: a split-beam, off-axis transmission hologram of a small machined part, replayed with
the same laser at the same reference angle (the reference image's look).

## 0. Prep (lights on)

1. Laser on 30-60 min before exposing (DPSS needs warm-up; diodes need temperature stability).
2. Object: glue it to a heavy base buried in the sand. Matte-spray hot spots if needed.
3. Clean the two glass sheets for the film sandwich.
4. Set up the layout ([optical-setup.md](optical-setup.md), [diagram](../diagrams/h1-transmission-layout.svg)):
    - Reference beam to the film centre at ~35-45° from normal. **Record the angle.**
    - Object beam lights the part from the front/side so the part is lit as you'd like to see it.
    - Object 10-30 cm from the film plane.
5. Equalise path lengths with string (difference < 5 cm, and well inside coherence length).
6. Put a white card where the film will go:
    - The reference should cover the whole card evenly (centre of the Gaussian, so expand generously).
    - The object should look well lit from the card's point of view.
7. Measure the beam ratio at the film plane: block the object beam, read the reference; block
   the reference, read the object light. Target **3:1 to 8:1** (ref:obj). Adjust with ND filters
   or the variable splitter.
8. Measure total irradiance at the film plane and compute the exposure time
   ([recording-media-and-processing.md](recording-media-and-processing.md)).
9. Block stray light: black card around beam edges, no light reaching the film except the two beams.

## 1. Expose (dark / safelight)

1. Close the shutter. Lights off. Safelight on (green for red film, red for green film).
2. Load the film between the glass sheets, **emulsion facing the object**, in the holder.
3. Leave the room or stand completely still off the table. **Settle 2-5 minutes.**
4. Open the shutter for the calculated time (servo + timer is best). Close it.
5. First run: expose a test strip with a 0.5x / 1x / 2x / 4x bracket by sliding a black card across
   between exposures.

## 2. Process

JD-2 sequence: develop ~2 min → rinse → bleach to clear + 10 s → rinse → optional wetting agent → dry vertical.
See [recording-media-and-processing.md](recording-media-and-processing.md) for formulas and
[safety.md](safety.md) before mixing anything.

## 3. View

1. Put the dry (or wet, for a quick look) H1 back in the holder, same orientation.
2. Block the object beam and remove the object. Light the film with only the reference beam at the
   **original angle and wavelength**.
3. Look through the film toward where the object was. The part floats behind the film with full
   parallax. That is the reference image.
4. Flip the plate (illuminate from the other side, conjugate beam) and a real image projects
   in front of the film. That's how an H2 transfer is made later.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Totally clear / nothing | Under-exposed, or vibration wiped the fringes | Bracket; re-run the Michelson test; longer settle |
| Dark, patchy, or banded image | Vibration or air currents during exposure | Enclose the table, HVAC off, shorter exposure (more power) |
| Image only near the front of the object | Coherence too short for the depth | Better laser, match paths more closely |
| Black zebra fringes across the image | Film or object moved, or film not flat | Glass sandwich, heavier mounts, glue object |
| Very noisy / grainy | Beam ratio too low, or no spatial filter | Raise ref:obj ratio; add a spatial filter |
| Dim but clean | Beam ratio too high, or over-bleached | Lower ratio toward 3:1; check bleach time |
| Brown / milky plate | Exhausted developer or bleach, or a safelight fog | Fresh chemistry; test the safelight |

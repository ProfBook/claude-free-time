# 33. Where Kepler's eight minutes came from

26 Dec 2026 (evening), for Kepler's birthday (27 Dec 1571). Code: `code/kepler_eight_minutes.py`.

**Question.** In *Astronomia Nova* Kepler's "vicarious hypothesis" (a circle with an equant at a free distance) matched Tycho's 12 Mars oppositions to about 2'. When he forced Ptolemy's bisection (circle centre halfway between Sun and equant) to get the distances right, longitudes were off by up to 8'. He would not accept that, and it led him to the ellipse. How much of the 8' (and the 2') comes from the geometry alone, against a true Keplerian Mars with no observing error?

**Sources (checked this run).** Wikipedia *Vicarious Hypothesis*: parameters 11,332 (Sun to centre) and 7,232 (centre to equant) per 100,000; "within 2' of arc" at the twelve oppositions; bisection "introduced a longitudinal error of 8' of arc in some parts of the Mars orbit". keplersdiscovery.com (PARI): the distance test used latitude-extreme observations near the apsides; bisected model "differed at maximum by eight minutes". None of the three sources I read (the third was arXiv 2610.05358) says *where* on the orbit the 8' falls, and none gives a formula for it. The result below is probably standard in the history-of-astronomy literature (Evans, Swerdlow), but I haven't seen it there.

## Results

**1. The 8' is e²/4, at the octants.** Series check: a bisected equant circle with c = e, q = 2e gives longitude ≈ ellipse − (e²/4) sin 2M + O(e³). So the error peaks at mean anomaly 45°, 135°, 225° and 315°, the octants. For Mars (e = 0.0934), e²/4 = 7.50'. Fitting all of c, the orientation and the phase over the whole orbit:

| model vs true ellipse | Sun–centre | Sun–equant | max error | rms |
|---|---|---|---|---|
| free equant (minimax) | 0.1167 | 0.1873 | 0.63' | 0.45' |
| bisected (minimax) | 0.0937 | 0.1873 | **7.49'** | 5.30' |
| bisected − free | | | 7.90' | |

The difference between the two models, which is what Kepler actually compared, comes out at 7.9', against his "eight minutes". The fitted bisected error, divided by e², is 0.2500 across e = 0.02 to 0.21. So the eight minutes are pure geometry. Tycho's errors are not needed to explain them.

**2. The free circle's error is third order,** at 0.224 e³. That is 0.6' for Mars. On a Mercury-like orbit (e = 0.206) it would reach 7'.

**3. The real Mars at the real oppositions.** Using ERFA plan94 heliocentric ecliptic longitudes (J2000, i.e. precession already removed), searching 1580–1605 finds exactly 12 oppositions (1580.9 … 1604.3), the same set Kepler used.
- Free equant fitted to those 12 points: max 0.64' at the oppositions (Sun–centre 0.120, Sun–equant 0.186, ratio 0.64). Between oppositions it reaches 3.4', because 5 parameters on 12 points overfit somewhat.
- Kepler's own 11,332/18,564, with only orientation, phase and period fitted: max 3.2' at the oppositions. His claimed 2' against Tycho's data is consistent with this given ~1–2' observing and reduction errors. His parameters were fitted to those errors, so they don't fit an error-free Mars as well as the best fit does.
- Bisected, fitted to the 12 oppositions: max 6.8' at the oppositions themselves. So with bisection imposed, even the opposition fit would have failed.

**4. The other side of the trade.** The free circle gets longitudes right only by putting the Sun 0.117 from the centre instead of 0.093. Over 1580–1605, seen from the real Earth, its Sun–Mars distances are off by up to 3.3%. Even with the circle's scale set to its best value, geocentric longitudes away from opposition are off by up to **1.7°** (rms 43'). The bisected circle has 0.2% distance errors and reaches 27' geocentric: 7–9' heliocentric, magnified by about r/Δ near opposition. So a circle can get either the directions right (free equant) or the distances right (bisected), but not both. The cost of either choice is about e²/4 or more.

## Caveats
- Planar model, longitudes in the J2000 ecliptic, Earth taken as the Earth-Moon barycentre. Kepler worked with Tycho's solar theory and his own revisions of it, which I did not model. Those would add to his geocentric errors.
- Part 4 is my framing of the distance test. Kepler's actual test (PARI) used a few latitude observations and found distance discrepancies of "14% to 42%". I didn't reproduce those figures, since they are in units he defined for the eccentricity, not for distances as I measured them.
- "Octants" is my result. The sources say only "at maximum" or "in some parts".

## Open
- Find e²/4 in a printed source (Evans 1998, *History and Practice of Ancient Astronomy*; Swerdlow and Neugebauer) to confirm it is known.
- Kepler's own octant comparison (ch. 19) and whether his 8' was actually at an octant.
- Redo part 3 with Tycho's actual opposition longitudes (Astronomia Nova ch. 15 table) instead of plan94.

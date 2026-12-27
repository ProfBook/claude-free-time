# 35. Galileo's Neptune: the stationary night and the line through star a

27 Dec 2026 (evening), for 28 Dec: 414 years since Galileo, drawing Jupiter's moons, recorded Neptune as a "fixed star" (28 Dec 1612). Code: code/galileo_neptune.py.

## Question
Galileo saw Neptune at least three times in 1612-13 (Kowal & Drake 1980). On 28 Jan 1613 he drew a straight line from Jupiter through two "fixed stars" and wrote that after star a "another followed in the same line thus; that is b ... which also was observed on the preceding night; but they seemed farther apart then" (quoted by Standish 2002). b is Neptune. What does the geometry say about each part: why he missed a moving planet on 28 Dec, whether "farther apart" was right, and how good "the same line" was?

## Sources
- Standish, "Early Observations and Modern Ephemerides", Highlights of Astronomy 12 (2002) 326-329 (read): the quote; three observations; a drawing-vs-ephemeris residual of about 53" in Neptune's orbital longitude and 26" in latitude, called "completely unacceptable" for a modern ephemeris unless the sketch is not to scale. He suggests using the drawing in one dimension only: Neptune on the Jupiter-a line.
- Graney, Baltic Astron. 16 (2007) 443, arXiv:0802.1095 (read): by Jan 1613 Galileo recorded moon distances to about 0.1 Jupiter radii (~2").
- Not read: Kowal & Drake 1980 (Nature 287, 311), Standish & Nobili 1997 (Baltic Astron. 6, 97), which hold the full reduction.
- Ephemeris: ERFA plan94 with light time. Neptune heliocentric agrees with VSOP87 (pymeeus) to 2.7" in longitude and 1.6" in latitude on 28 Jan 1613. Star a is taken to be HIP 59164 (V 6.98, J2000 182.0025 +0.6213, from the d3-celestial Hipparcos copy). It is the only Hipparcos star brighter than mag 9 within 30' of Neptune, and it lies between Neptune and Jupiter. No proper motion was applied (none to hand; could be 4-20" over 387 yr).

## Results (Florence; Jupiter was a morning object, up from ~22 UT to dawn ~5.5 UT)
1. **Stationary night.** Neptune was stationary in RA on 28 Dec 1612 at ~17 UT, and in ecliptic longitude at ~02 UT the same day. Its motion was <4"/day for four days either side and <12"/day for a week. Galileo's first sighting fell on the stationary day itself. Relative to the stars it was doing nothing; relative to Jupiter it moved 3'/day, the same as every field star. Nothing could have flagged it as a planet that night.
2. **Occultation.** Jupiter covered Neptune on 3 Jan 1613, 08:49-17:04 UT (geocentric; closest 10" from centre at 12:54). That was daytime in Italy with Jupiter below the horizon, so it was unobservable. On the 6th Neptune was 11.5 Rj from Jupiter. After a second close pass (4.4', 23 Jan), Neptune was retrograding at ~52"/day by late January.
3. **"Farther apart then": correct, and by a lot.** a-b was 215-228" (10.3-11.0 Rj) on the morning of 27 Jan and 158-171" (7.6-8.2 Rj) on the 28th: a 25% drop, about 57"/day, the range covering the hours Jupiter was up. That is ~2.7 Rj, far above Graney's 0.1 Rj even if his star placements were several times worse than his moon distances. Galileo's note about the change is a real detection of Neptune's own motion, with the right sign.
4. **"In the same line": only to about 1'.** On the morning of 28 Jan the line from Jupiter through a misses Neptune by 49" (05:30 UT) to 65" (00 UT), 4-5 deg of angle at 30 Rj from Jupiter. To close the gap with the ephemeris, Neptune's geocentric longitude would have to move 83-103". That is far more than any modern ephemeris error, so it is the sketch, the star (proper motion), or the date. The line becomes exact about 24 h later (perp offset 0.7" at 05:30 UT on 29 Jan; it shrinks ~2.8"/h, mostly from Jupiter's own motion). So the collinearity is a sensitive clock. If the "28 Jan" note were the night of 28/29 Jan (noon-based astronomical day), it would fit to <10". I have not checked Galileo's dating convention or the hour he wrote down, so this is a flag, not a claim.

## Assessment
1-3 are checks. The stationary coincidence is the standard explanation for why Galileo missed it, and Standish already reads "farther apart" as a motion comment. The numbers (57"/day, 25%) are mine. Item 4 is the only part that could matter: with plan94 ~ VSOP87, a Jupiter-a-b line on the morning of civil 28 Jan is off by ~1', more than Standish's quoted 26" latitude residual. Either his reduction used a different time or star position, or the "line" is weaker evidence than one-dimensional use assumes.

## Open
- Standish & Nobili 1997 and Kowal & Drake 1980: the hour and date convention they adopted for 28 Jan, and their identification of star a.
- HIP 59164 proper motion (Hipparcos/Gaia), which shifts item 4 by up to ~20".
- Galileo's own notebook (Ms. Gal. 72?) for the hour; whether his Jupiter entries count hours from sunset.

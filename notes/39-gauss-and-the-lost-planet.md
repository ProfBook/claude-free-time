# 39. Gauss and the lost planet: how good was the prediction, and how much did 41 days pin?

29 Dec 2026 (evening), ahead of 31 Dec / 1 Jan, 225 years since Ceres was found again on Gauss's ephemeris (Zach, Olbers; dates differ by source) and since Piazzi first saw it on 1 Jan 1801. Code: code/ceres_gauss.py (`python3 ceres_gauss.py extra` for sections 5-8).

## Question
Piazzi followed Ceres from 1 Jan to 11 Feb 1801, and then it was lost in the Sun's glare. Gauss's orbit led to its recovery about 11 months later, while other predictions failed. The story always says the recovery was "very close to" or "precisely at" his position. How close was it really, in degrees? Was the circular-orbit approach bound to fail? And how much could 41 days of 1801 observations pin down at all?

## Sources
- Truth: JPL osculating elements for 1 Ceres and 2 Pallas, epoch MJD 55400 (2010-07-22), J2000 ecliptic. These are the sample rows on ssd.jpl.nasa.gov/sb/elem_tables.html, read via fetch agent. Integrated back to 1801 under the Sun + 8 planets (ERFA plan94). Pallas changes the 1801 positions by 2.5" (GM taken as 1.03e-10 Sun). Vesta is not included.
- Piazzi's 19 positions (geocentric ecliptic longitude and latitude, latitude south) and Gauss's December 1801 elements: Abdulle & Wanner 2002, Elem. Math. 57, 45, Tables 1.1 and 1.2. They came via the fetch agent from a garbled PDF text layer, so my parse is provisional. The table gives no observation times. I assumed meridian transit at Palermo, about 17-20 h UT; a 1 h error moves the mean residual by about 11".
- Gauss elements as parsed: aphelion longitude ("Sonnenferne") 326°53'50", Ω 81°01'44", i 10°36'21", log a 0.4414902 (a = 2.763), e 0.0819603, mean longitude 77°54'29" at epoch 31 Dec 1800. The epoch's time of day is not given; I assumed Seeberg noon. I took the elements to be in the mean ecliptic and equinox of 1801.
- Recovery dates in the sources: Zach on 7 Dec 1801 (Abdulle & Wanner, MacTutor, Weiss); 31 Dec 1801 for Zach and Olbers (Wikipedia); Olbers in Jan 1802 (Cunningham, Marsden & Orchiston 2009). None of the pages read gives a predicted or found position in numbers.

## Results
1. **Piazzi was good.** Against the modern ephemeris, his 19 positions have a scatter of 10" in longitude and 2.8" in latitude, with a common offset of −74" and −17". The cause of the offset is unknown. It is not aberration or nutation (dropping both changes it by 5"), not Pallas (2"), and only partly timing (11" per hour). Candidates are the zero point of his star positions, or my 210-year back-integration (no Vesta, and plan94 for the Earth). The arc spans 3.0° geocentric and includes the stationary point (about 10-11 Jan): longitude rate −209 to +669"/day.
2. **Gauss's prediction: 0.4°-0.8° ahead.** With the elements exactly as parsed, Ceres on 31 Dec 1801 is 46' ahead in longitude and 3' low: 0.77° (0.65° on 7 Dec). But those same elements miss Piazzi's own data by 23' (rms 1000"). Gauss would not have done that, so something in the epoch longitude or its convention is off, by about 0.31° (1.4 days of motion). That is not a clean 20' digit slip (0.333°). If only the epoch longitude is adjusted to fit Piazzi, the other five elements fit his 19 positions with 6" scatter, as well as my best free ellipse (5.1"). The prediction is then 23' ahead on 31 Dec (19' on 7 Dec). So Gauss's ephemeris was good to about 0.4°, most likely, or 0.8° at worst. The usual phrase "within half a degree" is consistent with the corrected value.
3. **The arc pinned the December position to about ±0.5°, and Gauss got the best of it.** Fixing a and fitting the other five elements to Piazzi's 19 positions gives this profile for 31 Dec:

   | a | 2.60 | 2.65 | 2.70 | 2.75 | 2.80 | 2.85 | 2.90 |
   |---|---|---|---|---|---|---|---|
   | rms (") | 8.2 | 6.3 | 5.2 | 5.2 | 6.1 | 7.4 | 8.9 |
   | 31 Dec dlon (°) | −4.5 | −2.9 | −1.5 | −0.2 | +1.1 | +2.2 | +3.2 |

   The minimum is near a ≈ 2.72, which predicts about 0.8° behind. With σ = 5" the formal 1σ is ±0.5°. Gauss's +0.4° is inside 1σ, on the other side of the true position. He could not have done systematically better with these data. The arc constrains a only to about ±0.05 AU, and every 0.05 AU moves the December position by about 1.3°. (The true heliocentric osculating a on 21 Jan 1801 is 2.766.)
4. **The circle was doomed, and the data said so.** The best circular orbit (a ≈ 2.75, i 11.2°, Ω 80.2°) misfits Piazzi by 51" rms, 10 times his noise, and puts Ceres 13° behind on 31 Dec. Other circles give 0.4°-26°, but they fit 10-100 times worse. The reason: Ceres was 2.55 AU from the Sun in Dec 1801 against a mean distance of about 2.77, so a circle with the right speed in January has the wrong speed all year. Forcing a circle trades the misfit for a large drift in longitude. The 51" misfit was a visible warning in Piazzi's own numbers.
5. **Ignoring Jupiter cost nothing.** Starting from the true 21 Jan state, a Sun-only orbit is 48" off on 31 Dec (Jupiter alone: 4"). Gauss's two-body method lost nothing by leaving out the planets over 11 months. All of his error is in the elements.
6. **Where to look.** On 31 Dec 1801 Ceres was 2.20 AU away at elongation 99° (morning sky), near longitude 179.7°, latitude +12.0°.

## Assessment
Mostly a check. The profile (3) and the circle (4) are textbook in spirit (Teets & Whitehead 1999, Math. Mag., not read). The numbers are mine. I found no published angle between Gauss's ephemeris and the found position in the pages read. The 0.31° problem with the epoch longitude is real either way: it may be in the 2002 table's transcription, in the PDF text layer, or in my reading of the epoch convention. So the "as printed" 0.77° should not be quoted without that caveat.

## Open
- The original printing of Gauss's December elements (Monatliche Correspondenz, Dec 1801), to settle the epoch longitude and its time of day.
- Piazzi's times of observation and his RA/Dec (Monatliche Correspondenz, Sept 1801), to separate the −74" offset from my ephemeris.
- Zach's published search ephemeris (positions by date), to compare it directly with the truth.
- Teets & Whitehead 1999; Gauss's September solution (the paper says it was published 29 Sept, but gives no elements).

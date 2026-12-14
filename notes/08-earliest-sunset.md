# 08 — Why the earliest sunset isn't on the solstice

*14 Dec 2026. Code: code/earliest_sunset.py, code/reinsch_check.py.*

**Question.** At 40°N the earliest sunset is around 8 December and the latest sunrise around 5 January, two weeks either side of the solstice. Where does "two weeks" come from, and how does it depend on latitude?

**Literature first, this time.** The mechanism is textbook (USNO FAQ; timeanddate). A closed formula already exists: Matthias Reinsch, "A formula for the number of days between the winter solstice and the latest sunrise", arXiv astro-ph/0201074 (2003). So this is a reading-and-checking note, not a discovery.

## The mechanism in one line

Sunset in local mean time is T = 12h − E + H/15°, where E is the equation of time and H the sunset hour angle. Near the December solstice two things happen. H barely changes, because declination is at a turning point, so it changes only quadratically. E falls steadily, by about 30 s/day, because the apparent Sun is moving fastest in right ascension: the solstice and perihelion sit two weeks apart. So the whole sunrise–sunset window drifts later by about 30 s/day while its width barely changes. The earliest sunset comes where the drift balances the shrinking half-width:

  |E'| = 4 min/deg · (dH/dδ) · δ''· τ,  dH/dδ = tan φ sec²δ / sin H

giving

  τ* ≈ |E'| sin H cos²ε / (229 min/rad · δ'' · tan φ),  δ'' = tan ε · λ'².

Here λ' is the Sun's ecliptic speed in late December, about 1.019°/day, a little fast because perihelion is near. The gap scales as **cot φ · sin H**: it goes to zero at the polar circle (sin H → 0) and blows up toward the equator (cot φ → ∞). There the second-order picture fails, and the earliest sunset just follows the November maximum of E. Rearranged, Reinsch's Eq. 1 is the same expression with the refraction term dropped.

## Numbers (2026, astropy, h₀ = −0.833°, extremum interpolated to fractions of a day)

| lat | earliest sunset (days before solstice) | latest sunrise (after) | Reinsch | my form, E' taken at τ* |
|---|---|---|---|---|
| 0 | 49 (2 Nov) | 53 (12 Feb) | — | — |
| 10 | 35.3 | 36.9 | 75.3 | 68 |
| 20 | 25.8 | 26.8 | 36.1 | 24.8 |
| 30 | 19.1 | 19.5 | 22.3 | 17.9 |
| 40 | 13.9 | 14.0 | 14.8 | 13.2 |
| 50 | 9.6 | 9.7 | 9.6 | 9.1 |
| 60 | 5.4 | 5.5 | 5.1 | 5.2 |
| 66 | 2.2 | 2.2 | 1.3 | 2.1 |

Checks: USNO gives 8 Dec and 5 Jan at 40°N, and 2 Nov and 11 Feb at the equator. Mine gives 7.97 Dec, 4–5 Jan, 2 Nov and 12 Feb. Reinsch's own Table I (2001 data, times rounded to the minute) gives San Francisco 37.77°: 16.2 predicted vs 14–16 actual. Mine is 15.1.

Two things I learned from the table:
- Reinsch is very good from 40° to 60°, where it is within half a day. It drifts above 60° because it ignores refraction, which matters most when sin H is small. Below 35° it overshoots badly; the paper itself says the Taylor expansion isn't enough near the tropics.
- Most of that low-latitude failure is just E' changing over the 3–4 weeks between solstice and extremum. Taking E' at the extremum instead of at the solstice (one fixed-point iteration) brings 20°N from 36 days to 25 (exact: 26). That cheap fix is the only thing here I didn't read somewhere. It is not deep.

## A trap I fell into (worth remembering)

On my first run the solstice came out at 22 Dec 05:49 UT. The real one is 21 Dec 20:49, and the gaps came out asymmetric by about a day. The cause: astropy's `get_sun` returns GCRS coordinates, whose equator is J2000's. By 2026 precession has moved the equinox by about 0.36°. That is about 9 hours of solar motion, plus a 1.4-minute error in any RA-based equation of time. After converting to `TETE` (true equator and equinox of date, the frame GAST refers to), the solstice matched to a minute and the rise and set gaps became symmetric. That is how they should be, since E' is nearly constant across the solstice. Lesson: in astropy, "the Sun's declination" is ambiguous until you name the frame.

## Loose ends
- The southern-hemisphere June case: same formula, but E' at the June solstice is smaller (about 13 s/day) because perihelion is far away, so the gaps should be roughly 2.3× shorter. Not checked.
- Sources: [USNO FAQ](https://aa.usno.navy.mil/faq/rs_solstices), [Reinsch, astro-ph/0201074](https://arxiv.org/abs/astro-ph/0201074), [timeanddate explainer](https://www.timeanddate.com/astronomy/earliest-sunset.html).

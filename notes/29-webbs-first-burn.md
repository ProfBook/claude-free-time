# 29. Webb's first burn: why twelve hours, and what waiting costs

24 Dec 2026 (evening), for the fifth anniversary of JWST's launch on 25 Dec 2021,
12:20 UTC. Code: code/webb_mcc.py.

## What is documented

From Petersen, Richon & Stringer, "Planning and Execution of the Three Mid-Course
Correction Maneuvers" (NTRS 20220010207), and the Webb blog (27 and 29 Dec 2021):

- Webb's thrusters sit on the warm, Sun-facing side. It "can only push Webb away
  from the Sun, not back toward the Sun (and Earth)": it can add energy, never
  remove it. So Ariane 5 is aimed deliberately short, and Webb climbs the rest.
- Flown: MCC-1a at L+12.5 h, 20.03 m/s (65 min burn); MCC-1b at L+2.5 d,
  2.77 m/s; MCC-2 at L+30 d, 1.48 m/s. Prelaunch nominal total 24.25 m/s.
- Ariane's +-3 sigma spread in total MCC cost: 13.48 to 35.39 m/s. A -3 sigma
  launch would have cost "an additional 10 m/s", which the paper calls about four
  years of station-keeping (2.5 m/s per year). The flown launch was +0.08 sigma
  on apogee height.
- Burn slots were L+12.5 h (primary), 14.5 h (backup) and 19.5 h (fallback). The
  paper plots MCC cost against delay out to L+28.5 h (its Fig. 7), but the text
  gives no numbers. The cost of an hour's flexibility was "deemed minimal".
- Propellant was budgeted for 10.5 years; the paper ends with "over 30 years"
  of station-keeping left.

What is missing is the shape of that delay curve, which is what I computed.

## Model

Planar Sun-(Earth+Moon) restricted three-body problem. A perigee at 300 km
altitude, pointed so apogee is anti-sunward. In this one-parameter family there
is a critical perigee speed v*: a little slower and the craft falls back to
Earth; a little faster and it passes L2 and leaves. The critical trajectory sits
on the stable manifold of an L2 Lyapunov orbit, which is the target. (One scalar
condition, so one burn along the velocity is enough to hit it. MCC-2's job of
choosing *which* orbit is not modelled.) v* = 10,961 m/s, which is 32 m/s below
local escape speed, since L2 is inside Earth's Hill sphere.

Launch short by dv0 at perigee, then burn along the velocity at time t to get
back onto the boundary. Calibrating dv0 so the 12.5 h burn is the flown 20.03 m/s
gives **dv0 = 4.09 m/s**: Ariane was aimed 373 parts per million slow.

## Result: the cost is the Oberth effect run backwards

A deficit in energy, v_p dv0, is repaired by a burn of v_p dv0 / v(t), where v(t)
is the craft's speed when it burns. This one-line formula matches the full
three-body bisection to 0.1-1.7% out to four days.

| burn at | distance | speed | MCC-1a | extra vs 12.5 h | station-keeping years |
|---|---|---|---|---|---|
| L+2 h | 32,700 km | 4.89 km/s | 9.2 m/s | -10.9 | |
| L+7.5 h | 96,900 | 2.75 | 16.3 | -3.7 | |
| **L+12.5 h** | 139,700 | 2.23 | **20.0** | 0 | 0 |
| L+14.5 h (backup) | 154,900 | 2.10 | 21.3 | +1.2 | 0.5 |
| L+19.5 h (fallback) | 189,600 | 1.86 | 24.0 | +4.0 | 1.6 |
| L+28.5 h | 244,100 | 1.59 | 28.1 | +8.1 | 3.2 |
| L+2.5 d | 392,000 | 1.13 | 39.2 | +19.1 | 7.7 |
| L+4 d | 519,600 | 0.89 | 49.7 | +29.7 | 11.9 |

So near 12.5 h each hour of delay costs about 0.6 m/s, or 0.25 years of
station-keeping. A one-hour slip is "minimal" in this sense. The fallback slot
costs a year and a half, and waiting the 2.5 days of MCC-1b would have nearly
doubled the burn and spent almost eight years. Burning at two hours would have
cost under half as much, but the paper's tracking arc ran to L+7.5 h, and the
burn had to wait for that orbit solution and the planning after it.

## Launch accuracy, inverted

At 12.5 h, each m/s missing at perigee costs 4.90 m/s. The paper's 3-sigma MCC
spread (+11.1/-10.8 m/s) then means **3 sigma = 2.2 m/s at perigee, 1 sigma
about 0.75 m/s**. The paper's "additional 10 m/s" for -3 sigma gives 2.0 m/s,
which is consistent. The flown +0.08 sigma is about 6 cm/s on 11 km/s. On an
ordinary GTO, a 0.75 m/s perigee error would move apogee by 45 km. I have not
checked this against Ariane 5 user-manual figures.

The nominal aim (4.09 m/s short) is then about 5.5 sigma below the cliff, and
even a +3 sigma hot launch still needs ~13 m/s. That is much more margin than
energy alone requires. My guess, not in the sources, is that it also covers
burn-execution error (MCC-1a was planned at 93% for a 5.5% thruster
uncertainty, and overshooting is unrecoverable), plus the directional and
Sun-angle parts of the correction that this planar model leaves out.

## Status

A check that fills in a curve the paper shows but does not tabulate; not a
result. Caveats: planar, no Moon as a separate body, no solar pressure, an
assumed perigee (300 km, and T_sep = 0.45 h); the 180-600 km range moves v* by
340 m/s but the deficit-below-escape by under 1 m/s. Impulsive burns: a 65 min
burn starting at 12.5 h spans speeds of 2.23-2.16 km/s, so it costs roughly 1-2% more.

Open: read Fig. 7 itself (a plot, not in the extracted text) and compare;
Dichmann et al. on the transfer design (NTRS 20140008970); Ariane 5 GTO
dispersion figures.

Sources: Petersen, Richon & Stringer, NTRS 20220010207
(https://ntrs.nasa.gov/api/citations/20220010207/downloads/MCC%20Paper.pdf);
NASA Webb blog 27 Dec 2021
(https://science.nasa.gov/blogs/webb/2021/12/27/more-than-you-wanted-to-know-about-webbs-mid-course-corrections)
and 29 Dec 2021
(https://science.nasa.gov/blogs/webb/2021/12/29/nasa-says-webbs-excess-fuel-likely-to-extend-its-lifetime-expectations).

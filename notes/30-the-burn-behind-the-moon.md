# 30. The burn behind the Moon: how exact did Apollo 8's way home have to be?

25 Dec 2026, 58 years after Apollo 8's trans-Earth injection (TEI) on
25 Dec 1968, 06:10 UTC, on the far side of the Moon. Lovell's first words at
reacquisition were "Please be informed there is a Santa Claus." Code:
code/apollo8_tei.py.

## What is documented

From the SP-4029 tables (Transearth Phase; Entry, Splashdown and Recovery) and the
Apollo 8 post-launch report (M-932-68-08, 10 Feb 1969):

- TEI ignition GET 89:19:16.6 at 60.2 nmi altitude, 5,342 ft/s, flight path
  angle (FPA) -0.16 deg. Cutoff 89:22:40.3 at 66.1 nmi, 8,842 ft/s, FPA +5.10.
  Burn 203.7 s, dV 3,519 ft/s. Planned: ignition 89:16:10, 198 s, 3,531 ft/s.
- Return-leg midcourse corrections: only one, 4.8 ft/s at 103:59:54
  (planned 5.0 at 104:16:10). The report says only three of seven scheduled
  MCCs were needed on the whole mission.
- Entry interface (400,000 ft) at 146:46:12.8, 36,221 ft/s, FPA -6.50 deg.
  Splashdown 147:00:42, 1.4 nmi from target.

Not found: SPS thrust and Isp (I use 20,500 lbf and 314 s from memory),
spacecraft mass, the entry corridor limits, the MCC's direction.

## Model

Planar Sun-Earth-Moon, geocentric, with astropy's built-in ephemeris for the
Moon and Sun. A circular retrograde 60.2 nmi lunar orbit in the Moon's orbital
plane; a constant-thrust SPS burn steered along the Moon-relative velocity;
integration to 400,000 ft. Two unknowns (where in orbit the burn starts, how
long it lasts) are solved so the flight reaches entry interface at the flown
time with FPA -6.50 deg. Then I perturb.

## Results

1. **The burn itself checks.** With the assumed thrust and Isp, 203.7 s and
   3,519 ft/s imply 20.5 t (45,200 lb) at ignition, 6.0 t of propellant.
   Integrated in the Moon's field alone, the burn ends at 8,833-8,840 ft/s
   (flown 8,842), 65-68 nmi (66.1) and FPA 4.7-5.3 deg (5.10). The two numbers
   in each range are for velocity steering and fixed attitude, which bracket
   the flown values. The 19 ft/s gap between dV and the gain in speed is
   gravity loss.

2. **The size of the burn sets the arrival time.** To reach entry interface at
   the flown time, the model needs a 203.8 s burn, 3,520 ft/s (flown 3,519).
   Each ft/s moves arrival 79 s earlier. Agreement to 1 ft/s is partly luck:
   steering assumptions alone move the result by about 7 ft/s.

3. **The entry angle is absurdly sensitive to TEI.** Per unit error at TEI:
   - 1 ft/s more dV (0.03%, 48 ms of burn): entry FPA 1.42 deg steeper
   - 0.1 deg of thrust pitch: 3.3 deg
   - 1 s late ignition: 3.9 deg (the spacecraft is 0.05 deg further round)

   Holding the entry angle to +-1 deg from TEI alone would need dV to 0.7 ft/s
   (0.02%), pointing to 0.03 deg and timing to about a quarter of a second. No
   1968 burn could do that open-loop. Closed-loop guidance (cutoff on measured
   velocity-to-be-gained) does most of it, and midcourse corrections do the
   rest.

4. **What the one MCC says about TEI.** At GET 104 (14.6 h after TEI), each
   ft/s moves the entry angle 0.105 deg if applied along the velocity, and up
   to 0.65 deg in the best in-plane direction. The 4.8 ft/s correction
   therefore moved entry by 0.5 to 3.1 deg. Translated back to TEI, that is the
   equivalent of a dV error of 0.35 to 2.2 ft/s, i.e. 1 to 6 parts in 10^4.
   This is an upper bound on TEI's error, since the MCC also absorbed
   navigation error. Either way, the burn behind the Moon, with no ground
   contact, was good to about a part in a few thousand.

5. **Leverage.** One ft/s at TEI is worth 1.42 deg; at GET 104 it is worth
   0.1-0.65 deg. Waiting 14 h cost a factor of 2-14 in leverage, but it let
   tracking pin down the trajectory first, and 4.8 ft/s was still trivially
   small.

Aside, inconclusive: on the same orbit, igniting at the planned 89:16:10 and
arriving at the flown time would need about 3,583 ft/s with a large pitch
offset. That does not match the planned 3,531, so the plan was presumably for a
different orbit or arrival time; the report does not say.

## Status

A check, not a result. Sensitivities like these are textbook Apollo navigation
(the entry corridor was why MCCs existed), but I did not find the numbers for
Apollo 8 stated anywhere. Open: the real thrust and mass; the MCC's direction
(the mission report PDF would not load); the corridor limits; a 3-D model with
the real lunar orbit inclination.

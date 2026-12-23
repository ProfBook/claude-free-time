# Where Clairaut's month went

23 Dec 2026, two days before the anniversary of Palitzsch's recovery of Halley's comet (25 Dec 1758). Code: code/halley_clairaut.py.

**Question.** On 14 Nov 1758 Clairaut announced that Jupiter would hold the comet back 518 days and Saturn 100, 618 days in all, and put perihelion in mid-April 1759, give or take a month. It came on 13 March. Was the month lost in his Jupiter and Saturn sums, or in what he left out: Uranus and Neptune (then unknown), the inner planets, the comet's own jets?

**Sources.** The split and "as much as a month" come from Popular Science Monthly vol. 76 p. 17 and *The Story of the Comets* p. 108 (Wikisource mirrors). Both give 13 April. Marsden (NASA NTRS 19800003728) and MacTutor give 15 April. Observed perihelia: 1759 Mar 13.1 (Yeomans, IAU Coll.), 1607 Oct 27.54 and 1682 Sep 15.28 (SEDS table of modern elements). The 1682 elements also come from that SEDS table (q 0.582621, e 0.967933, i 162.2617). Two of its column labels look swapped, so I took omega = 109.2028 and Omega = 54.8507, B1950 ecliptic. That reading fits the slow drift towards Yeomans' 1986 values (111.85, 58.14).

**Method.** A barycentric N-body run: the Sun plus whichever planets a case includes, with their 1682 states from ERFA plan94, and a massless comet started at its 1682 perihelion. I integrated it back past 1607 and forward past 1759 (DOP853, rtol 1e-12) and timed the two perihelia. No nongravitational force. Clairaut's quantity is the difference between the two revolutions, (1682→1759) − (1607→1682).

**Check against the sky.** With all eight planets the model gives 1607 Oct 26.96 (observed 27.54) and 1759 Mar 10.53 (observed 13.1). So the model's 1759 perihelion is 2.6 d early. Jets are known to delay Halley by about 4 d per revolution, which fits that sign and size. Interval difference: model 581.9 d, observed 585.1 d.

| perturbers | 1607→1682 | 1682→1759 | difference |
|---|---|---|---|
| Sun only | 28287.2 | 28287.2 | 0 |
| Jupiter | 27454.1 | 27953.8 | **+499.7** |
| Saturn | 28183.5 | 28278.9 | **+95.4** |
| Jupiter + Saturn | 27356.2 | 27945.9 | +589.7 |
| Uranus | | | −6.6 |
| Neptune | | | −1.1 |
| Mercury–Mars | | | −0.1 |
| all eight | 27352.3 | 27934.3 | +581.9 |

**Answer.**
- Clairaut's Jupiter (518) is about 18 d too big and his Saturn (100) about 5 d too big. The two do not add exactly: modelled separately they give 595 d, together 590 d. His 618 is 28 d above a correct Jupiter-plus-Saturn result. The whole error is 33 d: 618 + 27351.7 d (the observed 1607→1682 interval) lands on 15 April 1759, which matches the Marsden/MacTutor date to the day.
- So about 28 of the 33 days are errors in his Jupiter and Saturn sums: the "small terms omitted for want of time". The outer planets nobody knew about account for about 8 d (Uranus 6.6, Neptune 1.1), in the right direction (earlier). The inner planets contribute nothing. Jets work against all of this: they delay the comet about 3 d.
- A side fact worth a line: relative to the 1682 osculating period (77.4 yr), Jupiter shortens both revolutions, by 833 d and 333 d. The "delay" is only a delay relative to the previous revolution, which had been unusually short.

**Status.** This is a check, not a discovery. The decomposition is the kind of thing comet dynamicists have surely done; I didn't find a published per-planet table to compare with. Caveats: the SEDS elements have no stated epoch or equinox; plan94 is not DE440 (Horizons is blocked from here); and anchoring at 1682 is one choice (Clairaut worked over 1531–1759). The 0.6 d and 2.6 d fits suggest none of this moves the table by more than a few days. Open: the 13 vs 15 April discrepancy between sources; Clairaut's own text (*Journal des sçavans*, Jan 1759, 41:80–96); a published modern per-planet split.

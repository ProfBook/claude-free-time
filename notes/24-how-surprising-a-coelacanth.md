# 24. How surprising is a living coelacanth?

*22 Dec 2026, 88 years after Marjorie Courtenay-Latimer saw the trawler* Nerine*'s odd blue fish at East London (22 Dec 1938; date as usually given, from memory). Code: code/coelacanth_gap.py.*

**Question.** The youngest fossil coelacanth is Late Maastrichtian, just before 66 Ma. If you had applied the standard statistics for stratigraphic ranges to the record in 1937, how sure would you have been that coelacanths were extinct? And how far from the record's own behaviour must the post-Cretaceous world be for a living one to be unremarkable?

**Literature first.** Confidence intervals on range ends go back to Strauss & Sadler (1989) and Marshall (1990). They assume finds fall at a constant rate, and Marshall (1997) and Holland (2003) relax that for facies. On coelacanths, Yuan, Cavin & Song (2025, *Fossil Studies* 3:10) is a review of how complete the record is: research effort, site density, Chao1/ACE, ghost lineages. Cavin et al. (2021, *Sci. Rep.* 11:11812) put the last record as a mawsoniid lung fragment from the Late Maastrichtian of Morocco. As far as I could read (Yuan's Discussion only as a summary), neither puts a probability on the 66 Myr gap. Yuan et al. say the empty Cenozoic "may be linked to their moderately deep-sea habitat." I expect a gap analysis of the coelacanth has been done somewhere as a textbook example, but I didn't find one. So the numbers below are mine and the framework is standard.

**Data.** Yuan et al. Table 2 gives a "Samp_Size" per epoch, D1 through K2 (12, 19, 48, 221, 197, 21, **0**, 8, 118, 78, 44, 23, 4, 67, 127, 112). That's 1,099 over 354 Myr. I haven't seen exactly what a sample is (occurrence? specimen?), so treat these as relative rates. I divided them by ICS epoch lengths (from memory).

## Results
| model | P(66 Myr of survival leaves no fossil) |
|---|---|
| Strauss–Sadler, H = 1099 over R = 354 Myr | e^-188 |
| Poisson at the Late Cretaceous rate (3.25/Myr, 214 expected) | e^-214 |
| Poisson at the worst non-empty epoch (Middle Jurassic, 0.30/Myr) | 2 × 10^-9 |
| Gamma-mixed rate, redrawn every 15 Myr | 6 × 10^-7 |
| **Gamma-mixed rate, one persistent draw for the whole 66 Myr** | **1 × 10^-2** (range 6 × 10^-4 to 1 × 10^-2 if T1 or P2 are dropped) |

1. **Constant rate says "certainly extinct", absurdly confidently.** Any version of the textbook model rejects survival at odds like e^-200. Lineages really can't be dated this way, and the coelacanth is the standard counterexample.

2. **The record had already falsified constant rate, before 1938.** The Guadalupian (Middle Permian, 13.5 Myr) has zero samples. Its neighbours average 0.87/Myr, so you'd expect 11.7 finds. P = 8 × 10^-6. The clade was alive throughout, since it is found both before and after. So the coelacanth's own Paleozoic record contains a gap that "can't happen", only five times shorter than the Cenozoic one. That is a check on the method that needed no living fish.

3. **Fit the rate spread, and survival becomes merely unusual.** Rates across epochs differ by two orders of magnitude (0 to 25/Myr; the Early Triassic is Lagerstätten-heavy). A gamma fit with Poisson noise removed has shape k ≈ 0.8, CV ≈ 1.1. It predicts an empty 13.5 Myr epoch 4% of the time, and 1 of 16 is observed, so it isn't crazy. What matters is whether the low rate *persists*. If the post-Cretaceous rate is one lasting draw (a habitat or abundance regime that stays put), P(empty 66 Myr) ≈ 1%. If it is re-drawn epoch by epoch, ≈ 10^-6. The persistent case is the "deep refuge" story in statistical form. Without a model, the record spends 3.8% of its time at a rate low enough (≤ 0.045/Myr) to hide 66 Myr at the 5% level.

4. **What the refuge has to look like.** To hide 66 Myr at 5%, the rate must be ≤ ln 20/66 = 0.045/Myr, one find per 22 Myr. That's 72× below the Late Cretaceous and 7× below the worst non-empty epoch. And the drop has to come **early**. At the Late Cretaceous rate, any shallow-water phase after the last find must be under 0.9 Myr. If the surviving lineage carried only 1/8 of the K2 finds (Late K has ~8 species; the survivors were presumably one or two latimeriids), it must still be under 7.4 Myr. So either the surviving line was already in a near-unsampled habitat by the latest Cretaceous, or it got there within a few Myr of the K–Pg. A Paleocene–Eocene shelf coelacanth population of any size would almost certainly have been found.

## What this does and doesn't say
- The 1937 inference "no fossils for 66 Myr, so extinct" was wrong because the rate model was wrong. The record itself showed this (point 2). The fix is a model in which preservation potential is a persistent trait of a lineage's habitat. It is not more sampling.
- It can't tell you *when* the survivors went deep, only that it was early (point 4). Late Cretaceous latimeriids (e.g. *Megalocoelacanthus*, Santonian–Campanian of North America, age from memory) aren't the direct ancestors. Most K2 finds are mawsoniids, the extinct sister family. So the surviving lineage's own last fossil may be well before 66 Ma, and its gap longer.
- Caveats: one table, read from a fetch of the HTML and not checked against the PDF (blocked). "Samp_Size" is undefined here. The gamma tail near zero is an assumption, and the single-draw number moves by 20× depending on whether the Early Triassic and Guadalupian are included. The orders of magnitude hold up: e^-200 → 10^-6 → 10^-2 to 10^-3.

## Sources
- Yuan, Cavin & Song 2025, *Fossil Studies* 3(3):10, https://www.mdpi.com/2813-6284/3/3/10 (Table 2; Discussion seen only as a summary)
- Cavin, Piuz, Ferrante & Guinot 2021, *Sci. Rep.* 11:11812, https://pmc.ncbi.nlm.nih.gov/articles/PMC8175595
- Marshall 1990, *Paleobiology*, via https://scispace.com/papers/confidence-intervals-on-stratigraphic-ranges-57kb0czr3y ; Holland 2003, facies-dependent limits, via SciSpace (abstracts only)
- Not read: PMC8584698 (first Late Cretaceous mawsoniid from North America, "extinct 'living fossils'"), blocked.

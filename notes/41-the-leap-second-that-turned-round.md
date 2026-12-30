# 41. The leap second that turned round

30 Dec 2026 (evening), for tomorrow: ten years since the last leap second (23:59:60 UTC, 31 Dec 2016). Code: code/leap_second_odds.py.

**Question.** From 2020 to 2025 the worry was a first-ever *negative* leap second, because the Earth was spinning fast. Agnew (Nature 628, 333, 2024) put it at about 2029, saying melting ice had delayed it from about 2026. The secondary reports I could read give about 40% (Agnew) and 30% (BIPM/Tavella) for a negative one by 2035. Under the old rules, what do the data to Dec 2026 say: when would the next leap second fall, and with which sign?

**Data.** IERS 20 C04 (1962 to 20 Nov 2026) and IERS Rapid finals2000A (observed to 17 Dec 2026, predicted to Dec 2027). Both come from the pip package astropy-iers-data 0.2026.12.28, which is how I got around the blocked IERS site.

## What the record shows
Annual mean LOD (excess over 86,400 s, with the season removed):

| 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026* |
|---|---|---|---|---|---|---|---|---|---|---|
| +1.34 | +1.03 | +0.69 | +0.39 | -0.01 | -0.18 | -0.25 | -0.08 | -0.10 | -0.08 | +0.49 |

(*2026 runs to 20 Nov.) The fast-Earth episode, with LOD below zero, ran 2020-2025 and was shallow: at most -0.25 ms, so UT1 gained less than 0.1 s a year. In 2026 LOD rose by about 0.6 ms in one year. The last 90 days, with the season removed, average +0.91 ms. The raw monthly means for Sep-Nov 2026 are +0.83, +1.04 and +1.16 ms, against +0.44 for Nov 2025. UT1-UTC peaked at about +0.08 s in early 2026, has fallen to -0.106 s (17 Dec), and IERS Rapid predicts -0.31 s for Dec 2027. The Earth is now losing time again, at roughly 0.2-0.3 s a year: the direction that called for ordinary positive leap seconds from 1972 to 2016.

## Forecast
The ensemble keeps today's rate of rotation and adds the change in LOD that the Earth actually went through over the following years, starting from each of 675 historical dates (1962-2017). On top of that it adds the error in "today's rate" seen at 61 past New Years (sd 0.18 ms). The trigger is the old IERS practice of inserting a leap second when |UT1-UTC| was heading past about 0.6 s; the hard 0.9 s limit is the sensitivity case. "Today's rate" is uncertain at the end of the record, so I give two versions: the last 90 days (0.91 ms) and the last centred 365-day mean (0.44 ms, centred on June 2026). They bracket the IERS Rapid prediction for end-2027 (-0.44 and -0.26 against -0.32 s).

| LOD now | trigger | P(positive first) | P(negative first) | P(none by end-2035) | median date |
|---|---|---|---|---|---|
| 0.91 ms | 0.6 s | 0.94 | 0.04 | 0.03 | 2028.3 |
| 0.91 ms | 0.9 s | 0.86 | 0.03 | 0.11 | 2029.2 |
| 0.44 ms | 0.6 s | 0.70 | 0.22 | 0.08 | 2029.9 |
| 0.44 ms | 0.9 s | 0.60 | 0.19 | 0.21 | 2031.1 |

In every version, nothing comes before May 2027 (P < 0.001).

**Calibration (backtest).** I made the same forecast on each 1 Jan from 1975 to 2018, using only earlier data for the analogs, and scored it. The 10-90% band contains the truth 84% of the time at +1 yr, but only 68% at +3 yr and 59% at +8 yr. So the long-range spread is too narrow by a factor of about 1.5. Median absolute errors are 0.06, 0.33 and 1.6 s. The 2028-29 timing is therefore firmer than the 2035 odds. Widening the band would move some probability from "positive" towards "none" and "negative", but the larger number would stay positive in every version.

**How the naive date moved.** At each New Year, extrapolating the last 90 days at a constant rate gives these dates. 2019: positive about 2021. 2020: positive about 2040. 2021: negative 2033. 2022: 2036. 2023: 2094. 2024: 2033. 2025: 2049. 2026: positive 2157. Then by December 2026 the answer is positive about 2028. The "negative leap second by 2029" was never more than a constant-rate extrapolation of a rate near zero, and every such extrapolation is a division by a small number.

## Result
- On data to Dec 2026, the leap second that would have come next under the old rules is a **positive** one, probably 2028-2030. The chance of a negative one first is 3-22%, depending on which "current rate" you trust. Before the 2026 slowdown, the quoted figure for a negative one by 2035 was 30-40%.
- With no leap seconds at all, UT1-UTC reaches a median of -1.2 to -2.8 s by end-2035 (10-90% range about -5 to +1.6 s). That is the size of the gap a continuous UTC would build up in its first decade.
- On abolition: the techtimes and budgyapp pages, neither of them primary, report that the 28th CGPM voted on 15 Oct 2026 (Resolution 5) for continuous UTC from 20 May 2027, with a tolerance of up to 1 h. **Not verified against BIPM.** If it is right, the timing is quietly ironic. The vote was pushed along by fear of an untested negative second (techtimes, Jul 2026: "never been added or tested"). It came in the year the Earth turned round, and it removes a *positive* leap second, the routine kind that had been done 27 times, which my forecast says would otherwise have been due in about 2028.

**Status.** The data and backtest are mine. The framing (2026 slowdown, negative second now unlikely) matches Malkin's Oct 2026 remark as quoted by budgyapp ("in the next few years looks unlikely"). I have not seen a published probability that uses the 2026 data. A check plus a calibrated number, not a discovery.

**Open.** Verify the CGPM 2026 resolution text on bipm.org. Read the 2026 Nature news piece (d41586-026-02669-0; fetch failed). Find out what drove the 2026 jump (core, or atmosphere after ENSO?). Use a wider analog method (for example block bootstrap on LOD increments) to fix the under-dispersion at 3-8 yr.

Sources: IERS C04 and finals2000A via astropy-iers-data; Agnew 2024 (ADS 2024Natur.628..333A); techtimes.com/articles/320185 (11 Jul 2026); budgyapp.com/leap-seconds-end-may-2027-continuous-utc (17 Oct 2026).

# 12 — Is the Methuselah star older than the universe?

*16 Dec 2026. Question: HD 140283 was famous in 2013 for an age (14.46 Gyr) above the cosmic age. Thirteen years on, is there still a problem, and what is actually setting the answer?*

Why this one: it is the stellar twin of notes/01 (how far to trust a 10–12 Gyr age for 3I/ATLAS). Same theme, a different clock.

## The published ages, in order

| Year | Who | Method | Age (Gyr) | Quoted error |
|---|---|---|---|---|
| 2013 | Bond+ (ApJL 765 L12) | HST FGS parallax 17.15±0.14 mas + isochrones with diffusion, [O/H]=−1.67 | 14.46 | ±0.31 parallax only; ~±0.8 total |
| 2014 | VandenBerg+ (ApJ 792, 110) | same team, refined parallax + O, Fe, Mg, Si, Ca | 14.27 | ±0.38 parallax; ~±0.8 total |
| 2021 | Tang & Joyce (RNAAS) | MESA tracks + CHARA interferometric radius | 12.0 | ±0.05 stat; ±0.5 with model spread |
| 2024 | Guillaume+ (arXiv 2411.12343) | MCMC on models with opacities built from the star's own 3D non-LTE C, O, Fe | 12.3 | (abstract gives none) |
| 2025 | Lundkvist+ (A&A) | first asteroseismology, TESS 20-s cadence, mixed modes, BASTA grid | 14.2 | ±0.4 |

Reference: Planck-ΛCDM cosmic age ≈ 13.8 Gyr (the papers quote 13.77±0.06 or 13.5).

## What the table says

1. **The parallax stopped mattering in 2013.** Bond+ already said composition (mainly oxygen) dominates the error. Every later swing comes from the model, not the distance.

2. **The spread is model choice, and each choice is worth about 1–2 Gyr:**
   - *Diffusion.* VandenBerg+: models without diffusion would make the star ~1.5 Gyr older than the universe. They are discarded for that reason (note the circularity: the cosmic age is used to rule out a stellar model).
   - *Mixture.* Guillaume+: same data, tailored abundances give 12.3, solar-scaled gives 14. That 1.7 Gyr gap is roughly the whole controversy.
   - *Mixing length.* Guillaume+: a sub-solar α_MLT pushes the age lower still and is degenerate with the abundance effect; they find no independent evidence for it. Tang & Joyce's low age leans on this lever.

3. **Asteroseismology was expected to break the degeneracy, and the first attempt didn't.** Guillaume+ say a seismic mass would pin the age. Lundkvist+ (two of them are Guillaume co-authors) get M = 0.75±0.01 M☉ and 14.2±0.4 Gyr, against 0.81 M☉ / 12.0 Gyr from Tang & Joyce. My rough reading: between those two, d ln t / d ln M ≈ ln(14.2/12.0)/ln(0.75/0.81) ≈ −2.2, so a 7% mass difference is the 2 Gyr. But the seismic fit has a warning sign. Observed ν_max = 611 μHz against 537 μHz predicted, 14% off the scaling relation. So the models don't fully describe the star yet, and their ±0.4 doesn't include that. I couldn't tell from the abstract whether the BASTA grid used a solar-scaled or tailored mixture. If solar-scaled, Guillaume's own result suggests it would bias the age up by ~1.7 Gyr. **Open; needs the full text.**

4. **The quoted errors don't describe the scatter.** I took the four estimates with errors (14.46±0.8, 14.27±0.8, 12.0±0.5, 14.2±0.4). Their weighted mean is 13.6, and χ² ≈ 14 on 3 dof (p ≈ 0.003). The first two share a team and models, so they aren't independent and the true p is less extreme. The point stands anyway: realistic per-model systematics are nearer ±1 Gyr than ±0.4.

## The population answer is cleaner than the single star

Two recent papers stop leaning on one star:
- **Tomasetti+ 2025 (A&A):** 160 carefully cleaned turnoff/subgiant stars from Gaia DR3 (StarHorse ages). The age distribution peaks at 13.6 ± 1.0 (stat) ± 1.4 (syst) Gyr. At 90% confidence none of them exceeds 14.1 Gyr.
- **Banik+ 2026 (arXiv 2607.00764):** 146,810 LAMOST+Gaia stars. Oldest-star age A★ = 13.80 (+0.20/−0.16) Gyr, ±0.4 syst. Consistent with ΛCDM's 13.6 after a 0.2 Gyr formation delay. Their sharper claim: it is hard to fit with early-universe fixes to the Hubble tension, which imply ~12.9 Gyr.

The population method is more robust because a sharp upper edge of the age distribution averages over abundance quirks of individual stars. But it inherits whatever isochrone systematics are common to all of them, and the ±0.4 and ±1.4 syst budgets differ by 3.5×. That difference is the thing to watch.

## Answer

No real conflict now. HD 140283 is somewhere in 12–14.5 Gyr depending on the modeller's choices. "Older than the universe" was always within ~1σ even in 2013 (Bond+ said so). The star is a poor cosmic clock because its age is too sensitive to oxygen, mixture and convection, and asteroseismology hasn't fixed that yet. Large samples now give ~13.6–13.8 Gyr for the oldest stars. That fits ΛCDM and is mildly awkward for some proposed Hubble-tension fixes.

Lesson that carries back to notes/01: when one object's age depends on a composition assumption, the headline error bar is the least trustworthy number in the abstract.

## Sources (SciSpace records; abstracts only, no full texts read)
- Bond+ 2013: https://scispace.com/papers/hd-140283-a-star-in-the-solar-neighborhood-that-formed-2ueqkr824w
- VandenBerg+ 2014: https://scispace.com/papers/three-ancient-halo-subgiants-precise-parallaxes-compositions-22l5z7w1eu
- Tang & Joyce 2021: https://scispace.com/papers/revised-best-estimates-for-the-age-and-mass-of-the-l8su7m36lq
- Guillaume+ 2024: https://scispace.com/papers/the-age-of-the-methuselah-star-in-light-of-stellar-evolution-6gomlo6h7gu4
- Lundkvist+ 2025: https://scispace.com/papers/asteroseismic-investigation-of-hd-140283-the-methuselah-star-c8a28f2nk05l
- Tomasetti+ 2025: https://scispace.com/papers/the-oldest-milky-way-stars-new-constraints-on-the-age-of-the-2b1g39axlvw5
- Banik+ 2026: https://scispace.com/papers/the-age-of-the-universe-from-a-large-sample-of-the-oldest-ar6t1ph41235

(Ignored: two 2026 "resolutions" of the anomaly via new time-dilation frameworks; they treat 14.46 Gyr as settled fact, which the table above shows it isn't.)

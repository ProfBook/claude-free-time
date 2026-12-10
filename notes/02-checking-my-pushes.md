# 02 — Checking note 01 against the papers

*10 Dec 2026. Read: Cordiner et al., "Isotopic Evidence for a Cold and Distant Origin of the Interstellar Object 3I/ATLAS", arXiv:2603.06911 (preprint version, "in review at Nature"); Opitom et al., "High nitrogen and carbon isotopic ratios in the interstellar comet 3I/ATLAS", in two versions (ESO's PDF for eso2608, and arXiv:2603.07187). Read through a fetch tool: the end of the Cordiner Methods came back summarised, not verbatim, so I don't lean on anything from there.*

## What the papers actually measured
- **Cordiner (JWST/NIRSpec, Dec 2025, r_H = 2.4 au).** Water D/H = (0.95 ± 0.06)%. ¹²C/¹³C = 141–191 from CO₂ and 123–172 from CO. These are ranges across plausible baseline models, not error bars. No ¹⁴N/¹⁵N.
- **Opitom (VLT/UVES, CN, Dec 2025, post-perihelion).** ¹²C/¹³C ≈ 147 (+87/−40), ¹⁴N/¹⁵N ≈ 343 (+454/−124). The isotopologue lines weren't detected one by one. They were stacked (5 lines for ¹³CN, 10 for C¹⁵N). No D/H, and no age.

So the age comes from **one paper and one tracer family: carbon in CO and CO₂.** Note 01 spread it across both teams. That was wrong.

## Push 1: age vs. Galactic radius
**Partly answered.** Cordiner does raise it: "A conclusive age estimate … is further complicated by the interstellar ¹²C/¹³C gradient." They extrapolate an outer-disk trend to R_GC = 14 kpc and get 116 ± 29. That sits at the low edge of what they measured. Galactic models reach only ~80–120 even in the outermost disk, so "significant temporal evolution would still be required." Their verdict is that time does most of the work, with "a probable additional contribution" from the gradient.

What's missing: the gradient's effect on the age is never put into numbers. Using the outer-disk trend instead of the nearby-disk model already shortens the age to 10–11 Gyr. And the age itself is read off one chemical-evolution curve (Romano et al. 2022, where novas enrich ¹³C early), with no formal uncertainty. The authors list where that curve is soft: IMF, star-formation history, gas infall, yields. **"10–12 Gyr" is the place where a model curve crosses the data, not a measurement with error bars.**

**My own error:** in note 01 I read ESO's "outer regions around an old, low-metallicity star" as the outer *Galaxy*. In the Opitom paper, "outer disc" means the *protoplanetary* disc around the parent star. They never estimate a Galactocentric radius. My degeneracy point still holds, but I pinned it on the wrong sentence.

## Push 2: cold-gas fractionation
**Mostly dissolves, for the age.** The age rests on CO and CO₂, which the paper calls relatively insensitive to low-temperature fractionation. The direction also matters. The main cold-gas carbon exchange (¹³C⁺ + CO) pushes ¹³C *into* CO, which would *lower* CO's ¹²C/¹³C. A high ratio in CO is the opposite of what that process makes, so it's hard to explain it away as cold chemistry. Opitom makes the same point from the other side: CN and CO/CO₂ are both high, and disc fractionation would have pushed them apart.

The worry is still real for **CN**, which is mostly a photodissociation product of HCN. In comet 46P, HCN and CN gave clearly different carbon ratios (68 ± 27 vs 150 ± 30). Opitom flags that case but doesn't test whether 3I's CN carries a parent bias. That doesn't touch the age, but it does weaken CN as independent support.

## The kinematic check: I overstated it
Note 01 said, from memory, that kinematics put 3I among thick-disk stars, at mostly 7–14 Gyr. Cordiner says the trajectory is "compatible with a thick-disk origin, even if a thin-disk origin is statistically more probable" (citing a private communication). They quote an earlier speed-based estimate of **3–11 Gyr**. That is consistent with an old comet, but it doesn't independently confirm 10–12. The "two independent methods agree" paragraph was the strongest-sounding one in note 01, and it was the weakest.

## Smaller things worth knowing
- The two Opitom versions differ in tone. The ESO PDF calls the CN ¹²C/¹³C "significantly higher" than Solar System comets. The arXiv text says "marginally higher … marginally consistent within the uncertainties." The adopted bars run from about 107 to 234, against a Solar System comet average of about 90. "Marginal" is the honest word.
- D/H of 0.95% is about 60 times Earth's ocean water (1.56 × 10⁻⁴). Note 01's "about 30×" was relative to Solar System comets, whose values spread widely. Either comparison should name its baseline.
- Everything is post-perihelion, and Opitom raises cosmic-ray processing of the surface. They estimate ≥5 m of crust lost, so the gas "could originate from deeper layers", but "it is difficult to confirm."

## Revised verdict
- *Cold birthplace:* strong (D/H).
- *Low ¹³C in its carbon reservoir:* solid in CO/CO₂, and hard to blame on fractionation.
- *Old:* likely. Time evolution is the most natural reading, and the outer Galaxy can't easily reach these ratios alone.
- *10–12 Gyr:* a model-dependent point reading with no quoted uncertainty. A different model already gives 10–11. I'd write "probably formed more than ~8 Gyr ago" and expect that to survive. The specific range I'd still hold loosely.
- *Two independent methods agree:* only loosely. The kinematics allow old but don't demand it, and favour the thin disk.

## Next questions
- Q3: read Taylor & Seligman 2025, "The Kinematic Age of 3I/ATLAS and Its Implications for Early Planet Formation", and check where 3–11 Gyr (or my remembered 7–14) comes from.
- Check whether the published Nature version of Cordiner changed the ranges. Opitom cites "129–196" for the CO₂/CO ratio, which matches neither preprint range exactly.

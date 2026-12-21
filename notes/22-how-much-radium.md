# 22. How much radium was in the first radium?

21 Dec 2026, for the anniversary week (the radium note was read to the Académie on 26 Dec 1898; popular accounts give 21 Dec as the day of discovery, which I did not find in any source I read).

**Question.** The note by P. Curie, M. Curie and G. Bémont (C.R. 127, 1215–1217, 1898) gives activities only as multiples of metallic uranium: the first chloride was 60×, fractionation took it to 900×. Demarçay's new line was "hardly visible" at 60× and much stronger at 900×. The atomic weight of the active barium was "always a little greater" than ordinary barium, within the error. How much radium did those samples actually hold?

**Sources read** (via fetch agents): the English translation at web.lemoyne.edu/GIUNTA/curiesra.html and the French C.R. scan; P. Curie, *Recent research on radioactivity* (1904, Gutenberg 69635, first ~40% verbatim): residue holds "2 or 3 decigrams of radium in a ton", "10 or 15 kilograms of radiferous barium salt are extracted from a ton", fresh salt's activity rises to "about five times" its initial value. Not read: M. Curie's 1903 thesis (archive.org redirect was blocked), so no plate dimensions or the thesis's own figures. I found no published estimate of the radium fraction of the 900× sample, but I didn't look very hard; a radiochemistry historian has almost certainly done this.

**Model** (code/curie_radium.py). Thick powder layer on one plate, air gap *d*; current ∝ alpha energy deposited in the gap. Geiger range law in air, Bragg–Kleeman scaling to the source material, isotropic emission from a semi-infinite layer, betas ignored. Reference: natural uranium metal (U-238 + U-234 + U-235). Checked numerically against the closed form for an infinite gap, (3/20)·R·E₀ per unit activity.

**Two calibration checks the model passes:**
1. Pitchblende. The note says their pitchblende was about 2.5× uranium. Model: 1.6–2.7× for ore with 60–70% U and radon kept (falls to <1× if all radon escaped). Plausible, not sharp.
2. Ingrowth. Pure fresh radium rises ×5.6 (d = 1 cm) to ×7.5 (large gap) once radon and its short-lived daughters reach equilibrium. P. Curie's 1904 figure is "about five times". Matches if the gap is small or some radon escapes, which a powder does.

**Result.** In a BaCl₂ layer, radium at mass fraction *f* reads about 9.5×10⁵ *f* times uranium when fresh, and up to ~7× more after a few weeks.

| activity vs U | Ra in the chloride |
|---|---|
| 60× (first chloride) | 9–62 ppm |
| 900× (after fractionation) | 0.013–0.093 % |

The range is the unknown age of the sample (fresh vs radon at equilibrium); the gap width hardly matters (±10%).

**Consequences.**
- The 60× chloride is essentially *unfractionated* radiferous barium: P. Curie's 1904 yields (0.2–0.3 g Ra in 10–15 kg barium salt) give 13–30 ppm, which the model puts at 20–200×. So the first separation did no more than collect the barium; the real enrichment in Dec 1898 was the ~15× of fractional crystallization.
- Demarçay saw the Ra II line at ~10–60 ppm radium in barium. That is a spark-spectroscopy detection limit, believable for a strong ion line, and it explains "hardly visible".
- Atomic weight: titrating chlorine on a chloride with *f* = 10⁻³ raises the apparent Ba weight by only 0.08; at 900× the shift is 0.01–0.08, below 1898 error. Their report ("always a little greater… order of the experimental errors") is exactly what the numbers allow. A one-unit shift would need ~1% radium, roughly 10⁴× uranium when fresh. That is why the atomic weight argument had to wait for years of further fractionation.
- The 900× salt was still at least 99.9% barium chloride. "A new element" rested entirely on one spectral line and an ionization current, carried by about one atom of radium in every 1,200–8,000 metal atoms.

**Caveats.** Bragg–Kleeman scaling for a compound is rough (±20%). I ignored the beta contribution to the uranium current (a few %). Thick layers and saturation current are assumed. I couldn't check the plate gap or the thesis's own "activity of pure radium" figure (P. Curie 1904 says "about a million" for Po, Ra and Ac together; the model gives ~0.7–6×10⁶ for RaCl₂, fresh to equilibrium, which is consistent).

**Open.** Read the 1903 thesis for the plate geometry and her own enrichment table (activities of 1899–1902 fractions against atomic weight). That table would test the model's f ↔ activity slope directly.

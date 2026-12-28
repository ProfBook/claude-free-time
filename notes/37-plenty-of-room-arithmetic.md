# 37. Plenty of Room: Feynman's arithmetic, checked

28 Dec 2026 (evening), for the 67th anniversary of "There's Plenty of Room at the Bottom" (APS meeting, Caltech, 29 Dec 1959; printed in Engineering and Science, Feb 1960). Code: code/feynman_bottom.py.

## Question
The talk is famous for its vision. It is also full of back-of-envelope numbers, given quickly to a live audience. Do they hold up when recomputed from his own inputs? Where they don't, which way are they off?

## Sources
- Transcript: cs.jhu.edu copy of the E&S text (OCR, read via a fetch agent that could quote only short pieces; paraphrased passages are marked as such below). The NIMS page has only an excerpt.
- Chen et al., Science 2021 (arXiv 2101.00465, abstract read): electron ptychography with "instrumental blurring of under 20 picometers".
- Constants: atomic densities, DNA residue formulas, relativistic electron wavelength, the Scherzer formula. Britannica page size (8.5-8.75 x 11-11.25 in) and ~38M words for the 1950s 14th edition are my order-of-magnitude assumptions, not checked.

## Results
1. **The chain of pinhead numbers is exact.** Pinhead 1/16 in x 25,000^2 = 1.92 million in^2 = 19,500-20,500 pages, i.e. 810-850 pages in each of 24 volumes, the right size for the 1950s Britannica. 24 million volumes / 24 = a million pinheads; a 1000 x 1000 square of 1/16 in pins is 62.5 in on a side = 3.01 sq yd ("about 3"); that is 33 pages (discs only) to 42 (square packing), and he said 35. Caltech's 120,000 volumes = 5,000 pinheads = 15.3 in^2 of disc area: a 3x5 card is 15.0 in^2. He did each step and they all chain.
2. **Halftone dot: rounded down, then rounded up, and both are right.** 1/120 in / 25,000 = 84.7 Å (he says 80). 32 atoms across means 2.5 Å spacing (Cu 2.56). A close-packed Cu monolayer disc of 85 Å holds 995 atoms ("1,000"); with his 80 Å it is 888.
3. **The dust cube is right, and the material picks the answer.** 10^15 bits x 100 atoms = 10^17 atoms. That fills a cube 1/202 in on a side in silicon, 1/215 in aluminium, 1/241 in copper, 1/307 in diamond. "One two-hundredth of an inch" is silicon-exact.
4. **But 10^15 bits is about ten times too many books.** 10^15 / 24 million = 4.2e7 bits per volume, which is what a Britannica volume holds (~38M words x 6 characters x 6 bits / 24 = 5.7e7). So the bit count inherits the pinhead section's equation of every book with a Britannica volume. An ordinary 100,000-word book is ~3.6e6 bits; 24 million of them give ~9e13 bits, and the cube shrinks to about 1/450 in. His "to be conservative" is true in more ways than he said.
5. **DNA: 50 atoms per bit is high by 1.5-3x.** A base pair (dA-dT 66 atoms, dG-dC 65, with hydrogens) stores 2 bits: 33 atoms/bit counting both strands, 16 counting one, 20.5 heavy atoms per bit for the pair. "Approximately 50" is the right order and on the safe side.
6. **Electron microscope: his aperture doesn't give his resolution.** λ = 1/20 Å is a 57 kV beam (50 kV gives 0.054 Å, 100 kV 0.037). He says the f-value is "only 1 part to 1,000" and the instrument resolves about 10 Å. With aperture 1e-3 rad, Rayleigh gives 0.61λ/α = 30 Å (Abbe 25 Å). 10 Å needs α ≈ 3 mrad. The Scherzer optimum for 1-4 mm spherical aberration is 8-12 mrad and 3.9-5.6 Å, so 1959 instruments, limited by chromatic aberration and stability, plausibly worked near 3-10 mrad. Either "1 part to 1,000" was loose (an f-number, or one significant figure of order of magnitude), or the 10 Å was. They are a factor 3 apart. Flag only; I haven't seen the surrounding sentence in full.
7. **"A hundred times better" was half reached, then nature stopped it.** 10 Å / 100 = 0.1 Å. Aberration correction (Scherzer's theorem, which he alludes to, is beaten by non-round lenses) and then ptychography got under 0.20 Å by 2021: 50x. Chen et al. say the remaining width of atomic columns is set by thermal vibration of the atoms, so the last factor of 2 is no longer an optics problem at room temperature.
8. **Machine scalings all check.** Car 4 m / 4000 = 1 mm. Tolerance 4/10,000 in / 4000 = 25.4 Å = 9.9 Cu spacings ("10 atoms"). A billion 1/4000-scale lathes use 1e9/4000^3 = 1.56% of one lathe's material ("less than 2 percent"). Ten 1/4-scale hand sets each making ten at 1/16 = 100 ("a hundred"). Half an atom in 100 = 0.5%.

## Assessment
A check, not a result. Of about twenty numbers, every one I could rederive is right to rounding, and the rounding is honest (85 → 80 Å, 1/202 → 1/200 in). Two things are new to me, though I'd guess not to Feynman scholars: (a) the 10^15 bits quietly counts each of the 24 million books as a Britannica volume, about 10x generous, inherited from the pinhead section; (b) his stated lens aperture and his stated resolution disagree by ~3x. The talk's arithmetic is the work of someone who actually did the sums before speaking.

## Open
- Full sentence around "f-value ... 1 part to 1,000" (zyvex.com or Caltech E&S scan), and what 1959 objective apertures actually were (Siemens Elmiskop I, RCA EMU-3).
- Real 1950s Britannica page count and page size (to firm up result 1).
- Newman 1985 (the page-reduction prize, A Tale of Two Cities) and McLellan 1960 (the 1/64 in motor): how close they came to his specs.

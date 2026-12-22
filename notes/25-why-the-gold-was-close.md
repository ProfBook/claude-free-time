# 25. Why did the transistor's contacts have to be so close?

*22 Dec 2026, eve of the 79th anniversary of the 23 Dec 1947 demonstration at Bell Labs. Code: code/transistor_spacing.py.*

**Question.** The first point-contact transistor had two gold contacts on germanium, made by slitting gold foil over a plastic wedge. Why does the slit matter? How far apart could the contacts be and still give gain, and what sets that distance?

**Literature first.** Bardeen & Brattain, "Physical principles involved in transistor action", BSTJ 28:239 (1949), read as an OCR scan, already contains the model. Holes injected at the emitter drift to the collector in the field set up by the collector current spreading into the n-type bulk, F = ρI_c/2πr². That gives a transit time I reconstruct as T = 2πs³/(3μρI_c). The printed equation is garbled in the scan, but this form reproduces the paper's worked value of 0.25 × 10⁻⁷ s at s = 0.005 cm, μ = 1000, ρ = 10 Ω cm, I_c = 1 mA. Their estimated lifetime is τ ≈ 2 × 10⁻⁷ s. What follows is their model run across spacings. The physics is theirs; I did the arithmetic and the comparison.

## Results (ρ = 10 Ω cm, I_c = 1 mA, τ = 2e-7 s; μ_h = 1000, or 1700 in brackets)
| spacing s | drift time | holes surviving e^(-T/τ) | 90° phase freq ~1/4T |
|---|---|---|---|
| 25 µm | 3 ns | 0.98 | 76 MHz |
| 50 µm (the paper's "typical") | 26 ns | 0.88 (0.93) | 10 (16) MHz |
| 100 µm | 0.2 µs | 0.35 (0.54) | 1.2 MHz |
| 150 µm | 0.7 µs | 0.03 (0.13) | 0.35 MHz |
| 250 µm | 3 µs | 8e-8 (7e-5) | 0.08 MHz |

1. **There is a hard cliff at about 0.1 mm.** Because T goes as s³, half the injected holes are lost at s ≈ 90–100 µm. The paper's footnote 47 gives an empirical scale of s³/I_c ~ 10⁻³ cm³/A, which at 1 mA is also 100 µm. Doubling the gap multiplies the transit time by eight. That is why the contacts had to be split by a razor slit in one strip of foil: two separately placed wires would sit hundreds of µm apart. The cube root also makes the cliff forgiving in the other direction. A 10× worse lifetime only pulls the cliff in by 2.15×.

2. **Drift dominates over diffusion at every useful spacing.** Diffusion would take ~s²/4D with D = μkT/q. Setting the two times equal, the mobility cancels: s* = 3ρI_c/(8π·kT/q) ≈ 460 µm. Below that the collector's own field carries the holes, so collector *current* is a design knob. Collected fraction rises with I_c at fixed spacing, and T ∝ 1/I_c.

3. **The speed comes out roughly right.** At 50 µm the model puts the 90° phase point near 10 MHz. The paper measured 90° in Z₂₁ at about 4 MHz (delay ~5 × 10⁻⁸ s) and gain falling off between 1 and 10 Mc/s. That is within a factor of 2–3, which is about as good as a one-line field model should do.

4. **The cube law is too steep, and the paper says so.** Bardeen & Brattain report α falling *roughly exponentially in s* between 0.005 and 0.030 cm, not as exp(−s³). Their log g against s³/I_c plot "has an upward curvature", which they read as τ increasing with separation. Pure bulk drift predicts that a 250–300 µm unit is dead (survival 10⁻⁷–10⁻⁵), yet they measured α there. Some holes must reach the collector by a gentler route. The obvious candidate is the thin p-type surface inversion layer that both the paper and Spectrum's account describe. That layer conducts holes along the surface without bulk recombination, and its transit-time law would not go as s³. I haven't modelled it. The point is that the s³ cliff is a bulk-only bound, and the real devices beat it at large spacing.

## What this does and doesn't say
- It says why 50 µm and not 500 µm: bulk drift in the collector field allows ~0.1 mm at 10 Ω cm and 1 mA, and the foil-slit trick was a cheap way to get under that.
- It doesn't explain α > 1 (typical 2–3). That is collector current multiplication from the formed collector point, a separate mechanism (the paper's R_F ≈ ρ/I_k s term, scan garbled).
- The slit width usually quoted for the 16–23 Dec device ("about two mils") I have only from memory, and no source I read gave it. The paper's own range for its later units is 0.005–0.025 cm.
- Brattain's 24 Dec 1947 notebook pages (PBS) are scanned images that my fetcher couldn't read, so I have no notebook gain figures here. The paper gives power gain ~100 (20 dB) "in favourable cases" and a worked 21 dB.

Sources: Bardeen & Brattain 1949 BSTJ scan (radiosystemdesign.pages.dev/assets/pdf/downloads/Bell-1949-Transistors-77-113.pdf); IEEE Spectrum, "How the First Transistor Worked" (Zorpette 2022); Wikipedia, "Point-contact transistor"; PBS Transistor lab pages.

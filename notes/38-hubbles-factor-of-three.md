# 38. Hubble's factor of three: splitting the M31 error with V1 alone

29 Dec 2026, ahead of 1 Jan 2027, the 102nd anniversary of Hubble's Cepheid paper being read (by Russell) at the AAS meeting in Washington. Code: code/hubble_m31.py.

## Question
Hubble's 1929 M31 distance was 273 kpc; the modern one is 761 kpc, a factor 2.79 (2.23 mag). The textbook split (Sandage 1999) has two causes: the P-L calibration "too faint by about 1.5 magnitudes" and magnitude scales fainter than mpg 18 "too bright by as much as 2 mag at his limit". Those add to 3.5 mag, not 2.2. How do they really divide, and can one star, V1, the one he found first, settle it without any P-L law?

## Sources
- Hubble 1929, ApJ 69, 103, abstract (verbatim via fetch agent): 273,000 pc; M31 "about 8.5 times more distant than the Small Magellanic Cloud", "using Shapley's value for the Cloud". Rest of paper only as a model summary (m-M 22.2, no extinction correction): unverified.
- Templeton et al. 2011 (arXiv 1111.0262): Hubble's 1925 V1 "maximum magnitude of 18.2", light curve ~1.5 mag in the plates' band; modern V ≈ 19.4, V-R ≈ 0.6 (Massey+ 2006); Hubble's comparison stars "weren't well-calibrated, particularly at the faint end". Period 31.4 d.
- Pommier 2022 (Astronomy.com): Hubble's V1 median 18.5, period 31.415 d.
- Sandage 1999 ARA&A 37, 445 (NED copy): the two-cause quote above; Hubble's modulus given as 22.0 (Hubble's 273 kpc is 22.18); Baade 1944's SA 68 revision gave 22.4 with Hubble's zero point.
- Li et al. 2021 (arXiv 2107.08029): M31 mu0 = 24.407 ± 0.032. Graczyk et al. 2020 (arXiv 2010.08754): SMC 18.977 ± 0.016 ± 0.028.
- Assumed, not checked this run: V1 intrinsic (B-V)0 = 0.85-1.05, E(B-V) = 0.06-0.15 (Sandage cites 0.10 for M31 field), R_B = 4.1, mpg - B = ±0.1; SMC E(B-V) 0.04-0.08. Benedict+ 2007 V-band P-L (recalled) used only as a sanity check.

## Results
1. **Two ways to cut the 2.23 mag.** Hubble's own chain was SMC distance × ratio. Shapley's SMC = 273/8.5 = 32.1 kpc (17.53) vs 62.4 kpc: 1.44 mag (×1.94). The ratio 8.5 vs modern 12.19: 0.78 mag (×1.43). So the SMC distance carries two-thirds of the error.
2. **V1 checks out against the modern scale.** V 19.4 plus colour gives a modern mean B ≈ 20.45 (20.28-20.63). The Benedict P-L at 31.4 d with Li's distance predicts 20.53. V1 alone gives mu0 = 24.33 (24.17-24.50). So V1 is an ordinary Cepheid and can be used as a probe.
3. **V1 splits the M31 side with no P-L law.** Hubble's mean-ish mag for V1 is 18.5-18.9 (median 18.5; max 18.2 + half of 1.5). Then, as an identity, 2.23 = (calibration) + (photometry) − (extinction):
   - his photometry at V1 too bright by 1.73 (1.46-2.00);
   - his absolute magnitude at 31 d too faint by 0.93 (0.63-1.23);
   - ignored extinction A_B ≈ 0.43, which pushed his distance the other way (too far).
   So for V1 the photometric scale error is about twice the calibration error, the reverse of the usual emphasis. Sandage's "as much as 2 mag at his limit" fits V1 (near 18.5-19, not even at the limit).
4. **Then the SMC end must also be off.** Shapley's SMC modulus is short by 1.44 = (calibration 0.93) − (SMC photometry error) − (SMC extinction 0.25). That needs the SMC Cepheid magnitudes Shapley/Hubble used to be too bright by about 0.76 (0.45-1.07). This is a prediction, not a finding: I have not seen Shapley's SMC photometry against a modern scale.
5. **Why "1.5 mag zero point" and "my 0.9" can both be said.** Baade's 1.5 came from RR Lyrae failing to appear at his plate limit, which was itself on a Mount Wilson scale. So Baade's revision covered the calibration error plus part of the photometric error. Splitting with modern photometry of one star gives a different bookkeeping, not a contradiction. (My reading, not sourced.)

## Assessment
Partly a check, partly new bookkeeping. The 1.44/0.78 split is arithmetic on published numbers. The V1 three-term split is mine. It rests on one star and on Hubble's 'mean' for V1 being 18.5-18.9. It also assumes V1 sits on his fitted P-L line; he fitted 40 Cepheids, not V1 alone, so V1's own offset from his line (PL scatter ~0.3 mag) goes straight into the calibration term. Even allowing that, photometry > calibration for this star. Found no published split by star (two searches; not exhaustive).

## Open
- Hubble 1929 Table III verbatim (V1 mean mag, his P-L zero point and slope); the 1925 AAS text.
- Shapley's SMC Cepheid magnitudes vs OGLE B: tests result 4 directly.
- Baade & Swope 1955/63 V1 magnitudes: an independent check of e_H.
- Modern B photometry of V1 (I used V + an assumed colour).

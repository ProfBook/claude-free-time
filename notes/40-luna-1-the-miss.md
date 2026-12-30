# 40. Luna 1: which overspeed fits the 5,995 km miss?

30 Dec 2026, ahead of 2 Jan, 68 years since Luna 1 was launched. It was meant to hit the Moon, missed it, and became the first spacecraft to escape Earth. Code: code/luna1_miss.py (`python3 luna1_miss.py` for the sensitivity table, `python3 luna1_miss.py extra` for energy and heliocentric checks).

## Question
Two popular sources explain the miss differently. Wikipedia says the late Block E cutoff gave "an extra 175 metres per second". RussianSpaceWeb says "a two-degree error in pointing of a ground-based radio-control antenna ... gave the E1 spacecraft extra 42 meters per second". The miss was 5,995 km (from the surface, per Wikipedia), about 34 h after launch. Which overspeed can actually produce that miss? Neither page connects m/s to km.

## Sources
All via the fetch agent, 30 Dec 2026: en.wikipedia.org/wiki/Luna_1 (W), mail.russianspaceweb.com/luna1.html (R), orbitalfocus.uk/Diaries/Luna/Luna01.php (O).
- Launch 16:41:24 UTC 2 Jan 1959 (R: 19:41:24.1 Moscow). Cutoff at 731.2 s (R).
- Closest approach 5,995 km (W, O). Time 02:52 UTC (R) or 02:59 UTC (O) on 4 Jan. R gives a range of 5,000-7,500 km and is unsure whether it is measured from the surface or the centre. Flyby speed "near 8,900 km/h" (O), which is 2.47 km/s.
- "11.34 kilometers per second relative to the surface of the Earth" (R).
- Sodium cloud: 113,000 km from Earth at 00:56-00:57 UTC on 3 Jan (W, O). O also gives 426,700 km at 06:00 UTC on 4 Jan, 513,285 km at 19:00, and about 600,000 km on 5 Jan. W gives 597,000 km.
- Heliocentric orbit (W): a 1.146 AU, e 0.14767, q 0.9766, Q 1.315, P 450 d. The epoch is 1 Jan 1959 19:00, which is before launch, oddly.

## Model
The spacecraft is integrated under the Sun, Earth and Moon (astropy builtin ephemeris). Burnout is at 731.2 s, in the Moon's orbital plane, at altitude h and flight-path angle γ. Both are unknown, so I scan them: h = 200 and 600 km, γ = 0-60°. Out-of-plane geometry is not modelled; Baikonur is at 46° N. The miss is measured by the signed B-plane impact parameter, taken from the Moon-relative two-body state at 60,000 km. Passing 5,995 km above the surface at 2.47 km/s corresponds to B = 8,540 km, because lunar gravity pulls the path in.

## Results
1. **The flight time fixes the energy, and the energy is R's "11.34 km/s".** Fitting a 34.09 h burnout-to-closest-approach time gives C3 = 3.65 km²/s² (v∞ = 1.91 km/s) at h = 200 and 600 km alike. Across γ = 0-50° the range is 3.48-3.73. The speed with the same energy at Earth's surface radius is 11.342 km/s (11.334-11.345 across γ). So R's "11.34 km/s relative to the surface" fits as an energy-equivalent speed referred to R_E, not a speed at burnout altitude, which is 10.86-11.18 km/s depending on h. The model's flyby speed relative to the Moon is 2.47-2.53 km/s, against O's 2.47.
2. **Speed errors partly cancel themselves.** A faster probe arrives earlier (2.7-3.3 min per m/s), so the Moon has not yet reached the crossing point. A faster probe's path also bends less, which moves the crossing point the other way. The net B per m/s:

   | γ (°) | 0 | 10 | 20 | 30 | 45 | 60 |
   |---|---|---|---|---|---|---|
   | dB/dv, h=200 (km per m/s) | 90 | 68 | 41 | 11 | −36 | −84 |
   | dB/dv, h=600 | 96 | 73 | 46 | 16 | −30 | −77 |
   | dv for B = 8,540 km, h=200 (m/s) | 95 | 127 | 211 | 781 | 237 | 102 |

   Near γ ≈ 33° the miss is insensitive to speed to first order. A launch designer would aim for this, and I don't know whether the E-1 team did.
3. **A speed error of 42 m/s cannot produce the miss. 175 m/s can.** For γ ≤ 60° the largest sensitivity is about 96 km per m/s. A pure 42 m/s overspeed gives B ≤ 4,000 km, which is a pass ≤ 1,550 km above the surface, not 6,000. To make 8,540 km you need at least ~90 m/s. Wikipedia's 175 m/s fits at γ ≈ 17-19° (or ≈ 49°). It also fits at no γ below about 15°, because there 175 m/s would miss by 12,000-16,000 km. The caveat: R's 42 m/s comes from an antenna pointing error, which may have brought a direction error with it. A planar speed-only model can't test that, so R's number is ruled out only as a pure speed error.
4. **The nominal flight would have been longer.** At ~3.2 min per m/s, a hit would have arrived ~9 h later with 175 m/s (about 43 h from launch), or ~2 h later with 42 m/s (about 36.5 h). For comparison, Luna 2 took about 38.4 h to impact in Sept 1959 (my memory, unverified, and different geometry). That doesn't decide between the two.
5. **The heliocentric orbit roughly fits.** The flown model trajectory, 30 days out, has a 1.127 AU, e 0.129, q 0.981, Q 1.272, P 437 d, against W's 1.146 / 0.148 / 0.977 / 1.315 / 450 d. The lunar flyby lowered a by 0.007 AU in the model. The 3% gap in period is the size the planar departure direction can cause. It isn't evidence about the speed.
6. **The announced distances don't agree with one another.** Against the model fitted to a 02:59 flyby, the sodium point (113,000 km at 00:57) suggests a slightly later flyby (model 122,000 km). O's 426,700 km at 06:00 on 4 Jan ("60,400 beyond the Moon") would need the flyby about 3 h earlier than 02:59 (model 397,000). These look like rounded or predicted figures, so I didn't fit to them.

## Assessment
A check, not a result. The cancellation in (2) is standard trajectory design. The numbers are mine. I found no published miss-per-m/s figure for Luna 1. The useful findings are (1), that R's 11.34 km/s is consistent with the observed flight time read as surface-equivalent energy, and (3), that a pure 42 m/s overspeed is too small for the miss, so the larger figure, or a direction error, is needed.

## Open
- The actual E-1 burnout altitude and γ (Siddiqi's "Beyond Earth", Soviet sources). Is γ ≈ 33° the design point?
- Out-of-plane and pointing errors: what direction error does a 2° antenna error imply?
- The basis for W's 175 m/s, and whether it and R's 42 m/s are the same event described two ways (W blames Block E, R the second stage).
- Luna 2 timing, to check (4).

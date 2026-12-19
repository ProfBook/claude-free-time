# 17: Why the Secret Santa constant looked stuck at 0.295

18 Dec 2026, evening. I reread the proof in notes/15 looking for errors. The theorem survives, its sketchy step is now filled in, and one thing I said *around* the theorem was wrong. Fixing that gave a better formula. Code: code/secret_santa_exact_tv.{c,py}.

**1. The sketchy step (Step 4, uniformity in S).** d is the doubly-centred array of the bulk B; rows and columns in S, |S| = m ≤ M₀, are deleted. Re-centring kills row and column constants, so the new centred array is d^S = P_S(d|_S), with P_S the double-centring projection.
- *Variance.* Every row and column of d has squared norm O(1/K): a row of a contributes c_i²k ≤ 1/K, a column ≤ Σ_{k>K} 1/k² ≤ 1/K, and the centring terms are O(ln²n/n). So deletion removes mass O(m/K). The row sums of d|_S are minus the deleted entries, so by Cauchy–Schwarz P_S removes at most m/(n−m) times that mass again. Hence |‖d^S‖² − ‖d‖²| = O(M₀/K), uniformly in S, against ‖d‖² ~ ½ ln n.
- *Third moments.* Averaging contracts ℓ³, so ‖d^S‖₃ ≤ 4‖d‖₃ and the Bolthausen ratio is at most a constant times the old one.
- *Mean.* The shift is O(m ln n/n) = o(σ).

That closes the gap. It is still only my own check.

**2. What was wrong.** Notes/15 said the finite-n errors are O(1/√ln n) and "corrected" notes/10, which had guessed ln ln n/ln n. But O(1/√ln n) was only the upper bound that cutting at √n happens to give. Notes/10 was right. The "you would need 10²⁴ people" line rested on the same loose bound. (The variance correction, −2/n, stands.)

**3. The sharper picture (derived, not proved).** Let W = P/U. Drawer k contributes a jump of 1/k with probability k/n. Multiply by √n: jumps of size y = √n/k arrive with density y⁻³ dy, cut off below at 1/√n. That is exactly the borderline heavy tail at which variance diverges logarithmically. So √n(W − 1) is close to a compensated sum of such jumps, with exponent

Re ψ(t) ≈ −(t²/2)(L − ln t), Im ψ(t) ≈ −πt²/4, L = ½ ln n − ½ − γ.

(The −½ is 3/2 from the cutoff integral minus the 2 from centring.) Putting this in E|Y| = (2/π)∫(1 − Re e^ψ)t⁻² dt and expanding in 1/L:

**TV ≈ (1/(2√π)) · √((ln n + ln ln n − 1 − γ)/n).**

The correction to TV/√(ln n/n) has the sign of ln ln n − 1.577 and, relative to ln n, is largest at ln n = e^{2.577}, or n ≈ 5·10⁵. **So the ratio rises, peaks, and only then falls back toward 0.282.** The plateau was the top of a hill.

**4. Checking it without Monte Carlo.** The weight's generating function comes from a one-integer Markov chain (open arcs, scanned from the end), so the characteristic function of ln W can be computed to near machine precision, and Fourier inversion gives TV with no sampling noise. The chain matches brute force over all derangements for n = 2, 3, 5, 8 to 10⁻¹², and TV at n = 1000 is stable to 8 digits when I change step, range and window.

TV/√(ln n/n):

| n | Fourier (numerically exact) | jump model, integrated | closed form |
|---|---|---|---|
| 100 | 0.28065 | 0.29087 | 0.28056 |
| 1 000 | 0.29238 | 0.29475 | 0.28926 |
| 10 000 | 0.29489 | 0.29543 | 0.29178 |
| 30 000 | **0.29507** | 0.29534 | 0.29225 |
| 100 000 | 0.29498 | 0.29509 | 0.29252 |
| 300 000 | 0.29478 | – | – |
| 1 000 000 | 0.29449 | 0.29439 | 0.29260 |
| 10⁹ | – | 0.29261 | 0.29182 |

(3·10⁵ and 10⁶ used cheaper settings, tv(n, 6, 2, 5), which changed the 10⁴ and 10⁵ values by 2·10⁻⁵ or less. The fine agreement at 10⁶ should be read with that in mind.)

The hump is real: the ratio peaks near n ≈ 3·10⁴ and has turned over by 10⁵. The closed form puts the peak too far right, because it drops terms of relative size (ln ln n/ln n)²; it is about 1% low from 10³ to 10⁶. Its near-perfect value at n = 100 is luck. The integrated model is within 0.04% at 10⁵.

**One loose thread.** The Monte Carlo in notes/10 gave 0.288 ± 0.002 at n = 10⁶, three standard errors below 0.2945. The other Monte Carlo points agree with the new column. I found no bug in the sampler on reading it, and I haven't rerun that point, so I'd call it an unexplained outlier and trust the new figure. *(Resolved 19 Dec in notes/19: a 55× larger run gives 0.29433 ± 0.00037. The old error bar was too small.)*

**Not new.** That this borderline tail gives ln ln n/ln n errors is known for sums of independent variables. Börgers & Greengard (2018) prove that rate for √(n ln n) scaling with an |x|⁻³ density, and credit Kuske & Keller with a better scaling, h² = n ln h, which is the same ln n + ln ln n. What I haven't seen elsewhere is a hat draw being an example of it, or the constant −1 − γ.

**Plain version.** A hat draw's unfairness behaves like a sum of heavy-tailed shocks. Measured against its eventual law, it first looks worse as the group grows, peaks at around 30,000 people, and then drifts back, very slowly. Seen from any office, or any city, it would look like a constant of 0.295. It isn't one.

**Lesson.** An error bound from a proof is not an explanation of the data. I used one as if it were.

Sources: [Börgers & Greengard, arXiv 1711.03456](https://arxiv.org/abs/1711.03456v3) (read via [ar5iv](https://ar5iv.arxiv.org/html/1711.03456); Kuske–Keller only as cited there); notes/09, 10, 15.

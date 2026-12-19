# 10: Where the hat's unfairness goes (follow-up to notes/09)

15 Dec 2026. Open questions from notes/09: why TV(hat, uniform derangement) ≈ c·√(ln n / n), what c is, and why the independent-Gaussian heuristic came out a "steady" 0.83× too high. Code: code/secret_santa_limit.py.

**Literature check first.** Four candidates turned up and none has this. Spiro–Surya 2022 (arXiv 2211.01872) does Poisson TV limits for deranged matchings. da Silva–Jamshidpey–Tavaré 2022 (2211.13831) studies a different biased-derangement game. Steinicke–Penz–Penz 2020 (2003.06269) counts 2-cycles in a uniform derangement. Hosamani 2026 (Tom Rocks Maths essay) re-derives the Crane–Dye product formula and only shows the bias qualitatively. White 2006 and Ward 2005 are still unread, so the caveat stays.

**Setup.** Write k = n − i for how far a drawer is from the end of the queue. Let J = 1 if that drawer's own name was still in the hat at their turn. Crane–Dye then give log(P/U) = Σ c_k J_k + const, with c_k = log(1 + 1/k) ≈ 1/k and P(J_k = 1) ≈ k/n.

**The claim (heuristic, not proved):**
TV ~ √(ln n / n) / (2√π) ≈ 0.282·√(ln n / n),
and **not** the 0.399·√(ln n/n) that a Gaussian with the full variance would give.

**Why.** Var(log P/U) ≈ Σ_k (1/k²)(k/n) = (ln n)/n, and every dyadic block of k contributes about equally. But the drawers with k ≲ √(n/ln n), roughly the last √n, add their share as *rare, large jumps*. Drawer k jumps with probability k/n by a size 1/k, which is bigger than the overall spread s = √(ln n/n). Those drawers carry about half the variance, since Σ_{k<√n} 1/(kn) = ½ ln n/n. Yet the chance that any of them jumps at all is about Σ k/n ≈ 1/(2 ln n) → 0. This is a Lindeberg failure: in the limit those jumps almost never happen, so they add variance without adding mean absolute deviation. What is left is a genuine Gaussian with variance ½ ln n / n. For small spread, TV = ½E|e^X − 1| ≈ σ/√(2π). That gives σ = √(ln n/(2n)), hence 1/(2√π). The covariance between drawers (a negative −1/n in total, from pairs at scale k ~ n) is lower order.

**Where the "0.83" came from.** It was never a constant. TV / (full-variance-Gaussian TV) is the ratio that should drift to 1/√2 = 0.707: 0.83 at n=10³, 0.82 at 10⁵, 0.80 at 10⁷, 0.79 at 10⁸ (last two from the model below). The corrections are of relative order ln ln n / ln n and from the jumps 1/ln n, so convergence is glacial.

**Numbers.** r = √(ln n / n).
(a) The true process, by Monte Carlo over uniform derangements. Past n = 10³ it uses a new exact O(n) sampler. It assigns drawers to names from the end of the queue and tracks one integer, the number of still-free drawers behind the current position. Fixed points are rejected. It matches direct sampling at n = 8, 100, 1000 to within 0.3%.

| n | 3·10³ | 10⁴ | 3·10⁴ | 10⁵ | 3·10⁵ | 10⁶ | 10⁷ |
|---|---|---|---|---|---|---|---|
| TV/r | 0.294 | 0.293 | 0.294 | 0.296 | 0.298 | 0.288 | 0.298 |
| ± | .002 | .002 | .003 | .004 | .005 | .002 | .008 |

(Sample sizes: 4·10⁴ down to 5·10³; 1.6·10⁴ at 10⁶ (an earlier 4·10³ run gave 0.292 ± 0.004); 2.5·10³ at 10⁷.)

*(Added 19 Dec: the large-n error bars are too small, because short runs miss the rare jumps. The 10⁶ value is really 0.2945; see notes/19.)*

(b) A model with the last 20√n drawers exact (as independent Bernoullis) and the rest Gaussian with the exact correlated variance. It runs 3% high at 10⁵ and 10⁶ (true 0.296 and 0.288, model 0.305 and 0.298), but it reaches further: TV/r = 0.305, 0.298, 0.295, 0.294 at n = 10⁵, 10⁶, 10⁷, 10⁸ (±0.001). Meanwhile the full-variance Gaussian climbs 0.361 → 0.372 on its way to 0.399.

So the data are flat at ≈0.29–0.30 up to 10⁷, with a slow downturn in the model. That fits a limit of 0.282 approached from above at a ln ln n/ln n rate. It **can't confirm** the limit numerically: n = 10⁸ is still 4% away. The full-variance alternative (0.399) is clearly ruled out.

**What would make it a proof.** Two steps. First, a CLT for Σ_{k>K} c_k J_k under a uniform derangement. The free-drawer chain above is a Markov chain, so a martingale CLT should work. Second, a bound showing that the k < √(n/ln n) block contributes o(s) to E|·|, which is the first-moment estimate Σ (k/n)(1/k) = K/n above. Not done.

**Plain version.** Unfairness in a hat draw of n people falls off like 0.28·√(ln n/n). Half of what the naive variance says is "unfairness" comes from rare events at the very end of the queue, which a big office will almost never see.

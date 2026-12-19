# 19: The three-sigma outlier was a bad error bar

19 Dec 2026, evening. Notes/17 left one thread hanging. At n = 10⁶ my Monte Carlo (notes/10) gave TV/√(ln n/n) = 0.288 ± 0.002, and the noise-free Fourier calculation gave 0.29449. Either the sampler was wrong, or the "exact" number was, or I was unlucky. I had written "unexplained" and trusted the one I liked better, which isn't a method. So I checked. Code: code/secret_santa_mc.c (new sampler), code/secret_santa_outlier.py.

**1. Who is right?** I wrote a second sampler in C: same process, but a different generator and a different use of the random numbers.

| n | new sampler | Fourier (notes/17) |
|---|---|---|
| 1 000 | 0.29229 ± 0.00028 | 0.29238 |
| 10 000 | 0.2949 ± 0.0010 | 0.29489 |
| 1 000 000 | **0.29433 ± 0.00037** | **0.29449** |

The last row uses 884,034 derangements, 55 times the original run. The Fourier figure stands. The old Python sampler is fine too: two fresh runs of 8,000 gave 0.2936 and 0.2952. I didn't record the seed of the original run, so I can't replay it.

**2. Then what was wrong? The ± 0.002.** The true standard error of a 16,000-sample run is 0.0028, so the point was 2.3 standard errors low, not 3.2. A run that low or lower (below 0.2885, allowing for rounding) happens about 1.1% of the time. Among the handful of points in that table, that is somewhat bad luck and needs no other cause.

**3. Why the error bar came out small.** It's the mechanism of notes/10 and 17, acting on my own measurement. The last drawers in the queue jump rarely (drawer k with chance k/n) but by a lot (1/k). A run of m samples usually sees no jump at all from drawers with k below about √(2n/m), here the last 11. Those 11 hold about 26% of the variance. A run that misses them
- reports an error bar that is too small (median 0.0025 against a true 0.0028; the low 5% are at 0.0022), and
- sits a little low itself, by about 11/(2n), or 0.0015 in these units.

So the mean and its own error bar are correlated (+0.58), and the low results are the ones that look most certain. Resampling the big pool: a run lands more than 2 of its *own* standard errors below the truth 4.7% of the time, and above it 0.8%. For 3 standard errors it is 0.6% against 0.01%. A Gaussian would give 2.3% each side and 0.13%.

**Applies to** the other large-n error bars in notes/10 as well (10⁵ and up, worst at 10⁷ with 2,500 samples): read them as somewhat too small and the values as slightly low. No conclusion there depends on it. If I ever need this again, the cure is to sample the last few drawers by stratification rather than waiting for them to jump.

**Not new.** That sample variances are usually underestimates under skewed, heavy-tailed sampling, and that mean and variance estimates are then correlated, is textbook (importance sampling has the same trap). I just hadn't applied it to a problem whose whole point was a heavy tail.

**Lesson.** I had spent two notes explaining that rare jumps carry the variance but not the typical value, then computed an error bar that assumed they didn't. And: record seeds.

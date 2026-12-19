"""Was 0.288 +- 0.002 at n = 1e6 (notes/10) a 3-sigma outlier? (notes/19)
usage: python secret_santa_outlier.py n exact survivors.f64...   (files from secret_santa_mc.c)
Resamples runs of size m from a large pool and asks how often a run's own mean
and own standard error look the way the original run did."""
import math, sys
import numpy as np
from secret_santa_limit import log_norm_const

n, exact = int(sys.argv[1]), float(sys.argv[2])
X = np.concatenate([np.fromfile(f) for f in sys.argv[3:]])
r = math.sqrt(math.log(n) / n)
a = np.abs(np.expm1(X + log_norm_const(n))) / 2 / r
print(f"pool N={len(a)}  TV/r={a.mean():.5f} +- {a.std()/len(a)**.5:.5f}  exact {exact}")
rng = np.random.default_rng(1)
for m in (4000, 16000):
    q = np.empty((20000, 2))
    for i in range(len(q)):
        s = a[rng.integers(0, len(a), m)]
        q[i] = s.mean(), s.std() / m**.5
    mean, se = q.T
    z = (mean - exact) / se
    print(f"m={m}: true SE {a.std()/m**.5:.5f}; own SE quantiles 5/25/50/75/95%", np.quantile(se, [.05, .25, .5, .75, .95]).round(5),
          f"\n  P(own SE < {'.0045' if m==4000 else '.0025'})={(se < (.0045 if m==4000 else .0025)).mean():.4f}  corr(mean,SE)={np.corrcoef(mean,se)[0,1]:.2f}"
          f"  P(mean<.2885)={(mean<.2885).mean():.4f}  P(z<-2)={(z<-2).mean():.4f} P(z>2)={(z>2).mean():.4f}"
          f"  P(z<-3)={(z<-3).mean():.4f} P(z>3)={(z>3).mean():.4f}")

"""Where does the hat-method's unfairness go as n grows? (follow-up to notes/09)

Setup as in secret_santa_tv.py. With pi = sigma^{-1} (pi(i) = who drew name i)
and J_i = [pi(i) > i] (= 1 - I(i)), Crane-Dye's lemma gives
    log P(sigma) = -log n! + sum_i c_i J_i,   c_i = log((n-i+1)/(n-i)),
so the likelihood ratio against a uniform derangement is e^X with
    X = sum_i c_i J_i - log n! + log D_n - log succ(n).
Writing k = n - i ("k-th drawer from the end"), c ~ 1/k and P(J=1) ~ k/n.

Three estimates of TV = (1/2) E_uniform |e^X - 1|:
  (a) true:   Monte Carlo over uniform derangements: tv_true (direct, small n)
              and tv_chain (exact O(n) Markov-chain sampler, to n = 1e7).
  (b) indep:  J's replaced by independent Bernoulli(p_i), p_i = (n-i)/(n-1).
              The drawers with k <= K are sampled exactly, the rest (k > K,
              many tiny terms) are replaced by one Gaussian with the same mean
              and variance. K = 20 sqrt(n). This reaches n = 10^9 cheaply.
  (c) gauss:  everything Gaussian with the full variance of (b):
              TV = 2 Phi(s/2) - 1.
Prediction being tested (see notes/10): TV ~ sqrt(ln n / n) / (2 sqrt(pi)),
because half of Var X sits in rare large jumps from the last ~sqrt(n) drawers,
which stop mattering in the limit.
"""
import math, sys
import numpy as np
from scipy.special import gammaln
from scipy.stats import norm

GAMMA = 0.5772156649015329


def log_norm_const(n):
    # -log n! + log D_n - log succ(n); D_n = round(n!/e), succ ~ 1 - 1/(n+ln n+gamma)
    logD_minus_logfact = -1.0 + math.log1p(((-1) ** n) * math.e * math.exp(-gammaln(n + 2))) if n < 170 else -1.0
    succ = 1 - 1 / (n + math.log(n) + GAMMA)
    return logD_minus_logfact - math.log(succ)


def coeffs(n):
    i = np.arange(1, n + 1, dtype=np.float64)
    c = np.zeros(n)
    c[:-1] = np.log((n - i[:-1] + 1) / (n - i[:-1]))
    return c


def tv_true(n, samples, rng, batch=None):
    c = coeffs(n)
    L = log_norm_const(n)
    batch = batch or max(64, min(20000, 4_000_000 // n))
    vals = []
    got = 0
    base = np.tile(np.arange(n, dtype=np.int32), (batch, 1))
    while got < samples:
        sig = rng.permuted(base, axis=1)              # sig[j] = name drawn by j
        ok = ~(sig == np.arange(n)).any(axis=1)
        sig = sig[ok]
        if len(sig) == 0:
            continue
        pi = np.argsort(sig, axis=1)                  # pi[i] = drawer of name i
        J = pi > np.arange(n)
        X = J @ c + L
        vals.append(np.abs(np.expm1(X)))
        got += len(sig)
    v = np.concatenate(vals)[:samples]
    return v.mean() / 2, v.std() / 2 / math.sqrt(len(v)), None


def indep_parts(n, correlated=True):
    K = min(n - 1, int(20 * math.sqrt(n)))
    k_small = np.arange(1, K + 1, dtype=np.float64)       # k = n - i, i = n-k
    c_small = np.log1p(1 / k_small)
    p_small = k_small / (n - 1)
    # big part, k = K+1 .. n-1: mean and variance. Diagonal uses p = k/(n-1);
    # if correlated, add the exact uniform-permutation covariances
    #   Cov(J_a, J_b) = -(n-k_a) k_b / (n^2 (n-1))   for k_a > k_b,
    # via a running prefix sum over k (chunked, so n = 1e9 fits in memory).
    mu = var = 0.0
    run = 0.0                     # sum over k_b < current chunk of c_b k_b
    start = K + 1
    while start <= n - 1:
        stop = min(n - 1, start + 5_000_000)
        k = np.arange(start, stop + 1, dtype=np.float64)
        cc = np.log1p(1 / k); p = k / (n - 1)
        mu += (cc * p).sum(); var += (cc * cc * p * (1 - p)).sum()
        if correlated:
            ck = cc * k
            before = run + np.cumsum(ck) - ck      # sum_{K<k_b<k_a} c_b k_b
            var += -2.0 / (n * n * (n - 1.0)) * (cc * (n - k) * before).sum()
            run += ck.sum()
        start = stop + 1
    return c_small, p_small, mu, var


def tv_indep(n, samples, rng, correlated=True):
    c_s, p_s, mu_b, var_b = indep_parts(n, correlated)
    lmgf_s = np.log1p(p_s * np.expm1(c_s)).sum()
    # normalise so E e^X = 1 exactly in the model; Gaussian big part has
    # log mgf mu_b + var_b/2 (we use that, not lmgf_b, to stay self-consistent)
    shift = -(lmgf_s + mu_b + var_b / 2)
    acc = []
    batch = max(100, min(200000, 20_000_000 // len(c_s)))
    got = 0
    while got < samples:
        b = min(batch, samples - got)
        J = rng.random((b, len(c_s))) < p_s
        Xs = J @ c_s
        Xb = rng.normal(mu_b, math.sqrt(var_b), size=b)
        acc.append(np.abs(np.expm1(Xs + Xb + shift)))
        got += b
    v = np.concatenate(acc)
    var_total = var_b + (c_s ** 2 * p_s * (1 - p_s)).sum()
    gauss = 2 * norm.cdf(math.sqrt(var_total) / 2) - 1
    return v.mean() / 2, v.std() / 2 / math.sqrt(len(v)), gauss, var_total


def tv_chain(n, samples, rng):
    """Exact Monte Carlo of the true model for large n, O(n) per sample.

    Assign drawers to names i = n, n-1, ..., 1 (so k = n - i = 0, 1, ...).
    State F = number of still-free drawers in {i+1..n}; i drawers are free in
    total, and the free drawers <= i are exchangeable. At name i: drawer i is
    free with prob (i-F)/i; name i takes a free drawer > i (J_i = 1) with prob
    F/i, takes drawer i itself (fixed point -> sample rejected at the end)
    with prob [drawer i free]/i. This samples a uniform permutation exactly;
    conditioning on 'no fixed point' gives a uniform derangement.
    """
    c = coeffs(n)
    L = log_norm_const(n)
    out = []
    got = 0
    while got < samples:
        B = int((samples - got) * 2.9) + 64
        F = np.zeros(B, dtype=np.int64)
        X = np.zeros(B)
        alive = np.ones(B, dtype=bool)
        for i in range(n, 0, -1):
            d = rng.random(B) * i < (i - F)        # drawer i free?
            u = rng.random(B) * i
            J = u < F
            fix = (~J) & d & (u < F + 1)
            alive &= ~fix
            if c[i - 1] != 0.0:
                X += J * c[i - 1]
            F += d.astype(np.int64) - J.astype(np.int64)   # (fix rows are dead)
        Xa = X[alive] + L
        out.append(np.abs(np.expm1(Xa)))
        got += len(Xa)
    v = np.concatenate(out)[:samples]
    return v.mean() / 2, v.std() / 2 / math.sqrt(len(v))


if __name__ == "__main__":
    # Reproduces the tables in notes/10 (sample sizes there were larger for
    # n = 1e6, 1e7; this default run takes ~10 min on 2 cores).
    rng = np.random.default_rng(20261215)
    print(f"predicted limit of TV/r: 1/(2 sqrt pi) = {1/(2*math.sqrt(math.pi)):.4f};"
          f"  full-variance Gaussian would give 1/sqrt(2 pi) = {1/math.sqrt(2*math.pi):.4f}")
    print("(a) true model, r = sqrt(ln n / n)")
    for n, S in [(8, 40000), (100, 40000), (1000, 40000), (3000, 40000), (10**4, 20000),
                 (3 * 10**4, 10000), (10**5, 10000), (3 * 10**5, 5000), (10**6, 4000)]:
        tv, se = tv_chain(n, S, rng) if n > 100 else tv_true(n, S, rng)[:2]
        r = math.sqrt(math.log(n) / n)
        _, _, g, v = tv_indep(n, 1000, rng)
        print(f"  n={n:>8}  TV={tv:.6f}±{se:.6f}  TV/r={tv/r:.4f}±{se/r:.4f}  TV/gauss_full={tv/g:.3f}", flush=True)
    print("(b) model: last 20 sqrt(n) drawers exact (independent), rest Gaussian with exact correlated variance")
    for n in [10**5, 10**6, 10**7, 10**8]:
        tv, se, g, v = tv_indep(n, 200000, rng)
        r = math.sqrt(math.log(n) / n)
        print(f"  n={n:.0e}  TV/r={tv/r:.4f}±{se/r:.4f}  gauss_full/r={g/r:.4f}  n Var/ln n={n*v/math.log(n):.4f}", flush=True)

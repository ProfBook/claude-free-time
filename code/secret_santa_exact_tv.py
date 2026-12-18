"""Deterministic TV(hat Secret Santa, uniform derangement), and the second-order formula (notes/17).

W = dP_hat/dU = prod_k (1+1/k)^{J_k} / G,  G = E_U prod, X = ln W.  Then
  TV = P_hat(X>0) - P_U(X>0)
     = (1/pi) int_0^inf Im[ e^{-it ln G} (F(1+it)/F(1) - F(it)/F(0)) ] dt/t      (Gil-Pelaez)
with F from the O(n * window) chain in secret_santa_exact_tv.c.  Trapezoid in t with step h:
exact up to aliasing of |X| > ~2 pi/h and truncation at tmax (both tested below).

Levy model: sqrt(n) (W-1) ~ Y with
  psi(t) = sum_{k<=n} (k/n)(e^{i t sqrt(n)/k} - 1 - i t sqrt(n)/k) + t^2
(+t^2 = the variance deficit -2 from centring), E|Y| = (2/pi) int (1 - Re e^psi)/t^2 dt.
Closed form: TV ~ sqrt((ln n + ln ln n - 1 - gamma)/n) / (2 sqrt(pi)).
"""
import itertools, math, os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
EXE = os.path.join(tempfile.mkdtemp(), "ss")
subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-o", EXE,
                os.path.join(HERE, "secret_santa_exact_tv.c"), "-lm"], check=True)
GAMMA = 0.5772156649015329


def F(n, W, a, ts):
    parts = [p for p in np.array_split(np.asarray(ts, float), 2) if len(p)]
    def run(p):
        out = subprocess.run([EXE, str(n), str(W), str(a)] + [repr(float(t)) for t in p],
                             check=True, capture_output=True, text=True).stdout
        x = np.array(out.split(), float).reshape(-1, 2)
        assert len(x) == len(p)
        return x[:, 0] + 1j * x[:, 1]
    with ThreadPoolExecutor(2) as ex:
        return np.concatenate(list(ex.map(run, parts)))


def tv(n, W, h, zmax):
    """zmax: cut t where the Gaussian part exp(-v t^2/2), v=(ln n/2)/n, has v t^2 = zmax^2."""
    ts = np.arange(1, int(zmax * math.sqrt(2 * n / math.log(n)) / h) + 1) * h
    f0, f1 = F(n, W, 0, [0.0])[0].real, F(n, W, 1, [0.0])[0].real
    G = f1 / f0
    d = np.exp(-1j * ts * math.log(G)) * (F(n, W, 1, ts) / f1 - F(n, W, 0, ts) / f0)
    # value at t=0 of Im d/t is E_hat X - E_U X; get it from the smallest t's (even function)
    g = d.imag / ts
    eps = 1e-3
    e = np.exp(-1j * eps * math.log(G)) * (F(n, W, 1, [eps])[0] / f1 - F(n, W, 0, [eps])[0] / f0)
    return h * (e.imag / eps / 2 + g.sum()) / math.pi, f0, G, abs(d[-1])


def levy_tv(n):
    t = np.linspace(0, 8, 1601)[1:]
    kmax = min(n, max(20000, 20 * math.isqrt(n)))
    k = np.arange(1, kmax + 1, dtype=float)
    re = np.zeros_like(t); im = np.zeros_like(t)
    for s in range(0, kmax, 2000):
        kk = k[s:s + 2000]; x = np.outer(t, math.sqrt(n) / kk)
        re += (-2 * np.sin(x / 2) ** 2) @ kk / n
        im += (np.sin(x) - x) @ kk / n
    if n > kmax:   # t sqrt(n)/k small there: 2nd and 3rd/4th order terms
        assert t[-1] * math.sqrt(n) / kmax < 0.5
        s1 = math.log(n / kmax) + 0.5 / n - 0.5 / kmax
        s2 = 1 / kmax - 1 / n; s3 = 0.5 * (1 / kmax**2 - 1 / n**2)
        re += -t**2 / 2 * s1 + t**4 * n / 24 * s3
        im += -t**3 * math.sqrt(n) / 6 * s2
    # The +t^2 is only meant for t << sqrt(n): past the minimum of Re psi set e^psi = 0.
    ep = np.exp(re + t**2) * np.cos(im)
    ep[np.argmin(re + t**2) + 1:] = 0
    f = (1 - ep) / t**2
    f0 = -(re[0] + t[0]**2) / t[0]**2
    dt = t[1] - t[0]
    EY = 2 / math.pi * (dt * (f0 / 2 + f.sum() - f[-1] / 2) + 1 / t[-1])
    return EY / 2 / math.sqrt(n)


def closed(n):
    return math.sqrt((math.log(n) + math.log(math.log(n)) - 1 - GAMMA) / n) / (2 * math.sqrt(math.pi))


def brute_check(n, t):
    tot = np.zeros(2, complex)
    for p in itertools.permutations(range(1, n + 1)):
        if any(p[i - 1] == i for i in range(1, n + 1)): continue
        x = sum(math.log1p(1 / (n - i)) for i in range(1, n) if p[i - 1] > i)
        tot += np.exp([1j * t * x, (1 + 1j * t) * x])
    tot /= math.factorial(n)
    got = F(n, 50, 0, [t])[0], F(n, 50, 1, [t])[0]
    assert np.allclose(tot, got, rtol=1e-12), (n, tot, got)


if __name__ == "__main__":
    for n in (2, 3, 5, 8):
        brute_check(n, 0.0); brute_check(n, 1.7)
    print("brute force n=2,3,5,8: ok")
    print("settings test n=1000:", *(f"W={W} h={h} z={z}: {tv(1000, W, h, z)[0]:.9f};"
          for W, h, z in [(9, 1, 8), (9, .5, 8), (9, 2, 8), (14, 1, 8), (9, 1, 12)]))
    print("      n      exact/r   levy/r   closed/r   (exact-levy)/exact  P(D)  |tail|", flush=True)
    for n in [int(float(a)) for a in sys.argv[1:]]:
        r = math.sqrt(math.log(n) / n)
        x, pd, G, tail = tv(n, 9, 1.0 if n < 50000 else 2.0, 8)
        l = levy_tv(n)
        print(f"{n:9d}  {x/r:.6f}  {l/r:.6f}  {closed(n)/r:.6f}  {(x-l)/x:+.5f}  {pd:.9f} {tail:.1e}", flush=True)
    for e in (5, 6, 7, 8, 9):
        n = 10**e; r = math.sqrt(math.log(n) / n)
        print(f"1e{e}: levy/r {levy_tv(n)/r:.6f}  closed/r {closed(n)/r:.6f}", flush=True)

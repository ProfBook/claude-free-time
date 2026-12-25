"""How long can a difference engine run on a log table before it must be re-seeded?

Exact simulation: registers are integers in units u = 10^-D (fixed point, all
columns aligned, as the engines add digit to digit). Each segment is seeded
with the exact forward differences of log10 at its first argument, each rounded
to the nearest unit; then the engine only adds (exactly). Output is compared to
the true log10 (mpmath) and we count entries that would be mis-rounded to p
figures, and the largest error in units of the last printed figure.

Table: mantissas of log10 N for N = 10000..99999 (step 1), i.e. a 5-digit-argument
table like Babbage's 1827 seven-figure table.
"""
import sys
from math import comb
import mpmath as mp

mp.mp.dps = 60

def true_logs(N0, N1):
    return [mp.log10(N) - 4 for N in range(N0, N1 + 1)]

def run(D, k, p, seg, N0=10000, N1=99999, logs=None):
    U = mp.mpf(10) ** D          # units per 1.0
    ulp = mp.mpf(10) ** (-p)
    if logs is None:
        logs = true_logs(N0, N1 + k + 1)
    nmis = 0; maxerr = mp.mpf(0); nseg = 0
    i = 0; total = N1 - N0 + 1
    overflow = False
    while i < total:
        # exact forward differences at logs[i]
        vals = logs[i:i + k + 1]
        diffs = []
        cur = list(vals)
        for j in range(k + 1):
            diffs.append(int(mp.nint(cur[0] * U)))
            cur = [cur[m + 1] - cur[m] for m in range(len(cur) - 1)]
        nseg += 1
        reg = diffs[:]
        for s in range(seg):
            if i >= total: break
            val = mp.mpf(reg[0]) / U
            t = logs[i]
            err = abs(val - t)
            if err > maxerr: maxerr = err
            if abs(reg[0]) >= 10 ** D: overflow = True
            if mp.nint(val / ulp) != mp.nint(t / ulp):
                nmis += 1
            # one engine cycle: column j += column j+1
            for j in range(k):
                reg[j] += reg[j + 1]
            i += 1
    return nseg, nmis, float(maxerr / ulp), overflow

def first_diffs_scale(D, k):
    """Size of the k-th difference, in register units, at both ends of the table."""
    U = 10 ** D
    out = []
    for N in (10000, 99999):
        vals = [mp.log10(N + j) for j in range(k + 2)]
        cur = vals
        for j in range(k + 1):
            if j == k or j == k+1: pass
            cur = [cur[m + 1] - cur[m] for m in range(len(cur) - 1)]
        # cur now has the (k+1)th differences; recompute kth
        cur = vals
        for j in range(k):
            cur = [cur[m + 1] - cur[m] for m in range(len(cur) - 1)]
        out.append(float(abs(cur[0]) * U))
    return out

if __name__ == "__main__":
    logs = true_logs(10000, 99999 + 10)
    print("size of k-th difference in register units at N=10000 and N=99999")
    for D, k in [(15, 2), (15, 3), (15, 4), (31, 5), (31, 6), (31, 7)]:
        print(f"  D={D} k={k}: {first_diffs_scale(D, k)}")
    configs = [
        ("Scheutz-like D=15", 15, [2, 3, 4], [7, 8]),
        ("DE2-like D=31", 31, [5, 6, 7], [7, 10, 14]),
    ]
    for name, D, ks, ps in configs:
        for p in ps:
            for k in ks:
                best = None
                for seg in [25, 50, 100, 150, 200, 300, 400, 500, 700, 1000, 1500, 2000, 3000,
                            5000, 7500, 10000, 15000, 20000, 30000, 45000, 90000]:
                    nseg, nmis, mx, ov = run(D, k, p, seg, logs=logs)
                    if nmis == 0:
                        best = (seg, nseg, mx)
                    print(f"{name} p={p} k={k} seg={seg}: segments={nseg} misrounded={nmis} maxerr={mx:.3g} ulp")
                    if nmis > 2000: break
                print(f"  => longest zero-misround segment tried: {best}")
                sys.stdout.flush()


# ---- second pass: adaptive segments with an a-priori error budget ----------

def bound(logs, i, k, n, D):
    """A-priori max error (absolute) over n outputs from seed at index i:
    truncation |Delta^{k+1}| C(n-1,k+1) (diff taken at the seed, where it is
    largest for log) + seed rounding (u/2) sum_j C(n-1,j)."""
    cur = logs[i:i + k + 2]
    for j in range(k + 1):
        cur = [cur[m + 1] - cur[m] for m in range(len(cur) - 1)]
    tr = abs(cur[0]) * comb(n - 1, k + 1)
    ro = mp.mpf(10) ** (-D) / 2 * sum(comb(n - 1, j) for j in range(k + 1))
    return tr + ro

def best_bound(logs, i, kmax, n, D):
    """The operator may leave high columns at zero: use the best order <= kmax."""
    return min((bound(logs, i, k, n, D), k) for k in range(1, kmax + 1))

def adaptive(D, kmax, p, eps_ulp, logs, N0=10000, N1=99999):
    """Seed, run as long as the bound stays under eps_ulp, reseed. Simulate exactly."""
    U = mp.mpf(10) ** D; ulp = mp.mpf(10) ** (-p); eps = eps_ulp * ulp
    total = N1 - N0 + 1
    i = 0; nseg = 0; maxerr = mp.mpf(0); nmis = 0; lens = []
    while i < total:
        # longest n with bound <= eps (doubling then bisection)
        B = lambda n: best_bound(logs, i, kmax, n, D)[0]
        lo, hi = 1, 2
        while B(hi) <= eps and hi < total - i:
            lo, hi = hi, hi * 2
        hi = min(hi, total - i)
        if B(hi) <= eps:
            lo = hi
        else:
            while hi - lo > 1:
                mid = (lo + hi) // 2
                if B(mid) <= eps: lo = mid
                else: hi = mid
        n = lo
        k = best_bound(logs, i, kmax, n, D)[1]
        cur = logs[i:i + k + 1]; reg = []
        for j in range(k + 1):
            reg.append(int(mp.nint(cur[0] * U)))
            cur = [cur[m + 1] - cur[m] for m in range(len(cur) - 1)]
        for s in range(n):
            val = mp.mpf(reg[0]) / U; t = logs[i + s]
            e = abs(val - t)
            if e > maxerr: maxerr = e
            if mp.nint(val / ulp) != mp.nint(t / ulp): nmis += 1
            for j in range(k): reg[j] += reg[j + 1]
        nseg += 1; lens.append((N0 + i, n, k)); i += n
    return nseg, float(maxerr / ulp), nmis, lens

def hard_cases(p, logs, N0=10000, delta_ulp=1e-3):
    """Arguments whose true mantissa lies within delta_ulp of a rounding tie."""
    out = []
    for i, t in enumerate(logs[:90000]):
        x = t * mp.mpf(10) ** p
        d = abs(x - mp.floor(x) - mp.mpf(0.5))
        if d < delta_ulp: out.append((N0 + i, float(d)))
    return out

# Driver for the adaptive results in notes/31: see the run3 loop described there
# (configs (D,kmax,p) x eps in {0.01, 0.1}).

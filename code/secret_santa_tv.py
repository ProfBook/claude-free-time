"""How far is the hat-method Secret Santa from a uniform derangement, for large n?

Crane & Dye (2017, Lemma 3.1): a derangement sigma (person j gives to sigma(j))
comes out of the hat method with unconditional probability
    P(sigma) = prod_{i=1..n} 1/(n - i + I(i)),
where I(i) = 1 if name i was drawn by someone before person i's turn, i.e. by
j < i, else 0 (I(1)=0 and I(n)=1 automatically).

1. success(n): exact sum of P over all derangements, by a transfer DP that
   scans k = 1..n with a = number of "open arcs" (earlier positions still
   waiting for a later value = earlier values still waiting for a later
   position). Compared with 1 - p_fail from secret_santa.py.
2. TV distance from uniform: Monte Carlo over uniform derangements,
   TV = (1/2) E_uniform |ratio - 1|, ratio = P(sigma)/success * D_n.
"""
from fractions import Fraction
import math, random, sys
from secret_santa import p_fail


def success(n):
    # dist over a: total weight. Step k (1-indexed): value k and position k.
    dist = {0: Fraction(1)}
    for k in range(1, n + 1):
        new = {}
        w1 = Fraction(1, n - k + 1)               # I(k)=1
        w0 = Fraction(1, n - k) if n - k > 0 else None  # I(k)=0
        for a, w in dist.items():
            def add(b, x):
                new[b] = new.get(b, 0) + x
            if a > 0:  # value k taken by one of a open earlier positions: I=1
                add(a - 1, w * a * a * w1)   # position k takes an open old value
                add(a, w * a * w1)           # position k opens
            if w0 is not None:  # value k opens: I=0
                if a > 0:
                    add(a, w * a * w0)       # position k takes an open old value
                add(a + 1, w * w0)           # position k opens
        dist = new
    return dist.get(0, Fraction(0))


def derangement_count(n):
    d = [1, 0]
    for m in range(2, n + 1):
        d.append((m - 1) * (d[-1] + d[-2]))
    return d[n]


def random_derangement(n, rng):
    while True:
        s = list(range(n)); rng.shuffle(s)
        if all(s[i] != i for i in range(n)):
            return s


def log_P(s):
    n = len(s)
    drawn_by = [0] * n
    for j, v in enumerate(s):
        drawn_by[v] = j
    tot = 0.0
    for i in range(n):  # 0-indexed person i is the (i+1)-th drawer
        I = 1 if drawn_by[i] < i else 0
        tot -= math.log(n - (i + 1) + I) if n - (i + 1) + I > 0 else 0.0
    return tot


def tv_mc(n, samples, rng):
    logc = math.log(derangement_count(n)) - math.log(float(success(n)))
    acc = 0.0
    for _ in range(samples):
        r = math.exp(log_P(random_derangement(n, rng)) + logc)
        acc += abs(r - 1)
    return acc / 2 / samples


if __name__ == "__main__":
    print("check success(n) == 1 - p_fail(n):")
    for n in range(3, 13):
        s = success(n)
        assert s == 1 - p_fail(n), n
    print("  ok for n=3..12")
    print("p_fail(n) for larger n, vs Schoenfield's guess 1/(n+ln n+gamma):")
    g = 0.5772156649
    for n in [20, 50, 100, 200, 400]:
        f = 1 - float(success(n))
        print(f"  n={n:4d} p_fail={f:.6f}  n*p={n*f:.4f}  guess={1/(n+math.log(n)+g):.6f}  ratio={f*(n+math.log(n)+g):.4f}")
    rng = random.Random(20261214)
    S = int(sys.argv[1]) if len(sys.argv) > 1 else 40000
    print(f"TV(hat, uniform) by Monte Carlo, {S} samples each:")
    for n in [6, 8, 12, 20, 50, 100, 300]:
        print(f"  n={n:4d}  TV~{tv_mc(n, S, rng):.4f}")
